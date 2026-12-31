# Phase A A3-D1: Scientific Proposal — Multi-Category Structural Participation and Diagnostic Characterization

**Document:** notes/program/category_signal_preservation_phase_a_a3_d1_scientific_proposal.md  
**Status:** DRAFT FOR REVIEW. Design only. A3 not closed. A4 not authorized.  
**Date:** 2026-12-31  
**Scope:** Scientific motivation and questions for a controlled diagnostic comparison of M0 (existing realization) and M1 (multi-category diagnostic). M2 held to a feasibility gate. Non-normative research record.  
**Governing documents:** category_signal_preservation_phase_a_protocol.md; category_signal_preservation_phase_a_a1_evidence_ledger.md; category_signal_preservation_phase_a_a2_interpretation.md.  
**Boundaries observed:** No simulator code modified. No experiments executed. No normative requirements changed. November Category Selection HOLD preserved. A4 not authorized. No cognition-level claims.

## 1. Purpose and epistemic stance

This document is the scientific proposal (A3-D1) for Phase A progression after closed A1 and A2. It does not authorize A4 execution. It defines the questions the controlled comparison is intended to answer, the competing explanations that must remain distinguishable, and the information value of favorable, unfavorable, and inconclusive outcomes.

A1 established that the current Path A realization generates and preserves multi-category information. A2 concluded that the available evidence cannot establish independent non-top category participation across the broader Phase A scope (H3). The present instrument therefore leaves open whether independently supported multi-category information can produce useful downstream behavior beyond the existing top-category/cue mechanism, and what the results of a controlled diagnostic comparison can reveal about the category structure that should ultimately be developed.

The weighted distribution retained by the current instrument is the starting instrument, not an assumed correct representation.

## 2. Primary objective

Determine whether independently supported multi-category information can improve downstream candidate selection and admission, while identifying structural limitations that explain unsuccessful or ambiguous outcomes.

Two distinct deliverables are required of the eventual experiment:

- **Functional characterization.** Determine whether additional category evidence produces measurable, legitimate, reproducible differences in downstream behavior.
- **Structural characterization.** Identify what the results suggest about category identity, relationships, evidence representation, and downstream processing requirements.

Neither deliverable depends on obtaining a favorable result.

## 3. Experimental architecture (agreed)

| Mechanism | Role | Decision |
|-----------|------|----------|
| M0 | Existing top-category/cue admission mechanism | Include |
| M1 | Diagnostic multi-category participation mechanism | Include |
| M2 | Explicit relational category mechanism | Conditional feasibility study |

M2 is not rejected. It is not included in the executable protocol until a sufficiently precise, instrumentable representation is produced that can be distinguished from M1 under the same controls. That representation is an A3 feasibility item, not a presupposed arm of A4.

## 4. Questions the M0/M1 comparison must distinguish

Two questions are kept separate:

- **Participation.** Can independently supported non-top category evidence change downstream decisions?
- **Utility.** Do those changes improve legitimate interpretation or candidate admission?

A mechanism may demonstrate participation without providing utility. That outcome remains valuable evidence. A mechanism may also improve an outcome because of a changed admission threshold rather than because of meaningful category structure. A3 must keep those explanations distinguishable.

## 5. Competing explanations that must remain open until evidence excludes them

- Additional admissions under M1 are produced by a lowered or differently shaped threshold rather than by non-top category evidence.
- Selected-space mediation, not category probability, accounts for any observed difference.
- Candidate availability or licensed-tuple constraints mask or mimic participation.
- Cue membership (rather than probability mass) remains the operative signal under both mechanisms.
- Determinism or observability gaps prevent reliable discrimination.

## 6. Information value of outcome classes

| Observed outcome class | What it may tell us (provisional; not automatic) |
|------------------------|--------------------------------------------------|
| M1 improves legitimate admission relative to M0 | Multi-category probability may provide useful downstream information |
| M1 changes decisions but reduces legitimacy | Additional evidence is being consumed, but the admission policy may be inadequate |
| M1 produces no differences | Thresholds, candidate availability, or representation may prevent participation |
| Results are inconsistent across controlled replications | Controls, determinism, or observability may require improvement |

Each class must be tested against the competing explanations in section 5. An unfavorable or null outcome is not a failure of the experiment if it excludes some explanations and identifies the residual uncertainty.

## 7. Relationship to A3-D2 and later deliverables

This proposal is upstream of A3-D2 (controlled experimental protocol). A3-D2 must translate the questions, controls, and outcome classes defined here into exact fixture requirements, mechanism definitions, measurements, and stop conditions. M2 feasibility requirements are stated in A3-D2 as a separate gate, not as an executable arm.

## 8. Status and authorization boundary

**A3-D1 status: DRAFT FOR REVIEW.**  
No simulator Python code was modified. No experiments were executed. No normative requirements were changed. November Category Selection remains on HOLD. A4 remains unauthorized.  
This document is ready for independent Copilot review and CuriousOne23 review. Formal progression beyond A3 design occurs only after review of the complete A3 deliverable set.
