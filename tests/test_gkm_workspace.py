"""Round preparation against real source archives and snapshot manifests."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from machinery.gkm_workspace import prepare_workspace
from machinery.study import Arm
from machinery.study_common import Invalid, digest, inventory, read, sha, snapshot, write


class WorkspacePreparation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.arm = arm = Arm.__new__(Arm)
        arm.study = Path(tmp.name)
        arm.mode = 'exploration'
        arm.root = arm.study/'arms'/arm.mode
        self.ws = arm.workspace = arm.root/'workspace'
        self.transaction = arm.root/'rounds/0001'
        seed = {name: self.put(name) for name in ('contract.json', 'MathGKM/Goal.lean',
                'research/provenance.json', 'evidence/source.md')}
        seal = {'seed': seed}
        write(arm.study/'seal.json', seal)
        research = {group: {'a': {'source_files': {name: self.put(name)}}}
                    for group, name in [('knowledge', 'MathGKM/Claim.lean'),
                                        ('components', 'MathGKM/Bridge.lean')]}
        arm.s = {'round': 1, 'research': research, 'seal_hash': digest(seal)}
        self.retained = inventory(self.ws)
        self.drafts = ('MathGKM/Draft.lean', 'research/test.py', 'evidence/new.txt')
        for name in self.drafts:
            self.put(name)
        for name in ('.scratch/tmp', '.lake/build/Draft.olean', '.lake/packages/keep',
                     'research/untracked.bin', 'history/round-0000.json'):
            self.put(name)
        self.before = snapshot(self.ws, arm.root/'snapshots/round-0000', {})['files']

    def put(self, name):
        path = self.ws/name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(name)
        return sha(path)

    def prepare(self, reset=True):
        prepare_workspace(self.arm, self.transaction, reset)

    def test_warm_keeps_exact_drafts_and_detects_changed_source(self):
        self.prepare(False)
        self.prepare(False)
        self.assertEqual(inventory(self.ws), self.before)
        self.assertTrue((self.ws/'.scratch/tmp').exists())
        self.assertEqual(read(self.ws/'history/manifests/round-0001.json'), self.before)
        (self.ws/self.drafts[0]).write_text('unexpected change')
        with self.assertRaises(Invalid):
            self.prepare(False)

    def test_reset_preserves_all_protected_files_history_and_non_inventory(self):
        self.prepare()
        self.prepare()
        self.assertEqual(inventory(self.ws), self.retained)
        self.arm.archive_sources()  # ordinary end of round
        self.assertEqual(read(self.ws/'history/manifests/wip-0001.json'), self.before)
        for name in self.drafts:
            self.assertEqual((self.ws/'history/objects'/self.before[name]).read_text(), name)
        for name in ('.lake/packages/keep', 'research/untracked.bin', 'history/round-0000.json'):
            self.assertEqual((self.ws/name).read_text(), name)
        self.assertEqual(list((self.ws/'.scratch').iterdir()), [])
        self.assertFalse((self.ws/'.lake/build').exists())
        self.assertTrue((self.transaction/'prior-scratch/tmp').is_file())
        self.assertTrue((self.transaction/'prior-build/Draft.olean').is_file())
        write(self.transaction/'start.json', {})
        with self.assertRaises(Invalid):
            self.prepare()

    def test_reset_cannot_promote_or_destroy_pending_discovery(self):
        job = self.arm.root/'jobs/branch'
        write(job/'spec.json', {'role': 'researcher'})
        write(job/'receipt.json', {'outcome': 'completed'})
        name = self.drafts[0]
        core = {'kind': 'completion', 'source_files': {name: self.before[name]},
                'origin': {'job_key': job.name, 'arm': self.arm.mode,
                           'receipt_sha256': sha(job/'receipt.json'), 'spec_sha256': sha(job/'spec.json')}}
        key = digest(core)
        folder = f'inbox/discoveries/{key}'
        candidate = f'{folder}/source/{name}'
        path = self.ws/candidate
        path.parent.mkdir(parents=True)
        path.write_text(name)
        entry = {'binding': key, 'core': core, 'source_paths': {name: candidate},
                 'manifest': folder+'/manifest.json'}
        write(self.ws/entry['manifest'], entry)
        self.arm.s['research']['pending_discoveries'] = {key: entry}
        self.prepare()
        self.assertFalse((self.ws/name).exists())
        self.assertEqual(path.read_text(), name)
        path.write_text('changed')
        with self.assertRaises(Invalid):
            self.prepare()

    def test_interrupted_reset_resumes_only_with_same_intent_and_unchanged_files(self):
        unlink = Path.unlink
        def interrupt(path):
            unlink(path)
            raise InterruptedError()
        with patch.object(Path, 'unlink', interrupt), self.assertRaises(InterruptedError):
            self.prepare()
        self.assertEqual(len(inventory(self.ws)), len(self.before)-1)
        with self.assertRaises(Invalid):
            self.prepare(False)
        survivor = self.ws/self.drafts[1]
        survivor.write_text('uncommitted revision')
        with self.assertRaises(Invalid):
            self.prepare()
        self.assertEqual(survivor.read_text(), 'uncommitted revision')
        self.put(self.drafts[1])
        self.prepare()
        self.assertEqual(inventory(self.ws), self.retained)

    def test_protected_source_changes_and_draft_drift_block_before_reset(self):
        for name in ('contract.json', 'MathGKM/Claim.lean', 'MathGKM/Bridge.lean', self.drafts[0]):
            with self.subTest(name=name):
                (self.ws/name).write_text('changed')
                with self.assertRaises(Invalid):
                    self.prepare()
                self.assertFalse(self.transaction.exists())
                self.assertTrue((self.ws/self.drafts[1]).exists())
                self.put(name)

    def test_missing_archive_object_blocks_before_removing_any_draft(self):
        with patch('machinery.gkm_workspace._isolate_caches', side_effect=InterruptedError), \
                self.assertRaises(InterruptedError):
            self.prepare()
        archived = self.ws/'history/objects'/self.before[self.drafts[1]]
        archived.rename(archived.with_name('displaced'))
        with self.assertRaises(Invalid):
            self.prepare()
        self.assertEqual(inventory(self.ws), self.before)

    def test_history_cannot_alias_disposable_cache(self):
        (self.ws/'history/objects').symlink_to(self.ws/'.scratch', target_is_directory=True)
        with self.assertRaises(Invalid):
            self.prepare()
        self.assertEqual(inventory(self.ws), self.before)
        self.assertEqual(list((self.ws/'.scratch').iterdir()), [self.ws/'.scratch/tmp'])
