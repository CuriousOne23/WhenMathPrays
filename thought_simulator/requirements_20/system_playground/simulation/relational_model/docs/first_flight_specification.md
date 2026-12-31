# S2M First-Flight Specification

**Status:** DRAFT FOR REVIEW — not approved for implementation  
**Location:** `relational_model/docs/first_flight_specification.md`  
**Scope:** Standalone relational model only. No Path A code or data.

## Purpose

Define the minimum operating rules, representation, and observable trace that constitute a first controlled flight of relational construction, composition, revision, and objective contribution.

Success or failure must be visible in a single inspectable trace. The prototype is allowed to fail informatively.

## Agreed Operating Principles

| Component | Principle |
|-----------|-----------|
| Relational identity | Separate content identity (participants, relation, temporal scope, modality, polarity) from record identity (particular assertion or derivation). Support-status changes update the record; changes in polarity or temporal scope establish different content. |
| Engine | Generic evaluator that consults an explicit composition-property registry. |
| Composition | Transitivity and symmetry exercised by the same machinery. |
| Controls | Refuse when the registry lacks the required property or when participant identity / temporal compatibility fails. |
| Stability | Preserve support status, uncertainty, and historical records. |
| Revision | Withdraw support without asserting falsity or erasing history. |
| Objective | Record that a derived relationship contributed to an outcome; contribution does not alter identity. |
| Instrumentation | Emit a complete derivation and revision trace. |

## Required Demonstrations (same engine, same structures)

A. **Transitivity** — Derive a justified relationship from two supporting relationships.  
B. **Symmetry** — Derive a justified reversed relationship from one supporting relationship.  
C. **Refusal** — Reject an unsupported composition (missing property or identity mismatch).  
D. **Revision** — Withdraw supporting evidence, preserve history, mark dependent conclusions unsupported without asserting their negation.  
E. **Objective contribution** — Show that a derived relationship supplies information needed to satisfy an objective, and that the result changes when support is withdrawn.

## Pass/Fail Criteria

**Pass:** The trace contains, for each demonstration:

- Input record(s) with stable identities.
- Derived record (where applicable) whose `support_ids` and `composition_property` are readable and not reducible to a simple lookup.
- Refusal record with explicit reason (where applicable).
- After support withdrawal: original records preserved, dependent record marked unsupported, no negation asserted.
- Objective result that cites the derived record identity and changes when that record’s support status changes.

**Fail:** Any collapsed distinction (derivation identical to lookup, history erased, unsupported treated as false, symmetry on a separate code path, objective result independent of the derived record).

## Next Steps

1. Complete the exact field names, registry entries, identity rule, and five deterministic input–output cases in this document.
2. Independent review.
3. Only after approval: implement the minimal Python prototype under `src/relational_model/`.

A3 remains paused. A4 remains unauthorized. No implementation is authorized by this stub.
