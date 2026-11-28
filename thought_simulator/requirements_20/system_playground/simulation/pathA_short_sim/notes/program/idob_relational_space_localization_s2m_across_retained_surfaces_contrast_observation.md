# IdOB Relational-Space Localization Observation (S2M Across Retained Surfaces Contrast)

**Date:** 2026-11-28  
**Status:** Executed characterization observation record (non-normative).  
**Proposal authority:** [idob_relational_space_localization_s2m_across_retained_surfaces_contrast_proposal.md](idob_relational_space_localization_s2m_across_retained_surfaces_contrast_proposal.md).  
**Design authority:** [idob_relational_space_localization_s2m_across_retained_surfaces_contrast_design.md](idob_relational_space_localization_s2m_across_retained_surfaces_contrast_design.md).

Review state: **BEING REVIEWED**

## 1) Scope

Executed only the authorized **across-retained-surfaces** unit.

- Fixed-condition contrast across retained surfaces: `S_surface_seed`, `S_surface_candidates`, `S_surface_support`.
- Deterministic M1-M5 eligibility/selection rule applied exactly as frozen.
- No redesign, no new observation surface, no read-edge change, no localization-source selection, no architecture change.
- HOLD units remained closed and untouched:
  - `idob_relational_space_localization_s2m_separate_together_contrast_*`
  - `idob_relational_space_localization_s2m_identity_retaining_organizational_change_*`

## 2) Implementation and evidence artifact

Characterization implementation:

- [idob_relational_space_localization_s2m_across_retained_surfaces_contrast_characterization.py](../../support/tools/idob_relational_space_localization_s2m_across_retained_surfaces_contrast_characterization.py)

Evidence artifact:

- `local_characterization/sessions/idob_relational_space_localization_s2m_across_retained_surfaces_contrast/runs/20261128_141004__idob_rel_space_localization_s2m_across_retained_surfaces_contrast.json`

Authority records used:

- traversal: `local_characterization/sessions/s2m_idob_traversal_exp/runs/20261125_073021__s2m_idob_traversal_exp.json`
- correspondence: `local_characterization/sessions/s2m_idob_correspondence_exp/runs/20261125_083313__s2m_idob_correspondence_exp.json`
- lineage/opposition: `local_characterization/sessions/s2m_idob_lineage_opposition_exp/runs/20261125_085112__s2m_idob_lineage_opposition_exp.json`

## 3) Deterministic eligibility list and selection result

Authoritative order: `M1, M2, M3, M4, M5`

Eligibility evaluation:

- `M1`: eligible
  - anchor: `TC02_no_correspondence` + `CR02_no_relation_record`
  - all three retained surfaces represented
  - condition/anchor integrity check: pass
- `M2`: eligible
  - anchor: `TC10_multi_candidate`
  - all three retained surfaces represented (support from traversal aggregate support fields)
  - condition/anchor integrity check: pass
- `M3`: eligible
  - anchor: `TC01_support` + `CR01_support_record`
  - all three retained surfaces represented
  - condition/anchor integrity check: pass
- `M4`: ineligible
  - anchor: `CR06_duplicate_dependency`
  - ineligible reason: `S_surface_seed` and `S_surface_candidates` not represented in authority records for this cell
- `M5`: ineligible
  - anchor: `CR08_independence_unavailable`
  - ineligible reason: `S_surface_seed` and `S_surface_candidates` not represented in authority records for this cell

Eligible list in order: `["M1", "M2", "M3"]`

Frozen deterministic selection rule application:

- earliest eligible cell selected: **M1**

Selected fixed condition and anchor:

- condition: `cue_absent_sentence_only_candidate_available`
- input: sentence `"The sky is blue."`, prior context `[]`
- anchor set: traversal `TC02_no_correspondence`; support `CR02_no_relation_record`
- explicit condition/anchor integrity check across surfaces: **pass**

## 4) Literal semantic-slice observation (selected condition only)

### S_surface_seed

- authority case: `TC02_no_correspondence`
- written relations count: `1`
- crossing fields remained null (structural packet fields present, no post-crossing values)

### S_surface_candidates

- authority case: `TC02_no_correspondence`
- candidate count: `4`
- all candidate selection states: `candidate_unselected`
- candidate identities:
  - `sky|affords|openness|mental`
  - `sky|tends_toward|higher|perspectival`
  - `blue|evokes|cold|affective`
  - `blue|denotes|color|perceptual`

### S_surface_support

- authority case: `CR02_no_relation_record`
- cue values: `[]`
- cue provenance: `[]`
- support states: `no_established_relation=4`
- support rows present for the same four candidate identities listed above

## 5) Admissible comparison record

### 5.1 Presence/absence of directly shared authorized identifiers/relations

Directly shared authorized candidate identities across `S_surface_candidates` and `S_surface_support`:

- `sky|affords|openness|mental`
- `sky|tends_toward|higher|perspectival`
- `blue|evokes|cold|affective`
- `blue|denotes|color|perceptual`

For each shared identifier:

- candidate selection state: `candidate_unselected`
- support correspondence state: `no_established_relation`

### 5.2 Surface-specific information

- seed-only: written-relation count and crossing-field packet values
- candidates-only: candidate selection-state distribution
- support-only: correspondence-state distribution and cue fields

### 5.3 Unavailable/unresolved comparison

- none required for the selected M1 anchor under this bounded record

### 5.4 No inferred equivalence

No equivalence was inferred from wording, position, role, or intuition.  
Only explicit shared authorized identities/relations were treated as shared.

## 6) Replay and execution checks

- semantic-slice replay: **pass**
  - duplicate semantic extraction fingerprints matched exactly
- execution status: `EXECUTED_PENDING_REVIEW`
- script syntax check (`py_compile`): pass

## 7) Outcome and bounded claim boundary

Outcome: **COMPLETED (not HOLD)** for the authorized unit.

Bounded claim boundary preserved:

- case-bounded to selected M1 condition and its recorded authority anchor;
- no claim of surface independence/coherence/common underlying structure;
- no claim of S2M dimensions/geometry/topology/coordinates;
- no localization source/representation claim;
- no basis or monotonic narrowing claim;
- no architecture requirement/change claim;
- no HOW-2 or Gate C claim;
- no claim about the two HOLD units beyond their unchanged HOLD closure.
