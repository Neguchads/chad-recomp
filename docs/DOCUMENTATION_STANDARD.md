# CHAD documentation standard — release candidate

English is canonical; translations are optional. This guidance supplements GOVERNANCE.md and CSR-01/05/08/09 and preserves local paths and NAVI/NEF. Apply proportionately, with documented exceptions.

| Document | Applicability |
| --- | --- |
| README, contributing, security and provenance | Project baseline; preserve applicable upstream notices. Verify private disclosure route before advertising it. |
| Architecture | Nontrivial boundaries; context/container views where useful, optional component detail. |
| ADR | Material architecture, dependency, data, security or release decisions. Preserve decision history. |
| AGENTS.md | Agent-assisted repositories; scope, actual commands, constraints and handoff. |
| Data/API contracts | Shared interfaces; specify schema dialect where used, positive/negative fixtures and semantic checks. |
| Testing/evidence | Acceptance requirements, actual outcomes and untested behavior. |
| Roadmap/handoff | Nontrivial work and session boundaries; revision, blockers, next actions. |
| Changelog | Versioned releases; Unreleased is not shipped. |

Use Diataxis as an audience map: tutorial, how-to, reference, explanation. Do not create empty folders or duplicate sources of truth. Review diagrams against actual boundaries, mark proposals and link material changes to relevant ADR/spec, contract, tests and docs. Community reports may stay lightweight; maintainers refine accepted work. Use N/A with reason. File presence alone is not conformance.

See [original templates](../templates/documentation/README.md), [governance](../GOVERNANCE.md), [CSR](STANDARD.md) and [Feature Assurance](FEATURE_ASSURANCE.md). References are conceptual, not copied upstream implementations.
