import io
import json
import unittest
from contextlib import redirect_stdout
from dataclasses import asdict
from unittest.mock import patch

import vpnspeed


class BaselineOutputTest(unittest.TestCase):
    def run_baseline(self, *args):
        sample = vpnspeed.Measurement(123.0, 100.0, 50.0, 12.0, 1.5, "baseline")
        output = io.StringIO()
        with patch.object(vpnspeed, "run_measurement", return_value=sample) as measure, \
                patch.object(vpnspeed, "save_baseline") as save, redirect_stdout(output):
            self.assertEqual(vpnspeed.main(["--baseline-only", *args]), 0)
        measure.assert_called_once_with("baseline")
        save.assert_called_once_with(sample)
        return sample, output.getvalue()

    def test_baseline_json(self):
        sample, output = self.run_baseline("--json")
        self.assertEqual(json.loads(output), {"baseline": asdict(sample)})

    def test_baseline_text(self):
        _, output = self.run_baseline()
        self.assertEqual(
            output,
            "Baseline saved: dl=100.0 Mbps, ul=50.0 Mbps, latency=12.0 ms\n",
        )
