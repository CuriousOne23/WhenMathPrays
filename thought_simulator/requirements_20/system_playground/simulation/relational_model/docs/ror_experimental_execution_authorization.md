# ROR Experimental Execution Authorization

**Status:** AUTHORIZED AND EXECUTED — CuriousOne23 and Copilot approved on 2026-12-31  
**Date:** 2026-12-31  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Baseline:** Stage B bounded implementation, commit `0946303e7862b71f115f3dce56f945d9fb3ffc61`  
**Architecture:** `docs/relational_objective_resolution_architecture_proposal.md` (accepted)  
**Specification:** `docs/ror_implementation_specification.md` (accepted; Fixture A and Fixture B contracts)  
**Plan:** `docs/ror_implementation_and_experimental_plan.md`  
**Scope:** Standalone relational model. No Path A changes.  
**Authorization:** Authorized and executed. Evidence: `experiments/ror/results/ror_first_execution_evidence.md`.  
**Boundaries:** Stage 4 optimization not authorized. Path A integration not authorized. A3 paused. A4 unauthorized.

## 1. Purpose

Request authorization to execute the two approved ROR scenarios against the completed Stage B machinery.

Stage B established reported functional correctness of the reusable machinery. This experiment is intended to establish whether that machinery can carry a useful objective through changing relational conditions.

No architectural redesign is proposed.

## 2. What authorization would cover

If approved, the authorized work is limited to:

1. Preparing the two fixtures as prepared knowledge and prepared conditional rules. No fixture-specific rule may enter the engine.
2. Publishing each fixture into the immutable prepared store and indexing it with a declared population.
3. Running the conversational sequence for each scenario on the ROR engine.
4. Running the same sequence on an assertion-only baseline that cannot apply the prepared conditional rules.
5. Recording the traces and the comparison.

Authorization would not cover Stage 4 optimization, Path A integration, A3, A4, or any claim beyond the recorded outcomes of these two scenarios.

## 3. Scenarios

Both scenarios use the contracts already accepted in `docs/ror_implementation_specification.md`.

### Scenario A — Resource availability under changing conditions

Prepared knowledge and rules are those of Fixture A.

Sequence:

1. Locate the item from the prepared containment and location records.
2. Evaluate availability against the declared objective `available(book, meeting)`.
3. Open a hypothetical that withdraws only the transport record.
4. Re-evaluate. Presence in the vehicle must remain supported. Timely arrival and availability must become neither. The objective must become blocked.
5. Report a justified candidate remedy that restores the transport condition, with the four required evidence elements and no minimality claim.

### Scenario B — Task completion under constraints

Prepared knowledge and rules are those of Fixture B.

Sequence:

1. Determine whether the task is completable from the prepared prerequisite, assignment, and temporal records.
2. Open a hypothetical that withdraws only the assignment. The objective must become blocked. Absence of the derivation is not negation.
3. Add an explicit contradicting record for the assignment. Because assignment is an explicit required condition, the objective must become unsatisfied.
4. Report a justified candidate remedy that restores the assignment, with the four required evidence elements and no minimality claim.
5. Demonstrate causal reuse: a relational object established while checking the prerequisite is later used in the completeness evaluation; withdrawing its support changes the outcome.

## 4. Protocol

### 4.1 Arms

| Arm | What it may do |
|-----|----------------|
| ROR | Retrieve from the prepared store, apply the prepared conditional rules, evaluate the objective, open and discard hypotheticals, propose a remedy. |
| Assertion-only baseline | Retrieve and evaluate only records that were asserted. It may not apply conditional rules and may not derive new relational objects. |

Both arms receive the same prepared records. Only the ROR arm receives the prepared rules.

### 4.2 What must be recorded

For each scenario and each arm:

- Objective status at each step: satisfied, unsatisfied, blocked, or refused.
- Derived records, their support ids, bindings, and provenance. The baseline should produce none.
- Evidence-state transitions for each required condition.
- Retrieval events: index, criteria, declared population, records retrieved, completeness under selection, coverage evidence, whether the objective population is covered, and any scope claim.
- Hypothetical open, withdrawal or contradiction, re-evaluation, and discard or refusal. The prepared store must be unchanged afterward.
- Causal reuse: identity and provenance of the reused object, and the change in the later objective after withdrawal.
- Remedy record: condition, dependency, assumptions, whether the objective would be satisfied, and the explicit statement that minimality is not claimed.

Traces must be deterministic for the same initial records and the same operation sequence.

### 4.3 Comparison

The comparison is whether the ROR arm produces a justified derivation that the assertion-only arm cannot produce, and whether that derivation changes the objective outcome under the declared changes.

A correct assertion-only refusal is not a failure of the baseline. It is the contrast the experiment is meant to show.

## 5. Success and failure

### Success, for this experiment only

- Scenario A: initial objective satisfied by a justified derivation; transport withdrawal leaves presence supported and blocks the objective; remedy identifies the transport condition and the four evidence elements.
- Scenario B: initial objective satisfied; withdrawal-only blocks; explicit contradiction of the required assignment unsatisfies; remedy identifies the assignment and the four evidence elements; causal reuse is observable.
- Both scenarios use the same engine. No scenario-specific rule appears in the engine.
- The assertion-only baseline does not produce the derived conclusions.
- Retrieval completeness is reported separately from reasoning completeness. A complete-scope claim appears only with derived coverage evidence.
- The prepared store is unchanged by online operations.

### Failure classifications

- Implementation failure: incorrect derivation, silent store mutation, missing provenance, promotion without acceptance, or withdrawal treated as contradiction.
- Representational limitation: the declared contract cannot be expressed with the authorized machinery.
- Incomplete search misreported as unsupported.
- Scenario-specific rule detected in the engine.
- Reuse that is only citational, not causal.
- Remedy that lacks one of the four evidence elements, or that claims minimality.

## 6. Known limitations that remain in force

- Temporal reasoning is form-checked (`before`, `after`, `during`) plus matching evidence-record equality. It is not a general interval comparison. The fixtures must supply the temporal condition explicitly.
- Remedy generation reports a supplied candidate. It does not search alternatives and does not claim minimality.
- These limitations are accepted for this experiment. They are not grounds for expanding the machinery before the authorization decision.

## 7. What this document does not do

- It does not authorize experimental execution.
- It does not authorize Stage 4, Path A integration, A3, or A4.
- It does not claim that the machinery works on these scenarios. That claim requires the authorized runs and their traces.
- It does not replace independent verification of the Stage B artifacts.

## 8. Decision requested

CuriousOne23 is asked to decide whether to authorize the first ROR experimental execution under the bounds in Section 2.

Until that decision, experimental execution remains unauthorized.
