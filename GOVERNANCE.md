# CHAD universal governance — 0.1.0 release candidate

CSR remains normative for game engineering; this cross-project process is independent of language and runtime. Non-game profiles apply the shared process without guest-specific requirements. MUST/SHOULD/MAY follow the CSR interpretation. A document or green build alone is not certification.

## Ownership and authority

| Role | Responsibility |
| --- | --- |
| Maintainer | Own scope, triage, risk acceptance, branch and release policy; approve exceptions. |
| Contributor | Provide scoped changes, provenance, acceptance criteria, actual evidence and limitations. |
| Reviewer | Review the exact proposed revision, record findings and dispositions, request re-verification after material changes. |
| Release owner | Verify artifact and source identity, required checks, approvals and rollback before authorizing publication. |

Roles may overlap in small projects. Record independence limitations; do not claim a separate reviewer when none exists. Automated or AI review is complementary, not an approval identity.

## Lifecycle and triage

Intake → triage → scoped requirement → implementation or research → verification → review → integration → release where applicable. Triage duplicates, unsupported requests, ownership, affected profile, dependencies, risk and permission constraints before accepting work. Split initiatives into independently reviewable tasks. Link issues and requirements; record out-of-scope work, observable acceptance and planned verification. Issues track work, registries track requirements and evidence records outcomes. Unverified or blocked work stays explicit.

## Risk and escalation

| Class | Examples | Minimum review |
| --- | --- | --- |
| R0 — low | Documentation, presentation without behavioral claims | Scope review, relevant checks, provenance. |
| R1 — standard | Bounded code or configuration change | Native tests, regression evidence and rollback. |
| R2 — elevated | CI permissions, dependencies, compatibility, data migration, build/release changes | Impact analysis, targeted security and compatibility checks, maintainer approval. |
| R3 — critical | Credentials, disputed redistribution rights, destructive data changes, publication or access control | Stop affected integration; escalate privately where appropriate; explicit owner decision and independent review where feasible. |

Risk is based on impact, not file count. Escalate unresolved findings to the maintainer; never silently downgrade a failed check. Record exceptions with scope, rationale, owner, compensating controls, expiry or review date and evidence. No exception authorizes redistribution without rights, secret exposure or fabricated verification.

## Branches and review

Use development for integration and main for reviewed promotion unless a documented publication boundary requires another release branch. Prefer focused branches from development; never force-push shared history. Reference issues in integration PRs; closing keywords belong to the default-branch PR only when it genuinely resolves the issue. Review actual diff and current-head evidence. Resolve findings or document explicit accepted exceptions before approval. Branch protection and required checks are administrative controls, not implied by this policy. See [branch administration](docs/BRANCH_ADMINISTRATION.md).

## Quality, security and release gates

Use native commands, deterministic outputs, scoped CI permissions and reviewed dependency pins. Required checks MUST be selected from actually applicable, stable check names. Distinguish documentary, static, build, automated and manual/runtime evidence. Failed or unavailable mandatory checks block promotion unless a documented permitted exception exists. Public issues must not disclose sensitive vulnerabilities; use SECURITY.md. Release requires exact revision, provenance, artifact checks where applicable, release notes, limitations, rollback and explicit publication approval. No automatic release or merge is authorized by this policy.

## Adoption

The canonical master pack lives in templates/github. Record version, immutable commit, selected profiles, local deviations, actual test results and rollback before consumer adoption. Preserve native controls and CSR, NAVI and NEF contracts. See [Feature Assurance](docs/FEATURE_ASSURANCE.md), [adoption guidance](docs/GOVERNANCE_ADOPTION.md) and issue #6.

## Architecture and documentation

Apply the [documentation standard](docs/DOCUMENTATION_STANDARD.md) proportionately; use [original templates](templates/documentation/README.md). Record significant decisions, boundaries, contracts and actual evidence without duplicating authoritative sources.

## Engineering review

Use the [review standard](docs/REVIEW_STANDARD.md) and risk-based review areas. Bind findings and evidence to the exact base/head; review changes after new commits. Native GitHub review submissions remain authoritative. The local record validator is advisory and cannot establish human approval or administrative enforcement.

## Distribution integration

Review applicable [RecompLauncher SDK integration](docs/RECOMPLAUNCHER_STANDARD.md) and publish only independently verified, sanitized distribution evidence. Catalog approval is separate from engineering review.


## Chad Branch Governance v1.0

Use the [portfolio branch lifecycle](docs/BRANCHES.md) as a reference profile. Existing CSR, review and release requirements remain normative; this adds no merge or administrative authority.
