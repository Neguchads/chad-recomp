# Chad Branch Governance v1.0 — reference framework

This lifecycle is the portfolio reference, subordinate to existing CHAD/CSR risk, review and release requirements. Consumer repositories MUST preserve stricter project policies and document deviations. This document is not a permission grant or certification.

## Minimal model

- Two permanent refs: main (human-approved public promotion), development (reviewed integration). Existing protected alternate publication branches, such as CAOS master, retain their name and rules until a separately reviewed migration.
- Target zero to three active human topic branches per repository; two to five total operational refs. Up to seven total human/permanent refs only as a documented temporary exception. Bot, operational state, upstream and approved recovery refs are excluded; do not delete them to meet a count.
- One scoped task per active topic. Use lowercase English kebab-case names and concise prefixes: feat/, fix/, docs/, ci/, refactor/, security/, perf/, integration/. Respect project-native naming checks. Examples: docs/branches, fix/saves, ci/checks. Grandfather active PR heads; do not rename in-flight work. Review inactive topics after seven days; record owner and decision.
- Create work from current reviewed development, integrate with reviewed PRs targeting development, require current applicable CI, resolved findings and approvals, preserve release boundaries. Main promotion requires explicit human decision. No force push, direct permanent writes, or agent-authorized branch deletion.
- Cleanup is owner-only after exact remote tip, ancestry, semantic equivalence, provenance, absence of dependent PRs and preservation of recovery/ownership are verified. Never delete exclusive work or infer equivalence from squash/cherry-pick ancestry alone.
- Administrative rules are separately verified. Require PRs, no permanent deletion or force push, stable applicable checks and risk-appropriate review. Preserve stronger controls and avoid solo-maintainer lockout; no bypass or weakened gates to meet branch limits.
- Update ROADMAP and HANDOFF in English, include base/head, evidence, blocked steps and rollback. Use reviewed revert rather than history rewriting.

## Consumer profiles

| Profile | Permanent refs | Exceptions |
| --- | --- | --- |
| CCOD Xbox | main, development | Legacy integration/recovery; no expansion before stable v1.0.0 |
| CDOS NDS | main, development | Preserve operational state/CAS and release-please bot; save compatibility |
| CAOS GBA | master, development | Existing rulesets and public documentation-only scope; slice dependencies |
| CSOTN Saturn | main, development | Separate public export and private assets; preserve upstream licenses |
| CHAD | main, development | Existing framework governance and active release candidate review |

Technical reference forks are not automatically mutated. Adopt consumer policy through scoped reviewed PRs and record actual immutable versions; the advisory .github/branch-governance.json is not a GitHub ruleset. Framework-wide template/validator integration requires review of existing contracts; never alter consumer protection settings automatically.

## Framework inventory — 2026-12-07

Development baseline c1b14505a5204c9c9a54a431c7e75ba1f753b21d. Preserve open PR #8 (development to main); do not modify its head or scope directly. All existing refs retained. Both permanent refs reported unprotected; owner verification and configuration pending.

| Ref | Exact tip | Protection |
| --- | --- | --- |
| `development` | `c1b14505a5204c9c9a54a431c7e75ba1f753b21d` | not reported protected |
| `feat/autoverify-template` | `aced5db87f4e420d83e833e17a0edc4e653af8e2` | not reported protected |
| `feat/navi-core-pilot` | `8dc9a81271baf7377c85ed54638430d506898cc2` | not reported protected |
| `feat/nef-pilot-ci` | `1fe4305c8d25c34d857157d06819d76e6466dbc8` | not reported protected |
| `feat/nef-reference-adoption` | `b9de03098d5c84398c8da3cdfb79d522b283d862` | not reported protected |
| `main` | `7a9968ff853340c2c3e751c387baf2fbcb913766` | not reported protected |


## Read-only validation

Run `python tools/branch_governance.py .github/branch-governance.json` for structural checks. Optionally supply `--inventory path/to/branches.json` (a unique JSON array of names collected from GitHub). The report flags missing permanent refs, legacy names and inventory budgets, but does not establish activity, branch protection, code equivalence or safe deletion. Existing CSR unit-test discovery runs the contract tests. Consumer rollout remains a separate reviewed step; the existing template contract is unchanged.
