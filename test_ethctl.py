import runpy
import unittest
from unittest.mock import patch

app = runpy.run_path("ethctl")["snapshot"].__globals__

class StatusTests(unittest.TestCase):
    def test_payload(self):
        sync = dict(is_syncing=False, el_offline=False, is_optimistic=True)
        data = {"reth_consensus_engine_beacon_new_payload_"+k:v for k,v in
                dict(latency_count=2, latency_sum=.2, last=.08).items()}
        self.assertNotIn("last_ms", app["payload_stats"](data, sync))
        sync["is_optimistic"] = False
        result = app["payload_stats"](data, sync)
        self.assertEqual(result["last_ms"], 80)
        self.assertEqual(result["valid_avg_ms"], 100)

    def test_disk(self):
        with patch("os.path.ismount", return_value=False):
            self.assertRaises(ValueError, app["disk"])
        with patch("os.path.ismount", return_value=True), patch.dict(app, UUID="expected", cmd=lambda *a:"other"):
            self.assertRaises(ValueError, app["disk"])

    def test_rates(self):
        monitor = app["Monitor"]()
        for i in (1, 2):
            d = dict(io=dict(device="example", reads=16000*i, read_ms=640*i),
                     swap=dict(in_bytes=i*4096), network={}, reth={}, stages={}, cpu={})
            monitor.update(d, i)
        self.assertEqual(d["io"]["read_await_us"], 40)
        self.assertEqual(d["swap"]["in_kib_s"], 4)

if __name__ == "__main__":
    unittest.main()
