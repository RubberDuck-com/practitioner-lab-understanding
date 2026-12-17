import json
import subprocess
import sys
import unittest
from pathlib import Path

from billing.clock import utc_month

ROOT = Path(__file__).resolve().parents[1]


def run(surface: str, month: str):
    output = subprocess.check_output([sys.executable, "-m", "billing", surface, month], cwd=ROOT, text=True)
    return json.loads(output)


class WorkbenchSmokeTests(unittest.TestCase):
    def test_support_panel_is_addressable(self):
        self.assertIn("INV-106", run("panel", "2026-03"))

    def test_export_contains_same_month_control(self):
        self.assertIn("INV-106", run("export", "2026-03"))

    def test_late_posting_on_a_utc_ledger_stays_in_its_month(self):
        self.assertIn("INV-108", run("export", "2026-03"))

    def test_empty_month_is_an_empty_list(self):
        self.assertEqual([], run("export", "2025-01"))

    def test_month_uses_utc(self):
        self.assertEqual("2026-04", utc_month("2026-03-31T23:30:00-03:00"))


if __name__ == "__main__":
    unittest.main()
