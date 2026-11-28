# IdOB Relational-Space Localization S2M Model 0

**Status:** Provisional S2M mapping model, non-normative, **FROZEN FOR CHALLENGE**.  
**Review state:** **APPROVED**.  
**Document kind:** Formulation artifact (not a requirement, architecture specification, implementation plan, or experiment design).  
**Active continuity:** [idob_relational_space_localization_index_2.md](idob_relational_space_localization_index_2.md)

## Purpose

Freeze the first explicit provisional S2M mapping model derived from:

- established language-side priors;
- known TS / Path A realization;
- executed TS observations and characterization;
- known accessibility and realization boundaries;
- explicit conjectured relations.

This document is a **formulation artifact**. It is **not**:

- a normative requirement;
- an architecture specification;
- an implementation plan;
- an experiment design;
- a claim about the fundamental structure of cognitive/S2M space;
- a production authorization;
- or a completed theory of meaning.

The document freezes Model 0 so that predictions can be derived from it and the model can subsequently be challenged.

## 1. Epistemic / methodological boundary

Avoiding ungrounded ontology remains necessary.

Refusing to state a provisional relational hypothesis after sufficient evidence and structural knowledge exist can also prevent useful scientific progress.

Model 0 therefore distinguishes explicitly among:

- established language prior;
- existing TS realization;
- executed TS observation;
- engineering/accessibility constraint;
- mechanical fact;
- conjectured Model 0 interpretation;
- identified realization gap;
- candidate realization requirement;
- prediction.

Scientific truth and utility are not treated as identical.

Model 0 may be useful, testable, and revisable without being asserted as an ultimate description of cognitive/S2M space.

## 2. Minimum Utility Criteria — Revision 0

The six frozen Minimum Utility Criteria, Revision 0:

### 1. Traceability

Given a bounded meaning state, the mapping must permit identification of the realized structures and typed relations that contributed to that state.

### 2. Contribution accounting

The mapping must identify the functional contribution of contributing material.

The initial role vocabulary is **not** a closed ontology.

Possible contribution roles may include:

- introduces;
- constrains;
- supports;
- weakens;
- supplies;
- qualifies;
- preserves-unresolved.

Additional roles may later be admitted when motivated by language prior, TS structure, observation, or Model 0 challenge.

### 3. Alternative preservation

Where multiple candidate organizations remain viable, the mapping must preserve them rather than silently collapse them.

Unresolved, unavailable, unselected, and other explicit states must not automatically be treated as equivalent.

### 4. Viability-change explanation

When contextual or provenance information participates in a change in candidate viability/state, the mapping must provide an attributable relation sufficient to explain that participation rather than record mere co-occurrence.

This criterion is **not** weakened merely because current TS cannot yet satisfy it.

### 5. Deterministic replay

Fixed realized inputs, authority records, and typed relations must reproduce the same bounded state and contribution trace under the applicable replay discipline.

### 6. Explicit failure attribution

When a predicted relation or state does not appear, the mapping must support a bounded distinction among:

- failure of the conjectured relation;
- inability to observe/access the required information;
- missing representation or operation under present realization.

A perpetual result of “more characterization needed” without bounded attribution does not satisfy this criterion.

## 3. Initial language-prior set

Five constructs selected as the initial language-prior set for Model 0.

They are **candidate constraints**, not automatic TS requirements and not a complete linguistic theory.

1. Predicate-argument / dependency organization
2. Modification / qualification
3. Ambiguity / alternative interpretations
4. Context / discourse / provenance
5. Unresolved / indeterminate status

Other linguistic constructs may be admitted later only if Model 0 challenge shows that they are necessary. The linguistic inventory is not expanded by this freeze.

## 4. Discussion-3 inventory result

Compact result of the independent TS-side inventory, bounded to completed analysis and observations.

### Predicate-argument / dependency

- multi-component candidate identities exist;
- candidate selection/support states exist;
- seed written-relation count and crossing fields exist;
- explicit functional role assignment is not retained;
- seed-to-candidate identity is not established;
- source-to-candidate contribution provenance was later found missing at element level.

### Modification / qualification

- multi-component structures and attached states exist;
- contextual/cue/provenance information exists;
- no explicit qualification relation is retained.

### Ambiguity / alternatives

- multiple candidate identities may coexist;
- distinct candidate/support/unresolved/unavailable states exist;
- basic alternative preservation is already supported.

### Context / discourse / provenance

- cue, cue provenance, dependency/provenance, prior-context, and candidate-state information exist in bounded records;
- prior characterization observed bounded co-variation;
- no explicit context/provenance → candidate-state mechanical edge exists.

### Unresolved / indeterminate

- unresolved, unavailable, candidate_unselected, and no_established_relation distinctions are explicitly represented;
- preservation of these distinctions is already mechanically available.

## 5. Model 0 relations

Exactly **three** relation families are frozen. **R4 is not added.**

### R1 — source-structure traceability / contribution path

**Mechanical fact:**

```text
structural_key / card_id
    → retrieves →
candidate identity / candidate_group_id
```

The existing production path deterministically uses `structural_key` or `card_id` to retrieve `meaning_group_candidates` and emits/stores the resulting candidate-group list.

**Model 0 interpretation:**

The retained retrieval relationship may serve provisionally as a contributes-to path at structural-assignment granularity.

**Important distinction:**

- “retrieves” is the mechanical fact.
- “contributes-to” is the provisional Model 0 interpretation.

These are **not** collapsed into one claim.

**Current realization status:**

- The mechanical lookup exists.
- The relationship is not retained as explicit citable provenance.
- Individual structural ID → candidate contribution is **not** established.
- Component-level derivation is **not** required by Model 0 at present.

**R1 candidate minimum realization:**

Retain the already-existing deterministic relationship:

```text
structural_key / card_id
    → retrieves →
candidate identity
```

as explicit, citable, replayable, non-policy-bearing provenance.

This is Level 1.5a.

- Criterion 1 is satisfied at structural-assignment granularity if this relationship is retained.
- Criterion 2 is only partially satisfied at this granularity.
- finer element-level attribution remains unresolved and deferred unless testing shows it is required.

### R2 — contextual/provenance participation

**Model 0 conceptual relation:**

```text
context / provenance
    → qualifies? →
candidate viability / state
```

The question mark is intentional.

No qualification relation is currently established as a mechanical fact.

Observed bounded co-variation motivates the conjecture but does not establish causation or qualification.

**Current realization status:**

- relevant cue/provenance/dependency fields exist;
- candidate/support states exist;
- bounded co-variation has been observed;
- no deterministic retained context/provenance → candidate-state operation exists;
- evidence-to-cue attachment is missing;
- support visibility is aggregate in relevant current records;
- no truthful attributable participation triple is currently produced.

**R2 candidate minimum capability:**

When identifiable contextual/provenance information **actually participates** in determination of a candidate support/correspondence state, retain:

```text
(context evidence, candidate identity, resulting state)
```

with the mechanical relation:

```text
participates-in-state-computation
```

This mechanical relation is weaker than:

- causes;
- qualifies;
- means.

Model 0 may conjecture qualification from the recorded participation, but the record itself must remain mechanically honest.

The triple may only be created when:

- an identifiable context/provenance object is actually available at the state-producing operation;
- the affected candidate identity is simultaneously available;
- the resulting state is known;
- the named context input actually participates in determination of that state.

No post-hoc reconstruction.  
No inference from co-occurrence.  
No fabricated attribution.

**Current status:**

This capability does **not** presently exist.

R2 is therefore the major unrealized Model 0 relation.

Criterion 4 remains protected; it is not weakened simply to match the current realization.

### R3 — candidate status

**Mechanical fact:**

```text
candidate
    → has-status →
bounded state
```

Examples of existing state distinctions include:

- selected / unselected where applicable;
- supporting;
- no_established_relation;
- unresolved;
- unavailable.

**Current status:**

R3 is already realized and replayable.

No new Model 0 realization capability is presently required for R3.

R3 supports:

- alternative preservation;
- state traceability;
- part of failure attribution.

## 6. Model 0 information flow

Provisional Model 0 flow:

```text
utterance
    →
structural assignment
    →
structural_key / card_id
    →
R1 mechanical lookup: retrieves
    →
candidate organization
    →
R3: has-status
    →
bounded meaning state
```

with the required but presently unrealized contextual path:

```text
context / provenance
    →
R2: participates-in-state-computation
    →
candidate state
```

and higher-level interpretation:

- R1 retrieval may function as contribution.
- R2 participation may function as qualification.
- R3 status is mechanically represented directly.

Neither Model 0 interpretation is stated as proven.

## 7. Conceptual walkthrough

Compact walkthrough using the already-discussed example: `"The sky is blue."`

No new experiment results are introduced.

- utterance enters existing structural assignment;
- structural assignment creates `structural_key` / `card_id`;
- existing lookup retrieves candidate set;
- R1 provenance would retain key → retrieves → candidate edges;
- candidate alternatives remain explicit;
- R3 attaches existing states;
- R2 participation edges are unavailable in the current realization;
- bounded meaning state therefore includes the traceable candidate/status organization plus explicit absence/unavailability of R2;
- no single selected meaning is required;
- unresolved or unavailable information remains explicit.

The walkthrough completed without requiring a fourth primitive relation.

## 8. Current realization status

Model 0 asymmetry is explicit; the three relations are **not** equally mature.

**R1:**

- mechanical operation exists;
- provenance retention missing;
- small finite realization gap.

**R2:**

- conceptually required by Criterion 4;
- observationally motivated;
- no mechanically attributable edge currently exists;
- larger finite realization gap.

**R3:**

- already realized and replayable;
- no current realization gap.

## 9. Candidate realization requirements derived from Model 0

These are **non-normative**.  
They are **not** TS requirements yet.

### Candidate R1 realization requirement

Retain the existing deterministic `structural_key` / `card_id` → retrieves → candidate identity relationship as explicit, citable, replayable, non-policy-bearing provenance.

### Candidate R2 realization requirement

When identifiable context/provenance information participates in determination of a candidate state, retain an explicit replayable:

```text
(context evidence, candidate identity, resulting state)
```

record with relation:

```text
participates-in-state-computation
```

Do not create such an edge where participation is not mechanically true.

### Candidate R3 realization requirement

None at present.

**No normative requirement change is authorized by Model 0.**

Any future TS requirements change requires separate review and authorization.

## 10. Model 0 prediction principles

Frozen as prediction principles, **not** experiment designs.

### P1 — R1 traceability

Every candidate retrieved through an authorized deterministic lookup should have a replayable path to the `structural_key` / `card_id` used to retrieve it once R1 provenance retention exists.

### P2 — R3 alternative/status preservation

Candidate alternatives and their distinct statuses should remain explicit and uncollapsed through the bounded mapping.

### P3 — R2 contextual participation

When identifiable contextual/provenance information actually participates in determining a candidate state, the mapping trace should expose that participation.

When no attributable participation exists, the trace should state that the relation is unavailable rather than infer qualification.

Challenge fixtures and implementation are not designed in this document.

## 11. Failure / revision boundary

Model 0 is provisional and challengeable.

Possible conclusions after challenge include:

- retain Model 0;
- revise R1 interpretation;
- require finer R1 attribution;
- revise or reject R2 qualification interpretation;
- determine that R2 requires semantic-policy change;
- determine that an additional capability is required;
- reject Model 0 if its predictions systematically fail.

A new relation family such as R4 should **not** be introduced before challenge unless testing exposes a specific blocking omission that R1–R3 cannot represent.

## 12. What Model 0 does not claim or authorize

Model 0 does **not**:

- define cognitive/S2M space;
- establish geometry, topology, dimensions, coordinates, basis, boundaries, or composition law;
- claim scientific truth;
- establish a final theory of meaning;
- authorize architecture changes;
- authorize normative requirements changes;
- authorize new read edges;
- authorize localization-source selection;
- authorize mapping implementation;
- authorize production changes;
- authorize HOW-2;
- authorize Gate C;
- authorize Category/YAML integration;
- authorize Batch 3;
- authorize implementation of R1 or R2;
- authorize challenge experiments yet.

## 13. Freeze point

**Review state: APPROVED.**  
**MODEL 0 IS FROZEN FOR CHALLENGE.**

Human approval accepts this freeze-point formulation. It does **not** reopen conceptual expansion, authorize implementation, authorize requirements changes, or authorize challenge experiments.

Meaning:

- conceptual expansion pauses here;
- no R4;
- no finer R1 decomposition;
- no richer R2 qualification theory;
- no expanded linguistic-prior inventory;
- no additional mapping primitives;

unless challenge/testing exposes a specific blocking omission.

The next research phase is:

derive the smallest bounded challenge set for P1–P3 and determine which parts can be tested against existing TS versus which depend on the candidate R1/R2 realization requirements.

That challenge design is **not** performed in this document.
