import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from audit_recomplauncher import audit, SCHEMA_URL

class LauncherAuditTests(unittest.TestCase):
    def setUp(self):
        self.m = {"$schema": SCHEMA_URL, "format": 1, "inputs": [{"id": "game"}],
                  "start": {"program": ["Synthetic.exe"]}, "settings": [{"id": "display"}],
                  "system": {"windows": {}}}

    def test_aggregate_not_verification(self):
        r = audit(self.m)
        self.assertEqual(r["findings"], [])
        self.assertEqual(r["settings"], 1)
        self.assertEqual(r["platforms_declared"], ["windows"])
        self.assertFalse(r["official_schema_verified"])
        self.assertFalse(r["runtime_verified"])
        self.assertNotIn("Synthetic.exe", str(r))

    def test_legacy_and_duplicate(self):
        self.m["game"] = {}
        self.m["inputs"].append({"id": "game"})
        self.assertIn("deprecated_game_field", audit(self.m)["findings"])
        self.assertIn("duplicate_inputs_id", audit(self.m)["findings"])

    def test_malformed(self):
        self.m["format"] = True
        self.m["settings"] = [None]
        self.m["start"] = None
        self.assertEqual(len(audit(self.m)["findings"]), 3)
        self.assertIn("manifest_not_object", audit([])["findings"])

    def test_no_raw_data_in_report(self):
        self.m["inputs"][0]["label"] = "PRIVATE"
        self.m["system"]["PRIVATE"] = {}
        self.assertNotIn("PRIVATE", str(audit(self.m)))

if __name__ == "__main__":
    unittest.main()
