"""Structural regression checks for the original documentation pack."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "templates/documentation"
REQUIRED = {
    "PROJECT-README.md": [
        "Purpose and status",
        "Quick start",
        "Build and verify",
        "Support and limitations",
        "License and provenance"
    ],
    "ARCHITECTURE.md": [
        "Scope and baseline",
        "Context view (C4 level 1)",
        "Container view (C4 level 2)",
        "Component detail",
        "Constraints and verification"
    ],
    "ADR-TEMPLATE.md": [
        "Status and date",
        "Context",
        "Options considered",
        "Decision",
        "Consequences",
        "Verification and revisit"
    ],
    "AGENTS.md": [
        "Scope and authority",
        "Before editing",
        "Conventions",
        "Verification commands",
        "Safety and provenance",
        "Handoff"
    ],
    "CHANGELOG.md": [
        "Unreleased",
        "Version — YYYY-MM-DD"
    ],
    "ROADMAP.md": [
        "Objective and constraints",
        "Milestones",
        "Verification and decisions",
        "Review"
    ],
    "HANDOFF.md": [
        "Baseline and scope",
        "Changes",
        "Evidence",
        "Open work and blockers",
        "Rollback"
    ],
    "API.md": [
        "Contract and version",
        "Operations",
        "Security and data",
        "Verification and compatibility"
    ],
    "TESTING.md": [
        "Supported environments",
        "Verification matrix",
        "Evidence records",
        "Regression and rollback"
    ],
    "SECURITY.md": [
        "Scope and support",
        "Private disclosure",
        "Response and coordination",
        "Handling and prevention"
    ],
    "CONTRIBUTING.md": [
        "Intake",
        "Branch and development",
        "Verification and review",
        "Provenance and conduct"
    ],
    "DATA-CONTRACT.md": [
        "Identity and purpose",
        "Schema and semantics",
        "Examples and validation",
        "Evolution",
        "Evidence and limitations"
    ]
}

class DocumentationPackTests(unittest.TestCase):
    def test_required_sections(self):
        for filename, sections in REQUIRED.items():
            with self.subTest(filename=filename):
                body = (PACK / filename).read_text(encoding="utf-8")
                self.assertTrue(body.startswith("# "))
                self.assertIn("Template:", body)
                headings = set(re.findall(r"^## (.+)$", body, re.MULTILINE))
                self.assertTrue(set(sections) <= headings)

    def test_reference_guide(self):
        guide = (PACK / "README.md").read_text(encoding="utf-8")
        for domain in ("architecture-decision-record", "c4model.com", "agents.md",
                       "json-schema.org", "diataxis.fr", "keepachangelog.com"):
            self.assertIn(domain, guide)
        self.assertTrue((PACK / "diataxis/README.md").is_file())
        self.assertTrue((ROOT / "docs/DOCUMENTATION_STANDARD.md").is_file())

    def test_version_alignment(self):
        github = ROOT / "templates/github"
        version = (github / "VERSION").read_text(encoding="utf-8").strip()
        policy = json.loads((github / "branch-policy.json").read_text(encoding="utf-8"))
        self.assertEqual(policy["version"], version)
        self.assertIn(version, (github / "CHANGELOG.md").read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
