# ROR Implementation and Experimental Plan

**Status:** PLAN — FOR REVIEW ONLY  
**Date:** 2026-12-31  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Baseline:** Relational Objective Resolution Architecture Proposal (`docs/relational_objective_resolution_architecture_proposal.md`) — accepted as design baseline (six gates PASS at architectural level)  
**Scope:** Standalone relational model. No Path A changes.  
**Authorization:** This plan does not authorize implementation, characterization runs, Stage 4 work, or Path A integration. A separate authorization decision is required before any code or experimental execution.  
**Boundaries:** A3 remains paused. A4 remains unauthorized. First Flight CLOSED. Phase 2 Stages 2–3 COMPLETE.

## 1. Purpose

Define the smallest coherent path from the approved ROR design baseline to a first experimental demonstration that the proposed machinery can be implemented and observed to satisfy the success criteria in the architecture proposal.

The plan separates:
- What must be built.
- How it will be validated.
- What remains unauthorized until a later decision.

## 2. Implementation Scope (not yet authorized)

The following extensions to the existing `RelationalEngine` would be required. All remain design descriptions only.

### 2.1 Generic machinery additions
- Conditional dependency with antecedent-eligibility check (`antecedent_not_supported` refusal).
- Temporal qualification (before / after / during).
- Objective record and satisfaction predicate.
- Four-valued evidence-state calculation and derived gap classification.
- Objective-status mapping (both state blocks satisfaction).
- Hypothetical branch with explicit acceptance for promotion (provenance preserved; prepared store immutable).

### 2.2 Offline / online boundary
- Prepared store remains read-only.
- Online engine retrieves only via declared indexes (participant, relation type, temporal scope, dependency).
- Retrieval completeness reported as `complete_under_selection` or `incomplete_under_selection`.
- `UNSUPPORTED_WITHIN_DECLARED_COMPLETE_SCOPE` permitted only when coverage of the objective’s predeclared eligible population is complete and reasoning completeness holds.

### 2.3 Causal reuse
- Derived relational objects retain content_id and provenance across objectives.
- Withdrawal of support for an object established under Objective 1 must be observable as a change in Objective 2’s evaluation.

No domain-specific rules (books, cars, meetings, etc.) may appear in the engine.

## 3. Experimental Design (not yet authorized)

Two structurally different scenarios, executed against the same machinery.

### Scenario A – Resource availability
Prepared knowledge: containment, location, scheduled event, transport condition.  
Conversation sequence:
1. Locate item.
2. Evaluate availability against explicit conditions.
3. Introduce hypothetical transport failure.
4. Identify missing-evidence or unsatisfied-condition gap.
5. Report a justified candidate remedy.

### Scenario B – Task completion under constraint
Prepared knowledge: prerequisite relations, resource assignments, deadline.  
Conversation sequence:
1. Determine whether task can be completed.
2. Introduce hypothetical resource withdrawal.
3. Identify unsatisfied prerequisite.
4. Report a justified candidate remedy that would restore the supported state.

### Success criteria (observable in trace)
- At least one derived record produced by generic machinery and cited in an objective evaluation.
- Explicit four-valued evidence states and derived gaps.
- Hypothetical branch with explicit acceptance or documented refusal; base state unchanged.
- Causal reuse: withdrawal of an object from Objective 1 changes Objective 2’s evaluation; identity and provenance remain inspectable.
- Separate reporting of retrieval completeness (under selection and relative to objective population) and reasoning completeness.
- Justified candidate remedy (no minimality claim unless completeness within declared scope is demonstrated).
- No scenario-specific rules in the engine.

### Failure classifications
- Implementation failure (incorrect derivation, silent store mutation, missing provenance, promotion without acceptance).
- Representational limitation.
- Incomplete search misreported as unsupported.
- Scenario-specific rule detected.
- Reuse that is only citational, not causal.

## 4. Measurement and Evidence

- Deterministic traces for both scenarios.
- Explicit recording of evidence states, gap classifications, retrieval completeness, and reasoning completeness.
- Comparison against an assertion-only baseline for at least one objective that requires derivation.
- No performance claims beyond functional correctness on the declared scenarios.

## 5. What This Plan Does Not Authorize

- Any modification to `src/relational_model/`.
- Any new experiment runner or characterization script.
- Stage 4 optimization.
- Path A integration.
- Claims of generality, cognitive validity, or minimality without demonstrated completeness.

## 6. Next Step

Independent review of this plan by CuriousOne23, Copilot, and Grok.  
If accepted, a separate authorization decision is required before any implementation or experimental execution begins.

No code changes occur until that decision.
