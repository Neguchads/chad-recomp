# Agent instructions
Read docs/STANDARD.md and docs/ADAPTERS.md before editing. Keep claims grounded in tested evidence. Do not import proprietary game content or relicense third-party code. Use `python tools/validate.py examples/project.json` and `python -m unittest discover -s tests -v`. Update schemas, registry, tests and docs together. Do not invent tool flags or unsupported platform support. Report failures and unresolved issues. No automatic publication of game artifacts.

For nontrivial tasks, read ROADMAP.md and docs/HANDOFF.md. Clarify material ambiguity before implementation; document acceptance and actual test evidence. Preserve the existing repository layout and use the optional provider-neutral NEF references in docs/NEF.md. Do not require multiple agents or store raw user prompts. Update handoff at session boundaries.

For material documentation and architecture work, read GOVERNANCE.md and docs/DOCUMENTATION_STANDARD.md. Preserve existing paths, link applicable decisions, and run native tests. Do not publish or change permissions automatically.

For reviews, follow docs/REVIEW_STANDARD.md. Report evidence-based findings with severity, location and disposition; do not claim human independence, approve your own work or auto-merge. Review the exact current head.


## Branch lifecycle

Read [Chad Branch Governance](docs/BRANCHES.md) before creating topics. Preserve existing governance contracts, exact-head evidence and active PRs; agents may not delete refs or change administration.
