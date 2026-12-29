"""Reuse-first search over a study arm's exact Lean obligations."""
from . import residual_dag
from .study_common import Invalid, digest, inventory, read, write
from .study_knowledge import ingest, verify_record


def frontier(state):
    """First open premise on the first retained route. Alternatives remain usable."""
    dag = state['proposition_dag']
    stack = ['root']
    seen = set()
    while stack:
        key = stack.pop()
        if key in seen:
            continue
        seen.add(key)
        if dag['nodes'][key].get('proof'):
            continue
        edges = dag['edges'].get(key)
        if not edges:
            break
        stack.extend(reversed(edges[0]['premises']))
    else:
        key = 'root'
    node = dag['nodes'][key]
    return {'id': key, 'constant': node['constant'], 'module': node['module'],
            'context': node['context'], 'proof_id': node.get('proof_id')}


def schedule(state, cap):
    goal = frontier(state)
    journal = state['gkm']
    n = 0
    for entry in reversed(journal):
        if entry['goal'] != goal or entry['next_goal'] != goal:
            break
        if entry['outcome'] == 'clean_retry':
            n += 1
    # The math deployment fixes high reasoning and a <= 1800s cap.
    minutes = (15, 20, 25, 40, 60, 90, 120, 180, 180, 300)[min(9, n)]
    reset = (n == 0 or journal[-1]['outcome'] == 'incomplete'
             or (n >= 5 and n % 2 == 1))
    return {'goal': goal, 'clean_retries': n, 'reset': reset,
            'researcher_seconds': min(cap, minutes * 60)}


def attach(request, state, plan, source):
    budget = request.setdefault('execution_budget', {})
    budget['tool_seconds'] = min(plan['researcher_seconds'],
                                 budget.get('tool_seconds', plan['researcher_seconds']))
    request['gkm'] = {**plan, 'researcher_seconds': budget['tool_seconds'],
        'working_sources': source, 'recent_attempts': state['gkm'][-3:]}
    request.setdefault('research_focus', plan['goal']['id'])


def application(name, record, key, node):
    # A claim with explicit discharges exports a conjunction whose first
    # projection is the original claim. Always re-elaborate at the new type.
    export = record['exports'][0]
    proof = export + ('.1' if record['proposal'].get('discharges') else '')
    term = (f'by\n  first\n  | exact {proof}\n  | apply {proof} <;> assumption'
            f'\n  | intros; apply {proof} <;> assumption')
    return 'mathematical_claims', {
        'statement': node['constant'], 'module': record['export_module'], 'term': term,
        'discharges': [] if key == 'root' else [key], 'dependencies': [name],
        'required_constants': [export]}, [name]


def candidates(state):
    """Try closed routes and matching statements before direct applications.

    Lean can specialize a more general export or apply it to available
    hypotheses. The declared dependency must appear in the proof closure.
    """
    dag = state['proposition_dag']
    goal = frontier(state)
    if goal['proof_id']:
        return
    claims = [(name, record) for name, record in sorted(state['knowledge'].items())
              if record['kind'] == 'mathematical_claims']
    seen, pending = set(), ['root']
    while pending:
        key = pending.pop()
        if key in seen:
            continue
        seen.add(key)
        node = dag['nodes'][key]
        if node.get('proof'):
            continue
        edges = dag['edges'].get(key, [])
        if edges:
            try:
                route = residual_dag.composition(dag, state, key)
            except residual_dag.PlanningLimit:
                # A closed subroute can still become a shorter checked leg.
                route = None
            if route and not route['open_leaves']:
                yield 'compositions', {'target_id': key}, route['dependencies']
            pending.extend(reversed([p for e in edges for p in e['premises']]))
        expected = state['remaining_obligations'].get(key, {}).get('statement')
        for name, record in claims:
            if record['proposal']['statement'] in (expected, node['constant']):
                yield application(name, record, key, node)
    for name, record in claims:
        yield application(name, record, goal['id'], goal)


def reuse(arm, state, directory):
    """Check new routes before the next proposal, including at the horizon."""
    tried = {a['id'] for row in state['gkm'] for a in row['reuse']}
    attempts = []
    for index in range(arm.p['gkm_reuse_checks']):
        if arm.stopped():
            raise Invalid('stopped during automatic reuse')
        for kind, fields, deps in candidates(state):
            parents = {k: state['knowledge'][k]['receipt_hash'] for k in deps}
            name = 'gkm-' + digest([kind, fields, parents])
            if name not in tried and name not in state['knowledge'] and name not in state['components']:
                break
        else:
            break
        for dep in deps:
            verify_record(state['knowledge'][dep], arm.workspace)
        tried.add(name)
        before = inventory(arm.workspace)
        item = {'id': name, **fields}
        ingest(arm, state, {kind: [item]}, arm.workspace, directory/str(index))
        record = state['knowledge'].get(name)
        if record:
            verify_record(record, arm.workspace)
        elif inventory(arm.workspace) != before:
            raise Invalid('failed automatic reuse changed working sources')
        attempts.append({'id': name, 'kind': kind, 'parents': parents,
            'goal': fields.get('target_id') or (fields['discharges'] or ['root'])[0],
            'receipt_hash': record['receipt_hash'] if record else None})
    return attempts


def finish(arm, transaction, start, updated, result, valid_report):
    """Append one main-round observation, never a model-authored verdict."""
    plan = start['gkm']
    prior = start['research']
    complete = result['outcome'] == 'completed'
    if complete and result['before'] != start['source']:
        raise Invalid('researcher started from unexpected sources')
    attempts = reuse(arm, updated, transaction/'reuse') if complete else []
    next_goal = frontier(updated)
    clean = (complete and valid_report and
             updated.get('submission_failures', []) == prior.get('submission_failures', []))
    old = {v['projection_hash'] for v in prior.get('own_check_feedback', [])}
    for feedback in updated.get('own_check_feedback', []):
        if (feedback['projection_hash'] not in old and not feedback['checked'] and
                feedback['diagnostic']['category'] not in {
                    'type_or_elaboration_rejection', 'required_constant_rejection'}):
            clean = False
    outcome = ('incomplete' if not clean else
               'frontier_changed' if next_goal != plan['goal'] else 'clean_retry')
    entry = {**plan, 'round': arm.s['round'], 'next_goal': next_goal,
             'outcome': outcome, 'reuse': attempts, 'researcher_receipt': digest(result)}
    path = transaction/'gkm.json'
    if path.exists() and read(path) != entry:
        raise Invalid('GKM round changed during recovery')
    write(path, entry)
    updated['gkm'].append(entry)


def verify_journal(root, state):
    """Verify retry inputs against charged main calls, including on resume."""
    research = state['research']
    journal = research['gkm']
    # Completion validation can save the current entry before round close.
    if not state['round'] <= len(journal) <= state['round'] + 1:
        raise Invalid('missing or unexpected GKM round')
    for index, entry in enumerate(journal):
        job = root/'jobs'/f'round-{index:04d}'
        receipt = read(job/'receipt.json')
        if (entry['round'] != index or entry != read(root/'rounds'/f'{index:04d}'/'gkm.json')
                or (index and journal[index-1]['next_goal'] != entry['goal'])
                or receipt['role'] != 'researcher' or receipt['request_id'] != job.name
                or entry['researcher_receipt'] != digest(receipt)
                or state['receipt_hashes'].get(str(job)) != digest(receipt)
                or (entry['outcome'] == 'clean_retry' and receipt['outcome'] != 'completed')):
            raise Invalid('GKM history disagrees with charged researcher')
        for attempt in entry['reuse']:
            bindings = dict(attempt['parents'])
            if attempt['receipt_hash']:
                bindings[attempt['id']] = attempt['receipt_hash']
            for key, expected in bindings.items():
                if research['knowledge'].get(key, {}).get('receipt_hash') != expected:
                    raise Invalid('GKM reuse lineage changed')
