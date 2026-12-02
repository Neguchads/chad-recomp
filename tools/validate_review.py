"""Validate a local review record; never authenticate identities or approve a PR."""
import argparse
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY = json.loads((ROOT / "templates/github/review/policy.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((ROOT / "schemas/chad.review.schema.json").read_text(encoding="utf-8"))

def structural(value, spec, path="record"):
    errors = []
    if "anyOf" in spec:
        return [] if any(not structural(value, s, path) for s in spec["anyOf"]) else [path + ": invalid alternative"]
    if "const" in spec and (type(value) is not type(spec["const"]) or value != spec["const"]):
        errors.append(path + ": invalid constant")
    if "enum" in spec and value not in spec["enum"]:
        errors.append(path + ": invalid choice")
    kind = spec.get("type")
    if kind == "object":
        if not isinstance(value, dict):
            return errors + [path + ": expected object"]
        if set(value) != set(spec["required"]):
            return errors + [path + ": missing or unexpected fields"]
        for key, child in spec["properties"].items():
            errors.extend(structural(value[key], child, path + "." + key))
    elif kind == "array":
        if not isinstance(value, list):
            return errors + [path + ": expected array"]
        for index, item in enumerate(value):
            errors.extend(structural(item, spec["items"], f"{path}[{index}]"))
    elif kind == "string":
        if not isinstance(value, str) or not value.strip():
            return errors + [path + ": expected nonempty string"]
        if "pattern" in spec and not re.fullmatch(spec["pattern"], value):
            errors.append(path + ": invalid format")
        if spec.get("format") == "date":
            try:
                if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
                    raise ValueError("invalid date")
                date.fromisoformat(value)
            except ValueError:
                errors.append(path + ": invalid date")
    elif kind == "integer":
        if type(value) is not int or value < spec.get("minimum", 0):
            errors.append(path + ": invalid integer")
    elif kind == "null" and value is not None:
        errors.append(path + ": expected null")
    return errors

def assess(record, expected_head=None, expected_base=None, expected_repository=None, expected_pr=None, as_of=None):
    errors = structural(record, SCHEMA)
    if errors:
        return errors, []
    blockers = []
    if expected_head is not None and record["head_sha"] != expected_head:
        blockers.append("stale head revision")
    if expected_base is not None and record["base_sha"] != expected_base:
        blockers.append("stale base revision")
    if expected_repository is not None and record["repository"].casefold() != expected_repository.casefold():
        blockers.append("repository mismatch")
    if expected_pr is not None and record["pull_request"] != expected_pr:
        blockers.append("pull request mismatch")
    if record["base_sha"] == record["head_sha"]:
        errors.append("base and head must differ")
    reviewer = record["reviewer"]
    if reviewer["relationship"] == "independent" and reviewer["identity"].casefold() == record["author"].casefold():
        errors.append("reviewer cannot claim independence from self")
    if reviewer["kind"] == "automated" and reviewer["relationship"] == "independent":
        errors.append("automated review cannot claim independent human review")
    areas = {}
    for area in record["areas"]:
        if area["area"] in areas:
            errors.append("duplicate area: " + area["area"])
        areas[area["area"]] = area
        if area["result"] in ("fail", "blocked"):
            blockers.append("unresolved area: " + area["area"])
    for name in POLICY["risk_requirements"][record["risk"]]:
        if name not in areas or areas[name]["result"] != "pass":
            blockers.append("required area not passed: " + name)
    ids = set()
    for finding in record["findings"]:
        fid = finding["id"]
        if fid in ids:
            errors.append("duplicate finding: " + fid)
        ids.add(fid)
        disposition = finding["disposition"]
        if disposition == "open":
            blockers.append("open finding: " + fid)
        if disposition == "accepted_exception":
            exception = finding["exception"]
            if finding["severity"] in ("critical", "high") or record["risk"] == "R3":
                blockers.append("non-waivable finding: " + fid)
            if exception is None:
                errors.append("missing exception authorization: " + fid)
            elif as_of is None:
                blockers.append("exception review date requires explicit --as-of: " + fid)
            elif date.fromisoformat(exception["review_date"]) < as_of:
                blockers.append("expired exception: " + fid)
        elif finding["exception"] is not None:
            errors.append("unexpected exception: " + fid)
    if record["decision"] != "ready_for_owner_review":
        blockers.append("review decision is not ready for owner review")
    if record["decision"] == "ready_for_owner_review" and blockers:
        errors.append("ready decision conflicts with blockers")
    return errors, blockers

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("record", type=Path)
    p.add_argument("--head", required=True, help="actual current PR head SHA from a trusted source")
    p.add_argument("--base", required=True, help="actual current base SHA")
    p.add_argument("--repository", required=True)
    p.add_argument("--pr", required=True, type=int)
    p.add_argument("--as-of", type=date.fromisoformat)
    args = p.parse_args()
    try:
        record = json.loads(args.record.read_text(encoding="utf-8"))
        errors, blockers = assess(record, args.head, args.base, args.repository, args.pr, args.as_of)
    except (OSError, ValueError, TypeError, KeyError, RecursionError) as exc:
        errors, blockers = [str(exc)], []
    print(json.dumps({"errors": errors, "blockers": blockers,
                      "status": "invalid" if errors else "blocked" if blockers else "record_valid",
                      "limitation": "Structural and declared-policy checks only; no identity, evidence, GitHub approval or merge certification."}, indent=2))
    return 1 if errors or blockers else 0

if __name__ == "__main__":
    raise SystemExit(main())
