# Phase A A3-D3: Instrumentation Specification — M0/M1 Diagnostic Comparison

**Document:** notes/program/category_signal_preservation_phase_a_a3_d3_instrumentation.md  
**Status:** DRAFT FOR REVIEW. Design only. A3 not closed. A4 not authorized.  
**Date:** 2026-12-31  
**Scope:** Exact evidence A4 must collect to distinguish retention, consumption, influence, and causal attribution. Non-normative research record.  
**Governing documents:** category_signal_preservation_phase_a_a3_d1_scientific_proposal.md; category_signal_preservation_phase_a_a3_d2_experimental_protocol.md.  
**Boundaries observed:** No simulator code modified. No experiments executed. No normative requirements changed. November Category Selection HOLD preserved. A4 not authorized. No cognition-level claims.

## 1. Purpose

This document defines the instrumentation required for A4. It specifies concrete data fields, types, and stage boundaries so that retained information, consumed information, behavioral influence, and causal attribution remain distinguishable. Logging a field does not establish that the field influenced a decision.

## 2. Evidence levels (mandatory distinction)

| Level | Definition | How instrumentation must support it |
|-------|------------|-------------------------------------|
| Retained | Field is present in TP or recorded output | Record presence and value |
| Consumed | Field is read by the admission logic of the mechanism under test | Record the exact fields read for each decision |
| Influential | Reading the field changes a candidate decision or selected space relative to a controlled contrast | Record the decision difference and the controlled contrast |
| Causal attribution | The difference is isolated by a controlled intervention or contrast that holds alternative explanations fixed, and residual alternative explanations are recorded | Record the isolating contrast, the residual after that contrast, and the alternative explanations that remain compatible |

Recording a residual after applying the controls listed in D2 is necessary but not sufficient for causal attribution. Causal attribution requires a pre-declared controlled intervention or contrast that isolates the relevant mechanism (non-top category evidence) while holding the listed alternatives fixed, together with an explicit record of any alternative explanation that the contrast does not exclude.

## 3. Required fields (both mechanisms)

**Category representation**
- category_id (string)
- evidence_weight / probability (float)
- rank (integer)
- cue_provenance (string or structured provenance record)
- confidence (float, if available)
- distribution_entropy (float, calculated diagnostically)
- top_versus_second_margin (float, calculated diagnostically)

**Mechanism and configuration**
- mechanism_id (M0 or M1)
- mechanism_config (qualification rule identifier and parameters for M1; null for M0)
- fixture_id
- source_revision (commit or artifact identifier)
- replay_id / seed

**Downstream participation (per decision)**
- fields_read (list of category fields actually accessed)
- candidate_proposals (list with structural provenance)
- selected_space (resolved space identifier)
- decision (selected / refused / legitimized)
- category_evidence_contributed (list of category_ids whose values were used in the decision rule)
- independent_legitimacy_assessment (classification against the independent criteria of D2/D5)
- isolating_contrast_id (identifier of the controlled intervention or contrast used for causal attribution, if any)
- residual_alternative_explanations (list of explanations still compatible after the isolating contrast)

**Per-decision evidence provenance**
- For each decision: the exact values of the fields that were read, the rule that was applied, and the contrast (fixed-space or mechanism-mediated) under which the decision was produced.

## 4. Distinguishing direct category participation from selected-space mediation

Instrumentation must support both contrast classes defined in D2:

- Fixed-space: selected_space is recorded as held constant. Any decision difference is attributable only to fields other than selected_space.
- Mechanism-mediated: selected_space is recorded as a measured mediator. The instrumentation must record both the space change and the subsequent decision so that the mediation path can be separated from direct field consumption.

A change in selected_space is not treated as evidence of direct non-top category participation unless the fixed-space contrast also shows a decision difference under the same controls.

## 5. Stage boundaries

Instrumentation records values at:
- Category-result production (distribution present).
- Admission-logic entry (fields available to the mechanism).
- Decision production (fields actually read and rule applied).
- Outcome recording (decision, selected space, legitimacy classification).

## 6. Status and authorization boundary

**A3-D3 status: DRAFT FOR REVIEW.**  
No simulator Python code was modified. No experiments were executed. No normative requirements were changed. November Category Selection remains on HOLD. A4 remains unauthorized.  
This document is ready for independent Copilot review and CuriousOne23 review.
