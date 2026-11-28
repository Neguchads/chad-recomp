"""Read-only preview of selected master templates against a consumer repository."""
import argparse
import hashlib
import json
from pathlib import Path

PACK = Path(__file__).resolve().parents[1] / "templates/github"
FORMS = ("bug_report", "feature_request", "technical_implementation",
         "research_proposal", "quality_audit", "security_improvement", "initiative")

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def safe_path(root, relative):
    candidate = root / relative
    current = candidate
    while current != root:
        if current.is_symlink():
            return None
        current = current.parent
    if not candidate.resolve().is_relative_to(root):
        return None
    return candidate

def preview(root, pack=PACK):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("consumer must be a directory")
    mapping = [(f"ISSUE_TEMPLATE/{name}.yml", f".github/ISSUE_TEMPLATE/{name}.yml") for name in FORMS]
    mapping.append(("PULL_REQUEST_TEMPLATE.md", ".github/PULL_REQUEST_TEMPLATE.md"))
    result = []
    for src, dest in mapping:
        source = pack / src
        target = safe_path(root, dest)
        status = "blocked"
        existing = None
        if target is not None:
            # GitHub accepts case variants; avoid creating a parallel PR template.
            if dest.endswith("PULL_REQUEST_TEMPLATE.md"):
                variants = [root / "PULL_REQUEST_TEMPLATE.md",
                            root / "pull_request_template.md",
                            root / "docs/PULL_REQUEST_TEMPLATE.md",
                            root / "docs/pull_request_template.md",
                            root / ".github/pull_request_template.md",
                            root / ".github/PULL_REQUEST_TEMPLATE",
                            root / ".github/pull_request_template"]
                # Compare actual directory entry spelling, including on case-insensitive filesystems.
                def exact_entry(path):
                    if not path.parent.is_dir() or path.parent.is_symlink():
                        return False
                    return any(child.name == path.name for child in path.parent.iterdir())
                if any(exact_entry(p) for p in variants):
                    result.append({"template": src, "target": dest, "status": "manual_review_alternate_pr_template", "master_sha256": digest(source), "existing_sha256": None})
                    continue
            if target.exists():
                if target.is_file():
                    existing = digest(target)
                    status = "identical" if existing == digest(source) else "review_existing"
            else:
                status = "candidate_addition"
        result.append({"template": src, "target": dest, "status": status,
                       "master_sha256": digest(source), "existing_sha256": existing})
    return {"pack_version": (pack / "VERSION").read_text(encoding="utf-8").strip(),
            "files": result,
            "manual_review": ["config.yml", "labels", "branch rulesets", "CODEOWNERS",
                              "Dependabot", "Actions", "release policy", "feature registry"],
            "limitation": "Read-only comparison of fixed paths; review all alternative templates and existing controls. No files written or settings changed."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("consumer", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(preview(args.consumer), indent=2, sort_keys=True))
    except (OSError, ValueError) as exc:
        print("INVALID: " + str(exc))
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
