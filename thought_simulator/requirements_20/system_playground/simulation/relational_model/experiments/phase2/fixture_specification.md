# Phase 2 Fixture Specification

**Status:** DRAFT FOR REVIEW — NOT AUTHORIZED FOR EXECUTION  
**Date:** 2026-12-31  
**Governing document:** `docs/phase2_boundary_characterization_proposal.md`  
**Baseline:** Unmodified first-flight implementation (Revision 5 contract)  
**Boundaries:** No engine changes. No new relation types. No registry modifications. A3 paused. A4 unauthorized.

## 1. Purpose

Define the exact deterministic fixtures, expected outcomes, and classification rules for the Phase 2 boundary characterization before any execution occurs.

Expected results are stated independently of observed results. Observations will be recorded later against this specification.

## 2. Common Rules

- All fixtures use only the existing registered properties (`contained_within` transitive, `connected_to` symmetric, others non-composable).
- No new relation types are introduced.
- Participant names are arbitrary strings; held-out cases use names not present in the first-flight demonstrations.
- Temporal scope is `current`, modality is `asserted`, polarity is `positive` unless a fixture explicitly varies one of them.
- Each fixture is self-contained and begins with an empty engine.
- Expected outcomes list the records that should be derived, the refusals that should occur (with reason), and the final support status of relevant records.
- Every outcome is pre-classified as expected refusal, implementation failure (if the engine violates the contract), representational limitation, or resource failure (if a declared bound is exceeded).

## 3. Fixture Set

### F1 — Long dependency chains
Initial characterization points: depth 2, 5, 10, 20.

**Construction:** Assert a linear chain of `contained_within` relations of the stated depth, then compose successively so that the first participant is derived as contained within the last.

**Expected:**
- One derived record per composition step.
- Final content identity links the first and last participant.
- All intermediate derived records remain supported until an explicit withdrawal.
- Trace contains one derivation event per step with correct `support_ids`.

**Classification:** Correct completion is expected behavior. Failure to derive the final content or incorrect support propagation is an implementation failure. Depths beyond 20 require a separately documented extension.

### F2 — Branching and convergence
**Purpose:** Examine how the engine handles branching (one premise supporting multiple dependents) and convergence (multiple independent paths producing the same content identity).

**F2a (branching):** One premise supporting two independent derivations.  
**F2b (convergence):** Two complete, independent derivation paths that produce records with the same content identity.  

**F2b construction:**  
Path 1: assert A contained_within B and B contained_within C; compose to derive A contained_within C.  
Path 2: assert A contained_within D and D contained_within C; compose to derive a second record with the identical content identity A contained_within C, supported by the second pair.  

**Expected:**  
- F2a: both derivations succeed; withdrawing the shared premise marks both dependents unsupported.  
- F2b: both derivation records are created with the same content identity but distinct support_ids. The fixture records that convergence occurred (two records, one content identity). Support-persistence behavior under selective withdrawal is examined in F3, not here.

### F3 — Content-level support persistence under selective withdrawal
**Purpose:** Examine whether content-level support remains when one of two independent derivations is withdrawn while the other remains.

**Construction:** Create two complete, independent derivation paths that produce records with identical content identity (same construction as F2b). Then withdraw all supports of the first path only.

**Expected:** Both records are created. After withdrawal of the first path’s supports, the second record remains supported and content-level support remains true. Withdrawing the second path’s supports as well marks the content unsupported. History of the withdrawn path is preserved.

This fixture is distinct from F2b: F2b establishes that convergence produces multiple records of the same content; F3 tests the persistence of content-level support when one supporting derivation is removed.

### F4 — Circular and near-circular structures
**F4a:** Mutual support cycle (two records each listing the other in `support_ids`) presented for further composition.  
**F4b:** Near-cycle (A depends on B, B depends on C, C does not depend on A).

**Expected:** F4a produces refusal with reason `circular_support`. F4b is allowed (acyclic).

### F5 — Conflicting or unsupported premises
Attempt composition using a record whose `record_support_status` is already `unsupported`, or using a relation type with no registered property.

**Expected:** Refusal with reason `unsupported_premise` or `missing_property`. These are expected refusals, not experimental failures.

### F6 — Repeated objective evaluations under changing support
Derive a content, evaluate an objective (supported true, citing the derived record), withdraw a supporting premise, re-evaluate the same objective.

**Expected:** First evaluation reports supported true and cites the record. Second evaluation reports supported false and still cites the same record. History is preserved.

### F7 — Held-out participant and relation configurations
Repeat a transitive composition and a symmetric composition using participant names and a chain topology not present in the first-flight cases, while using only registered properties.

**Expected:** Same composition behavior as the corresponding first-flight cases. Success supports generalization of the registered mechanism; failure is an implementation defect relative to the contract.

### F8 — Utility fixture (minimum utility requirement)
**Assertions only:**  
- book contained_within table  
- table contained_within kitchen  

**Objective:** Determine whether book is contained within kitchen.

**Assertion-only baseline:** The objective cannot be satisfied from the asserted records alone (no record has content identity book|kitchen|contained_within|…).

**With composition:** The derived record supplies the missing content. The objective cites that derived record and reports supported true.

**Expected:** The difference is attributable to the derived record. The evidence record must identify the derived record ID and show that the assertion-only baseline lacks it.

**Interpretation boundary:** This fixture establishes the benefit of relational derivation over direct assertion lookup for the stated objective. It does not establish general objective-directed reasoning, multi-step planning, or utility beyond the narrow assertion-only baseline.

This fixture satisfies the minimum utility requirement of the Phase 2 proposal within the stated boundary.

## 4. Expected vs Observed

The tables above state expected outcomes. Observed outcomes, traces, timings, and classifications will be recorded in the evidence record after an authorized run. Discrepancies will be classified according to the measurement and classification procedure.

## 5. Authorization

This specification defines fixtures only. No characterization run is authorized by its creation. Engine modifications remain unauthorized. A3 remains paused. A4 remains unauthorized.
