# Roadmap
- [x] v0.1 draft standard, registry, manifest, local validation and test suite.
- [ ] v0.2 real adapter pilots for N64Recomp and ReXGlue using redistributable fixtures.
- [ ] v0.3 PS2 and ARM/Thumb adapters, capability reports and incremental cache.
- [ ] v0.4 Saturn, GameCube/Wii and modern runtime pilots; differential testing.
- [ ] v0.5 save migration, packaging, RecompLauncher schema validation and release attestations.
- [ ] v1.0 conformance criteria validated across multiple distinct platforms.

No compatibility or schedule is guaranteed by this roadmap.

## Optional NEF adoption

Use the existing roadmap and architecture references with the optional NEF mapping. Keep the original validator gate and domain-specific CSR requirements. Record handoff and evidence before reporting completion. This does not certify console support or require an AI provider.


## Universal governance master pack (issue #6)

- [ ] Review the inactive v0.1.0-draft master pack and validate issue forms, policy contracts and CI examples.
- [ ] Add project profiles, reusable gates, dependency overlays, release guidance and migration tests.
- [ ] Generalize Feature Assurance, validate across two profiles, and adopt through reviewed consumer PRs.

- [ ] Validate the added six-profile catalog, dependency examples, structural tests and synthetic Feature Assurance fixtures in CI; GitHub rendering and real consumer migration remain open.

- [x] Add read-only adoption preview and document initial consumer audit (implementation; latest tests pending at commit time).
- [ ] Review actual GitHub form rendering, workflow semantics, real-registry Python validation and consumer rollout.

- [x] Add pinned consumer inventory compatibility workflow and reusable metadata contract; review CI at the new commit before marking validation complete.
- [ ] Review CDOS divergent development history, approve master version, and prepare non-destructive pilot adoption.

- [x] Dedicated compatibility CI passed on commit 3384ce9beacd8bdf3952007f338b99185d84afd4 (12 observed successful checks).
- [x] Stage self-adoption of forms, PR template and Actions-only Dependabot on CHAD development; latest revision checks and default-branch rendering pending.
- [ ] Resolve CDOS licensing/provenance and reconcile divergent development history without introducing legacy bundled patches into main. Pilot adoption remains blocked.

## Release-candidate follow-up

- [x] PR #7 merged; self-adoption files present on main, 13/13 head and 8/8 merge-commit observed checks successful.
- [x] Review distinct public Node profile alongside CDOS (read-only design review).
- [x] Draft ownership, risk, exceptions and release gates plus branch administration guidance.
- [ ] Review proposed 0.1.0-rc.1 and its latest CI; verify chooser manually and configure approved branch rules.
- [ ] Approve immutable stable pack version; prepare separate consumer adoption PRs. CDOS provenance blocker remains.

## Documentation completion candidate

- [x] Add original documentation templates informed by ADR, C4, AGENTS.md, JSON Schema, Diataxis and Keep a Changelog.
- [x] Add applicability guidance, traceability and structural regression tests.
- [x] NAVI Core provisional pilot passed six verification checks; four publication jobs skipped.
- [ ] Confirm rc.2 CI and owner review, actual form rendering and approved branch settings; stable publication is separate.
- [ ] Resolve CDOS provenance and complete consumer rollout.

## Engineering review system

- [x] Add risk-based review policy, structured findings, review template, schema, validator and negative tests.
- [x] Integrate review references into PR, agent instructions and governance; propose rc.3.
- [ ] Verify rc.3 CI, independent maintainer review and optional consumer adoption. Administrative enforcement remains separate.

## Launcher distribution standard (#9)

- [x] Audit official SDK and CDOS/CSOTN/public-safe CCOD manifest surfaces; add policy, checklist and offline aggregate audit tests.
- [ ] Verify new CI, official pinned schema against actual artifacts, consumer runtime/settings and launcher smoke; adopt through reviewed PRs.
- [ ] Integrate reviewed distribution evidence into NAVI Core #40 and public portfolio without duplicating source registries.


## Branch governance adoption

- [x] Prepare the v1.0 reference policy, advisory configuration and recovery inventory.
- [ ] Review exact candidate CI and integrate into development after resolving release-candidate coordination; evaluate template/validator integration without changing existing contracts.
- [ ] Verify owner-managed protections and reviewed cleanup.


- [x] Add read-only branch policy validator and unit tests to existing CSR test discovery.
- [ ] Verify exact new-head CI; adopt the validated tool in consumers after review.
