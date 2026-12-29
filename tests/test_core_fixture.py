"""Clean source checkouts can exercise core-only fixtures without Lake."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from machinery import protocol, study_common, study_transfer, trust


class CoreFixtureTests(unittest.TestCase):
    def test_missing_packages_and_dependency_binding(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            core = root/'core'
            core.mkdir()
            (core/'Lean.olean').write_bytes(b'core fixture')
            workspace = root/'workspace'
            with patch.object(study_common, 'ROOT', root), \
                    patch.object(study_transfer, 'CORE', core), \
                    patch.multiple(trust, CORE=core, LEAN=Path(__file__), CHECKER=Path(__file__)):
                study_common.dependencies(workspace)
                first = study_common.dependency_identity()
                self.assertEqual(set(first['trees']), {'lean-core'})
                self.assertFalse((root/'.lake').exists())
                self.assertEqual(study_transfer.dependency_paths(workspace), [core])
                module = workspace/'MathGKM/Toy.lean'
                module.parent.mkdir()
                module.write_text('import Lean\n')
                study_transfer.collect(workspace, 'MathGKM.Toy')
                module.write_text('import Mathlib\n')
                with self.assertRaisesRegex(study_common.Invalid, 'unpinned dependency'):
                    study_transfer.collect(workspace, 'MathGKM.Toy')
                package = root/'.lake/packages/mathlib/.lake/build/lib/lean'
                package.mkdir(parents=True)
                (package/'Mathlib.olean').write_bytes(b'package fixture')
                self.assertNotEqual(study_common.dependency_identity(), first)
                study_common.dependencies(workspace)
                study_transfer.collect(workspace, 'MathGKM.Toy')

    def test_protocol_creates_missing_scratch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'MathGKM').mkdir()
            (root/'MathGKM/Protocol.lean').write_text('import Lean\n')
            with patch.object(protocol, 'ROOT', root), patch.object(protocol, 'run',
                    return_value={'returncode': 0, 'termination': None, 'stdout': '{}'}) as run:
                protocol.transition({}, 'record')
            cwd = run.call_args.kwargs['cwd']
            self.assertEqual(cwd.parent, root/'.scratch')
            self.assertEqual(study_common.read(cwd/'invocation.json'), {'state': {}, 'command': 'record'})

    def test_neutral_contract_is_bound_to_the_fixture(self):
        root = study_common.ROOT
        contract = study_common.read(root/'contracts/harness-fixture.json')
        self.assertEqual(contract['id'], 'neutral-mechanism-fixture-v1')
        self.assertEqual(contract['root_sha256'], study_common.sha(root/'MathGKM/HarnessFixture.lean'))
