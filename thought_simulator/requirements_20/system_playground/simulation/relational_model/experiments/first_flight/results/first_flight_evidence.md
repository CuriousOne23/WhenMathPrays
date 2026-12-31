# First-Flight Evidence Record

**Status:** CLOSED — bounded demonstration successful  
**Date:** 2026-12-31  
**Specification:** Revision 5 (`docs/first_flight_specification.md`, commit `bd48b4b12f534e1582a8792a7cfeadae72f3ef7b`)  
**Implementation commits:**  
- Engine tightening: `e155a659ba608abf1151b6009b932d5ee953abbe`  
- Demo with Case I: `0c4add6b9745895734cfda3810e4f2f07f85b60f`  

## Results

Local execution of `python -m examples.first_flight_demo` produced `all_pass: true`.

| Case | Behavior | Result |
|------|----------|--------|
| A | Transitive composition (R1 + R2 → R3) | PASS |
| B | Symmetry (R4 → R5) | PASS |
| C | Structural refusal (`missing_property`) | PASS |
| D | Support withdrawal (R3 becomes unsupported; history retained) | PASS |
| E | Objective cites R3 before and after withdrawal; supported flag flips | PASS |
| F | Held-out participant substitution | PASS |
| G | Symmetry termination (record count remains 2) | PASS |
| H | Dependency-chain propagation | PASS |
| I | Circular-support refusal; acyclic chain allowed | PASS |

## Complete Trace

The full JSON output (cases, main trace, refusals, chain_trace, circular_trace) was captured from the local run and is the authoritative inspectable evidence for this closeout. Key observable events include:

- Derivation of R3 with `support_ids: [R1, R2]` and `composition_property: transitive`.
- Derivation of R5 with reversed participants and `composition_property: symmetric`.
- Refusal of beside composition with reason `missing_property`.
- Withdrawal of R2 followed by `propagated_unsupported` on R3.
- Objective events citing R3 both while supported and after withdrawal.
- Refusal of further symmetry with `content_recurrence` / `duplicate_derivation`.
- Chain trace showing propagation from R2 → R3 → downstream derived record.
- Circular trace showing acyclic derivation succeeding and mutual cycle rejected with `circular_support`.

## Instrumentation Limitations

1. The circular-support test uses a manually constructed mutual dependency. It establishes rejection for that condition; it does not prove detection of every possible cycle.
2. Record objects embedded in early trace events later receive revision-history entries. The event sequence is identifiable, but the embedded snapshots are not immutable historical copies.

These limitations are recorded; they do not invalidate the demonstrated behaviors.

## Claims Supported

The standalone model, under the Revision 5 contract, can:

- Construct a justified relational conclusion that was not explicitly supplied, recording its supporting identities and composition property.
- Preserve the derived record when support is withdrawn, changing only its support status and appending history, without asserting negation.
- Evaluate an objective that cites the derived record and reflects the change in support status.
- Refuse compositions that lack a registered property.
- Terminate repeated symmetry evaluation without unbounded record growth.
- Propagate support loss through a demonstrated dependency chain.
- Reject a mutual circular support configuration while allowing an ordinary acyclic chain.

## Claims Not Supported

- A general theory of meaning, cognition, or relational intelligence.
- Completeness of circular-dependency detection beyond the tested configuration.
- Equivalence to, or integration with, existing Path A S2M machinery.
- Any change to Path A category, cue, or licensing behavior.

## Boundaries

- No Path A code or requirements were modified.
- A3 remains paused.
- A4 remains unauthorized.
- The model remains a standalone instrument.

This record closes the first-flight experiment. Further investigation, if any, requires a new authorization.
