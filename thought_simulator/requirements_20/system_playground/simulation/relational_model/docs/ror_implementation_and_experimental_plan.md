# ROR Implementation and Experimental Plan

**Status:** PLAN — BOUNDED IMPLEMENTATION AUTHORIZED (experimental execution not authorized)  
**Date:** 2026-12-31  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Baseline:** Relational Objective Resolution Architecture Proposal (`docs/relational_objective_resolution_architecture_proposal.md`) — accepted as design baseline (six gates PASS at architectural level)  
**Scope:** Standalone relational model. No Path A changes.  
**Authorization:** Bounded implementation of the minimum reusable ROR machinery is authorized. Experimental execution is not authorized. Stage 4 optimization, Path A integration, A3, and A4 remain unauthorized.  
**Boundaries:** A3 remains paused. A4 remains unauthorized. First Flight CLOSED. Phase 2 Stages 2–3 COMPLETE.  
**Revision note:** Incorporates the four refinements from the implementation-plan review. Bounded implementation authorized by CuriousOne23 on 2026-12-31.

## 1. Purpose

Define the smallest coherent path from the approved ROR design baseline to a first experimental demonstration that the proposed machinery can be implemented and observed to satisfy the success criteria in the architecture proposal.

The plan separates:
- What must be built.
- How it will be validated.
- What remains unauthorized until a later decision.

## 2. Implementation Scope (bounded implementation authorized)

The following extensions to the existing `RelationalEngine` are authorized for implementation. Experimental execution remains unauthorized.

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

### 2.4 Component responsibilities (refinement 1)

| Responsibility | Component |
|----------------|-----------|
| Relational records, content identity, four-valued evidence states | `objects.py` (extended) |
| Generic inference (conditional dependency, temporal qualification), constraint evaluation, objective-status calculation | `engine.py` (extended) |
| Prepared-store indexing and bounded retrieval | Offline builder + retrieval interface (new, design only) |
| Conversational working state, isolated branches, provenance | `engine.py` working-layer (extended) |
| Objective evaluation and complete trace generation | `engine.py` (extended) |

No domain-specific rules (books, cars, meetings, etc.) may appear in any component.

## 3. Experimental Design (experimental execution not authorized)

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

### Exact experimental fixtures (refinement 2)

Before any execution, each scenario must be specified as an executable contract containing:
- Initial relational records (content, support status, provenance).
- Objective representation (required conditions, success predicate).
- Expected derivations (including any conditional or temporal steps).
- Expected evidence-state transitions.
- Expected trace events (including retrieval and hypothetical events).
- Expected objective outcomes.

These fixtures are not yet written. They are required before experimental execution is authorized.

### Observable retrieval boundaries (refinement 3)

Every retrieval step in the trace must record:
- Index queried.
- Selection criteria used.
- Declared eligible population for the objective.
- Records retrieved.
- Retrieval completeness status (`complete_under_selection` or `incomplete_under_selection`).
- Whether the retrieval covers the objective’s declared eligible population.

### Evidence required for proposed remedies (refinement 4)

A candidate remedy must identify:
- The condition it would establish or restore.
- The relational dependency justifying its contribution.
- The assumptions required.
- Whether the objective would become satisfied under those assumptions.

A remedy that omits any of these elements is incomplete.

### Success criteria (observable in trace)
- At least one derived record produced by generic machinery and cited in an objective evaluation.
- Explicit four-valued evidence states and derived gaps.
- Hypothetical branch with explicit acceptance or documented refusal; base state unchanged.
- Causal reuse: withdrawal of an object from Objective 1 changes Objective 2’s evaluation; identity and provenance remain inspectable.
- Separate reporting of retrieval completeness (under selection and relative to objective population) and reasoning completeness.
- Justified candidate remedy meeting the four evidence requirements above (no minimality claim unless completeness within declared scope is demonstrated).
- No scenario-specific rules in the engine.

### Failure classifications
- Implementation failure (incorrect derivation, silent store mutation, missing provenance, promotion without acceptance).
- Representational limitation.
- Incomplete search misreported as unsupported.
- Scenario-specific rule detected.
- Reuse that is only citational, not causal.
- Remedy that lacks the required evidence elements.

## 4. Measurement and Evidence

- Deterministic traces for both scenarios.
- Explicit recording of evidence states, gap classifications, retrieval completeness (including index, criteria, population, and retrieved records), and reasoning completeness.
- Comparison against an assertion-only baseline for at least one objective that requires derivation.
- No performance claims beyond functional correctness on the declared scenarios.

## 5. What This Plan Does Not Authorize

- Experimental execution.
- Stage 4 optimization.
- Path A integration.
- Claims of generality, cognitive validity, or minimality without demonstrated completeness.

## 6. Next Step

Bounded implementation of the minimum reusable ROR machinery is authorized.  
The next concrete step is to prepare the implementation specification (component interfaces and fixture contracts) under this authorization.  
Experimental execution remains unauthorized until a separate decision.

No experimental runs occur until that decision.
