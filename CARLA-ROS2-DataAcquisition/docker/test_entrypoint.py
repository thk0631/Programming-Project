"""No GPU, network or running simulator needed."""
import unittest
from unittest.mock import Mock, patch
import entrypoint as demo


class StartupTests(unittest.TestCase):
    def setUp(self):
        self.world = Mock()
        self.world.get_map.return_value.to_opendrive.return_value = "other"
        self.world.get_settings.return_value.synchronous_mode = False
        self.world.get_actors.return_value = []
        self.run = self.enterContext(patch.object(demo.subprocess, "run"))

    def test_keep_same_map(self):
        self.world.get_map.return_value.to_opendrive.return_value = demo.MAP.read_text()
        demo.prepare(self.world, True)
        self.run.assert_not_called()

    def test_keep_external_map(self):
        with self.assertRaisesRegex(SystemExit, "init"):
            demo.prepare(self.world, False)
        self.run.assert_not_called()

    def test_load_map(self):
        demo.prepare(self.world, True)
        self.run.assert_called_once_with(
            [demo.sys.executable, "tools/load_sketch_town.py", "--reset"], check=True)

    def test_active_session(self):
        for kind in ("vehicle.test", "sensor.test", "walker.test"):
            self.world.get_actors.return_value = [Mock(type_id=kind)]
            with self.assertRaises(SystemExit):
                demo.prepare(self.world, True)
        self.run.assert_not_called()

    def test_sync_session(self):
        self.world.get_settings.return_value.synchronous_mode = True
        with self.assertRaises(SystemExit):
            demo.prepare(self.world, True)
        self.run.assert_not_called()

    @patch.object(demo.carla, "Client")
    def test_wrong_version(self, factory):
        factory.return_value.get_server_version.return_value = "0.9.15"
        with self.assertRaisesRegex(SystemExit, "0.9.16"):
            demo.connect()

    @patch.object(demo.time, "sleep")
    @patch.object(demo.carla, "Client")
    def test_wait_for_server(self, factory, sleep):
        client = factory.return_value
        client.get_server_version.side_effect = [RuntimeError(), "0.9.16"]
        self.assertEqual(demo.connect(), (client, client.get_world.return_value))
        sleep.assert_called_once_with(1)

    @patch.object(demo.carla, "Client")
    def test_no_response(self, factory):
        factory.return_value.get_server_version.side_effect = RuntimeError()
        with self.assertRaisesRegex(SystemExit, "2000"):
            demo.connect(timeout=0)
