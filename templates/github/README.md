# Master GitHub pack — 0.1.0-rc.4 (proposed)

This original, inactive pack is a starting point for issue intake, PR review, branch policy, labels, CI and dependency management. GitHub does not load these files from this directory. Copy only selected, reviewed files to their active paths, preserve existing local templates, and validate them before default-branch promotion.

The JSON-serialized issue forms use YAML-compatible syntax; GitHub form rendering has not yet been tested. The Actions example deliberately fails until the adopter supplies its native gate. Do not rename or enable it as-is. The Dependabot example supports Actions only; add actual manifest ecosystems after discovery. Branch policy is an intent document, not a GitHub ruleset payload. No rules are enforced merely by adding the file.

## Adoption
1. Inventory current branches, project-specific workflows, manifests and existing controls.
2. Select forms and map labels; retain domain-specific forms such as toolchain proposals.
3. Resolve default branch and integration strategy, including CCOD publication boundaries.
4. Adapt native CI commands, pin reviewed actions, define required check names and test fork PR behavior.
5. Apply rulesets, private vulnerability reporting and CODEOWNERS only after owner review. Never invent owners.
6. Record the adopted pack version, deviations, verification results and rollback in the project handoff.
7. Promote via reviewed PR; never auto-merge or auto-publish.

## Remaining work
Confirm actual form rendering, administrative branch enforcement, native consumer adoption and workflow compatibility on each target. Existing structural tests and examples are not a conformance certification.

## References (design concepts only)
- GGLAGTEAM/nestjs-modulith at eb5db267407b698d0b94bf944c255af985e53f3a: bounded tasks, measurable acceptance and reusable gates.
- Neguchads/navi-governance at 944497a3edae8f4ff6aeee805e5617bc7720444d: validation, impact and reversal.
- Neguchads/navi-core at bfc6194b5cf38103adfd2b254fb5feca8c4da068: pinned reusable verification, profiles and bounded updates.
- Neguchads/navi-githomepage at 090bf90aa6da69b10c617cfbe6b100044adccc6a: sanitized evidence and advisory inventories.
- CDOS issue #67: illustrative checklist and matrix, not a normative baseline.

Normative requirements remain in docs/STANDARD.md; see issue #6.

## Phase 2 draft additions

See profiles.json, profiles/, RELEASE_CHECKLIST.md, CODEOWNERS.md and workflows/reusable-contract.yml.example. The reusable example checks only the declared profile, never substitutes for native verification. Run python tools/validate_governance.py and python -m unittest discover -s tests -v. Structural checks do not prove GitHub rendering or YAML workflow semantics. Feature Assurance draft: ../../docs/FEATURE_ASSURANCE.md.

## Read-only adoption preview

Run python tools/preview_governance_adoption.py /path/to/consumer from the CHAD repository. Existing customizations are reported, never overwritten. The preview covers selected forms and one conventional PR template path; it cannot certify all alternate locations or administrative settings. See ../../docs/GOVERNANCE_AUDIT.md.

## Reviewed caller and adoption plan

The central repository now provides a reusable metadata-only workflow at .github/workflows/governance-contract.yml and a dedicated compatibility workflow. Reference the reusable workflow by reviewed immutable SHA, and retain the native verification jobs. See ../../docs/GOVERNANCE_ADOPTION.md. The draft templates remain inactive until reviewed adoption.

## CHAD self-adoption pilot

The CHAD development branch stages seven master forms and PR template under .github, keeps the original toolchain form, and uses a local contact-link configuration. The master pack remains the canonical reusable source. The consistency test checks installed/master equality for shared files; config and Dependabot are local overlays. GitHub chooses issue forms from the default branch, so rendering is not established by staging or CI.

## Release candidate

See CHANGELOG.md and ../../docs/BRANCH_ADMINISTRATION.md. PR #7 was merged before this candidate; the installed forms are present on main. The master files are still reference files, and GitHub rendering requires a separate manual check. The candidate is not a stable release.

## Documentation companion

The shared VERSION covers [documentation templates](../documentation/README.md) and the [documentation standard](../../docs/DOCUMENTATION_STANDARD.md). Material PRs link applicable ADR/specs, contracts and evidence. Rendering and administrative enforcement remain separate.

## Engineering review companion

See [review policy](../../docs/REVIEW_STANDARD.md), review/REVIEW_TEMPLATE.md and review/policy.json. Structured records use ../../schemas/chad.review.schema.json and ../../tools/validate_review.py. The review record validator checks declared policy and revision identity, not actual GitHub approvals. Native tests discover review regression tests automatically; no automatic merge or remote approval.

## Launcher distribution companion

For applicable games, use [distribution standard](../../docs/RECOMPLAUNCHER_STANDARD.md) and recomplauncher/RELEASE_REVIEW.md. Local aggregate audit is advisory, not official schema validation or runtime certification.
