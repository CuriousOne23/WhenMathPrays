# ROR Implementation Specification

**Status:** SPECIFICATION — REVISED FOR REVIEW  
**Date:** 2026-12-31  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Baseline:** `docs/ror_implementation_and_experimental_plan.md` (bounded implementation authorized; experimental execution not authorized)  
**Architecture:** `docs/relational_objective_resolution_architecture_proposal.md` (six gates PASS)  
**Scope:** Standalone relational model. No Path A changes.  
**Authorization:** Bounded implementation of the machinery and fixtures described here is authorized. Experimental execution is not authorized.  
**Boundaries:** A3 remains paused. A4 remains unauthorized. First Flight CLOSED. Phase 2 Stages 2–3 COMPLETE.  
**Revision note:** Incorporates prior corrections plus explicit event binding in the final availability rule for Fixture A.

## 1. Purpose

Specify the component interfaces and the two experimental fixture contracts required to implement the minimum reusable ROR machinery under the existing authorization.

This document does not authorize experimental runs.

## 2. Component Interfaces

### 2.1 Relational records and evidence states (`objects.py` extension)

Existing semantics are preserved and extended, not replaced:

- `content_id`: identity of relational content (unchanged from First Flight / Phase 2).
- `record_id`: identity of an individual assertion or derivation record (unchanged).
- Record-level support status remains on the individual record: supported or unsupported. This is distinct from evidence polarity.
- A record may provide positive evidence or contradictory evidence. Withdrawal sets a record to unsupported; it does not automatically create a contradictory record.
- Content-level evidence state is derived from the set of applicable records for a content_id and is one of: supported, explicitly contradicted, both, neither.

The four-valued content-level evidence model must not replace or collapse the existing record-level support semantics (supported / unsupported). First Flight and Phase 2 foundations remain intact. Withdrawal is not treated as automatic contradiction.

Evidence-state calculation is pure: given the set of supporting and contradicting records for a content_id, return exactly one of the four states. No domain vocabulary.

### 2.2 Generic inference and constraint evaluation (`engine.py` extension)

- `apply_conditional(rule, working_layer) → Optional[DerivedRecord] | Refusal`  
  Rule form: `(R | C) → D`.  
  Returns a derived record only if C is in the supported evidence state in the working layer; otherwise returns `antecedent_not_supported`.  
  All variables in the conclusion must be bound by the premises or by an explicitly declared context record.
- `apply_temporal(record, interval) → TemporalRecord`  
  Forms: before, after, during.
- `evaluate_objective(objective, working_layer) → ObjectiveStatus`  
  Status: satisfied | unsatisfied | blocked.  
  Both-state required conditions block satisfaction. Neither-state required conditions produce blocked if no stronger blocking state exists.  
  If a required condition is explicitly contradicted, the objective is unsatisfied. Absence of a derivation is not treated as negation.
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

These are executable specifications. They are not yet executed. All licensing rules are supplied as prepared knowledge, not hard-coded. Every rule variable is bound by its premises or by an explicitly declared context. Transitive derivations preserve all supporting records in the trace.

### Fixture A – Resource availability

**Initial records (prepared store):**
- containment(book, bag) — supported
- containment(bag, car) — supported
- location(car, home) — supported
- event(meeting, office, 15:00) — supported
- transport(car, home, office, before 15:00) — supported
- access(office, authorized) — supported

**Generic conditional rules (prepared knowledge, not engine code):**
- `(containment(X, Y) | containment(Y, Z)) → containment(X, Z)`  
  Registered transitivity. Both supporting records are preserved in the trace.
- `(containment(X, Y) | location(Y, L)) → location(X, L)`
- `(containment(item, vehicle)) → present_in(item, vehicle)`  
  Presence within the vehicle is established independently of transport. The car is treated as a vehicle, not assumed to be a location.
- `(present_in(item, vehicle) | transport(vehicle, origin, destination, before T) | event(event_id, destination, required_time)) → location(item, destination) @ before required_time`  
  The transport arrival time is explicitly compared against the event’s required time. Transport determines whether the item reaches the destination in time; it does not determine initial presence.
- `(location(item, destination) @ before required_time | access(destination, authorized) | event(event_id, destination, required_time)) → available(item, event_id)`  
  Binding: event_id, destination, and required_time are bound by the event premise in this rule; item and destination are bound by the location premise. The event binding is not inherited from a prior derivation; it is established here.

These rules ensure a valid derivation chain: containment(book, bag) + containment(bag, car) derives containment(book, car) via registered transitivity (both records preserved); present_in(book, car) is derived from that containment alone; transport then establishes timely arrival at the office; the availability rule binds the event explicitly and connects the derived arrival to the event’s location and time. Presence does not depend on successful transport. No book-specific inference logic is in the engine. No unbound variables.

**Objective:** available(book, meeting)

**Required conditions:** the derived available condition is in the supported evidence state.

**Expected derivations:**
- containment(book, car) via the transitive containment rule (both supporting records preserved).
- location(book, home) via the containment/location rule.
- present_in(book, car) via the presence rule (independent of transport).
- location(book, office) @ before 15:00 via the arrival rule (transport time compared to event time).
- available(book, meeting) via the availability rule (event_id bound by the event premise in this rule).

**Expected evidence transitions:**
- Initial: available supported; objective satisfied.
- After hypothetical transport failure (withdrawal of the transport record only): present_in remains supported; the timely-arrival condition becomes neither; available becomes neither; objective becomes blocked.

**Expected trace events:**
- Retrievals with index, criteria, population, completeness, and coverage evidence.
- Application of the prepared conditional rules with antecedent-eligibility checks, variable bindings, and preservation of both transitive supporting records.
- Hypothetical branch open, re-evaluation, explicit acceptance or refusal.
- Objective status at each step.

**Expected outcome:** Objective blocked under the hypothetical transport failure (presence remains; timely arrival fails); justified candidate remedy that restores the transport condition (with the four required evidence elements).

### Fixture B – Task completion under constraint

**Initial records (prepared store):**
- prerequisite(task, resource_X) — supported
- assigned(resource_X, agent) — supported
- deadline(task, 17:00) — supported
- completable_before(task, 17:00) — supported   (explicit temporal evidence)

**Generic conditional rules (prepared knowledge):**
- `(prerequisite(T, R) | assigned(R, A)) → ready(T)`
- `(ready(T) | completable_before(T, deadline)) → completable(T)`

**Contradiction propagation rule (prepared knowledge, not engine code):**
- If a required condition of an objective is explicitly contradicted, the objective is unsatisfied.  
  Absence of a derivation is not treated as negation.

**Objective:** completable(task)

**Required conditions (explicit set):**
- assigned(resource_X, agent) supported
- ready(task) supported
- completable_before(task, 17:00) supported

The assignment condition is included explicitly in the required-condition set. This makes the withdrawal-versus-contradiction distinction deterministic.

The existence of a deadline record does not establish that the task can be completed before it. The temporal condition is supplied by the explicit completable_before record.

**Expected derivations:**
- ready(task) via the first conditional rule when both antecedents are supported.
- completable(task) via the second conditional rule when the temporal condition is supported.

**Expected evidence transitions:**
- Initial: assigned, ready, and completable_before supported; objective satisfied.
- After hypothetical withdrawal of the assignment record only (no contradicting record added): assigned becomes neither; ready becomes neither; objective becomes blocked.
- After addition of a contradicting record for the assignment: assigned becomes explicitly contradicted; because assigned is an explicit required condition of the objective, the objective becomes unsatisfied.

**Expected trace events:**
- Same retrieval and hypothetical recording requirements as Fixture A.
- Causal reuse demonstration: a relational object established while checking prerequisites is later used in the completeness evaluation; withdrawing its support changes the outcome from satisfied to blocked.
- Contradiction propagation recorded when an explicit required condition is contradicted.

**Expected outcome:** Objective blocked after withdrawal-only; objective unsatisfied after explicit contradiction of the assignment (a required condition); justified candidate remedy that restores the assignment (with the four required evidence elements). Absence of a derivation is not treated as negation.

Both fixtures must be executable by the identical component interfaces. No fixture-specific code is permitted in the engine. Withdrawal of support is not treated as automatic contradiction. Variable bindings are fully grounded in each rule’s premises. Contradiction propagates to objective status only through explicitly required conditions. Transitive containment is explicitly derived and both supporting records are preserved. Vehicle presence is established independently of transport. Event binding is established in the availability rule itself.

## 4. Verification Requirements (under implementation authorization)

- Unit tests for evidence-state calculation (preserving record-level supported/unsupported distinction), conditional eligibility with variable binding, objective-status mapping (both blocks, neither blocks, explicit contradiction of required condition yields unsatisfied), transitive derivation with preserved supporting records, and branch isolation.
- Trace inspection confirming retrieval boundaries, coverage evidence, variable bindings, and preservation of transitive supporting records are recorded.
- No experimental execution of the full fixtures until a separate authorization decision.

## 5. What This Specification Does Not Authorize

- Experimental execution of Fixture A or Fixture B.
- Stage 4 optimization.
- Path A integration.
- Any claim beyond the functional correctness of the authorized machinery on the specified fixtures.
- Replacement of existing content_id / record_id or record-level support semantics.
- Treating withdrawal as automatic contradiction.
- Inferring temporal satisfaction solely from the existence of a deadline record.
- Treating absence of a derivation as negation.
- Treating a container as a location without an explicit presence relation.
- Making vehicle presence dependent on successful transport.
- Relying on inherited bindings across independent derivations.

## 6. Next Step

Review of this revised specification by CuriousOne23, Copilot, and Grok.  
If accepted, implementation of the component interfaces and fixture contracts may proceed under the existing bounded authorization.  
Experimental execution still requires a separate decision.
