"""Model-free replay of the Markov height lemma using the GKM validator and search.

Run from the repository root. This submits the two local source artifacts,
never issues a role call and never writes a campaign authorization.
"""
from pathlib import Path
import shutil
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from machinery import residual_dag, study_gkm, study_knowledge, study_policy
from machinery.study_common import ROOT, dependencies, read, save_state, sha, write


class LocalChecks:
    # study_knowledge uses this flag only to select sandbox-exec for Lean.
    # This class has no model or controller methods.
    p = dict(transport='live', validation_seconds=1800,
             knowledge_checks_per_round=2, gkm_reuse_checks=1)

    def __init__(self):
        (ROOT/'.scratch').mkdir(exist_ok=True)
        self.root = Path(tempfile.mkdtemp(prefix='markov-local-', dir=ROOT/'.scratch'))
        print(self.root, flush=True)
        self.workspace = self.root/'workspace'
        for name in ('MathGKM', 'research', '.scratch'):
            (self.workspace/name).mkdir(parents=True, exist_ok=True)
        dependencies(self.workspace)
        self.contract = read(ROOT/'contracts/markov-clean-v2.json')
        write(self.workspace/'contract.json', self.contract)
        goal = self.contract['root_file']
        if sha(ROOT/goal) != self.contract['root_sha256']:
            raise ValueError('Pinned Markov goal changed')
        shutil.copyfile(ROOT/goal, self.workspace/goal)
        for source in (HERE/'formal/WordHeight.lean', HERE/'AtFloor.lean'):
            shutil.copyfile(source, self.workspace/'MathGKM'/source.name)
        self.reservations = {}

    def reserve(self, key, seconds):
        if key in self.reservations or len(self.reservations) >= 3 or seconds > 1800:
            raise ValueError('Exceeded local validation budget')
        self.reservations[key] = dict(seconds=seconds, start=time.time())
        write(self.root/'reservations.json', self.reservations)

    def stopped(self):
        return (self.root/'STOP').exists()


def main():
    arm = LocalChecks()
    state = study_policy.initial('exploration', arm.p)
    residual_dag.graph(state, arm.contract)
    ns = 'MathGKM.Markov.Retry.'
    heights = '∀ path : List Bool, ' + ns + 'HeightBounds path'
    leaf = 'word-height'
    remaining = 'middle-coefficients'
    items = [
        ('reductions', dict(id='floor-reduction', module='MathGKM.AtFloor',
             residuals=[dict(id=leaf, statement=heights),
                        dict(id=remaining, statement=ns+'MiddleLC')],
             term=ns+'assemble', required_constants=[ns+'assemble'])),
        ('mathematical_claims', dict(id='height-theorem', module='MathGKM.AtFloor',
             statement=heights, term=ns+'fullWord_height',
             required_constants=[ns+'fullWord_height'])),
    ]
    write(arm.root/'proposals.json', items)
    for kind, item in items:
        print('Checking', item['id'], flush=True)
        study_knowledge.ingest(arm, state, {kind: [item]}, arm.workspace, arm.root/item['id'])
        save_state(arm.root/'state.json', state)
        if item['id'] not in state['knowledge']:
            raise RuntimeError('No admission. See retained checks in ' + str(arm.root))
        study_knowledge.verify_record(state['knowledge'][item['id']], arm.workspace)

    before = study_gkm.frontier(state)
    print('Checking automatic reuse at', before['id'], flush=True)
    attempts = study_gkm.reuse(arm, state, arm.root/'reuse')
    save_state(arm.root/'state.json', state)
    after = study_gkm.frontier(state)
    if (before['id'] != leaf or len(attempts) != 1 or not attempts[0]['receipt_hash']
            or after['id'] != remaining or state['proposition_dag']['nodes']['root'].get('proof')):
        raise RuntimeError('Expected one verified application and an open root. See ' + str(arm.root))
    result = dict(before=before, after=after, reuse=attempts, hosted_calls=0,
                  scope='Local Lean replay only. MiddleLC and Conjecture63 remain open.')
    write(arm.root/'summary.json', result)
    print(result, flush=True)


if __name__ == '__main__':
    main()
