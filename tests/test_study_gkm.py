"""Scheduling, source binding and search controls. No model calls."""
import copy
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from machinery import residual_dag, study, study_gkm as gkm, study_policy
from machinery.study_common import ROOT, Invalid, digest, read


class Search(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.ws = Path(temp.name)
        self.p = {**study.DEFAULT, **read(ROOT/'studies/gkm-fixture.json')}
        self.state = study_policy.initial('exploration', self.p)
        self.dag = residual_dag.graph(self.state, read(ROOT/'contracts/harness-fixture.json'))
        self.arm = SimpleNamespace(p=self.p, s={'round': 0}, workspace=self.ws, stopped=lambda: False)

    def add_edge(self, key='a'):
        self.dag['nodes'][key] = dict(constant='Exact.'+key, module='MathGKM.Target',
                                      context=digest(key), status='open')
        self.state['remaining_obligations'][key] = {'statement': '∀ n : Nat, n = n'}
        self.dag['edges'].setdefault('root', []).append(dict(id='edge-'+key, premises=[key],
            proof='edge.'+key, module='MathGKM.Edge'))
        self.state['knowledge']['edge-'+key] = dict(kind='reductions', receipt_hash=digest(key))

    def test_only_exploration_and_charged_from_frozen_pool(self):
        for config in ('gkm-sol', 'gkm-fixture'):
            study.validate_protocol({**study.DEFAULT, **read(ROOT/f'studies/{config}.json')})
        for bad in (-1, True, '1', 9):
            with self.assertRaises(Invalid):
                study.validate_protocol({**self.p, 'gkm_reuse_checks': bad})
        old = {**self.p, 'gkm_reuse_checks': 0}
        self.assertNotIn('gkm', study_policy.initial('exploration', old))
        self.assertNotIn('gkm', study_policy.initial('baseline', self.p))
        cost = lambda p: study.episode_envelope(p, 2, 0)['research'][0]
        self.assertEqual(cost(self.p) - cost(old), 4*self.p['validation_seconds'])
        with self.assertRaises(Invalid):
            study.validate_protocol({**self.p, 'arm_seconds': cost(self.p)})

    def test_schedule_uses_only_completed_attempts_on_same_exact_goal(self):
        goal = gkm.frontier(self.state)
        for n in range(12):
            plan = gkm.schedule(self.state, 1800)
            self.assertEqual(plan['researcher_seconds'], min(900 + 300*n, 1800))
            self.assertEqual(plan['reset'], n in (0, 5, 7, 9, 11))
            self.assertEqual(plan['clean_retries'], n)
            self.state['gkm'].append(dict(goal=goal, next_goal=goal, outcome='clean_retry', reuse=[]))
        self.state['gkm'].append(dict(goal=goal, next_goal=goal, outcome='incomplete', reuse=[]))
        self.assertEqual(gkm.schedule(self.state, 30)['clean_retries'], 12)
        self.assertTrue(gkm.schedule(self.state, 30)['reset'])
        self.add_edge()
        self.add_edge('b')
        self.assertEqual(gkm.frontier(self.state)['constant'], 'Exact.a')
        self.assertEqual(gkm.schedule(self.state, 30)['clean_retries'], 0)
        self.assertTrue(gkm.schedule(self.state, 30)['reset'])
        self.dag['nodes']['a']['proof'] = 'admitted'
        self.assertEqual(gkm.frontier(self.state)['id'], 'root')

    def test_projection_and_lower_tool_limit(self):
        self.add_edge()
        self.state['audit'] = 'PRIVATE'
        req = study_policy.request(self.state, 0, self.p)
        req['execution_budget'] = {'tool_seconds': 5}
        gkm.attach(req, self.state, gkm.schedule(self.state, 30), {'research/test.txt': 'hash'})
        self.assertEqual(req['gkm']['researcher_seconds'], 5)
        self.assertEqual(req['research_focus'], 'a')
        for role in ('researcher', 'proposer'):
            text = study_policy.prompt({**req, 'role': role})
            self.assertIn('GKM reuse first', text)
            self.assertNotIn('PRIVATE', text)

    def test_first_closed_route_beats_later_and_open_options(self):
        self.add_edge()
        self.add_edge('b')
        self.add_edge('c')
        for key in ('b', 'c'):
            self.dag['nodes'][key].update(proof='Use.'+key, proof_module='MathGKM.Use',
                                          status='checked', proof_id='proof-'+key)
        kind, proposal, parents = next(gkm.candidates(self.state))
        self.assertEqual((kind, proposal['target_id']), ('compositions', 'root'))
        self.assertEqual(parents, ['edge-b', 'proof-b'])

    def test_failed_application_preserves_draft_and_does_not_retry_forever(self):
        self.add_edge()
        self.state['knowledge']['old'] = dict(kind='mathematical_claims', receipt_hash=digest('old'),
            proposal={'statement': '∀ n : Nat, n = n', 'discharges': ['other']},
            exports=['Prior.use'], export_module='MathGKM.Prior')
        draft = self.ws/'MathGKM/Draft.lean'
        draft.parent.mkdir()
        draft.write_text('own draft')
        with patch.object(gkm, 'verify_record'), patch.object(gkm, 'ingest') as submit:
            rows = gkm.reuse(self.arm, self.state, self.ws/'reuse')
            self.assertEqual(len(rows), 1)
            self.assertIsNone(rows[0]['receipt_hash'])
            item = submit.call_args.args[2]['mathematical_claims'][0]
            self.assertIn('apply Prior.use.1', item['term'])
            self.assertEqual(item['statement'], 'Exact.a')
            self.assertEqual(item['required_constants'], ['Prior.use'])
            self.assertEqual(item['discharges'], ['a'])
            self.state['gkm'].append({'reuse': rows})
            self.assertEqual(gkm.reuse(self.arm, self.state, self.ws/'later'), [])
            self.assertEqual(submit.call_count, 1)
            self.assertEqual(draft.read_text(), 'own draft')
            self.assertEqual(self.dag['nodes']['a']['status'], 'open')
            self.state['gkm'].clear()
            submit.side_effect = lambda *args: draft.write_text('altered')
            with self.assertRaisesRegex(Invalid, 'changed working'):
                gkm.reuse(self.arm, self.state, self.ws/'reuse')

    def test_no_promotion_from_text_or_unconnected_representation(self):
        self.state['knowledge']['other'] = dict(kind='mathematical_claims', receipt_hash=digest('old'),
            proposal={'statement': 'True'}, exports=['Prior.use'], export_module='MathGKM.Prior')
        self.state['remaining_obligations']['unused'] = {'statement': 'True'}
        kind, item, _ = next(gkm.candidates(self.state))
        self.assertEqual(item['discharges'], [])
        self.assertEqual(item['statement'], self.dag['nodes']['root']['constant'])
        self.assertIsNone(gkm.frontier(self.state)['proof_id'])

    def test_journal_recovery_and_operational_failures(self):
        start = {'gkm': gkm.schedule(self.state, 30), 'source': {}, 'research': self.state}
        for idx, (outcome, valid, expected) in enumerate([
                ('completed', True, 'clean_retry'), ('completed', False, 'incomplete'),
                ('uncertain_effects_not_replayed', False, 'incomplete')]):
            transaction = self.ws/str(idx)
            result = {'outcome': outcome, 'before': {}}
            for _ in range(2):
                updated = copy.deepcopy(self.state)
                gkm.finish(self.arm, transaction, start, updated, result, valid)
                self.assertEqual(len(updated['gkm']), 1)
                self.assertEqual(updated['gkm'][0]['outcome'], expected)
                self.assertEqual(updated['gkm'][0], read(transaction/'gkm.json'))
            with self.assertRaises(Invalid):
                gkm.finish(self.arm, transaction, start, copy.deepcopy(self.state),
                           {**result, 'changed': True}, valid)
        with self.assertRaises(Invalid):
            gkm.finish(self.arm, self.ws, start, copy.deepcopy(self.state),
                       {'outcome': 'completed', 'before': {'unexpected': 'version'}}, True)

    def test_audit_pause_precedes_further_work_and_does_not_resolve(self):
        arm = study.Arm.__new__(study.Arm)
        arm.p = self.p
        arm.root = self.ws
        arm.s = {'resolution': None, 'pending_correspondence': {'bundle_hash': 'fixture'},
                 'active': None, 'round': 0, 'phase': 'research'}
        with patch.object(arm, 'save'), patch.object(arm, 'stopped', return_value=True):
            arm.run()
            self.assertEqual(arm.s['status'], 'awaiting_independent_correspondence')
            self.assertIsNone(arm.s['resolution'])
            arm.run(resume=True)
            self.assertEqual(arm.s['status'], 'stopped')
            self.assertEqual(arm.s['deferred_correspondence'], [{'bundle_hash': 'fixture'}])
            self.assertIsNone(arm.s['resolution'])

    def test_journal_verification_rejects_changed_receipt_or_parents(self):
        from machinery.study_common import write
        job = self.ws/'jobs/round-0000'
        result = {'request_id': job.name, 'outcome': 'completed', 'role': 'researcher'}
        write(job/'receipt.json', result)
        entry = {'round': 0, 'goal': {}, 'next_goal': {}, 'outcome': 'clean_retry',
                 'researcher_receipt': digest(result),
                 'reuse': [{'id': 'attempt', 'parents': {'leg': 'original'}, 'receipt_hash': None}]}
        write(self.ws/'rounds/0000/gkm.json', entry)
        self.state['gkm'].append(entry)
        self.state['knowledge']['leg'] = {'receipt_hash': 'original'}
        state = {'round': 1, 'research': self.state, 'receipt_hashes': {str(job): digest(result)}}
        gkm.verify_journal(self.ws, state)
        self.state['knowledge']['leg']['receipt_hash'] = 'replaced'
        with self.assertRaisesRegex(Invalid, 'lineage'):
            gkm.verify_journal(self.ws, state)
        write(job/'receipt.json', {**result, 'outcome': 'timeout'})
        with self.assertRaisesRegex(Invalid, 'researcher'):
            gkm.verify_journal(self.ws, state)

    def test_opposing_arms_receive_same_unassisted_lemma(self):
        from machinery.study_common import write
        from machinery.study_fixture import main
        import json
        write(self.ws/'contract.json', read(ROOT/'contracts/harness-fixture.json'))
        (self.ws/'research').mkdir()
        for mode in ('baseline', 'exploration'):
            for index in range(2):
                job = self.ws/(mode+str(index))
                write(job/'spec.json', {'workspace': str(self.ws), 'fixture_connected': True,
                      'fixture_gkm': True, 'request_id': 'toy', 'role': 'researcher'})
                state = study_policy.initial(mode, self.p)
                write(job/'request.json', study_policy.request(state, index, self.p))
                main(job)
                payload = json.loads(read(job/'final.json')['payload_json'])
                if index == 0:
                    self.assertEqual(payload['reductions'][0]['residuals'][0]['id'], 'fixture-leaf')
                else:
                    self.assertNotIn('discharges', payload['mathematical_claims'][0])
                    self.assertNotIn('compositions', payload)
