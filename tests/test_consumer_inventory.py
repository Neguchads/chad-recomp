import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_consumer_inventory import blob_sha, check
from feature_assurance import summarize

class ConsumerInventoryTests(unittest.TestCase):
    def setUp(self):
        self.raw = (ROOT / "examples/feature-game.json").read_bytes()
        self.baseline = summarize(json.loads(self.raw))
        self.baseline["git_blob_sha"] = blob_sha(self.raw)

    def test_exact_registry(self):
        self.assertEqual(check(self.raw, self.baseline), [])

    def test_changed_bytes(self):
        self.assertTrue(check(self.raw + b" ", self.baseline))

    def test_changed_counts(self):
        self.baseline["requirements"] = 2
        self.assertTrue(check(self.raw, self.baseline))

    def test_invalid_registry(self):
        raw = b"{}"
        self.baseline["git_blob_sha"] = blob_sha(raw)
        self.assertTrue(check(raw, self.baseline))

if __name__ == "__main__":
    unittest.main()
