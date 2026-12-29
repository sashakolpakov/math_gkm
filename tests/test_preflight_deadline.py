"""Synthetic clock and nonlaunch checks for the optional deployment budget."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from machinery import study, study_deployment as deployment
from machinery.study_common import ROOT, Invalid, read


class SetupDeadline(unittest.TestCase):
    def setUp(self):
        (ROOT/'.scratch').mkdir(exist_ok=True)
        tmp = tempfile.TemporaryDirectory(dir=ROOT/'.scratch')
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)/'preflight'

    def test_invalid_limits_before_writes(self):
        for seconds, total in [(1801, 7200), (1800, 1799), (20, True), (20, 45.0), (20, 7201)]:
            with self.assertRaises(Invalid):
                deployment.preflight(self.out, seconds=seconds, total_seconds=total)
            self.assertFalse(self.out.exists())
        for total in [1800.0, True, 1799, 7201]:
            with self.assertRaises(Invalid):
                study.freeze(self.out, {'transport':'live'}, setup_seconds=total)
            self.assertFalse(self.out.exists())
        with self.assertRaises(Invalid):
            study.freeze(self.out, setup_seconds=3600)
        self.assertFalse(self.out.exists())

    def test_freeze_requires_real_controls_before_creating_seed(self):
        with patch.object(study, 'authorize_live'), patch.object(
            deployment, 'require_deployment', side_effect=Invalid('not ready')
        ) as require:
            with self.assertRaisesRegex(Invalid, 'not ready'):
                study.freeze(self.out, {'transport':'live'}, setup_seconds=7200)
            require.assert_called_once_with(self.out/'deployment-preflight',
                                            seconds=1800, total_seconds=7200)
        for name in ('seed', 'seal.json', 'arms'):
            self.assertFalse((self.out/name).exists())

    def run_to_deadline(self, total):
        elapsed = [0]
        limits = []
        def exhaust(workspace, task, solution, directory, seconds, **options):
            self.assertTrue(options['live'])
            limits.append(seconds)
            elapsed[0] += seconds
            return {'checked': True, 'checks': []}
        probes = [dict(returncode=code, termination=None, stdout=out, stderr=err)
                  for code, out, err in [(0, 'neutral-wrapper-startup', ''), (0, 'Lean', ''),
                                         (1, '', 'Permission denied'), (2, '', 'Permission denied')]]
        with patch.object(deployment.time, 'monotonic', side_effect=lambda: elapsed[0]), \
             patch.object(deployment, 'deployment_identity', return_value={}), \
             patch.object(deployment, 'run', side_effect=probes) as probe, \
             patch.object(deployment, 'check_task', side_effect=exhaust), \
             patch('machinery.study_completion.check') as completion:
            report = deployment.preflight(self.out, seconds=1800, total_seconds=total)
        self.assertFalse(report['ready'])
        self.assertIn('total time budget exhausted', report['failure'])
        self.assertFalse(read(self.out/'receipt.json')['ready'])
        self.assertEqual(report['budget_seconds'], total or 1800)
        self.assertEqual(report['control_limit_seconds'], 1800)
        self.assertEqual([call.kwargs['timeout'] for call in probe.call_args_list], [5]*4)
        completion.assert_not_called()
        return limits

    def test_default_has_one_shared_deadline(self):
        self.assertEqual(self.run_to_deadline(None), [1800])

    def test_extended_deadline_preserves_cap_and_shortens_last_control(self):
        self.assertEqual(self.run_to_deadline(3750), [1800, 1800, 150])
