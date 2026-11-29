import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from validate_governance import FORM_NAMES, check_form

class SelfAdoptionTests(unittest.TestCase):
    def test_forms_match_master(self):
        for name in sorted(FORM_NAMES):
            path = "ISSUE_TEMPLATE/" + name + ".yml"
            master = (ROOT / "templates/github" / path).read_text(encoding="utf-8")
            installed = (ROOT / ".github" / path).read_text(encoding="utf-8")
            self.assertEqual(master, installed)
            self.assertEqual(check_form(json.loads(installed)), [])

    def test_pr_template_matches_master(self):
        self.assertEqual(
            (ROOT / ".github/PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8"),
            (ROOT / "templates/github/PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8"))

    def test_legacy_toolchain_template_preserved(self):
        self.assertTrue((ROOT / ".github/ISSUE_TEMPLATE/toolchain.md").is_file())

    def test_local_security_route(self):
        config = json.loads((ROOT / ".github/ISSUE_TEMPLATE/config.yml").read_text(encoding="utf-8"))
        self.assertTrue(any(link["url"].endswith("/security/policy") for link in config["contact_links"]))

if __name__ == "__main__":
    unittest.main()
