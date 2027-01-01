# ROR Implementation Specification

**Status:** SPECIFICATION — REVISED FOR REVIEW  
**Date:** 2026-12-31  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Baseline:** `docs/ror_implementation_and_experimental_plan.md` (bounded implementation authorized; experimental execution not authorized)  
**Architecture:** `docs/relational_objective_resolution_architecture_proposal.md` (six gates PASS)  
**Scope:** Standalone relational model. No Path A changes.  
**Authorization:** Bounded implementation of the machinery and fixtures described here is authorized. Experimental execution is not authorized.  
**Boundaries:** A3 remains paused. A4 remains unauthorized. First Flight CLOSED. Phase 2 Stages 2–3 COMPLETE.  
**Revision note:** Incorporates required corrections for Fixture A relational justification, Fixture B withdrawal-vs-contradiction distinction, preservation of existing content_id / record_id and record-level support semantics, and retrieval evidence for population coverage.

## 1. Purpose

Specify the component interfaces and the two experimental fixture contracts required to implement the minimum reusable ROR machinery under the existing authorization.

This document does not authorize experimental runs.

## 2. Component Interfaces

### 2.1 Relational records and evidence states (`objects.py` extension)

Existing semantics are preserved and extended, not replaced:

- `content_id`: identity of relational content (unchanged from First Flight / Phase 2).
- `record_id`: identity of an individual assertion or derivation record (unchanged).
- Record-level support status remains on the individual record (supported or contradicted at the record level).
- Content-level evidence state is derived from the set of applicable records for a content_id and is one of: supported, explicitly contradicted, both, neither.

The four-valued content-level evidence model must not replace or collapse the existing record-level support semantics. First Flight and Phase 2 foundations remain intact.

Evidence-state calculation is pure: given the set of supporting and contradicting records for a content_id, return exactly one of the four states. No domain vocabulary.

### 2.2 Generic inference and constraint evaluation (`engine.py` extension)

- `apply_conditional(rule, working_layer) → Optional[DerivedRecord] | Refusal`  
  Rule form: `(R | C) → D`.  
  Returns a derived record only if C is in the supported evidence state in the working layer; otherwise returns `antecedent_not_supported`.
- `apply_temporal(record, interval) → TemporalRecord`  
  Forms: before, after, during.
- `evaluate_objective(objective, working_layer) → ObjectiveStatus`  
  Status: satisfied | unsatisfied | blocked.  
  Both-state required conditions block satisfaction. Neither-state required conditions produce blocked if no stronger blocking state exists.
- All operations leave the prepared store immutable.

### 2.3 Bounded retrieval interface

- `retrieve(index, selection_criteria, objective_eligible_population) → RetrievalResult`  
  Result contains: records, completeness_under_selection, covers_objective_population, index_name, criteria, population_identity, index_coverage_evidence.
- `covers_objective_population` must be justified by the returned evidence (declared population identity and index coverage evidence), not accepted as an unverified assertion.
- `UNSUPPORTED_WITHIN_DECLARED_COMPLETE_SCOPE` may be emitted only when covers_objective_population is true (with supporting evidence) and reasoning completeness holds.

### 2.4 Conversational working state and hypothetical branches

- Working layer is isolated from the prepared store.
- `open_branch(name, assumptions) → Branch`
- `promote(branch, acceptance_record) → None`  
  Requires explicit acceptance; preserves hypothetical provenance on promoted records.
- Discarding a branch leaves the base working layer unchanged.

### 2.5 Objective evaluation and trace generation

- Every retrieval, derivation, evidence-state change, hypothetical open/promote/discard, and objective evaluation is recorded in the trace with the fields required by the plan (index, criteria, population, retrieved records, completeness status, coverage evidence, etc.).
- Trace is deterministic given the same initial records and sequence of operations.

No component may contain scenario-specific rules.

## 3. Experimental Fixture Contracts

These are executable specifications. They are not yet executed. All licensing rules are supplied as prepared knowledge, not hard-coded.

### Fixture A – Resource availability

**Initial records (prepared store):**
- containment(book, bag) — supported
- containment(bag, car) — supported
- location(car, home) — supported
- event(meeting, office, 15:00) — supported
- transport(car, home, office, before 15:00) — supported

**Generic conditional rules (prepared knowledge, not engine code):**
- `(containment(X, Y) | location(Y, L)) → location(X, L)`  (with temporal qualification if the location is time-bounded)
- `(location(book, office) | before(meeting_time)) → available(book, meeting)`

These rules license the expected derivations. Containment alone does not establish location or availability.

**Objective:** available(book, meeting)

**Required conditions:** the derived available condition is in the supported evidence state.

**Expected derivations:**
- location(book, home) via the first conditional rule (antecedent supported).
- available(book, meeting) via the second conditional rule only if the temporal condition holds.

**Expected evidence transitions:**
- Initial: supported for available (or blocked if a required antecedent is neither).
- After hypothetical transport failure (withdrawal of the transport record): the temporal condition becomes neither; available becomes neither; objective becomes blocked.

**Expected trace events:**
- Retrievals with index, criteria, population, completeness, and coverage evidence.
- Application of the prepared conditional rules with antecedent-eligibility checks.
- Hypothetical branch open, re-evaluation, explicit acceptance or refusal.
- Objective status at each step.

**Expected outcome:** Objective blocked under the hypothetical transport failure; justified candidate remedy that restores the transport condition (with the four required evidence elements).

### Fixture B – Task completion under constraint

**Initial records (prepared store):**
- prerequisite(task, resource_X) — supported
- assigned(resource_X, agent) — supported
- deadline(task, 17:00) — supported

**Generic conditional rules (prepared knowledge):**
- `(prerequisite(T, R) | assigned(R, A)) → ready(T)`

**Objective:** completable(task)

**Required conditions:** ready(task) supported and deadline not violated.

**Expected derivations:**
- ready(task) via the conditional rule when both antecedents are supported.

**Expected evidence transitions:**
- Initial: ready(task) supported; objective satisfied (or blocked if any required condition is neither).
- After hypothetical withdrawal of the assignment record only (no contradicting record added): assigned becomes neither; ready becomes neither; objective becomes blocked.
- Separate explicit-contradiction case (if tested): addition of a contradicting record for the assignment produces explicitly contradicted; objective becomes unsatisfied.

**Expected trace events:**
- Same retrieval and hypothetical recording requirements as Fixture A.
- Causal reuse demonstration: a relational object established while checking prerequisites is later used in the completeness evaluation; withdrawing its support changes the outcome from satisfied to blocked.

**Expected outcome:** Objective blocked after withdrawal-only; justified candidate remedy that restores the assignment (with the four required evidence elements). The specification distinguishes this from an explicit-contradiction case that would produce unsatisfied.

Both fixtures must be executable by the identical component interfaces. No fixture-specific code is permitted in the engine. Withdrawal of support is not treated as automatic contradiction.

## 4. Verification Requirements (under implementation authorization)

- Unit tests for evidence-state calculation (preserving record-level support), conditional eligibility, objective-status mapping (both blocks, neither blocks), and branch isolation.
- Trace inspection confirming retrieval boundaries and coverage evidence are recorded.
- No experimental execution of the full fixtures until a separate authorization decision.

## 5. What This Specification Does Not Authorize

- Experimental execution of Fixture A or Fixture B.
- Stage 4 optimization.
- Path A integration.
- Any claim beyond the functional correctness of the authorized machinery on the specified fixtures.
- Replacement of existing content_id / record_id or record-level support semantics.

## 6. Next Step

Review of this revised specification by CuriousOne23, Copilot, and Grok.  
If accepted, implementation of the component interfaces and fixture contracts may proceed under the existing bounded authorization.  
Experimental execution still requires a separate decision.
