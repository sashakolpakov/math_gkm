"""End-to-end GKM fixture with the real watchdog, Lean and leanchecker."""
from pathlib import Path
import tempfile
import unittest

from machinery import study, study_gkm
from machinery.study_common import ROOT, load_state, lock, read
from machinery.study_observer import growth_ledger


class KernelReplay(unittest.TestCase):
    def test_automatic_discharge_and_composition(self):
        (ROOT/'.scratch').mkdir(exist_ok=True)
        base = Path(tempfile.mkdtemp(prefix='gkm-replay-', dir=ROOT/'.scratch'))
        print('RETAINED', base, flush=True)
        directory = study.freeze(base/'fixture', read(ROOT/'studies/gkm-fixture.json'),
                                 contract=read(ROOT/'contracts/harness-fixture.json'))
        with lock(directory/'controller.lock') as fd:
            arm = study.Arm(directory, 'exploration', fd)
            arm.run()
            study.verify(directory)
        self.verify_result(directory)

    def verify_result(self, directory):
        arm = directory/'arms/exploration'
        state = load_state(arm/'state.json')
        self.assertEqual(state['round'], 2, state.get('reason'))
        self.assertIsNone(state['resolution'])
        self.assertIn('finite_budget_finished', state['status'])
        study_gkm.verify_journal(arm, state)
        for role in ('plan', 'round'):
            req = read(arm/f'jobs/{role}-0001/request.json')
            self.assertEqual(req['gkm']['goal']['id'], 'fixture-leaf')
            self.assertIn('fixture-edge', req['knowledge'])
        research = state['research']
        self.assertNotIn('discharges', research['knowledge']['fixture-leg']['proposal'])
        self.assertNotEqual(research['knowledge']['fixture-leg']['proposal']['statement'],
                            research['remaining_obligations']['fixture-leaf']['statement'])
        self.assertNotIn('research/toy-0.txt', req['gkm']['working_sources'])
        self.assertTrue(req['gkm']['reset'])
        attempts = research['gkm'][1]['reuse']
        self.assertEqual([a['goal'] for a in attempts], ['fixture-leaf', 'root'])
        for attempt in attempts:
            record = research['knowledge'][attempt['id']]
            self.assertEqual(record['receipt_hash'], attempt['receipt_hash'])
            self.assertTrue(set(record['task']['required_constants']) <= record['used_declarations'].keys())
            self.assertTrue(record['task']['required_constants'])
            result = read(Path(record['validation_bundle']['directory'])/'result.json')
            self.assertTrue(result['checked'])
            self.assertEqual({row['operation'] for row in result['checks']},
                {'compile', 'kernel_replay', 'trusted_premise_inspection'})
        root = research['proposition_dag']['nodes']['root']
        self.assertEqual(root['proof_id'], attempts[-1]['id'])
        self.assertEqual(research['knowledge'][root['proof_id']]['composition']['open_leaves'], [])
        self.assertEqual(research['remaining_obligations']['fixture-leaf']['status'], 'checked')
        ledger = growth_ledger(directory, 'exploration')
        self.assertIn(research['knowledge']['fixture-edge']['exports'][0],
                      ledger['rounds'][1]['admissions'][root['proof_id']]['used_prior_exports'])
