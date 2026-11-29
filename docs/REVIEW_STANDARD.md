# CHAD engineering review standard — release candidate

Review is a distinct activity from implementation, CI and release approval. The system is language-independent and complements CSR, governance, Feature Assurance and NAVI/NEF. GitHub review submissions and threads remain the authoritative collaboration record; do not duplicate them as a second status registry.

## Workflow

1. Author declares scope, linked requirement, impact/risk, base and head, acceptance and actual checks.
2. Triage risk R0–R3; select applicable review areas from the policy. Reviewers may cover multiple areas; an area is not a mandatory separate person or AI agent.
3. Examine the actual diff, contracts, native verification and provenance. Each finding has stable ID, severity, location, evidence, impact and disposition; distinguish a confirmed defect from a hypothesis.
4. Author fixes findings or requests a bounded exception. Reviewer checks resolution evidence against the current revision. Do not resolve another person's review thread without agreement.
5. Re-evaluate changed head/base and required checks. Reviewer submits GitHub comments or requests changes; authorized human reviewer/owner determines actual approval and merge separately.
6. Record decision, exceptions, evidence and remaining limitations in the PR/handoff. Never automatically publish or merge.

## Risk-based review

| Risk | Required areas | Human authority |
| --- | --- | --- |
| R0 | Scope, provenance, documentation | Maintainer review; solo limitation documented |
| R1 | R0 plus correctness, tests, rollback | Maintainer review; independent review preferred |
| R2 | All nine areas | Maintainer approval and independent human review or explicit governance exception |
| R3 | All nine areas | Explicit owner decision and independent human review before promotion; otherwise blocked |

The required areas are deliberately conservative; a genuine inapplicable required area needs a documented policy change reviewed by the owner, not a passing checkbox. Other areas may be marked N/A with reason. A reviewer records evidence per area; not run, blocked or failed is never a pass. A successful record does not establish authority or authenticate human identity.

## Finding severity and disposition

| Severity | Meaning |
| --- | --- |
| Critical | Severe security, safety, data loss, unauthorized distribution or fundamental correctness risk |
| High | Material regression, contract failure, security or provenance risk |
| Medium | Bounded defect or quality gap |
| Low | Minor issue with limited impact |
| Note | Nonblocking suggestion when explicitly resolved or accepted |

Open findings block record readiness. Resolved findings require actual resolution evidence; never use placeholder evidence. High/critical findings and R3 exceptions are non-waivable in this record gate. Lower-severity exceptions require an owner approval reference, rationale, compensating control and review date; a date must be supplied when checking them. This does not authorize unsafe or unlawful actions. Sensitive details stay in verified private reporting channels.

## Record and validation

Use [review template](../templates/github/review/REVIEW_TEMPLATE.md) in the PR conversation. For structured exchange, use schemas/chad.review.schema.json and examples/review.json. The example is synthetic only. Store real JSON outside the proposed commit (e.g. approved sanitized review artifact or local file), so it can refer to the exact final head without self-reference. Do not commit confidential review records.

Run with trusted current GitHub identifiers (example values refer only to the synthetic fixture):

    python tools/validate_review.py examples/review.json --head 2222222222222222222222222222222222222222 --base 1111111111111111111111111111111111111111 --repository example/synthetic-project --pr 1

Use --as-of YYYY-MM-DD for exception expiry. The standard-library validator checks declared shape, area coverage, duplicates, stale revision/target, open findings and exception policy; it does not implement all JSON Schema semantics or inspect GitHub evidence, approve a PR, verify reviewer permissions, or enforce branch rules. A structurally valid pending record returns blocked; even ready_for_owner_review is not an approval. Native CI, GitHub required review/threads and owner decisions are separate. Test discovery exercises the validator without a new service or token.

## Adoption and rollout

Keep existing CODEOWNERS, security and native CI. Review branch enforcement separately. Start with advisory review records, then assess whether a separately trusted GitHub gate is appropriate; do not use pull_request_target to execute untrusted head code. Apply no automatic reviewer impersonation, approval, merge or release. Use actual human review and record solo-maintainer limitations honestly.
