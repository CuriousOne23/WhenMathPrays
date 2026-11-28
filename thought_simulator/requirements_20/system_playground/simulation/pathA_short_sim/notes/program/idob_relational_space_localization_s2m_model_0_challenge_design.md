# IdOB Relational-Space Localization S2M Model 0 Challenge Design

**Status:** Model 0 challenge design, non-normative.  
**Challenge design review state:** **APPROVED**  
**Challenge execution authorization (C1-C3):** **AUTHORIZED**  
**Challenge execution state:** **PERFORMED**  
**Evidence/results state:** **RECORDED**  
**C1 result:** **APPROVED**  
**C2 reconciled result:** **APPROVED**  
**C3 result:** **APPROVED**  
**Overall challenge disposition:** **APPROVED — RETAIN WITH BOUNDED REVISION**  
**Model 0 revision:** **NOT YET AUTHORIZED**  
**Frozen model authority:** [idob_relational_space_localization_s2m_model_0.md](idob_relational_space_localization_s2m_model_0.md)  
**Active continuity:** [idob_relational_space_localization_index_2.md](idob_relational_space_localization_index_2.md)

Human approval accepted this challenge design. C1–C3 execution was performed and the reconciled challenge results/disposition below are **APPROVED**. R1/R2 realization, normative requirements changes, architecture changes, creation of Model 0.1, and modification of frozen Model 0 remain unauthorized.

## Purpose

Define the smallest bounded challenge program capable of distinguishing whether frozen Model 0:

- is retained at its current resolution;
- requires bounded revision;
- is blocked by a named realization capability;
- has a specific relation or interpretation rejected;
- should be rejected at its present resolution;
- or remains insufficiently evidenced.

This is a **challenge design**. It is **not**:

- a Model 0 theory extension;
- a normative requirement;
- an implementation plan for R1/R2;
- an architecture proposal;
- a requirements change;
- a challenge execution record;
- an experiment observation;
- a final Model 0 disposition.

## 1. Freeze boundary

Model 0 remains **APPROVED** and **FROZEN FOR CHALLENGE**.

Challenge design does **not** authorize:

- R4;
- finer R1 decomposition;
- richer R2 qualification theory;
- new language priors;
- changes to P1/P2/P3;
- changes to the six Minimum Utility Criteria;
- repair of Model 0 during challenge design.

If challenge work later exposes a blocking omission, it must be recorded as an outcome rather than silently repaired.

## 2. Frozen model references

This design works against frozen Model 0. It references but does **not** redefine Model 0.

**R1 mechanical fact:**

```text
structural_key / card_id
    → retrieves →
candidate
```

**R1 Model 0 interpretation:**

retrieval may provisionally function as a contribution path.

**R2 conceptual relation:**

```text
context / provenance
    → qualifies? →
candidate viability / state
```

**Candidate mechanical relation** if a future attributable capability exists:

```text
(context evidence, candidate identity, resulting state)
```

relation:

```text
participates-in-state-computation
```

**R3 mechanical fact:**

```text
candidate
    → has-status →
bounded state
```

## 3. Frozen prediction principles

Recorded exactly in substance; not modified by this document.

### P1 — R1 traceability

Every candidate retrieved through an authorized deterministic lookup should have a replayable path to the `structural_key` / `card_id` used to retrieve it once R1 provenance retention exists.

### P2 — R3 alternative/status preservation

Candidate alternatives and their distinct statuses should remain explicit and uncollapsed through the bounded mapping.

### P3 — R2 contextual participation

When identifiable contextual/provenance information actually participates in determining a candidate state, the mapping trace should expose that participation.

When no attributable participation exists, the trace should state that the relation is unavailable rather than infer qualification.

## 4. Current challengeability classification

### P2 / R3: **CHALLENGEABLE NOW**

**Reason:** candidate alternatives and distinct statuses already exist on accessible/replayable common-anchor records.

### P1 / R1: **PARTIALLY CHALLENGEABLE NOW**

**Reason:** the existing deterministic lookup operation can be challenged for stability and replay before provenance retention is implemented.

Full P1 traceability remains blocked by the known provenance-retention gap.

### P3 / R2: **BLOCKED BY KNOWN CAPABILITY GAP FOR DIRECT PARTICIPATION TEST**

**Reason:** bounded cue/provenance and state co-variation exists, but no attributable participation computation currently exists.

Existing evidence may challenge the boundary between association and participation.

It may **not** be treated as a direct positive test of participation.

## 5. Challenge unit C1

**Title:** C1 — R3 alternative/status preservation challenge

**Target:**

- P2
- R3
- Minimum Utility Criterion 3
- relevant portion of Criterion 5

**Purpose:**

Challenge whether Model 0's bounded trace preserves the candidate set and its distinct status information without forced collapse or loss of distinctions.

This is stronger than merely confirming that status fields exist.

**Available evidence:**

Existing eligible/common-anchor records, including the previously qualified M1–M3 records where appropriate.

**Expectation if Model 0 is approximately right:**

- candidate alternatives remain individually identifiable;
- distinct statuses remain explicit;
- viewing the information through the Model 0 bounded trace does not collapse alternatives;
- replay preserves the same candidate/status organization.

**Revision/rejection evidence:**

- candidate alternatives are collapsed by the Model 0 trace;
- explicit status distinctions are lost or conflated;
- fixed-condition replay changes the candidate/status organization.

**Capability-failure outcome:**

None expected from the currently known realization.

If existing evidence cannot support the challenge as intended, record **INSUFFICIENT EVIDENCE** rather than inventing additional surfaces.

**Replay:**

Semantic-slice equality for the candidate/status organization used by C1.

Fixture mechanics are not created in this document.

## 6. Challenge unit C2

**Title:** C2 — R1 deterministic lookup challenge

**Target:**

- existing mechanical fact underlying P1
- R1
- Minimum Utility Criterion 5
- prerequisite for Criterion 1

**Purpose:**

Challenge whether the existing `structural_key` / `card_id` → candidate-set lookup is stable and deterministic before any provenance-retention requirement is considered.

**Available evidence:**

Existing production behavior and retained/common-anchor records that expose the relevant key/candidate relationship.

**Expectation if Model 0 is approximately right:**

Under identical authorized fixed inputs, the same `structural_key` / `card_id` retrieves the same candidate set in the same replayable relationship.

**Revision/rejection evidence:**

- identical key produces non-deterministic candidate sets;
- candidate retrieval cannot be tied consistently to the authorized key;
- replay of the mechanical lookup relation is unstable.

**Capability-failure outcome:**

None expected for the existing lookup fact.

If evidence cannot establish the lookup deterministically, the result challenges the assumed mechanical grounding of R1 rather than automatically opening provenance-retention requirements.

**Replay:**

Duplicate fixed-condition evaluation produces identical key/candidate retrieval results.

**Circularity safeguard:**

C2 tests the **existing** lookup.

Do **not** implement the proposed R1 provenance edge and then use the inserted edge as confirmation.

## 7. Challenge unit C3

**Title:** C3 — R2 participation-boundary challenge

Do **not** call this “R2 gap confirmation.”

**Target:**

- P3
- R2
- Minimum Utility Criterion 4
- relevant portion of Criterion 6

**Purpose:**

Determine whether existing evidence supports an attributable contextual/provenance participation claim, supports association only, remains unresolved, or is blocked by the known capability boundary.

The purpose is **not** to confirm a predetermined gap.

**Available evidence:**

Closed cue/provenance contrasts and existing correspondence/support evidence.

**Admissible outcomes:**

- attributable participation supported by existing evidence;
- association only;
- unresolved;
- blocked by named capability gap.

Existing co-variation must **not** automatically be labeled participation.

**Expectation if Model 0 is approximately right:**

The current trace should distinguish honestly between:

- observed contextual/state association;
- mechanically attributable participation;
- unavailable attribution.

If no attributable participation exists, the trace should mark that relation unavailable rather than infer qualification.

**Revision/rejection evidence:**

- existing evidence directly contradicts the distinction Model 0 makes between association and participation;
- a supposedly attributable participation relationship cannot be distinguished from uncontrolled co-variation;
- Model 0's qualification interpretation becomes unsupportable even as a bounded conjecture.

**Capability-failure outcome:**

If existing evidence cannot form a truthful attributable context/candidate/state relationship because the necessary computation does not exist, record:

**BLOCKED BY NAMED REALIZATION CAPABILITY**

or the appropriate bounded outcome.

Do not implement R2 to make C3 executable.

**Replay:**

Existing bounded association/status evidence used by C3 must remain replay-stable under the existing replay discipline.

## 8. Challenge order and staging

**Frozen challenge order:**

```text
C1 → C2 → C3
```

**Reasoning:**

- **C1:** challenge already-realized R3 first at lowest additional realization cost.
- **C2:** challenge R1's existing mechanical basis before discussing provenance retention.
- **C3:** challenge the R2 association/participation boundary last because R2 has the largest known realization gap.

**Stage 1:** Challenge existing realization only.

**Stage 2:** Possible R1/R2 realization work occurs only **after** challenge disposition and separately gated requirements/implementation review.

R1/R2 realization is **not** part of this challenge design.

## 9. Role of existing evidence

### Background motivating Model 0 may include

- across-retained-surfaces observation;
- seed-shared-content characterization;
- correspondence/lineage audit;
- closed cue/provenance contrasts;
- implementation inspections supporting the existing Model 0 formulation.

### Reusable challenge evidence

- M1–M3 common-anchor records where they directly support C1 or C2;
- existing stable lookup behavior for C2;
- closed cue/provenance/state contrasts for the C3 association baseline.

### Insufficient as direct frozen-model validation

Any prior observation that did not distinguish the frozen Model 0 relation or prediction being challenged.

### Accessibility evidence only

- construction HOLDs;
- aggregate dependency/provenance limitations;
- known inability to re-present or reorganize specific material under existing authority.

Do not rerun historical experiments automatically.

A rerun requires a specific challenge need.

## 10. Circular-testing safeguards

- **C1** must challenge whether the Model 0 trace preserves alternatives/statuses, not merely reread the fact that status fields exist.
- **C2** must test the existing deterministic lookup, not a newly inserted provenance edge.
- **C3** must test the boundary between association and participation, not define participation so that the observed correlation automatically satisfies it.

No Model 0 interpretation may be implemented and then treated as evidence that the interpretation is correct.

Mechanical conformance and scientific support must remain distinguishable.

## 11. Outcome / disposition classes

Bounded disposition vocabulary:

- **RETAIN AT CURRENT RESOLUTION**
- **RETAIN WITH BOUNDED REVISION**
- **BLOCKED BY NAMED REALIZATION CAPABILITY**
- **REJECT SPECIFIC RELATION / INTERPRETATION**
- **REJECT MODEL 0 AT CURRENT RESOLUTION**
- **INSUFFICIENT EVIDENCE**

No final disposition is assigned in this document.

The challenge program must produce evidence before disposition.

## 12. Requirements-change gate

No requirement change is authorized by this document.

### R1 gate

A separate normative requirements discussion may be opened only if:

- C2 confirms the existing lookup is stable/deterministic;
- full P1 traceability remains blocked specifically by absence of retained provenance;
- provenance retention is demonstrated to be necessary for the frozen Minimum Utility Criteria.

This does **not** automatically approve the candidate R1 requirement.

### R2 gate

A separate requirements discussion may be opened only if:

- C3 preserves the distinction between association and attributable participation;
- Criterion 4 remains unsatisfied because attributable participation cannot be represented;
- the missing capability is specifically identified.

If forming the required context/candidate/state relation requires changing the decision rule itself, classify this as a potential **SEMANTIC-POLICY GAP**.

Do not hide such a gap inside instrumentation or provenance work.

### Threshold

Named gap + demonstrated necessity for a frozen utility criterion.

No automatic requirement approval.

## 13. Hard stop condition

Challenge work ends after C1–C3 have produced sufficient evidence to assign a bounded Model 0 disposition.

Stop if the evidence supports one of:

- RETAIN AT CURRENT RESOLUTION;
- RETAIN WITH BOUNDED REVISION;
- BLOCKED BY NAMED REALIZATION CAPABILITY;
- REJECT SPECIFIC RELATION / INTERPRETATION;
- REJECT MODEL 0 AT CURRENT RESOLUTION;
- INSUFFICIENT EVIDENCE.

Additional characterization is **not** automatically authorized.

Any further characterization requires a new explicit reason tied to the challenge outcome.

The challenge program must not become an open-ended characterization loop.

## 14. What this document does not authorize

This challenge design section preserves the original non-authorization boundary at design freeze.  
Subsequent explicit authorization for C1-C3 execution was recorded separately and applied without changing the frozen design.

Still not authorized:

- new fixture creation;
- new characterization code;
- R1 implementation;
- R2 implementation;
- R1 provenance retention;
- R2 participation machinery;
- normative requirement changes;
- semantic-policy changes;
- architecture changes;
- new read edges;
- localization-source selection;
- mapping implementation;
- R4;
- Model 0 modification;
- Batch 3 selection;
- HOW-2;
- Gate C;
- Category/YAML integration;
- production behavior changes.

## 15. Challenge execution evidence (C1-C3)

Execution order applied exactly as frozen:

- C1 -> C2 -> C3

Machine-readable challenge artifact:

- `local_characterization/sessions/idob_relational_space_localization_s2m_model_0_challenge/runs/20261128_164419__idob_rel_space_localization_s2m_model_0_challenge.json`

Bounded execution utility used:

- [idob_relational_space_localization_s2m_model_0_challenge_characterization.py](../../support/tools/idob_relational_space_localization_s2m_model_0_challenge_characterization.py)
- purpose: execute C1-C3 evidence extraction/replay in one deterministic, auditable pass only.
- no Model 0 relation implementation, no production semantic change, no R1/R2 realization, and no new read edge.

Validation/replay:

- C1 semantic-slice replay: pass
- C2 duplicate fixed-input production probe replay: pass per case
- C3 reused evidence replay flags: pass (`CR01`, `CR02`, `CR06`)
- challenge runner syntax check (`py_compile`): pass

### C1 result — **APPROVED**

Target:

- P2 / R3 / Minimum Utility Criterion 3

Evidence used:

- `local_characterization/sessions/idob_relational_space_localization_s2m_seed_shared_content_experiment/runs/20261128_151324__idob_rel_space_localization_s2m_seed_shared_content_experiment.json`
- frozen inspected cells: M1, M2, M3

Observed bounded result:

- classification: `preservation_supported`
- candidate identity/multiplicity/status organization remained explicit;
- the bounded trace did not force collapse of alternatives;
- replay passed;
- distinct status values were preserved where present (for example `candidate_unselected` and `refused` in M2);
- unresolved/unavailable distinctions present in the bounded record remained explicit.

Bounded interpretation:

- supports alternative/status preservation for the challenged bounded trace at the challenged resolution.

Contradiction/capability boundary:

- contradiction: none
- named capability boundary: none

### C2 result — reconciled / **APPROVED**

Target:

- P1 / R1 / Minimum Utility Criterion 5 prerequisite

Evidence used:

- direct production behavior probe under identical fixed inputs for M1–M3 (`run1` vs `run2`), using existing runtime path only;
- subsequent read-only runtime-path reconciliation;
- subsequent read-only endpoint-association producer-provenance inspection;
- no R1 provenance retention or new edge implemented.

Observed:

- M1–M3 candidate outputs replayed deterministically.
- The challenged runtime path did not populate:
  - `structural_key`;
  - `card_id`;
  - `candidate_group_ids`.
- Runtime-path reconciliation showed that these S2M candidate identities are produced through endpoint association rather than the previously assumed keyed IdOB meaning-group lookup.

Actual challenged production path:

```text
seed written relations
    →
endpoint extraction
    →
endpoint association lookup
    →
candidate interpretations
```

Therefore:

- deterministic candidate production is supported;
- `structural_key` / `card_id` → candidate grounding is **not** supported for the challenged M1–M3 candidate path;
- the original R1 mechanical grounding is rejected for these challenged cases;
- this does **not** reject the R1 relation family itself.

**Corrected bounded classification:** `R1_MECHANICAL_GROUNDING_REJECTED_FOR_CHALLENGED_PATH`

The superseded original label `lookup_instability_or_contradiction` is withdrawn as too broad. Candidate production itself is **not** characterized as unstable.

#### Follow-up producer-provenance inspection (read-only)

A second read-only inspection traced candidate creation inside the endpoint-association producer and established:

- Seed endpoints are used to load endpoint association records.
- Candidate interpretations are constructed from association content.
- Candidate rows retain candidate content fields such as:
  - `from`;
  - `relation`;
  - `to`;
  - `major`;
  - optional subcategory;
  - later `selection_state`.
- The association loader exposes association content but does not retain an explicit source-row identity/provenance token sufficient to create a persisted provenance edge.
- Emitted candidate records do **not** preserve an explicit:

```text
endpoint / association-record
    →
candidate
```

provenance edge.

The lineage is therefore implicit/reconstructable by value matching in narrow cases, but is **not** retained as an explicit replayable per-candidate provenance edge.

Reconstructability-by-value is **not** upgraded into explicit provenance.

#### Revised R1 challenge interpretation

The R1 relation family survives the challenge.

What failed was the specific mechanical grounding frozen in Model 0:

```text
structural_key / card_id
    → retrieves →
candidate
```

for the challenged M1–M3 S2M candidate path.

The actual mechanically observed production route is:

```text
seed endpoint
    → endpoint association lookup →
candidate interpretation
```

At the mechanical level, this is recorded only as the actual producer relationship.

Frozen Model 0 is **not** silently rewritten and is **not** stated to already contain this corrected grounding.

The corrected grounding is a **proposed bounded revision** resulting from challenge evidence.

#### Revised R1 provenance gap

The actual endpoint-association producer does not retain explicit per-candidate producer provenance.

The revised finite R1 gap is therefore:

Retain an explicit, replayable provenance relationship connecting the actual endpoint/association producer input to its emitted candidate interpretation, if later requirements review determines such provenance is necessary.

No normative requirement text is written here.  
No implementation is authorized.  
Value matching is **not** asserted as sufficient provenance.

Contradiction/capability boundary:

- contradiction: original keyed R1 grounding rejected for challenged M1–M3 path;
- named capability boundary: `ENDPOINT_ASSOCIATION_PRODUCER_PROVENANCE_EDGE_NOT_RETAINED`.

### C3 result — **APPROVED**

Target:

- P3 / R2 / Minimum Utility Criterion 4

Evidence used:

- traversal: `TC01_support`, `TC02_no_correspondence`
- correspondence: `CR01_support_record`, `CR02_no_relation_record`
- lineage support boundary evidence: `CR06_duplicate_dependency`

Observed bounded result:

- strongest supported classification: **ASSOCIATION ONLY**
- contextual/provenance and state differences have bounded observed association/co-variation;
- existing evidence does not establish attributable participation;
- no context-evidence/candidate/state participation operation presently exists;
- qualification/causation is not inferred.

Contradiction/capability boundary:

- contradiction: none
- named capability boundary: `NO_ATTRIBUTABLE_CONTEXT_EVIDENCE_CANDIDATE_STATE_PARTICIPATION_OPERATION_IN_CURRENT_REALIZATION`.

The named R2 realization-capability boundary is preserved.

### Overall Model 0 challenge disposition — **APPROVED**

- **APPROVED — RETAIN WITH BOUNDED REVISION**

Reason:

- C1 supports the R3 use at the challenged resolution.
- C3 preserves the R2 association-versus-participation boundary and exposes the named R2 capability gap.
- C2 rejected a specific R1 mechanical grounding but did not reject the R1 relation family.
- Runtime-path reconciliation identified the actual candidate producer without requiring R4 or another relation family.
- Therefore the smallest response is a bounded R1 grounding revision, not rejection of Model 0.

Approved disposition meaning:

- Model 0 is **not** rejected.
- R3 remains supported at the challenged resolution.
- R2 remains association-only under current realization, with the named attributable-participation gap.
- R1 as a relation family remains viable.
- The original `structural_key` / `card_id` mechanical grounding for R1 is rejected for the challenged M1–M3 S2M candidate path.
- The actual challenged candidate-production path is the seed-endpoint → endpoint-association lookup → candidate-interpretation path.
- The actual producer does not retain an explicit replayable endpoint/association-record → candidate provenance edge.
- Therefore Model 0 requires a bounded R1 mechanical-grounding revision.

Frozen Model 0 was challenged as written. C2 identified a bounded mechanical-grounding error. This challenge record contains the proposed correction. Frozen Model 0 is **not** silently rewritten. A later explicit decision will determine whether the bounded revision becomes Model 0.1 or another approved revision state.

**Model 0 revision: NOT YET AUTHORIZED.**

### Requirements-change gate status (separate discussion only)

- R1 gate: **NOT OPEN**  
  Reason: the original R1 requirement candidate was based on the wrong mechanical grounding for the challenged path. The actual endpoint-association provenance gap is now identified, but the corrected R1 grounding and candidate realization requirement must first receive explicit review. No normative requirement is authorized.
- R2 gate: **OPEN FOR SEPARATE DISCUSSION**  
  Explicitly: no R2 requirement is approved; no R2 implementation is authorized; no semantic-policy change is authorized.
- potential semantic-policy gap: **NOT IDENTIFIED FROM CURRENT EVIDENCE**

No normative requirements change, semantic-policy change, architecture change, R1/R2 implementation, or Model 0.1 creation is authorized or performed by this challenge execution/reconciliation record.
