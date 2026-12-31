# Phase A A3-D2: Controlled Experimental Protocol — M0/M1 Diagnostic Comparison

**Document:** notes/program/category_signal_preservation_phase_a_a3_d2_experimental_protocol.md  
**Status:** DRAFT FOR REVIEW. Design only. A3 not closed. A4 not authorized.  
**Date:** 2026-12-31  
**Scope:** Exact protocol requirements for a controlled comparison of M0 (existing realization) and M1 (multi-category diagnostic). M2 held to a feasibility gate. Non-normative research record.  
**Governing documents:** category_signal_preservation_phase_a_a3_d1_scientific_proposal.md; category_signal_preservation_phase_a_protocol.md; category_signal_preservation_phase_a_a1_evidence_ledger.md; category_signal_preservation_phase_a_a2_interpretation.md.  
**Boundaries observed:** No simulator code modified. No experiments executed. No normative requirements changed. November Category Selection HOLD preserved. A4 not authorized. No cognition-level claims.

## 1. Purpose

This document is the controlled experimental protocol (A3-D2). It translates the scientific questions of A3-D1 into fixture, control, mechanism, measurement, and outcome requirements. It does not authorize A4 execution. Diagnostic implementations must remain distinguishable from the existing realization.

## 2. Fixtures and control requirements

All comparisons use identical input fixtures drawn from the closed A1 qualified baseline set or from a pre-declared extension of that set. No fixture is altered between mechanisms.

| Control | Requirement |
|---------|-------------|
| Input | Identical input fixtures |
| Category evidence | Same underlying evidence supplied to each mechanism |
| Dominant category | Held fixed for targeted contrasts |
| Category cues | Identical membership and provenance |
| Selected space | Controlled (fixed-space) or explicitly treated as a measured mediator (mechanism-mediated) |
| Licensed relations | Identical inventory |
| Candidate inventory | Identical available candidates |
| Seed relations | Identical starting structure |
| Replay | Deterministic and reproducible |

Two contrast classes are required and must be pre-declared:

- **Fixed-space comparisons.** Selected space is held constant. These isolate effects within the same selection space.
- **Mechanism-mediated comparisons.** The diagnostic mechanism is permitted to alter selected space; the change is measured and reported as a mediator, not treated as a confound.

A change in selected_space under M1 is not automatically excluded; it is measured and classified.

## 3. Mechanism definitions (executable arms)

**M0: Existing realization.**  
Run the current Path A short-simulator admission path without modification. Record category distribution, selected space, candidate decisions, and legitimation outcomes. This is the reference.

**M1: Multi-category diagnostic.**  
A separately identified diagnostic realization. Qualifying non-top category evidence may participate in candidate consideration according to a pre-declared qualification rule. The qualification rule (threshold, margin, or other criterion) is specified before any A4 execution and is not adjusted post hoc. M1 must not alter the production admission mechanism.

M2 is not an executable arm of this protocol. See section 7.

## 4. Independent legitimacy criteria

Legitimacy and correctness criteria are defined independently of both mechanisms under test. They are not derived from M1’s own qualification rule, and existing M0 baseline legitimacy classifications are historical evidence only; they are not automatically the independent standard, particularly for candidates M0 never admitted. Candidate coverage, incorrect or unsupported admissions, ability to distinguish competing interpretations, and stability under controlled evidence changes are evaluated against the same pre-declared legitimacy standard for both M0 and M1. A mechanism cannot appear successful solely because its own rules define success. The precise source of independent reference judgments is specified in D5 and remains OPEN: REQUIRES APPROVAL.

## 5. Required measurements

**Category representation (both mechanisms).**  
Category identities, evidence weights, category rank, cue provenance, confidence, distribution entropy (calculated diagnostically), top-versus-second margin (calculated diagnostically), and any represented relationships (none expected under M0/M1).

**Downstream participation.**  
Which category fields each mechanism reads; which candidate interpretations are considered; which candidates are selected, refused, or legitimized; and which category evidence contributed to each decision. Trace completeness is required so that consumption, influence, and causal attribution remain distinguishable. Causal attribution requires a controlled intervention or contrast that isolates the mechanism (see D3).

**Practical utility.**  
Legitimate candidate coverage, incorrect or unsupported admissions, ability to distinguish competing interpretations, stability under controlled evidence changes, reproducibility, and explanatory trace completeness. All evaluated against the independent legitimacy criteria of section 4.

## 6. Participation versus utility measurements

Participation and utility are recorded separately:

- Participation is evidenced by a change in candidate decisions or selected space that is attributable to non-top category evidence under the controls of section 2.
- Utility is evidenced by an improvement (or degradation) in legitimate coverage or discrimination relative to the independent criteria of section 4.

A result may show participation without utility. That classification is retained. Fixture-specific utility is recorded separately from potentially transferable structural findings (see D4 section 6 and D5 section 8).

## 7. M2 feasibility requirements (not an executable arm)

M2 remains a conditional feasibility item. It is not included in A4 unless A3 produces:

- an explicit, pre-declared representation of the relationship(s) under investigation (data shape, not prose);
- a deterministic consumption rule that can be instrumented;
- a predicted difference from M1 that can be isolated under the same controls;
- and an independent legitimacy criterion that does not depend on the relationship rule itself.

If these conditions are not met inside A3, M2 is deferred. It is not carried as an undefined arm.

## 8. Deterministic replay expectations

Each fixture is executed under deterministic replay. Re-execution of the same fixture and mechanism must produce identical category distributions, selected space, candidate decisions, and legitimation outcomes. Replay evidence is retained with each run. Non-determinism is treated as an observability failure, not as a finding about category structure.

## 9. Outcome conditions

**Positive (provisional).** M1 produces a measurable difference from M0 in candidate decisions or selected space that is attributable to non-top category evidence under the controls of section 2, and that difference improves legitimate coverage or discrimination under the independent criteria of section 4. Competing explanations in A3-D1 section 5 are addressed.

**Negative / null.** M1 produces no difference, or produces a difference that reduces legitimacy, or produces a difference that is explained by threshold, selected-space mediation, or candidate availability rather than by non-top category evidence. Residual competing explanations are recorded.

**Inconclusive.** Controls, determinism, or observability gaps prevent reliable discrimination between the competing explanations. The specific gap is identified.

For every outcome class the protocol requires: what failed or remained unresolved; which explanations remain compatible; which explanations were excluded; what additional information would discriminate further; and what structural change (if any) the evidence justifies investigating next.

## 10. Status and authorization boundary

**A3-D2 status: DRAFT FOR REVIEW.**  
No simulator Python code was modified. No experiments were executed. No normative requirements were changed. November Category Selection remains on HOLD. A4 remains unauthorized. Diagnostic implementations must remain distinguishable from the existing realization.  
This document is ready for independent Copilot review and CuriousOne23 review. Formal progression to A3-D3–D5 or to A4 occurs only after review of the complete A3 deliverable set and satisfaction of the significance and transferability gate in D5 section 8.
