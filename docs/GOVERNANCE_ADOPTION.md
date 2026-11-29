# Governance adoption plan — draft

## Distribution contract
The master pack has an independent version in templates/github/VERSION. Use an immutable reviewed commit SHA when referencing it. No moving branch or unreviewed tag is a release pin. Each consumer records pack version, commit, profiles, local deviations, evidence, and rollback in its own handoff. Existing native verification, security and publication policies remain authoritative.

## Pilot: CDOS
The default branch is main at 33a699174d9aa401fcb66dafb0cd7aea5ad19d2b. Development is 392d4ee67c4e60b2e9b17ad4228717d871c92437. GitHub comparison development...main reports 50 main-only commits and four development-only commits, with merge base 90b47b40cd1a54feee7c13124c7303a2eab0822f. Do not reset, force-push or silently replace either branch. Review the four unique commits and conflicts before selecting a non-destructive integration strategy.

Preserve existing community forms, catalog, generator, release-please, security jobs and project-specific checks. Start with missing maintainer forms only; review changes to existing forms separately. Do not replace the existing Feature Assurance inventory or historical evidence. Verify the pinned inventory against the generic validator first. The new workflow downloads only the public JSON at the pinned commit, verifies its Git blob identity and checks expected counts; it never executes consumer code. Actual GitHub form rendering requires review on a target default branch after approval.

## Second pilot
Select a distinct tooling or documentation project after review. Synthetic fixtures do not constitute real adoption. CCOD is not a safe first target because publish/public-safe is the publication boundary. Do not expose unreviewed branches.

## Reusable CI
The CHAD governance-contract workflow validates profile metadata only. Consumers may call it by reviewed SHA after approval; a successful result does not replace native compilation, tests, evidence or required check policy. The governance-compatibility workflow validates the master pack, tests and a pinned public CDOS inventory on main/development and PRs. Keep existing CSR and NAVI CI independent.

## Release and rollback
Review the draft PR, verify latest checks, approve the exact version, and record exceptions before distribution. Adopt via separate reviewed consumer PRs. Roll back via a normal revert; never force-push. Administrative settings and branch rules are separately reviewed.

## CDOS branch provenance review (blocking finding)

Read-only comparison main...development confirmed four unique commits: 1b471270cc49b9477d3a8908c4b7566c63b620d8 (bundle importer, composed Definitive/PT-BR patches, intro player); 673e46076a9a2a8390276fd5df243db1ceefca5a (save isolation/UI); b367ba313090e03c22513fc9932d00465aad3540 (launcher documentation); 392d4ee67c4e60b2e9b17ad4228717d871c92437 (previous merge and conflict resolution). The comparison shows two tracked .dospatch additions under mods/definitive. Their contents and distribution rights were not verified. Main docs/CREDITS.md and docs/CREATOR_OUTREACH.md explicitly prohibit bundling third-party patches and describe Definitive outreach as pending; PT-BR permission is manual import only. Treat this as a release/integration blocker, not a determination of infringement. Do not download, republish, merge, cherry-pick wholesale or force-push these commits. Review with maintainers, verify author permissions and actual content locally under authorized conditions, and design a clean-source integration of eligible changes only. Preserve historic refs pending an explicit remediation decision. No branch edits performed.

## CHAD self-adoption

Stage master forms and PR template on development first, preserving the existing toolchain template and configuring local security links. Test installed/master equality, keep the default branch unchanged until review, and confirm the GitHub chooser after promotion. Actions-only Dependabot is staged because the project currently has no supported language lockfile update configuration in scope. No automated merge or ruleset changes.

## Documentation companion

The shared pack version covers both templates/github and templates/documentation. Map existing decision, architecture, agent, schema and changelog files; never replace them indiscriminately. NAVI Core provisional pilot from merged draft passed six verification jobs; four publication jobs skipped. It does not yet adopt rc.2. CDOS provenance blocker unchanged.
