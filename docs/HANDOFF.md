# CSR handoff

## Current objective

Maintain the universal game engineering standard and its manifest validator. NEF is an optional engineering assistant reference, not a runtime or build dependency.

## Baseline and evidence

Baseline before this documentation-only change: `63183d6fd2ce7f671e7208c4a34c91e5a6227257`.
The repository contains the normative draft, platform registry, adapter design, schema, example, validator and regression suite. Real console adapters and game certification remain unimplemented; consult the actual CI runs for test evidence. This handoff does not claim tests executed for the new revision before CI runs.

## Next steps

1. Review the existing [roadmap](../ROADMAP.md) and outstanding platform requirements.
2. For a new adapter, identify authorized inputs, precise tool revisions and independently verified capabilities.
3. Update contracts and tests together; execute the original validator gate.
4. Record real outcomes, limitations and next steps at the next session boundary.

## Constraints and rollback

Do not move existing folders to match a reference layout. Do not add proprietary inputs, game binaries or claims without verification. Revert only the reviewed documentation integration if needed; original CI and source layout remain intact.

NEF follow-up: the complementary gate now proposes a pinned Core upgrade and reference audit with no file changes. Check the corresponding pull request CI before reporting success.

## AutoVerify release-only integration

PR #4 documents the optional final stable delivery policy. Previous documentation
revision 2edcd0dab03eb24c8985e0f3888ee701bdbf064f passed CI runs 45926147839
and 45926148102. Core PR #36 passed run 45926014379 for pin
c6037185830f24770f856d4cd69791c686095bc5. Consumers: CDOS #59, CSOTN #19,
CCOD #16. Keep external lookups disabled until independent review, owner
authorization and live acceptance. No private material, file uploads or automatic
publication. New final revisions require their own CI results.


## Universal governance master pack (issue #6)

Draft reference pack and governance policy prepared on development from `b99ff2ab47bfaa10217105fb84592ed61815b055`. Existing active workflows and toolchain template are preserved. The master CI example intentionally fails until configured. No runtime or template-rendering tests executed. Next: review pack, validate syntax and GitHub rendering, implement profile-specific checks and evidence registry, then adopt through reviewed PRs. Revert the draft commit if needed; no repository settings changed.

## Governance phase 2

Added six profile definitions, inactive dependency/reusable CI examples, release and ownership guidance, structural validator, generic Feature Assurance schema/validator/summary, synthetic game and tooling fixtures, and negative tests. Existing CSR test discovery should run the new tests. No local execution or CI outcome is asserted at commit time. Next: inspect PR #7 checks, resolve findings, test real consumer inventory, review form rendering and workflow syntax, implement adoption diff tooling. No active consumer workflows or settings changed.

## Governance phase 3

Phase 2 commit `930ba9d2fc66b1967037b2444e94a77c5975c704` had eight successful observed checks. See [GOVERNANCE_AUDIT.md](GOVERNANCE_AUDIT.md) for evidence and independent CDOS inventory comparison. Added a read-only adoption preview and tests; the new revision requires its own CI outcome. No consumer change or merge. Next: inspect the latest PR #7 checks and review real GitHub rendering, workflow semantics and CDOS development divergence before adoption.

## Governance phase 4

Commit b4879526ce83ffe5ba12fcf502d04c20d19c3109 had eight successful observed checks. Added dedicated compatibility CI using the pinned public CDOS registry only, Git blob identity and expected counts, reusable metadata workflow, inventory regression tests and a case-insensitive PR template preview correction. New revision CI remains unverified at commit time. See GOVERNANCE_ADOPTION.md for divergent CDOS branches and rollback constraints. No consumer refs, settings, release or active game workflows changed.

## Governance phase 5

Phase 4 commit 3384ce9beacd8bdf3952007f338b99185d84afd4 passed all 12 observed checks including real pinned CDOS inventory validation. Staged CHAD self-adoption in .github on development, retaining the toolchain template; added Actions-only Dependabot, pinned the existing CSR matrix actions without changing the matrix/test commands, and added master/installed consistency tests. No new default-branch adoption or release is claimed; GitHub form rendering and new-revision CI remain pending. CDOS legacy development contains tracked .dospatch additions inconsistent with the current main manual-import policy; do not merge or redistribute pending creator provenance review. See GOVERNANCE_ADOPTION.md. No consumer files or branches changed.

## Governance phase 6 — post-merge candidate

Observed PR #7 merged at 7a9968ff853340c2c3e751c387baf2fbcb913766; all 13 head and eight merge-commit checks succeeded. Development was one merge commit behind with identical tree; the follow-up uses main as parent and advances development without force. Drafted rc.1, risk and ownership policy, branch administration guidance and a second public project profile review. The latest candidate needs independent CI and review; no tag, release, consumer edit or settings change. GitHub form chooser fetch unavailable (404); owner must inspect actual rendering. CDOS legacy patch provenance remains unresolved. See GOVERNANCE_AUDIT.md and BRANCH_ADMINISTRATION.md.

## Governance phase 7 — documentation completion

rc.1 head b4e7595eb46fad1f3105445636217386afc57406 passed 12/12 observed checks. NAVI Core PR #39 head 916e1f47bc4fd7db51fd2b02634fce0a63589745 passed six verification checks; four publication jobs skipped. Added original documentation companion, proportional policy, PR traceability, version 0.1.0-rc.2 and structural tests. Existing paths and notices retained. Latest CI and owner review remain required. No stable release, merge, admin setting or CDOS change in this increment. Remaining external acceptance: actual chooser, rulesets, private disclosure route, CDOS provenance and separate rollout.

## Governance phase 8 — review system

Previous rc.2 head abc8584c261db1b1c39fbed439fbbb9e06be82c1 passed 12/12 checks. Added original review standard, structured policy/schema, synthetic example, validator and tests, integrated master/installed PR templates and governance, proposed 0.1.0-rc.3 on development. Review records are advisory, not GitHub approval or authenticated evidence. Latest CI needs independent confirmation. No consumer changes, settings changes, merge or release. Next: review rc.3 and verify native checks and real review workflow before rollout.

## Launcher distribution increment

rc.3 head 12b4eff0e13d707cf40539f5b3c54cd2f08e0be3 passed 12/12 observed checks. Added original RecompLauncher integration standard, release checklist, read-only aggregate audit and tests (issue #9), using official SDK e6430cab and CDOS reference 33a6991. Latest CI requires independent verification. CSOTN legacy game field and CDOS guide setting-count drift require consumer review. CCOD public-safe path missing; no other branch exposure. No game files, consumer changes, release or catalog changes. Official schema and actual launcher/runtime tests remain outstanding. NAVI Core #40 tracks visualization integration.


## Branch governance adoption — 2026-12-07

Documentation/configuration candidate from development `c1b14505a5204c9c9a54a431c7e75ba1f753b21d`. PR #8 is active; do not change its scope or promote main. New policy remains advisory pending reviewed integration, template compatibility and owner administration. No refs deleted or permissions modified. Rollback by reviewed revert.


## Governance validator follow-up

Added standard-library-only read-only inventory and schema validator with unit tests on PR #10, previous head `463064ad8537c4a5718222e5b8b33c8d5799e13d`. Existing CI discovers tests automatically. No remote calls, Git mutations, workflow permission changes or automated cleanup. Inventory count is conservative, not proof of inactivity. Exact new-head CI pending; rollback by reviewed revert.
