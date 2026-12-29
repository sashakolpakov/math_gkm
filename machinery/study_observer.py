"""One-way checkpoint producer and a separate offline retained-source audit.

checkpoint() exports only bound mathematical state, sources and accounting.
No research/control role reads the offline ledger or computes growth.
"""
from pathlib import Path

from .study_common import Invalid, digest, read, write, verify_snapshot, sha, inside


def validate_resolution(study, manifest, resolution):
    """Bind the terminal source snapshot to the exact finished checked bundle."""
    binding = resolution.get('binding')
    if (not resolution.get('resolved') or 'finished' not in resolution or
        not isinstance(binding, dict) or digest(binding) != resolution.get('bundle_hash') or
        binding.get('contract_hash') != digest(read(study/'seed/contract.json'))):
        raise Invalid('terminal requires exact finished resolution bundle')
    expected = {m.replace('.', '/')+'.lean': h for m,h in binding['sources'].items()}
    expected[binding['claim']['correspondence']] = binding['correspondence_sha256']
    if any(manifest['files'].get(n) != h for n,h in expected.items()):
        raise Invalid('terminal snapshot differs from finished resolution sources')


def checkpoint(study, arm, key, state, snapshot):
    manifest = verify_snapshot(snapshot)
    research = state['research']
    mathematical = {k: research.get(k, {}) for k in ('knowledge', 'components', 'remaining_obligations')}
    mathematical['program'] = research['program']
    mathematical['policy'] = research['policy']
    record = {'schema': 'math-gkm.observer-input.v1', 'key': key, 'arm': arm,
        'snapshot': str(snapshot.relative_to(study)), 'snapshot_binding': manifest['binding'],
        'mathematics': mathematical, 'mathematics_binding': digest(mathematical),
        'reservation_seconds': state['seconds'],
        'worker_observed_seconds': sum(read(p+'/receipt.json').get('elapsed_seconds', 0) for p in state['receipts']),
        'controller_active_seconds': state.get('controller_active_seconds', 0),
        'accounting': 'Reservations are caps, not measured cost; controller active wall overlaps subprocess wall. Never sum overlapping totals.',
        'created': manifest['created']}
    if 'gkm' in research:
        job = study/'arms'/arm/'jobs'/key
        record['gkm'] = {'state_binding': digest(research['gkm']),
                         'researcher_receipt_hash': state.get('receipt_hashes', {}).get(str(job))}
    if key == 'terminal':
        receipt = inside(study, state['resolution_receipt'])
        resolution = read(receipt)
        if (not resolution.get('resolved') or 'finished' not in resolution or
            not resolution.get('bundle_hash') or resolution != state['resolution']):
            raise Invalid('terminal requires exact finished resolution receipt')
        validate_resolution(study, manifest, resolution)
        record['resolution'] = {'receipt': str(receipt.relative_to(study)),
            'receipt_sha256': sha(receipt), 'bundle_hash': resolution['bundle_hash'],
            'result_binding': digest(resolution)}
    target = study/'audit/inputs'/arm/(key+'.json')
    # Research-owned durable outbox; audit-side values never gate execution.
    outbox = study/'arms'/arm/'observer-outbox'/(key+'.json')
    if not outbox.exists():
        write(outbox, record)
    else:
        previous = read(outbox)
        if key == 'terminal' and (previous.get('resolution') != record['resolution'] or
                                  previous['snapshot_binding'] != record['snapshot_binding']):
            raise Invalid('terminal outbox conflicts with finished resolution')
        record = previous
    if not target.exists():
        write(target, record)
    else:
        write(study/'audit/reconciliations'/arm/(key+'-'+digest(record)+'.json'), record)
    return record


def _working_baseline(root, feed, receipt_hashes):
    """The charged researcher's actual input can already include unpromoted work."""
    key = feed['key']
    job = root/'jobs'/key
    expected = feed['gkm']['researcher_receipt_hash']
    if receipt_hashes.get(str(job)) != expected:
        raise Invalid('researcher accounting and checkpoint disagree')
    if expected is None:  # No call, e.g. a controller-only composition.
        return None
    receipt = read(job/'receipt.json')
    if (digest(receipt) != expected or receipt['role'] != 'researcher' or
            receipt['request_id'] != key):
        raise Invalid('researcher receipt binding changed')
    return receipt.get('before')  # Interrupted workers may lack an inventory.


def _growth(files, retained, previous, before, sizes):
    """Positive net change per Lean file, never net across files."""
    changes = {}
    for name, hashed in files.items():
        if not name.endswith('.lean'):
            continue
        parent = previous.get(name)
        working = before.get(name) if before is not None else None
        if (name not in retained or parent == hashed) and (before is None or working == hashed):
            continue
        size = sizes[hashed]
        old = sizes.get(working) if working else 0
        changes[name] = {
            'sha256': hashed, 'bytes': size, 'retained': name in retained,
            'parent_sha256': parent, 'working_sha256': working,
            'from_parent_bytes': max(0, size - (sizes[parent] if parent else 0)) if name in retained else None,
            'from_working_bytes': None if before is None or old is None else max(0, size - old)}

    def working_total(entries):
        deltas = [c['from_working_bytes'] for c in entries]
        return sum(deltas) if before is not None and None not in deltas else None

    promoted = [c for c in changes.values() if c['retained']]
    return {'files': changes,
            'from_parent_bytes': sum(c['from_parent_bytes'] for c in promoted),
            'from_working_bytes': working_total(changes.values()),
            'retained_from_working_bytes': working_total(promoted)}


def _admissions(records, prior, previous):
    """Match by declaration, owning module and source version, never by reported links."""
    exports = {name: record['export_module'] for record in prior.values() for name in record['exports']}
    admitted = {}
    for key in sorted(records.keys() - prior.keys()):
        record = records[key]
        used = record['used_declarations']
        matches = [name for name in exports.keys() & used.keys()
                   if used[name]['module'] == exports[name] and
                   used[name]['source_sha256'] == previous[exports[name].replace('.', '/')+'.lean']]
        admitted[key] = {'receipt_hash': record['receipt_hash'], 'used_prior_exports': sorted(matches)}
    return admitted


def growth_ledger(study, arm):
    """Reconstruct the completed prefix from frozen sources, never the live workspace."""
    from .formal_projection import admitted_paths
    from .study_burden import fixed_inputs, bound_feed
    from .study_common import load_state

    seal, _, _, seed = fixed_inputs(study)
    protocol = read(study/'protocol.json')
    if digest(protocol) != seal['protocol']:
        raise Invalid('study protocol binding changed')
    root = study/'arms'/arm
    state = load_state(root/'state.json')
    rows, sizes, previous, prior_records = [], {}, {}, {}
    parent = None
    for key in ['initial'] + [f'round-{i:04d}' for i in range(state['round'])]:
        feed, snapshot, manifest = bound_feed(study, arm, key)
        if 'gkm' not in feed:
            raise Invalid('GKM accounting requires an enabled checkpoint')
        math = feed['mathematics']
        records = {**math['knowledge'], **math['components']}
        paths = admitted_paths(math, seed)
        if (paths != manifest['admitted_modules'] or
                any(manifest['files'].get(n) != h for r in records.values()
                    for n, h in r['source_files'].items()) or
                any(records.get(k, {}).get(field) != record[field]
                    for k, record in prior_records.items()
                    for field in ('receipt_hash', 'source_files', 'exports', 'export_module'))):
            raise Invalid('retained source lineage changed')
        # Keep prior WIP sizes, too. A later admission may reuse a file verbatim
        # or replace it. A missing working hash yields unknown growth, never zero.
        for name, hashed in manifest['files'].items():
            if name.endswith('.lean'):
                sizes[hashed] = (snapshot/'source'/name).stat().st_size
        files = {name: manifest['files'][name] for name in paths}
        binding = {'key': key, 'snapshot_binding': feed['snapshot_binding'],
                   'mathematics_binding': feed['mathematics_binding'], **feed['gkm']}
        if key == 'initial':
            initial = {**binding, 'seed_bytes': sum(sizes[h] for h in files.values())}
        else:
            before = _working_baseline(root, feed, state['receipt_hashes'])
            rows.append({**binding, 'parent': parent, 'admissions': _admissions(records, prior_records, previous),
                         **_growth(manifest['files'], files, previous, before, sizes)})
        previous, prior_records, parent = files, records, binding
    return {'schema': 'math-gkm.retained-lean-growth.v1', 'arm': arm,
            'study_seal': digest(seal), 'transport': protocol['transport'], 'initial': initial, 'rounds': rows,
            'total_from_parent_bytes': sum(row['from_parent_bytes'] for row in rows),
            'meaning': 'Audit only. Positive net UTF-8 bytes per Lean file. Parent compares retained '
                       'trees. Working compares inventoried files to researcher input, including WIP '
                       'unless marked retained. Null means unknown or inapplicable. '
                       'Prior exports are observed in the checked transitive closure. '
                       'Direct terminal proofs outside the admitted library are excluded.'}


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Audit retained Lean source growth for completed GKM rounds.')
    parser.add_argument('--study', type=Path, required=True)
    parser.add_argument('--arm', choices=['baseline', 'exploration'], default='exploration')
    args = parser.parse_args()
    study = args.study.resolve()
    target = study/'audit/gkm-growth'/(args.arm+'.json')
    write(target, growth_ledger(study, args.arm))
    print(target)
