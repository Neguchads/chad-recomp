import copy
import json
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from validate_review import assess

class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.r = json.loads((ROOT / "examples/review.json").read_text(encoding="utf-8"))

    def finding(self):
        return {"id": "F-001", "severity": "high", "location": "example.py:1",
                "description": "Synthetic defect", "evidence": "Synthetic reproduction",
                "disposition": "open", "resolution": "Pending", "exception": None}

    def test_valid_synthetic_record(self):
        self.assertEqual(assess(self.r, "2"*40, "1"*40, "example/synthetic-project", 1), ([], []))

    def test_stale_and_wrong_target(self):
        errors, blockers = assess(self.r, "3"*40, "4"*40, "other/project", 2)
        self.assertTrue(errors)
        self.assertEqual(len(blockers), 4)

    def test_open_finding_blocks(self):
        self.r["findings"] = [self.finding()]
        self.assertTrue(assess(self.r)[1])

    def test_high_exception_blocks(self):
        f = self.finding()
        f["disposition"] = "accepted_exception"
        f["exception"] = {"owner":"owner","approval_ref":"synthetic approval","rationale":"reason",
                          "compensating_controls":"control","review_date":"2027-01-01"}
        self.r["findings"] = [f]
        self.assertIn("non-waivable finding: F-001", assess(self.r, as_of=date(2026,11,29))[1])
        f["severity"] = "low"
        self.assertIn("expired exception: F-001", assess(self.r, as_of=date(2027,1,2))[1])
        self.assertTrue(assess(self.r)[1])

    def test_required_area_not_run(self):
        self.r["areas"][0]["result"] = "not_run"
        self.assertTrue(assess(self.r)[1])

    def test_risk_expansion(self):
        self.r["risk"] = "R3"
        self.assertTrue(assess(self.r)[1])

    def test_duplicate_area_and_finding(self):
        self.r["areas"].append(copy.deepcopy(self.r["areas"][0]))
        self.r["findings"] = [self.finding(), self.finding()]
        self.assertTrue(any("duplicate area" in e for e in assess(self.r)[0]))
        self.assertTrue(any("duplicate finding" in e for e in assess(self.r)[0]))

    def test_false_independence(self):
        self.r["reviewer"]["relationship"] = "independent"
        self.r["reviewer"]["identity"] = self.r["author"]
        self.assertTrue(assess(self.r)[0])

    def test_pending_decision_is_not_ready(self):
        self.r["decision"] = "review_pending"
        self.assertIn("review decision is not ready for owner review", assess(self.r)[1])

    def test_invalid_shape(self):
        self.r["pull_request"] = True
        self.assertTrue(assess(self.r)[0])

if __name__ == "__main__":
    unittest.main()
