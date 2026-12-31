# S2M First-Flight Specification

**Status:** DRAFT FOR REVIEW — not approved for implementation  
**Location:** `relational_model/docs/first_flight_specification.md`  
**Scope:** Standalone relational model only. No Path A code or data.

## Purpose

Define the minimum operating rules, representation, and observable trace that constitute a first controlled flight of relational construction, composition, revision, and objective contribution.

Success or failure must be visible in a single inspectable trace. The prototype is allowed to fail informatively. Rules are not adjusted after the fact merely to obtain a pass.

## 1. Relational Object Schema

A relational object is a record. Content identity and record identity are distinct.

### Content identity
Canonical string formed by joining, in order, with a delimiter that cannot appear in participant names:

`participants_joined | relation_type | temporal_scope | modality | polarity`

Participants are listed in the order supplied (no sorting). Two records with identical canonical strings have the same `content_id`.

### Record identity
A unique `record_id` minted for each assertion or derivation (e.g., `R1`, `R2`, … or UUID). Multiple records may support the same content identity.

### Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `record_id` | string | yes | Unique identifier for this assertion or derivation |
| `content_id` | string | yes | Canonical content identity string defined above |
| `participants` | list of strings | yes | Ordered participants |
| `relation_type` | string | yes | Name of the relation |
| `temporal_scope` | string | yes | For first flight: must be identical across composed records (e.g., both `current`) |
| `modality` | string | yes | e.g., `asserted`, `possible` |
| `polarity` | string | yes | `positive` or `negative` |
| `origin` | string | yes | `asserted` or `derived` |
| `support_ids` | list of strings | yes | `record_id`s that justify this particular record |
| `composition_property` | string or null | yes | Property used (`transitive`, `symmetric`, or null) |
| `assumptions` | list of strings | yes | Explicit additional premises, if any |
| `record_support_status` | string | yes | Support of this record: `supported`, `unsupported`, `uncertain` |
| `revision_history` | list of objects | yes | Append-only log; each entry has `seq` (logical sequence number) and `reason` |
| `provenance` | string | yes | Source description or viewpoint |

Content-level support is derived, not stored: a content_id is supported if at least one record with that content_id has `record_support_status=supported`.

A change in participants, relation_type, temporal_scope, modality, or polarity produces a different content_id. A change in record_support_status updates the same record.

## 2. Composition-Property Registry

The engine consults this registry. It does not infer properties from relation names.

| relation_type | property | arity | permitted operation | notes |
|---------------|----------|-------|---------------------|-------|
| `contained_within` | transitive | 2 | A within B, B within C → A within C | Requires exact participant match on the shared term and identical temporal_scope |
| `connected_to` | symmetric | 1 | A connected_to B → B connected_to A | Only when declared undirected; identical temporal_scope |
| `beside` | none | — | — | No inference |

## 3. Generic Evaluation Contract

**Property-specific preconditions**

- Transitive (arity 2): two records, shared participant identity exact, identical `temporal_scope`, both positive polarity, registry property present.
- Symmetric (arity 1): one record, registry property present, identical temporal_scope on the derived record.

**Permitted derivation**

- Mint a new record with `origin=derived`.
- Set `support_ids` to the input record_id(s).
- Set `composition_property` to the registry property.
- Set `record_support_status=supported`.
- Compute `content_id` from the canonical string.
- Assign next logical sequence number.

**Refusal reasons (recorded with sequence number)**

- `missing_property`
- `identity_mismatch`
- `temporal_mismatch` (scopes not identical)
- `arity_mismatch`
- `polarity_conflict`

## 4. Support Lifecycle

- Record-level: each record has its own `record_support_status`.
- Content-level: supported iff ≥1 record with that content_id is `supported`.
- Withdrawal of a supporting record:
  - Appends a revision_history entry (with next `seq`) to every dependent record that lists it in `support_ids`.
  - Re-evaluates that dependent record: if no remaining complete supporting set is supported, set its `record_support_status=unsupported`.
  - Does not assert negation.
  - Does not delete records.
  - Other independent records supporting the same content_id are unaffected.
- If one derivation is withdrawn and another independent derivation for the same content remains supported, content-level support continues; the withdrawn record itself is unsupported.

## 5. Deterministic Cases

### Case A — Transitivity

**Input**

- R1: participants=[book, table], relation_type=contained_within, temporal_scope=current, polarity=positive, origin=asserted, record_support_status=supported
- R2: participants=[table, kitchen], relation_type=contained_within, temporal_scope=current, polarity=positive, origin=asserted, record_support_status=supported

**Expected**

- R3: participants=[book, kitchen], relation_type=contained_within, origin=derived, support_ids=[R1, R2], composition_property=transitive, record_support_status=supported
- content_id of R3 differs from R1 and R2.

### Case B — Symmetry

**Input**

- R4: participants=[A, B], relation_type=connected_to, temporal_scope=current, polarity=positive, origin=asserted, record_support_status=supported

**Expected**

- R5: participants=[B, A], relation_type=connected_to, origin=derived, support_ids=[R4], composition_property=symmetric, record_support_status=supported

### Case C — Refusal

**Input**

- R6: participants=[A, B], relation_type=beside, temporal_scope=current, polarity=positive, origin=asserted
- R7: participants=[B, C], relation_type=beside, temporal_scope=current, polarity=positive, origin=asserted

**Expected**

- No derived record.
- Refusal with reason `missing_property`.

### Case D — Revision

Start from Case A.

**Action**

- Set R2.record_support_status=unsupported; append revision_history with next seq.

**Expected**

- R1, R2, R3 records remain.
- R3.record_support_status becomes unsupported.
- R3.revision_history records the loss.
- No negation record is created.
- Content-level support for R3’s content_id becomes unsupported (only one derivation existed).

### Case E — Objective contribution

**Objective:** determine_whether book contained_within kitchen

- Using Case A: result cites R3.record_id, reports content supported.
- After Case D: result cites R3.record_id, reports content unsupported.

### Case F — Held-out participant substitution

Same registry and engine. Substitute participants.

**Input**

- R8: participants=[cup, saucer], relation_type=contained_within, temporal_scope=current, polarity=positive, origin=asserted, record_support_status=supported
- R9: participants=[saucer, tray], relation_type=contained_within, temporal_scope=current, polarity=positive, origin=asserted, record_support_status=supported

**Expected**

- R10: participants=[cup, tray], relation_type=contained_within, origin=derived, support_ids=[R8, R9], composition_property=transitive, record_support_status=supported

No engine or registry change.

## 6. Pass/Fail Criteria

**Pass** if one trace contains successful A, B, F; refusal C with reason; revision D preserving history and marking only the dependent record unsupported without negation; and objective E citing the record and tracking content-level support.

**Fail** if any distinction collapses.

## 7. Boundaries

- No imports from pathA_short_sim.
- No TS category labels, cue membership, or licensed tuples.
- No cognition claims.
- Implementation not authorized until reviewed and approved.

A3 remains paused. A4 remains unauthorized.
