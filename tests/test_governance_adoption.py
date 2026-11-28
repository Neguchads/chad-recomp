import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from preview_governance_adoption import preview, PACK

class AdoptionPreviewTests(unittest.TestCase):
    def test_empty_consumer_untouched(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            result = preview(root)
            self.assertEqual(len(result["files"]), 8)
            self.assertTrue(all(x["status"] == "candidate_addition" for x in result["files"]))
            self.assertEqual(list(root.iterdir()), [])

    def test_existing_form_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / ".github/ISSUE_TEMPLATE/bug_report.yml"
            target.parent.mkdir(parents=True)
            target.write_text("local customization", encoding="utf-8")
            result = preview(root)
            entry = next(x for x in result["files"] if x["target"].endswith("bug_report.yml"))
            self.assertEqual(entry["status"], "review_existing")
            self.assertEqual(target.read_text(encoding="utf-8"), "local customization")

    def test_identical(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / ".github/ISSUE_TEMPLATE/bug_report.yml"
            target.parent.mkdir(parents=True)
            target.write_bytes((PACK / "ISSUE_TEMPLATE/bug_report.yml").read_bytes())
            self.assertEqual(preview(root)["files"][0]["status"], "identical")

    def test_lowercase_pr_template(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / ".github/pull_request_template.md"
            target.parent.mkdir(parents=True)
            target.write_text("existing", encoding="utf-8")
            self.assertEqual(preview(root)["files"][-1]["status"], "manual_review_alternate_pr_template")

    def test_uppercase_pr_template_identical(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / ".github/PULL_REQUEST_TEMPLATE.md"
            target.parent.mkdir(parents=True)
            target.write_bytes((PACK / "PULL_REQUEST_TEMPLATE.md").read_bytes())
            self.assertEqual(preview(root)["files"][-1]["status"], "identical")

if __name__ == "__main__":
    unittest.main()
