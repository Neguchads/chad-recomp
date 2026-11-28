"""Validate a local, pinned consumer registry without executing consumer code."""
import argparse
import hashlib
import json
from pathlib import Path
from feature_assurance import validate, summarize

def blob_sha(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw,
                        usedforsecurity=False).hexdigest()

def check(raw, baseline):
    if blob_sha(raw) != baseline["git_blob_sha"]:
        return ["consumer registry differs from pinned Git blob"]
    data = json.loads(raw)
    errors = validate(data)
    if errors:
        return errors
    summary = summarize(data)
    for key in ("groups", "requirements", "status_counts"):
        if summary[key] != baseline[key]:
            errors.append("baseline mismatch: " + key)
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", type=Path)
    parser.add_argument("baseline", type=Path)
    args = parser.parse_args()
    try:
        errors = check(args.registry.read_bytes(), json.loads(args.baseline.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors = [str(exc)]
    if errors:
        print("INVALID: " + "; ".join(errors))
        return 1
    print("VALID pinned consumer inventory and counts; not runtime certification.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
