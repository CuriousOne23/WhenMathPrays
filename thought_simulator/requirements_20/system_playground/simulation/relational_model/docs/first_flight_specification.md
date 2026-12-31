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
Determined by the tuple:

`(participants, relation_type, temporal_scope, modality, polarity)`

Two records that match on this tuple refer to the same relational content.

### Record identity
A unique `record_id` minted for each assertion or derivation. Multiple records may support the same content identity.

### Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `record_id` | string | yes | Unique identifier for this assertion or derivation |
| `content_id` | string | yes | Stable hash or canonical key of the content identity tuple |
| `participants` | list of strings | yes | Ordered participants (entities or other content_ids) |
| `relation_type` | string | yes | Name of the relation (e.g., `contained_within`, `connected_to`) |
| `temporal_scope` | string | yes | e.g., `current`, `past`, `future`, or explicit interval |
| `modality` | string | yes | e.g., `asserted`, `possible`, `necessary` |
| `polarity` | string | yes | `positive` or `negative` |
| `origin` | string | yes | `asserted` or `derived` |
| `support_ids` | list of strings | yes | `record_id`s that justify this record (empty for pure assertions) |
| `composition_property` | string or null | yes | Property used (`transitive`, `symmetric`, or null) |
| `assumptions` | list of strings | yes | Explicit additional premises, if any |
| `support_status` | string | yes | `supported`, `unsupported`, `uncertain` |
| `revision_history` | list of objects | yes | Append-only log of status changes with timestamps/reasons |
| `provenance` | string | yes | Source description or viewpoint |

A change in `participants`, `relation_type`, `temporal_scope`, `modality`, or `polarity` produces a different `content_id`. A change in `support_status` updates the same record.

## 2. Composition-Property Registry

The engine consults this registry. It does not infer properties from relation names.

| relation_type | property | permitted operation | notes |
|---------------|----------|---------------------|-------|
| `contained_within` | transitive | A within B, B within C → A within C | Requires matching participant identity and compatible temporal scope |
| `connected_to` | symmetric | A connected_to B → B connected_to A | Only when declared undirected |
| `beside` | none | — | No transitive or symmetric inference |

Additional properties may be registered later. Unregistered properties are refused.

## 3. Generic Evaluation Contract

**Preconditions for considering composition**

1. Two (or one, for symmetry) records share a participant whose identity matches exactly.
2. Temporal scopes are compatible (both `current`, or explicitly overlapping).
3. The relation type possesses the required property in the registry.

**Permitted derivation**

- Mint a new record with `origin=derived`.
- Set `support_ids` to the input record_ids.
- Set `composition_property` to the registry property used.
- Set `support_status=supported`.
- Compute `content_id` from the resulting content tuple.

**Refusal reasons (must be recorded)**

- `missing_property`: relation type has no registered property that licenses the inference.
- `identity_mismatch`: shared participant cannot be established.
- `temporal_incompatible`: scopes do not overlap.
- `polarity_conflict`: inputs have incompatible polarity for the property.

## 4. Support Lifecycle

- An asserted record begins as `supported`.
- A derived record is `supported` while at least one complete set of supporting records remains `supported` and the composition property still applies.
- Withdrawal of a supporting record:
  - Appends to `revision_history` of the dependent record.
  - Re-evaluates remaining supports.
  - Sets `support_status=unsupported` only if no valid derivation remains.
  - Does **not** assert the negation.
  - Does **not** delete the original or derived records.
- Multiple independent derivations: if one is withdrawn and another remains valid, the content stays `supported`.

## 5. Five Deterministic Cases

### Case A — Transitivity

**Input records**

- R1: `participants=[book, table]`, `relation_type=contained_within`, `temporal_scope=current`, `polarity=positive`, `origin=asserted`, `support_status=supported`
- R2: `participants=[table, kitchen]`, `relation_type=contained_within`, `temporal_scope=current`, `polarity=positive`, `origin=asserted`, `support_status=supported`

**Expected**

- New record R3: `participants=[book, kitchen]`, `relation_type=contained_within`, `origin=derived`, `support_ids=[R1.record_id, R2.record_id]`, `composition_property=transitive`, `support_status=supported`
- Trace shows R3.content_id distinct from R1 and R2.

### Case B — Symmetry

**Input**

- R4: `participants=[A, B]`, `relation_type=connected_to`, `temporal_scope=current`, `polarity=positive`, `origin=asserted`, `support_status=supported`

**Expected**

- New record R5: `participants=[B, A]`, `relation_type=connected_to`, `origin=derived`, `support_ids=[R4.record_id]`, `composition_property=symmetric`, `support_status=supported`

### Case C — Refusal

**Input**

- R6: `participants=[A, B]`, `relation_type=beside`, `temporal_scope=current`, `polarity=positive`, `origin=asserted`
- R7: `participants=[B, C]`, `relation_type=beside`, `temporal_scope=current`, `polarity=positive`, `origin=asserted`

**Expected**

- No derived record.
- Refusal record with reason `missing_property`.

### Case D — Revision

Start from Case A (R3 supported).

**Action**

- Withdraw R2: set R2.support_status=unsupported, append revision_history.

**Expected**

- R1 and R2 records remain.
- R3.support_status becomes `unsupported`.
- R3.revision_history records the dependency loss.
- No negative record asserting “book not contained_within kitchen” is created.

### Case E — Objective contribution

**Objective**

`determine_whether: book contained_within kitchen`

**Using Case A**

- Result cites R3.record_id and reports `supported`.

**After Case D withdrawal**

- Result cites R3.record_id and reports `unsupported`.
- Relational objects themselves are unchanged except for the support_status and history already required by Case D.

## 6. Pass/Fail Criteria

**Pass** if a single trace contains:

- Case A derived record with readable `support_ids` and `composition_property=transitive`.
- Case B derived record with `composition_property=symmetric` produced by the same evaluator.
- Case C refusal with explicit `missing_property` reason.
- Case D: history preserved, R3 marked unsupported, no negation asserted.
- Case E: objective result cites the derived record and changes with its support status.

**Fail** if any distinction collapses (derivation reducible to lookup, history erased, unsupported treated as false, symmetry on a separate path, objective independent of the derived record).

## 7. Boundaries

- No imports from `pathA_short_sim`.
- No TS category labels, cue membership, or licensed tuples.
- No cognition claims.
- Implementation is not authorized until this specification is reviewed and approved.

A3 remains paused. A4 remains unauthorized.
