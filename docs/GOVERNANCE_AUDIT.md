# Governance audit — initial adoption evidence

Date: 2026-11-28. Scope: structural audit and draft master pack; not a certification.

| Repository | Baseline | Findings |
| --- | --- | --- |
| CHAD Recomp | main b99ff2ab47bfaa10217105fb84592ed61815b055 | CSR, basic PR/toolchain templates, native validator and NAVI pilot; no development at audit time, now created; branch protection detail inaccessible (403). |
| CDOS | main 33a699174d9aa401fcb66dafb0cd7aea5ad19d2b | Native forms and feature inventory; existing development diverges; preserve catalog and active controls. |
| CCOD | publish/public-safe 3578409bf7f2220de8338dbedb5bdceef1535c49 | Publication boundary; do not change default branch or expose other refs. |
| CSOTN | main c0a656d66f3663d2f646cdcca65ec3d66e16149a | Existing security and quality workflows; no feature inventory at inspected path. |

## Evidence

- Phase 2 commit 930ba9d2fc66b1967037b2444e94a77c5975c704: all eight observed check runs completed successfully (six CSR matrix checks on push/PR, NAVI reusable verify and NEF audit). See [push run](https://github.com/Neguchads/chad-recomp/actions/runs/46190104035) and [PR run](https://github.com/Neguchads/chad-recomp/actions/runs/46190110245). These results apply only to that revision.
- Independent JavaScript structural cross-check against CDOS quality/features.json at the baseline above: 21 groups, 123 requirements, zero mismatches in required keys, identifier format/uniqueness, status vocabulary, source path format, issue-number type and evidence-array shape/uniqueness. Status counts: 57 documented_verified, 13 implemented, 2 beta, 3 partial, 33 planned, 15 unverified. This was not execution of the new Python validator, full JSON Schema validation, source existence verification or gameplay testing.
- No consumer changes or administrative settings changed. GitHub rendering, dependency configuration, native workflow behavior and actual ruleset enforcement remain unverified.

## Adoption preview

Run python tools/preview_governance_adoption.py /path/to/consumer to produce a read-only JSON inventory of selected forms and PR template. It never writes to the consumer, applies rulesets or enables workflows. Existing files remain manual-review items, even where content could be migrated. Check other possible template locations and local controls before adoption. Review all nonselected artifacts separately.

Next: independently review draft PR #7, validate real registry with Python, inspect consumer branch divergence, and prepare a separate opt-in CDOS adoption PR only after master pack approval.

## Phase 3 verification and phase 4 scope

All eight observed checks at b4879526ce83ffe5ba12fcf502d04c20d19c3109 passed (CSR matrix push/PR, NAVI verify, NEF audit). See runs 46190223121, 46190217859 and 46190223539. A new dedicated compatibility workflow now tests the actual pinned public CDOS registry; its results must be independently checked on the new revision. CDOS development divergence was confirmed; see GOVERNANCE_ADOPTION.md.

## Phase 4 verification

Commit 3384ce9beacd8bdf3952007f338b99185d84afd4: all 12 observed checks completed successfully, including both compatibility jobs, reusable metadata contract calls, CSR OS matrix and NAVI/NEF. Compatibility runs 46191533911 and 46191530074 validate the real pinned public CDOS inventory with Python, blob identity, expected counts and deterministic output check. This is not gameplay validation. Phase 5 stages CHAD self-adoption; its revision requires independent checks.

## Phase 5 integration and release-candidate review

PR #7 merged at 2026-11-29T00:10:16Z (2026-11-28 21:10 BRT); head bac93b24929e9a5252e8b05aaa5ffc7a68877f12 had 13 successful observed checks. Main merge commit 7a9968ff853340c2c3e751c387baf2fbcb913766 had eight successful observed checks, including CSR OS matrix, compatibility, metadata and Dependabot. Main/development trees matched; no rulesets returned and both branch records indicated protected=false. GitHub issue chooser fetch through the connector returned 404; actual rendering remains unverified. No rule changes.

### Distinct public project profile review

NAVI GitHomepage at 090bf90aa6da69b10c617cfbe6b100044adccc6a is a Node web/tooling project. Read package scripts, native test workflow, contributor policy, feature form and Dependabot. The existing Node 22 workflow runs npm ci --ignore-scripts, tests, ESLint, benchmarks and format checks; retain those native checks, existing labels and dependency configuration. The universal form fields and acceptance/rollback model map to its contributor policy without requiring game-specific fixtures. Add missing maintainer forms only after review; existing community forms remain local overlays. This is a read-only design/profile comparison, not execution or actual adoption. CDOS real registry compatibility was independently verified by CI; CDOS legacy-branch provenance blocker remains.

## Documentation completion candidate

Prior rc.1 head b4e7595eb46fad1f3105445636217386afc57406 passed 12/12 observed checks. NAVI Core PR #39 head 916e1f47bc4fd7db51fd2b02634fce0a63589745 passed six verification jobs; four publication-related jobs skipped. Existing architecture, AGENTS, changelog, schemas and NEF references were reviewed before adding original documentation templates. rc.2 structural checks require independent CI. Actual chooser and ruleset enforcement remain unverified.

## Review system candidate

rc.2 head abc8584c261db1b1c39fbed439fbbb9e06be82c1 passed 12/12 observed checks. rc.3 adds local review-record validation and tests for stale revision/target, open findings, risk coverage, exception dates, duplicate IDs and false independence. It does not verify external evidence or enforce GitHub approvals. Check exact new head independently.
