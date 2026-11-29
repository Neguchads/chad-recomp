import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from feature_assurance import validate, summarize

class FeatureAssuranceTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "examples/feature-game.json").read_text(encoding="utf-8"))
        self.feature = self.data["groups"][0]["features"][0]

    def test_two_synthetic_profiles(self):
        for name in ("feature-game.json", "feature-tool.json"):
            data = json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))
            self.assertEqual(validate(data), [])
            self.assertEqual(summarize(data)["requirements"], 1)
            self.assertEqual(summarize(data)["evidence_reference_coverage"], 0)

    def test_duplicate_requirement(self):
        self.data["groups"][0]["features"].append(copy.deepcopy(self.feature))
        self.assertTrue(validate(self.data))

    def test_invalid_status(self):
        self.feature["status"] = "certified"
        self.assertTrue(validate(self.data))

    def test_path_traversal(self):
        self.feature["source"] = "../private"
        self.assertTrue(validate(self.data))

    def test_invalid_evidence(self):
        self.feature["runtime_evidence"] = ["same", "same"]
        self.assertTrue(validate(self.data))

    def test_invalid_issue(self):
        self.feature["issue"] = True
        self.assertTrue(validate(self.data))

    def test_stale_summary(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "summary.json"
            cmd = [sys.executable, str(ROOT / "tools/feature_assurance.py"),
                   str(ROOT / "examples/feature-game.json"), "--output", str(out)]
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(subprocess.run(cmd + ["--check"], capture_output=True).returncode, 0)
            out.write_text("{}", encoding="utf-8")
            self.assertNotEqual(subprocess.run(cmd + ["--check"], capture_output=True).returncode, 0)

if __name__ == "__main__":
    unittest.main()
