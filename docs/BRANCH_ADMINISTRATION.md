# Branch administration — review required

Observed CHAD baseline after PR #7: main and development had identical trees; branch metadata protected=false, rulesets list empty. A prior detailed protection endpoint returned 403. Do not infer enforcement from policy files.

## Proposed settings (not applied)
- Target main and development separately; preserve documented alternative publication branches.
- Require pull requests; prevent deletion and force pushes; dismiss stale approvals or require approval of the latest reviewable change when supported.
- Select stable, observed check contexts after confirming duplicate contexts from push/PR do not make the rule ambiguous. Existing CSR, compatibility and NAVI checks must remain applicable; do not require a check that never triggers on a target branch.
- Decide review count and authorized bypass actors explicitly. A solo-maintainer workflow may require an exception with compensating review evidence; avoid locking the maintainer out.
- Test rules in evaluation mode when available or a disposable safe repository; inspect the resulting GitHub settings and demonstrate blocked direct push/failed checks without disrupting production.
- Record approved configuration, date, reviewer, exceptions and rollback. Never grant broad bypass or disable existing protection merely to pass a PR.

The connected API cannot apply rulesets or inspect detailed branch protection in this session. The owner must review and configure settings in GitHub, then record verification. No settings were changed.


## Portfolio lifecycle

See [Chad Branch Governance v1.0](BRANCHES.md). Verify actual protections and preserve the owner-only cleanup boundary.
