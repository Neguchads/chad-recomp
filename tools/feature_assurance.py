"""Read-only feature inventory validation and deterministic summary generation."""
import argparse
import json
import re
from collections import Counter
from pathlib import Path, PurePosixPath

STATUSES = ("documented_verified", "implemented", "beta", "partial",
            "planned", "unverified", "in_progress", "blocked", "regression")
ROOT_FIELDS = {"schema_version", "baseline_commit", "baseline_release", "method", "groups"}
GROUP_FIELDS = {"id", "name", "features"}
FEATURE_FIELDS = {"id", "name", "status", "source", "issue", "acceptance", "runtime_evidence"}

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def validate(data):
    errors = []
    def fields(value, expected, where):
        if not isinstance(value, dict) or set(value) != expected:
            errors.append(where + ": unexpected or missing fields")
            return False
        return True
    if not fields(data, ROOT_FIELDS, "registry"):
        return errors
    if type(data["schema_version"]) is not int or data["schema_version"] != 1:
        errors.append("unsupported schema version")
    if not isinstance(data["baseline_commit"], str) or not re.fullmatch(r"[a-f0-9]{40}", data["baseline_commit"]):
        errors.append("invalid baseline commit")
    for key in ("baseline_release", "method"):
        if not nonempty(data[key]):
            errors.append("missing " + key)
    groups = data["groups"]
    if not isinstance(groups, list) or not groups:
        return errors + ["groups must be a nonempty list"]
    group_ids, feature_ids = set(), set()
    for i, group in enumerate(groups):
        where = "group " + str(i)
        if not fields(group, GROUP_FIELDS, where):
            continue
        gid = group["id"]
        if not isinstance(gid, str) or not re.fullmatch(r"[A-Z][A-Z0-9_-]*", gid):
            errors.append(where + ": invalid id")
            continue
        if gid in group_ids:
            errors.append(where + ": duplicate group id")
        group_ids.add(gid)
        if not nonempty(group["name"]):
            errors.append(where + ": missing name")
        entries = group["features"]
        if not isinstance(entries, list) or not entries:
            errors.append(where + ": empty features")
            continue
        for k, entry in enumerate(entries):
            loc = gid + "/" + str(k)
            if not fields(entry, FEATURE_FIELDS, loc):
                continue
            fid = entry["id"]
            if not isinstance(fid, str) or not re.fullmatch(re.escape(gid) + r"-[0-9]+", fid):
                errors.append(loc + ": invalid feature id")
            elif fid in feature_ids:
                errors.append(loc + ": duplicate feature id")
            else:
                feature_ids.add(fid)
            for key in ("name", "acceptance"):
                if not nonempty(entry[key]):
                    errors.append(loc + ": missing " + key)
            if entry["status"] not in STATUSES:
                errors.append(loc + ": unsupported status")
            source = entry["source"]
            if (not nonempty(source) or not re.fullmatch(r"[-\w./]+", source)
                    or PurePosixPath(source).is_absolute() or ".." in PurePosixPath(source).parts
                    or source in (".", "..")):
                errors.append(loc + ": unsafe source path")
            issue = entry["issue"]
            if issue is not None and (type(issue) is not int or issue < 1):
                errors.append(loc + ": invalid issue")
            refs = entry["runtime_evidence"]
            if not isinstance(refs, list) or not all(nonempty(x) for x in refs) or len(set(refs)) != len(refs):
                errors.append(loc + ": invalid evidence references")
    return errors

def summarize(data):
    entries = [e for g in data["groups"] for e in g["features"]]
    counts = Counter(e["status"] for e in entries)
    return {
        "baseline_commit": data["baseline_commit"],
        "baseline_release": data["baseline_release"],
        "requirements": len(entries),
        "groups": len(data["groups"]),
        "status_counts": {s: counts[s] for s in STATUSES},
        "implementation_including_beta": sum(counts[s] for s in STATUSES[:3]),
        "documented_verification": counts["documented_verified"],
        "evidence_reference_coverage": sum(bool(e["runtime_evidence"]) for e in entries),
        "method": data["method"],
        "limitation": "Inventory counts only; references are not independently verified.",
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        if args.check and not args.output:
            raise ValueError("--check requires --output")
        if args.output and args.output.resolve() == args.registry.resolve():
            raise ValueError("output must not overwrite registry")
        data = json.loads(args.registry.read_text(encoding="utf-8"))
        errors = validate(data)
        if errors:
            raise ValueError("; ".join(errors))
        result = json.dumps(summarize(data), indent=2, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != result:
                raise ValueError("summary is stale")
        elif args.output:
            args.output.write_text(result, encoding="utf-8")
        else:
            print(result, end="")
    except (OSError, ValueError) as error:
        print("INVALID: " + str(error))
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
