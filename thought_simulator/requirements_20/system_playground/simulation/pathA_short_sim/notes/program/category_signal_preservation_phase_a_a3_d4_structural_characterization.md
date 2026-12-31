# Phase A A3-D4: Structural Characterization Framework — M0/M1 Diagnostic Comparison

**Document:** notes/program/category_signal_preservation_phase_a_a3_d4_structural_characterization.md  
**Status:** DRAFT FOR REVIEW. Design only. A3 not closed. A4 not authorized.  
**Date:** 2026-12-31  
**Scope:** How A4 results inform understanding of category structure. Non-normative research record.  
**Governing documents:** category_signal_preservation_phase_a_a3_d1_scientific_proposal.md; category_signal_preservation_phase_a_a3_d2_experimental_protocol.md; category_signal_preservation_phase_a_a3_d3_instrumentation.md.  
**Boundaries observed:** No simulator code modified. No experiments executed. No normative requirements changed. November Category Selection HOLD preserved. A4 not authorized. No cognition-level claims.

## 1. Purpose

This document defines how A4 results are interpreted with respect to category structure. It separates demonstrated findings from hypotheses and proposed design changes. An unfavorable result does not identify the correct structure; it identifies residual uncertainty and the information that would discriminate further.

## 2. Structural dimensions under examination

- Category identity and distinguishability.
- Overlap and competition between categories.
- Evidence magnitude versus cue membership.
- Candidate availability and licensed-tuple restrictions.
- Category relationships and dependencies (M2 feasibility only; not an executable arm).
- Representation limitations of the current weighted distribution.
- Downstream consumption limitations of the inspected admission path.

## 3. Outcome-class interpretation template

For every outcome class the following must be recorded:

- What was observed (instrumented fields and decision differences).
- Which explanations remain possible.
- Which explanations were excluded by the controls and contrasts.
- What additional evidence would distinguish the remaining explanations.
- What category-structure requirement, if any, the result suggests (hypothesis only; not a demonstrated finding).
- Whether the observed utility is fixture-specific or potentially transferable (see section 6).

## 4. Outcome classes

**Positive (provisional).**  
M1 produces a decision or selected-space difference attributable to non-top category evidence under D2 controls, and that difference improves legitimate coverage or discrimination under independent legitimacy criteria.  
Remaining explanations must still be addressed (threshold shape, mediation). Suggested requirement is recorded as a hypothesis only. Fixture-specific versus transferable status is recorded separately.

**Negative.**  
M1 produces a decision difference that reduces legitimacy relative to the independent criteria.  
Possible residual: admission policy inadequate for the additional evidence; representation insufficient. Excluded: pure non-participation if consumption is instrumented. Suggested requirement is a hypothesis about policy or representation, not a finding.

**Null.**  
M1 produces no measurable difference from M0 under the controls.  
Possible residual: thresholds, candidate availability, or representation prevent participation; cue membership remains the operative signal. Excluded: unmeasured selected-space mediation if both contrast classes were run. Suggested requirement is a hypothesis about what must change for participation to become observable.

**Inconclusive.**  
Controls, determinism, or observability gaps prevent discrimination.  
The specific gap is identified. No structural requirement is suggested until the gap is closed.

## 5. M2 feasibility assessment (bounded)

M2 may enter a future executable protocol only if A3 establishes all of the following:

- An explicit data representation (not prose).
- A deterministic consumption rule that can be instrumented under D3.
- A controlled predicted difference from M1 that can be isolated under D2 controls.
- Independent legitimacy criteria that do not depend on the relationship rule.

**Disposition (this document):** These conditions are not met by the current closed A1/A2 evidence or by the M0/M1 design. No explicit relationship representation has been defined that can be distinguished from M1 under the same controls without inventing unsupported structure. M2 is therefore deferred. It is not included in the core A4 execution plan.

## 6. Significance and transferability separation

Fixture-specific utility is recorded separately from any potentially transferable structural finding. A result that improves legitimate admission only on the fixtures used to define the M1 rule, and that does not appear under held-out category configurations or under comparison with a simpler diagnostic alternative, is classified as fixture-specific. It is not treated as evidence of a transferable category-structure requirement.

The minimum information-value criterion in D5 section 8 must be satisfied before A4 is authorized. If a result cannot exclude at least one competing explanation from D1 section 5, or cannot identify a specific structural limitation of the present instrument that is not an artifact of the M1 rule, the experiment has not met the significance gate.

## 7. Status and authorization boundary

**A3-D4 status: DRAFT FOR REVIEW.**  
No simulator Python code was modified. No experiments were executed. No normative requirements were changed. November Category Selection remains on HOLD. A4 remains unauthorized.  
This document is ready for independent Copilot review and CuriousOne23 review.
