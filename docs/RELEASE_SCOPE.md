# Public release scope

Version 0.1.1 is a clean-history framework extraction, published separately from its
private research source. The private repository and research history are preserved.

## Included

- Reviewed project-authored authority gate, in-memory procurement environment,
  deterministic evaluator and scripted action adapter.
- Minimal independent runner and CLI with no private imports or files.
- Newly written, clearly synthetic English/Arabic demonstration fixture and tests.
- Packaging, documentation, MIT license and continuous integration.

## Excluded

All source research datasets and generators, held-out/sealed cases and answers,
reference solutions, experiment logs/results, human-review records, private plans,
model weights/checkpoints, training/export pipelines, infrastructure credentials,
paid-service controllers, ERP/HR/support integrations, external benchmark assets,
and assets with uncertain redistribution rights. Nothing from the private Git
history is imported into this public repository's commit ancestry.

## Review and reproducibility

Accessible source history was screened for credential patterns, personal or
infrastructure data, protected benchmark material and licensing signals. The four
selected core files and their complete change history were manually reviewed.
Automated screening is heuristic; it is not proof that an entire private repository
contains no sensitive information. Safety comes from the small explicit inclusion
list and reviewing the exact public tree. Excluded material is not described here.

The release intentionally uses a separate evaluator identity,
`framework-procurement-1.0`. It is a reduced framework instrument, not the latest
private research evaluator. Scores must not be compared with unpublished experiments.
The published examples are new demonstrations; there is no benchmark score or
scientific validation claim.

Run the commands in README to reproduce functional checks. CI runs those same tests
and verifies that two demo invocations produce identical bytes. Tests cover
positive completion and negative controls, including denied payments, role/limit
checks, lost-response commits, retry idempotency, duplicate/extra orders, malformed
adapter actions, truncation, integrity evidence and observation mutation.

## Limitations

No independent security audit or Arabic human review is claimed. The simulator's
business rules are illustrative. There is no live purchasing or payment capability.
Inputs and adapters are trusted, tool arguments are not a complete hostile-input
schema, and in-process execution is not a security boundary. New domains, adapters
and real-world integrations require separate validation and rights review.
