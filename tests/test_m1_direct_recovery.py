"""Offline tests of the direct recovery entry point, never a real CARLA factory."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
from test_m1_session import snapshot, result

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('direct_recovery', ROOT/'scripts/run_m1_direct_recovery.py')
direct = importlib.util.module_from_spec(spec)
spec.loader.exec_module(direct)


class DirectRecoveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.output = Path(self.tmp.name)/'recovery'
        self.observer = Mock(events=[])
        self.observer.snapshot.side_effect = [snapshot(), snapshot()]
        self.value = result()
        self.value['capture'] = False
        self.runner = Mock(side_effect=self.drive)

    def drive(self, config, output, host, speed, offset, interruption, capture):
        self.assertTrue((self.output/'before.json').exists())
        self.assertEqual((speed, offset, interruption, capture),(20/3.6,0,None,False))
        output.mkdir()
        direct.save(output/'result.json', self.value)
        return self.value

    def execute(self):
        return direct.execute('offline', self.output, observer=self.observer, runner=self.runner)

    def test_success_one_run_and_postcheck(self):
        record = self.execute()
        self.assertEqual(record['status'],'PASS')
        self.runner.assert_called_once()
        self.assertEqual(self.observer.snapshot.call_args_list[0].kwargs,{'prepare_town02':True})
        self.assertEqual(self.observer.snapshot.call_args_list[1].kwargs,{})
        self.assertEqual(json.loads((self.output/'recovery-result.json').read_text())['status'],'PASS')

    def test_load_failure_blocks_run(self):
        self.observer.snapshot.side_effect = TimeoutError('load failed')
        r=self.execute()
        self.assertEqual(r['errors'][0]['stage'],'town02_preparation')
        self.runner.assert_not_called()
        self.assertFalse((self.output/'before.json').exists())

    def test_wrong_map_blocks_run(self):
        wrong=snapshot(); wrong['map']='Town10HD_Opt'
        self.observer.snapshot.side_effect=[wrong]
        self.assertEqual(self.execute()['status'],'FAIL')
        self.runner.assert_not_called()

    def test_failed_run_stops_before_postcheck(self):
        self.value['cleanup']['ok']=False
        self.assertEqual(self.execute()['status'],'FAIL')
        self.runner.assert_called_once()
        self.assertEqual(self.observer.snapshot.call_count,1)

    def test_missing_result_stops(self):
        self.runner.side_effect=lambda *args:self.value
        self.assertEqual(self.execute()['errors'][0]['stage'],'run_result')
        self.runner.assert_called_once()

    def test_restoration_failure(self):
        wrong=snapshot(); wrong['view']['location']['x']=1
        self.observer.snapshot.side_effect=[snapshot(),wrong]
        self.assertEqual(self.execute()['errors'][0]['stage'],'restoration')

    def test_save_failure_not_success(self):
        original=direct.save
        def save(path,data):
            if path.name=='recovery-result.json':raise OSError('injected disk full')
            original(path,data)
        with patch.object(direct,'save',side_effect=save),patch.object(direct.sys,'stderr'):
            self.assertEqual(self.execute()['status'],'FAIL')

    def test_existing_directory_preserved(self):
        self.output.mkdir()
        with self.assertRaises(FileExistsError):self.execute()
        self.runner.assert_not_called()
