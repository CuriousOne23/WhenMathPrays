# Phase A A3-D5: A4 Execution Plan — M0/M1 Diagnostic Comparison

**Document:** notes/program/category_signal_preservation_phase_a_a3_d5_a4_execution_plan.md  
**Status:** DRAFT FOR REVIEW. Design only. A3 not closed. A4 not authorized.  
**Date:** 2026-12-31  
**Scope:** Execution plan sufficiently precise that an implementing agent could execute A4 without inventing experimental policy, once A4 is separately authorized. Non-normative research record.  
**Governing documents:** category_signal_preservation_phase_a_a3_d1_scientific_proposal.md; category_signal_preservation_phase_a_a3_d2_experimental_protocol.md; category_signal_preservation_phase_a_a3_d3_instrumentation.md; category_signal_preservation_phase_a_a3_d4_structural_characterization.md.  
**Boundaries observed:** No simulator code modified. No experiments executed. No normative requirements changed. November Category Selection HOLD preserved. A4 not authorized. No cognition-level claims.

## 1. Purpose

This document is the A4 execution plan (A3-D5). It does not authorize A4. Unresolved experimental choices are labeled OPEN: REQUIRES APPROVAL rather than silently selected.

## 2. Exact fixtures

**Installed fixtures (from closed A1 qualified baseline).**  
The four qualified baseline traces recorded in the A1 evidence ledger. These are available and must be re-executed under both M0 and M1 for the fixed-space and mechanism-mediated contrasts. Exact run identifiers are those recorded in the A1 ledger; they are not re-specified here.

**Proposed fixtures (require creation; not yet installed).**  
- Independently supported non-top category cases: fixtures in which a non-top category has non-zero probability and independent structural support distinct from the top category.  
- Negative controls: fixtures in which non-top probability is present but cue membership and licensed inventory preclude any legitimate admission under either mechanism.  
- Positive controls: fixtures in which the top category alone is sufficient for a legitimate admission under M0.  
- Boundary cases: fixtures at the margin where top-versus-second is small.  
- Cases where licensed inventory prevents admission: fixtures whose candidate inventory is empty or constrained for the relevant spaces.

**OPEN: REQUIRES APPROVAL.** The exact population of proposed fixtures, their construction method, and confirmation that they can be installed without altering the production admission mechanism are not yet specified. A4 cannot execute the proposed-fixture arms until this is approved.

## 3. M1 qualification rule

M1 is a separately identified diagnostic realization. It does not alter the production admission mechanism.

**Provisional rule (OPEN: REQUIRES APPROVAL).**  
A non-top category qualifies for consideration if its probability exceeds a pre-declared threshold T and its cue membership is consistent with the selected space (or with the space that would be selected under the fixed-space contrast). Ties are broken by category_id lexical order. Missing probability is treated as zero. The rule interacts with top_category by considering non-top categories only after the top category has been evaluated; it does not replace the top category.

**OPEN: REQUIRES APPROVAL.** No numerical value of T is justified by the closed A1/A2 evidence. A provisional calibration procedure (for example, set T to the minimum non-top probability observed in the A1 traces, or to a small fixed value such as 0.05) must be proposed, reviewed, and approved before A4. The threshold is not chosen to produce favorable results.

## 4. Independent legitimacy criteria

Legitimacy is evaluated against a standard that does not depend on M1’s qualification rule.  
Reference judgments are the legitimacy classifications already recorded for the A1 baseline traces under the existing realization, plus any pre-declared independent judgments for proposed fixtures. Ambiguous cases are recorded as ambiguous rather than forced into legitimate or unsupported.  
A candidate is classified as a legitimate admission only if it meets the independent standard. An unsupported admission is one that does not meet that standard.

**OPEN: REQUIRES APPROVAL.** The precise source of independent reference judgments for proposed fixtures is not yet defined.

## 5. Experimental comparisons

Both classes defined in D2 are required:

- Fixed-space comparisons: selected_space held constant. Direct non-top evidence effects are isolated.
- Mechanism-mediated comparisons: selected_space may change and is measured as a mediator. Effects mediated through selected-space changes are distinguished from direct effects.

## 6. Replay and validation

- Deterministic seeds and configurations are recorded with each run.
- Required repetitions: each fixture × mechanism × contrast class is executed at least twice under the same seed to confirm replay equivalence.
- Replay equivalence criteria: identical category distributions, selected space, candidate decisions, and legitimation outcomes across replications.
- Evidence integrity checks: fixture_id, source_revision, and replay_id must match the declared set.
- Failure and stop conditions: non-determinism, missing required instrumentation fields, or fixture alteration between mechanisms stops the arm and records the failure.
- Partial or invalid runs are recorded with the failure reason; they are not discarded.

## 7. Outcome evaluation

Participation and utility are recorded separately (per D2 section 6).

- Positive: measurable difference attributable to non-top evidence under controls, and improvement under independent legitimacy criteria.
- Negative: difference that reduces legitimacy.
- Null: no measurable difference.
- Inconclusive: controls or observability prevent discrimination.

Every outcome supports a diagnostic report using the template in D4 section 3.

## 8. M2 disposition

M2 is deferred (see D4 section 5). It is not an arm of this execution plan.

## 9. Status and authorization boundary

**A3-D5 status: DRAFT FOR REVIEW.**  
No simulator Python code was modified. No experiments were executed. No normative requirements were changed. November Category Selection remains on HOLD. A4 remains unauthorized.  
This document is ready for independent Copilot review and CuriousOne23 review. A4 execution requires separate authorization after review of the complete A3 package and resolution of the OPEN items above.
