"""Structural checks for the inactive GitHub pack; no network or execution."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "templates/github"
FORM_NAMES = {"bug_report", "feature_request", "technical_implementation",
              "research_proposal", "quality_audit", "security_improvement", "initiative"}
PROFILES = {"cpp-cmake", "python", "node-typescript", "rust", "dotnet", "documentation"}

def check_form(form):
    errors = []
    if not isinstance(form, dict) or not form.get("name") or not form.get("description"):
        return ["missing form metadata"]
    body = form.get("body")
    if not isinstance(body, list) or not body:
        return ["empty form body"]
    ids = set()
    for field in body:
        if not isinstance(field, dict):
            errors.append("invalid field")
            continue
        kind = field.get("type")
        if kind == "markdown":
            continue
        identifier = field.get("id")
        if not isinstance(identifier, str) or not re.fullmatch(r"[a-z][a-z0-9_-]*", identifier) or identifier in ids:
            errors.append("invalid or duplicate field id")
        else:
            ids.add(identifier)
        attributes = field.get("attributes", {})
        if not isinstance(attributes, dict) or not attributes.get("label"):
            errors.append("missing field label")
            continue
        if kind not in ("checkboxes", "input", "textarea"):
            errors.append("unsupported field type")
        if kind == "checkboxes":
            options = attributes.get("options")
            if not isinstance(options, list) or not options or not all(isinstance(o, dict) and o.get("label") and o.get("required") is True for o in options):
                errors.append("preflight options must be required")
    if not {"preflight", "context", "baseline", "scope"} <= ids:
        errors.append("missing common fields")
    return errors

def validate_pack(pack=PACK):
    errors = []
    try:
        forms = {p.stem for p in (pack / "ISSUE_TEMPLATE").glob("*.yml")} - {"config"}
        if forms != FORM_NAMES:
            errors.append("unexpected form set")
        for name in sorted(forms):
            form = json.loads((pack / "ISSUE_TEMPLATE" / (name + ".yml")).read_text(encoding="utf-8"))
            errors.extend(name + ": " + err for err in check_form(form))
        data = json.loads((pack / "profiles.json").read_text(encoding="utf-8"))
        ids = [p["id"] for p in data["profiles"]]
        if data["schema_version"] != 1 or set(ids) != PROFILES or len(ids) != len(PROFILES):
            errors.append("invalid profile catalog")
        if any(not p["verification"] or not isinstance(p["ecosystems"], list) for p in data["profiles"]):
            errors.append("incomplete profile")
        labels = json.loads((pack / "labels.json").read_text(encoding="utf-8"))
        names = [entry["name"] for entry in labels]
        if len(names) != len(set(names)) or any(not re.fullmatch(r"[0-9a-f]{6}", entry["color"]) for entry in labels):
            errors.append("invalid label taxonomy")
        branch = json.loads((pack / "branch-policy.json").read_text(encoding="utf-8"))
        if branch["integration"] != "development" or branch["release"] != "main":
            errors.append("unexpected default branch policy")
        for name in ("VERSION", "README.md", "PULL_REQUEST_TEMPLATE.md", "RELEASE_CHECKLIST.md",
                     "CODEOWNERS.md", "dependabot.yml.example", "workflows/quality-gate.yml.example",
                     "workflows/reusable-contract.yml.example", "ISSUE_TEMPLATE/config.yml"):
            if not (pack / name).is_file():
                errors.append("missing " + name)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        errors.append(str(exc))
    return errors

if __name__ == "__main__":
    failures = validate_pack()
    if failures:
        print("\n".join(failures))
        raise SystemExit(1)
    print("VALID draft pack structure; not GitHub rendering, workflow or ruleset verification.")
