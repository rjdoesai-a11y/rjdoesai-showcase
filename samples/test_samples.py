"""Small checks for the three example scripts. Run: python3 -m unittest samples/test_samples.py"""
import json
import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "tender-screening"))
sys.path.insert(0, str(HERE / "statement-check"))
import tender_screen  # noqa: E402
import reconcile_statement  # noqa: E402
from decimal import Decimal  # noqa: E402


class TenderScreen(unittest.TestCase):
    def setUp(self):
        self.crit = json.load(open(HERE / "tender-screening" / "criteria.json"))

    def row(self, **kw):
        base = dict(id="T", title="Colorbond fence", buyer_type="x", location="Metro",
                    closing_date="2026-12-30", addendum_date="", notice_text="")
        base.update(kw)
        return base

    def test_good_fit_is_go(self):
        r = tender_screen.screen(self.row(), self.crit, date(2026, 12, 2))
        self.assertEqual(r["rec"], "GO")

    def test_far_away_is_no_go(self):
        r = tender_screen.screen(self.row(location="Remote region"), self.crit, date(2026, 12, 2))
        self.assertEqual(r["rec"], "NO-GO")

    def test_closing_soon_flag(self):
        r = tender_screen.screen(self.row(closing_date="2026-12-05"), self.crit, date(2026, 12, 2))
        self.assertTrue(r["closing_soon"])

    def test_open_question_goes_to_person(self):
        r = tender_screen.screen(self.row(notice_text="Gate size not stated."), self.crit, date(2026, 12, 2))
        self.assertTrue(r["checks"])


class Reconcile(unittest.TestCase):
    def test_three_lists(self):
        s = {("a", "1"): Decimal("10"), ("a", "2"): Decimal("20")}
        l = {("a", "2"): Decimal("21"), ("a", "3"): Decimal("5")}
        missing, different, extra = reconcile_statement.reconcile(s, l)
        self.assertEqual(missing, [("a", "1")])
        self.assertEqual(different, [("a", "2")])
        self.assertEqual(extra, [("a", "3")])


class RegoRegister(unittest.TestCase):
    def test_runs_and_flags_expired(self):
        out = subprocess.run(
            [sys.executable, str(HERE / "rego-register" / "rego_expiry.py"),
             str(HERE / "rego-register" / "example_vehicles.csv"), "--today", "2026-12-02"],
            capture_output=True, text=True, check=True).stdout
        self.assertIn("EXPIRED", out)
        self.assertIn("DUE SOON", out)


if __name__ == "__main__":
    unittest.main()
