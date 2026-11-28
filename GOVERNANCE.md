# CHAD universal governance — draft

The CSR standard remains normative for engineering. This document proposes a cross-project process independent of implementation language and execution mode.

## Lifecycle
Intake → triage → scoped requirement → implementation or research → verification → review → integration → release where applicable. Record decisions and unresolved limitations. Issues track work; feature registries track requirements; evidence records real outcomes. Closing issues or compiling code is not runtime validation.

## Branches and review
Use development as the integration branch and main for reviewed promotion unless a documented publication boundary requires a different release branch. Prefer focused branches from development. Require traceable PRs and appropriate independent review. For solo-maintainer exceptions, record the limitation and compensating evidence; do not claim independent review. Branch protection is a separate administrative control, not implied by documentation.

## Quality and security
Use project-native commands, deterministic outputs, scoped CI permissions and reviewed dependency pins. Preserve local controls and distinguish planned, blocked, unverified and documented outcomes. Public issues must not disclose sensitive vulnerabilities; follow SECURITY.md. No automatic release or merge is authorized by this policy.

## Adoption
Review the inactive master pack in templates/github. Record the version, profile, deviations, actual test results and rollback before enabling templates or workflows. The pack does not supersede existing CSR, NAVI or NEF policies. See issue #6 for open implementation and audit criteria.

## Requirement and profile contracts

See [Feature Assurance](docs/FEATURE_ASSURANCE.md) and [profile catalog](templates/github/profiles.json). Require project-native verification and evidence appropriate to each selected profile; an inactive example or metadata check is never a release gate. Keep release and ownership decisions subject to explicit review.
