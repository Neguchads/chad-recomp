import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from validate_governance import check_form, validate_pack

class GovernanceTests(unittest.TestCase):
    def test_pack_structure(self):
        self.assertEqual(validate_pack(), [])

    def test_duplicate_field_id(self):
        form = json.loads((ROOT / "templates/github/ISSUE_TEMPLATE/bug_report.yml").read_text(encoding="utf-8"))
        form["body"].append(form["body"][0])
        self.assertTrue(check_form(form))

    def test_missing_common_fields(self):
        self.assertTrue(check_form({"name": "Test", "description": "Test", "body": [{"type": "markdown"}]}))

if __name__ == "__main__":
    unittest.main()
