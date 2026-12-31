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
A unique `record_id` minted for each assertion or derivation (e.g., `R1`, `R2`, …). Multiple records may support the same content identity.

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
- Symmetric (arity 1): one record, registry property present.

**Duplicate prevention and non-recursion**

Before minting a derived record, the evaluator checks whether a record already exists with the same `content_id`, the same `support_ids` (as a set), and the same `composition_property`. If so, no new record is created. A derived record may not appear in its own `support_ids` or in any chain that would make it support itself.

**Permitted derivation**

- Mint a new record with `origin=derived` only if the duplicate check passes.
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
- `duplicate_derivation`

## 4. Support Lifecycle

- Record-level: each record has its own `record_support_status`.
- Content-level: supported iff ≥1 record with that content_id is `supported`.
- Withdrawal of a supporting record:
  - Identify all direct dependents (records that list the withdrawn record in `support_ids`).
  - Process dependents in deterministic order of increasing `record_id` (or creation sequence).
  - For each, append a revision_history entry and re-evaluate: if no remaining complete supporting set is supported, set `record_support_status=unsupported`.
  - Recursively propagate to dependents of those newly unsupported records, in the same deterministic order, until a fixed point.
  - Circular support is ignored for the purpose of establishing support; a cycle cannot keep a record supported if all external supports are gone.
  - Does not assert negation.
  - Does not delete records.
- Independent derivations of the same content are unaffected by withdrawal of a different derivation.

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
- No further record reversing R5 is created (duplicate prevention).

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
- Content-level support for R3’s content_id becomes unsupported.

### Case E — Objective contribution

**Objective:** determine_whether book contained_within kitchen

- Using Case A: result cites R3.record_id, reports content supported.
- After Case D: result cites R3.record_id, reports content unsupported.

### Case F — Held-out participant substitution

Same registry and engine.

**Input**

- R8: participants=[cup, saucer], relation_type=contained_within, temporal_scope=current, polarity=positive, origin=asserted, record_support_status=supported
- R9: participants=[saucer, tray], relation_type=contained_within, temporal_scope=current, polarity=positive, origin=asserted, record_support_status=supported

**Expected**

- R10: participants=[cup, tray], relation_type=contained_within, origin=derived, support_ids=[R8, R9], composition_property=transitive, record_support_status=supported

### Case G — Symmetry non-loop

After Case B, attempt to compose R5 symmetrically.

**Expected**

- Refusal or no-op with reason `duplicate_derivation`.
- Exactly one derived symmetry record exists.

### Case H — Dependency chain

Extend Case A: derive R11 from R3 and an additional asserted record R12 (table2 contained_within house, but use a chain that depends on R3).

For concreteness:

- After R3 exists, add R12: participants=[kitchen, house], relation_type=contained_within, temporal_scope=current, polarity=positive, origin=asserted, record_support_status=supported
- Derive R13: participants=[book, house], support_ids=[R3, R12], composition_property=transitive

**Action**

- Withdraw R2.

**Expected**

- R3 becomes unsupported (as in Case D).
- R13 becomes unsupported by propagation.
- All records preserved; no negations asserted; propagation order deterministic.

## 6. Pass/Fail Criteria

**Pass** if one trace contains successful A, B, F; refusal C; revision D; objective E; non-loop G; and chain propagation H, with history preserved and no negation asserted.

**Fail** if any distinction collapses or if symmetry generates unbounded records or if chain withdrawal fails to propagate.

## 7. Boundaries

- No imports from pathA_short_sim.
- No TS category labels, cue membership, or licensed tuples.
- No cognition claims.
- Implementation not authorized until reviewed and approved.

A3 remains paused. A4 remains unauthorized.
