# Phase A A2 Interpretation: Category Signal Preservation and Downstream Participation

**Document:** notes/program/category_signal_preservation_phase_a_a2_interpretation.md  
**Status:** DRAFT FOR REVIEW. Not closed. A2 interpretation record only.  
**Date:** 2026-12-31  
**Scope:** Interpretation of closed A1 evidence against H1/H2/H3. Non-normative research record.  
**Governing documents:** category_signal_preservation_phase_a_protocol.md; category_signal_preservation_phase_a_a1_evidence_ledger.md (particularly sections 10–11 and the formal closeout language).  
**Boundaries observed:** No simulator code modified. No new experiments executed. No normative requirements changed. November Category Selection HOLD preserved. A3/A4 not authorized. No cognition-level claims.

## 1. Purpose and epistemic stance

This record evaluates the closed A1 evidence against the protocol’s H1/H2/H3 definitions. It does not re-open A1 inspection, authorize new runs, or treat code-path existence as operational participation. Distinctions kept explicit throughout:

- Generation of multi-category evidence.
- Preservation in TP and recorded output.
- Downstream consumption (fields actually read by admission logic).
- Influence on admission decisions.
- Causal attribution (effect not explained by top_category, cue membership, selected space, or other listed controls).

A diagnostic variant that changes admission using non-top probability demonstrates only what a modified realization can do. It does not demonstrate that the existing instrument already uses that evidence. This boundary is mandatory.

## 2. Evidence base (closed A1)

Authoritative source: category_signal_preservation_phase_a_a1_evidence_ledger.md, sections 3–6 and 10.

- Four qualified baseline traces show multi-category distributions generated and retained (non-top probabilities present and non-zero in three runs; uniform in the no-cue run). Entropy and top-versus-second margin were unavailable.
- Field-by-field stage trace and supplementary code verification (section 10) establish that the inspected S2M admission path (`s2m/loop.py` lines 20–100, `s2m/legitimate.py`, `s2m/write.py`, and IdOB delegation in `idob/experimental_meaning.py`) reads `category_cue` and `top_category` for major-membership selection and does not directly read non-top probability values from `category_weighted_distribution`. Zero textual matches for the distribution field in the inspected loop.py.
- Contracts and historical baseline record local admission adequacy only; they do not claim broader independent non-top participation.
- Competing explanations recorded in the ledger (intentional retention for observability, cue membership rather than probability, top-mediated effects, licensed-tuple constraints, possible uninspected consumers) remain open.

No new artifacts were generated for this interpretation.

## 3. Assessment against H1, H2, and H3

**H1: Independent non-top category participation.**  
Not established. The protocol requires independently supported non-top signal, survival into the admission decision, an observed effect, and that the effect cannot be explained by top category alone (plus controls). A1 shows generation and preservation. It does not show direct consumption of non-top probabilities in the inspected admission path, nor an isolated admission effect. The four traces do not isolate such an effect. Status: unresolved / not observed in the selected evidence.

**H2: Singular reduction within a sufficiently controlled scope.**  
Not established across the broader Phase A scope. The inspected S2M admission path implements a reduction to top_category / cue-derived space. That is local implementation-boundary evidence. It is not yet sufficient controlled observation excluding independent non-top effects across the complete implementation or across a top-held-constant contrast set. Status: local code-level reduction observed; broader singular-reduction claim not established.

**H3: Insufficient evidence to discriminate H1 from H2.**  
Supported as the current broader evidence classification. The existing records lack controlled comparisons that hold top category, cue membership, selected space, licensed tuples, and seed relations fixed. Consequently, they cannot discriminate H1 from H2 at the broader Phase A level. Missing controlled contrasts, absent margin/entropy, and the possibility of uninspected consumers leave the discrimination unresolved. H3 is a legitimate research outcome under the protocol; it does not establish either H1 or H2.

This assessment challenges any reading that would treat the local top/cue reduction as already sufficient for H2 at Phase A scale, or that would treat preserved distributions as already demonstrating H1. Both overreach the closed A1 evidence.

## 4. Competing explanations still viable

All explanations listed in A1 section 7 and section 10 remain compatible with the observed behavior:

1. Deliberate top/cue reduction with distribution retained for observability or future use.
2. Cue-set membership (rather than probability mass) as the operative signal.
3. Softmax mass present but never crossing an admission threshold once top is selected.
4. Licensed-tuple and candidate-inventory constraints masking or mimicking participation.
5. Possible uninspected later consumer (not ruled out by the inspected path).
6. Indirect top-mediated effects from upstream distribution differences (not independent non-top participation).

Any future contrast must hold top category, cue membership/provenance, active/selected space, licensed tuples, seed relations, and candidate availability fixed before attributing an admission change to non-top probability.

## 5. Limitations and residual uncertainties

- Scope is the inspected S2M admission path plus the four qualified traces. Additional historical runs or uninspected consumers could alter the picture; A1 explicitly does not claim their absence.
- Entropy and top-versus-second margin were not available in the traces; their absence is a measurement gap, not evidence of uniformity or difference.
- Replay determinism was not independently re-executed in A1.
- The diagnostic-variant boundary is preserved: any later experiment that adds non-top admission logic characterizes a modified realization only.
- No cognition-level claim is made or licensed.

## 6. Explicit H1/H2/H3 outcome (draft)

- H1: Not established.
- H2: Not established across the broader Phase A scope (local inspected-path reduction is recorded but insufficient for the broader claim).
- H3: Supported as the current broader evidence classification.

Bounded finding retained from A1: multi-category information is generated and preserved; independent consumption of non-top probabilities has not been demonstrated in the inspected S2M admission path; the four qualified traces do not isolate an independent non-top admission effect.

## 7. Status and next boundary

**A2 status: DRAFT FOR REVIEW.** Not closed.  
No simulator Python code was modified. No new experiments were executed. No normative requirements were changed. November Category Selection remains on HOLD. A3/A4 remain unauthorized.  
This document is ready for independent Copilot review and CuriousOne23 review. Formal closeout of A2 occurs only after that review. The index is updated to register this draft.

## 8. Questions for reviewers

- Does the H3 classification correctly reflect the closed A1 evidence under the protocol’s strengthened H1 criterion?
- Is the local-versus-broader distinction on H2 stated with sufficient precision?
- Are any competing explanations or controls missing that would change the discrimination?
- Does the existing-versus-diagnostic boundary remain sufficiently explicit for any later A3 proposal?

## 9. Formal A2 closeout (2026-12-31)

**Disposition: CLOSED - H3, INSUFFICIENT DISCRIMINATION AT BROADER PHASE A SCOPE.** This supersedes earlier DRAFT FOR REVIEW status statements without changing historical evidence. Copilot independently reviewed the corrected Section 3 and approved its control-comparison wording. H1 is not established; H2 is not established across broader Phase A. The inspected S2M path has a bounded top/cue reduction finding, while the four traces do not isolate independent non-top influence. H3 is an evidence-limited interpretation, not proof of either H1 or H2. No experiment, code, or normative change occurred. A3/A4 and diagnostic variants remain unauthorized; November HOLD remains unchanged.
