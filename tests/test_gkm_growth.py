"""Synthetic observer feeds test accounting only. No mathematical admissions."""
import tempfile
import unittest
from pathlib import Path

from machinery.formal_projection import admitted_paths
from machinery.study_common import (Invalid, digest, inventory, read, save_state, sha,
                                    snapshot, write)
from machinery.study_observer import checkpoint, growth_ledger


class GrowthLedger(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.study = Path(temporary.name)
        self.arm = self.study/'arms/exploration'
        self.workspace = self.arm/'workspace'
        self.seed = 'MathGKM/Root.lean'
        for base in (self.study/'seed', self.workspace):
            (base/'MathGKM').mkdir(parents=True)
            (base/self.seed).write_text('-- seed')
        root_hash = sha(self.workspace/self.seed)
        write(self.study/'seed/seed-files.json', [self.seed])
        write(self.study/'seed/contract.json', {'root_file': self.seed, 'root_sha256': root_hash})
        write(self.study/'evaluation/suite.json', {})
        write(self.study/'protocol.json', {'transport': 'fixture'})
        seal = {'seed': {self.seed: root_hash}, 'suite': digest({}),
                'protocol': digest({'transport': 'fixture'}),
                'seed_files_sha256': sha(self.study/'seed/seed-files.json'),
                'observer_plan': {'root': root_hash, 'panel_hash': digest({})}}
        write(self.study/'seal.json', seal)
        save_state(self.study/'arms/baseline/state.json', {'seal_hash': digest(seal)})
        self.research = {'policy': {}, 'program': {}, 'knowledge': {}, 'components': {}, 'gkm': {}}
        self.state = {'seal_hash': digest(seal), 'seconds': 0, 'receipts': [],
                      'receipt_hashes': {}, 'round': 0, 'research': self.research}
        self.freeze('initial')

    def freeze(self, key):
        target = self.arm/'snapshots'/key
        snapshot(self.workspace, target, {}, admitted_paths(self.research, [self.seed]))
        checkpoint(self.study, 'exploration', key, self.state, target)
        save_state(self.arm/'state.json', self.state)

    def finish_round(self, before):
        key = f"round-{self.state['round']:04d}"
        if before is not None:
            job = self.arm/'jobs'/key
            receipt = {'request_id': key, 'role': 'researcher', 'before': before}
            write(job/'receipt.json', receipt)
            self.state['receipts'].append(str(job))
            self.state['receipt_hashes'][str(job)] = digest(receipt)
        self.state['round'] += 1
        self.freeze(key)

    def test_distinct_baselines_wip_and_checked_reuse(self):
        draft, scratch = 'MathGKM/A.lean', 'MathGKM/B.lean'
        before = inventory(self.workspace)
        (self.workspace/draft).write_text('λ')
        (self.workspace/scratch).write_text('shrink')
        (self.workspace/'MathGKM/Notes.md').write_text('excluded')
        self.finish_round(before)
        before = inventory(self.workspace)
        (self.workspace/draft).write_text('λxy')
        (self.workspace/scratch).write_text('x')
        self.research['knowledge']['A'] = {
            'source_files': {draft: sha(self.workspace/draft)}, 'receipt_hash': digest('A'),
            'exports': ['A.obligation', 'A.interface'], 'export_module': 'MathGKM.A', 'used_declarations': {}}
        self.finish_round(before)
        self.research['components']['B'] = {
            'source_files': {p: sha(self.workspace/p) for p in (scratch, draft)},
            'receipt_hash': digest('B'),
            'exports': ['B.obligation'], 'export_module': 'MathGKM.B',
            'used_declarations': {
                'A.obligation': {'module': 'MathGKM.A', 'source_sha256': sha(self.workspace/draft)},
                'A.interface': {'module': 'MathGKM.A', 'source_sha256': digest('other version')}}}
        self.finish_round(None)
        ledger = growth_ledger(self.study, 'exploration')
        a, b, c = ledger['rounds']
        self.assertEqual((a['from_parent_bytes'], a['from_working_bytes'],
                          a['retained_from_working_bytes']), (0, 8, 0))
        self.assertEqual((b['from_parent_bytes'], b['from_working_bytes'],
                          b['retained_from_working_bytes']), (4, 2, 2))
        self.assertFalse(b['files'][scratch]['retained'])
        self.assertEqual(c['parent']['snapshot_binding'], b['snapshot_binding'])
        self.assertEqual(c['admissions']['B']['used_prior_exports'], ['A.obligation'])
        self.assertIsNone(c['from_working_bytes'])
        self.assertEqual(ledger['total_from_parent_bytes'], 5)
        # Audit-side changes and a mutable workspace cannot alter a rerun.
        write(self.study/'audit/inputs/exploration/round-0000.json', {'tampered': True})
        (self.workspace/draft).write_text('changed')
        self.assertEqual(ledger, growth_ledger(self.study, 'exploration'))
        self.assertNotIn('from_parent_bytes', str(self.state))

    def test_working_input_is_receipt_not_previous_snapshot(self):
        name = 'MathGKM/Draft.lean'
        clean = inventory(self.workspace)
        (self.workspace/name).write_text('draft')
        self.finish_round(clean)
        self.finish_round(clean)  # A reset rewrote the same bytes after a clean start.
        ledger = growth_ledger(self.study, 'exploration')
        self.assertEqual(ledger['rounds'][1]['from_working_bytes'], 5)
        path = self.arm/'jobs/round-0001/receipt.json'
        write(path, {**read(path), 'before': inventory(self.workspace)})
        with self.assertRaisesRegex(Invalid, 'receipt binding changed'):
            growth_ledger(self.study, 'exploration')

    def test_unavailable_baseline_is_unknown_and_legacy_stays_disabled(self):
        name = 'MathGKM/Draft.lean'
        (self.workspace/name).write_text('draft')
        self.finish_round({name: digest('unobserved working version')})
        ledger = growth_ledger(self.study, 'exploration')
        self.assertIsNone(ledger['rounds'][0]['from_working_bytes'])
        del self.research['gkm']
        self.finish_round(None)
        self.assertNotIn('gkm', read(self.arm/'observer-outbox/round-0001.json'))
        with self.assertRaisesRegex(Invalid, 'enabled checkpoint'):
            growth_ledger(self.study, 'exploration')
