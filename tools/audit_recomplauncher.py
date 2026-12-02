"""Read-only, offline CHAD policy audit; not the official SDK validator."""
import argparse
import json
from pathlib import Path

SCHEMA_URL = "https://recomplauncher.com/schema/recomplauncher.json"
LIMIT = 1024 * 1024
PLATFORMS = ("windows", "linux", "macos")

def audit(manifest):
    findings = []
    if not isinstance(manifest, dict):
        return {"format": None, "named_inputs": 0, "settings": 0, "platforms_declared": [],
                "prepare_declared": False, "findings": ["manifest_not_object"],
                "official_schema_verified": False, "runtime_verified": False}
    if type(manifest.get("format")) is not int or manifest.get("format") != 1:
        findings.append("format_not_1")
    if manifest.get("$schema") != SCHEMA_URL:
        findings.append("official_schema_reference_missing")
    if "game" in manifest:
        findings.append("deprecated_game_field")
    def records(key):
        values = manifest.get(key, [])
        if not isinstance(values, list) or any(not isinstance(v, dict) for v in values):
            findings.append("invalid_" + key)
            return []
        return values
    inputs = records("inputs")
    settings = records("settings")
    for name, values in (("inputs", inputs), ("settings", settings)):
        ids = [v.get("id") for v in values]
        if any(not isinstance(v, str) or not v.strip() for v in ids):
            findings.append("invalid_" + name + "_id")
        elif len(ids) != len(set(ids)):
            findings.append("duplicate_" + name + "_id")
    if not inputs:
        findings.append("named_inputs_not_declared_review_applicability")
    start = manifest.get("start")
    if not isinstance(start, dict) or not isinstance(start.get("program"), list) or not start["program"] or any(not isinstance(p, str) or not p.strip() for p in start["program"]):
        findings.append("start_program_missing_or_invalid")
    if "prepare" in manifest and not isinstance(manifest["prepare"], dict):
        findings.append("invalid_prepare")
    system = manifest.get("system", {})
    if not isinstance(system, dict):
        findings.append("invalid_system")
        system = {}
    return {"format": 1 if type(manifest.get("format")) is int and manifest.get("format") == 1 else None,
            "named_inputs": len(inputs), "settings": len(settings),
            "platforms_declared": [p for p in PLATFORMS if isinstance(system.get(p), dict)],
            "prepare_declared": "prepare" in manifest,
            "findings": sorted(set(findings)), "official_schema_verified": False,
            "runtime_verified": False}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        if not args.manifest.is_file() or args.manifest.is_symlink():
            raise ValueError("expected regular manifest")
        with args.manifest.open("rb") as stream:
            raw = stream.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise ValueError("manifest exceeds size limit")
        report = audit(json.loads(raw))
    except (OSError, ValueError, RecursionError):
        print("Invalid or unreadable manifest.")
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return 1 if report["findings"] else 0

if __name__ == "__main__":
    raise SystemExit(main())
