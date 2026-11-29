# CHAD RecompLauncher integration standard — candidate

Tracking: #9. Applies to games intended for RecompLauncher distribution, not to every CHAD project. The official SDK is authoritative for its external format; CSR and CHAD govern our own release evidence.

## Reference baseline

- Official [SDK guide](https://recomplauncher.com/sdk), [schema](https://recomplauncher.com/schema/recomplauncher.json), [press kit](https://recomplauncher.com/press), [submission](https://recomplauncher.com/submit?platform=pc).
- Reviewed source: [RecompLauncher-SDK at e6430cab](https://github.com/elripalda/RecompLauncher-SDK/tree/e6430cab2579e50f953e04c79e25f55234e877b8), including docs/guide.md, docs/standards.md, docs/setup-inputs.md and schema/recomplauncher.json (Git blob ea0d8704e494eec785bd4f77074716eedd8f35f8). No upstream code copied.
- Internal reference: [CDOS at 33a6991](https://github.com/Neguchads/cdos-nintendods-recomp/tree/33a699174d9aa401fcb66dafb0cd7aea5ad19d2b): recomplauncher.json, docs/RECOMPLAUNCHER.md, docs/CATALOG_PUBLICATION.md, docs/UI_DESIGN_SYSTEM.md, docs/FEATURE_ASSURANCE.md and assets/recomplauncher/.

## Contract and release gates

1. Use official format 1 and named inputs for new or migrated integrations; validate the exact packaged manifest against the reviewed upstream schema using a reviewed, dialect-compatible JSON Schema validator. The schema URL alone does not validate anything. Pin schema source for reproducibility and review upstream changes separately. Never invent fields or reuse CSR manifest as launcher metadata.
2. Declare only inputs and formats actually supported. Use known game revision/region, verified identity and clear errors. Keep proprietary inputs local. No ROM, commercial BIOS, keys, unauthorized patches or extracted game assets in releases. Support additional formats only after native tests; no promised format inferred from a recommendation.
3. Stable start executable with actual supported arguments. Use named input placeholders and explicit install/data paths; verify path and working-directory behavior. Add prepare only when real setup is required; test success, failure, repeated runs and ready markers. Do not emulate another game's setup sequence.
4. Use immutable install files and a single movable user-data root where feasible. Preserve saves, configuration, logs and caches across upgrades and rollback. Never ship populated recompdata. Test standalone operation and launcher data/environment behavior, including paths with spaces and non-ASCII characters.
5. Expose only settings implemented by the runtime, with stable IDs, valid types, ranges, defaults and choice bindings. Keep the native UI and launcher configuration consistent; groups may include General, Display, Graphics, Audio, Controls, Language, Content & Mods, Performance when applicable. Do not expose hypothetical settings. Respect controller glyphs, Big Picture and portability where verified.
6. Record exact tested platform, architecture, backend, launcher version and build revision. Distinguish manifest presence, schema check, archive check, developer-tool smoke, actual launch, settings/save/update regression and gameplay. A listed game or verified dump does not prove runtime support.
7. Ship versioned artifacts with platform/architecture names, manifest in the correct release location (see official AppImage rules), hashes and provenance; test archive layout, executable candidates, dependency inventory, and prohibited-content exclusions. Keep stable and pre-release channels distinct.
8. Document optional media kit and catalog fields separately from the runtime manifest. CDOS convention: icon 256 square, cover 600×900, hero 1920×620, transparent logo 1000×500; verify current official guidance and artwork rights per game. Keep existing listing ID, credits, links and AI disclosure. Never infer a verified developer or Full Support badge from local metadata. Catalog submission/update and publication require owner review.

## Observed consumer baseline (read-only)

| Consumer | Observed revision / surface | Manifest | Next verification |
| --- | --- | --- | --- |
| CDOS | 33a699174d9aa401fcb66dafb0cd7aea5ad19d2b | format 1, named game, 48 settings in eight groups, no prepare, Windows declaration | Guide says 47 settings; reconcile count and actual settings, packaged schema/launcher smoke. Legacy development provenance remains blocked. |
| CSOTN | c0a656d66f3663d2f646cdcca65ec3d66e16149a | format 1, deprecated game field, prepare and start, 10 settings, Windows declaration | Migrate named input and placeholder only after checking runtime argument and disc format semantics; related #11/#18 in consumer. |
| CCOD | publish/public-safe (manifest path lookup returned 404) | not found at inspected path | Inventory reviewed public release/branch before proposing manifest. Do not expose other branches. |

These are source observations, not runtime tests or a full release audit.

## Evidence and adoption

Use [distribution checklist](../templates/github/recomplauncher/RELEASE_REVIEW.md), [Feature Assurance](FEATURE_ASSURANCE.md) and [Review Standard](REVIEW_STANDARD.md). The local audit emits an aggregate of manifest structure and named-input policy; it cannot replace upstream schema validation, actual native runtime checks or catalog acceptance.

`python tools/audit_recomplauncher.py path/to/recomplauncher.json`

Use a sanitized public report only for reviewed public sources. NAVI Core #40 consumes approved snapshots and evidence references; keep private findings and logs local. Public README uses static SVG/Markdown links; Homepage/Universe may render interactive views. No new web dependency in game runtimes, no arbitrary generated code, no automatic publication.

Adopt through reviewed consumer PRs after branch/provenance review. Preserve project-specific scripts and game config; do not copy CDOS command flags or platform claims. Revert only adoption commits if necessary.
