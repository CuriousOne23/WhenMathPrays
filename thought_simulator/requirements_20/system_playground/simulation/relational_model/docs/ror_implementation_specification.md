# ROR Implementation Specification

**Status:** SPECIFICATION — FOR REVIEW  
**Date:** 2026-12-31  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Baseline:** `docs/ror_implementation_and_experimental_plan.md` (bounded implementation authorized; experimental execution not authorized)  
**Architecture:** `docs/relational_objective_resolution_architecture_proposal.md` (six gates PASS)  
**Scope:** Standalone relational model. No Path A changes.  
**Authorization:** Bounded implementation of the machinery and fixtures described here is authorized. Experimental execution is not authorized.  
**Boundaries:** A3 remains paused. A4 remains unauthorized. First Flight CLOSED. Phase 2 Stages 2–3 COMPLETE.

## 1. Purpose

Specify the component interfaces and the two experimental fixture contracts required to implement the minimum reusable ROR machinery under the existing authorization.

This document does not authorize experimental runs.

## 2. Component Interfaces

### 2.1 Relational records and evidence states (`objects.py` extension)

- `RelationalRecord`: content_id, content, support_status (supported | contradicted | both | neither), provenance, timestamp.
- Evidence-state calculation is pure: given the set of supporting and contradicting records for a content_id, return exactly one of the four states.
- No domain vocabulary.

### 2.2 Generic inference and constraint evaluation (`engine.py` extension)

- `apply_conditional(rule, working_layer) → Optional[DerivedRecord] | Refusal`  
  Rule form: `(R | C) → D`.  
  Returns a derived record only if C is in the supported state in the working layer; otherwise returns `antecedent_not_supported`.
- `apply_temporal(record, interval) → TemporalRecord`  
  Forms: before, after, during.
- `evaluate_objective(objective, working_layer) → ObjectiveStatus`  
  Status: satisfied | unsatisfied | blocked.  
  Both-state required conditions block satisfaction. Neither-state required conditions produce blocked if no stronger blocking state exists.
- All operations leave the prepared store immutable.

### 2.3 Bounded retrieval interface

- `retrieve(index, selection_criteria, objective_eligible_population) → RetrievalResult`  
  Result contains: records, completeness_under_selection, covers_objective_population, index_name, criteria.
- `UNSUPPORTED_WITHIN_DECLARED_COMPLETE_SCOPE` may be emitted only when covers_objective_population is true and reasoning completeness holds.

### 2.4 Conversational working state and hypothetical branches

- Working layer is isolated from the prepared store.
- `open_branch(name, assumptions) → Branch`
- `promote(branch, acceptance_record) → None`  
  Requires explicit acceptance; preserves hypothetical provenance on promoted records.
- Discarding a branch leaves the base working layer unchanged.

### 2.5 Objective evaluation and trace generation

- Every retrieval, derivation, evidence-state change, hypothetical open/promote/discard, and objective evaluation is recorded in the trace with the fields required by the plan (index, criteria, population, retrieved records, completeness status, etc.).
- Trace is deterministic given the same initial records and sequence of operations.

No component may contain scenario-specific rules.

## 3. Experimental Fixture Contracts

These are executable specifications. They are not yet executed.

### Fixture A – Resource availability

**Initial records (prepared store):**
- containment(book, bag) — supported
- containment(bag, car) — supported
- location(car, home) — supported
- event(meeting, office, 15:00) — supported
- transport(car, home, office, before 15:00) — supported

**Objective:** available(book, meeting)

**Required conditions:** book is at office before 15:00, or an equivalent derived condition under the generic machinery.

**Expected derivations:**
- Derived location of book via transitive containment (if registered) or via conditional rules supplied in the prepared store.
- Evaluation of availability against the transport condition.

**Expected evidence transitions:**
- Initial: missing-evidence or unsatisfied for availability.
- After hypothetical transport failure: unsatisfied or blocked.

**Expected trace events:**
- Retrievals with index, criteria, population, completeness.
- Hypothetical branch open, re-evaluation, explicit acceptance or refusal.
- Objective status at each step.

**Expected outcome:** Objective unsatisfied under the hypothetical; justified candidate remedy that restores the transport condition (with the four required evidence elements).

### Fixture B – Task completion under constraint

**Initial records (prepared store):**
- prerequisite(task, resource_X) — supported
- assigned(resource_X, agent) — supported
- deadline(task, 17:00) — supported

**Objective:** completable(task)

**Required conditions:** all prerequisites supported and no deadline violation.

**Expected derivations:**
- Conditional derivation of task readiness from prerequisite and assignment.

**Expected evidence transitions:**
- Initial: supported (or blocked if a condition is neither).
- After hypothetical withdrawal of assignment: unsatisfied.

**Expected trace events:**
- Same retrieval and hypothetical recording requirements as Fixture A.
- Causal reuse demonstration: a relational object established while checking prerequisites is later used in the completeness evaluation; withdrawing it changes the outcome.

**Expected outcome:** Objective unsatisfied after withdrawal; justified candidate remedy that restores the assignment (with the four required evidence elements).

Both fixtures must be executable by the identical component interfaces. No fixture-specific code is permitted in the engine.

## 4. Verification Requirements (under implementation authorization)

- Unit tests for evidence-state calculation, conditional eligibility, objective-status mapping, and branch isolation.
- Trace inspection confirming retrieval boundaries are recorded.
- No experimental execution of the full fixtures until a separate authorization decision.

## 5. What This Specification Does Not Authorize

- Experimental execution of Fixture A or Fixture B.
- Stage 4 optimization.
- Path A integration.
- Any claim beyond the functional correctness of the authorized machinery on the specified fixtures.

## 6. Next Step

Review of this specification by CuriousOne23, Copilot, and Grok.  
If accepted, implementation of the component interfaces and fixture contracts may proceed under the existing bounded authorization.  
Experimental execution still requires a separate decision.
