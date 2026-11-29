# CHAD Feature Assurance — universal draft

The registry describes requirements, not tasks or release readiness. Use one canonical feature registry per consumer; do not duplicate the platform registry or issue tracker. The schema preserves the CDOS v1 inventory fields and status vocabulary. A consumer may retain its existing generator and richer dashboard.

## Contract
Stable group and requirement identifiers, source path, optional issue number, acceptance criterion, baseline commit/release and evidence references are mandatory as specified by the schema. The legacy field runtime_evidence is an array of references; new records should point to evidence documents that identify evidence type (documentary, static, build, automated test, manual/runtime), platform, exact revision, procedure, result and limitations. A reference is not proof of its contents. Do not add invented or placeholder evidence. Preserve historical baselines; do not rewrite old results as new verification.

The implementation metric counts documented_verified, implemented and beta; documentary verification and evidence-reference coverage are separate. Partial and unknown states are excluded. These counts are not elapsed effort, test pass rates or release readiness.

## Commands
- python tools/feature_assurance.py examples/feature-game.json
- python tools/feature_assurance.py examples/feature-tool.json
- python tools/feature_assurance.py path/to/features.json --output path/to/summary.json
- python tools/feature_assurance.py path/to/features.json --output path/to/summary.json --check

The validator is standard-library-only, reads local JSON without executing project commands, and applies structural constraints, unique identifiers and safe source paths. The schema is a companion contract, not a claim of complete JSON Schema implementation. Source existence and evidence validity require consumer-side review. Summary generation is deterministic and never changes the registry. The two examples are synthetic; they do not prove real project adoption or compatibility.
