# Relational Objective Resolution Architecture Proposal

**Status:** DESIGN PROPOSAL — REVISED FOR REVIEW  
**Date:** 2026-12-31  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Predecessor:** Objective-Directed Relational Utility design note (`docs/objective_directed_relational_utility_design.md`)  
**Scope:** Standalone relational model. No Path A changes.  
**Authorization:** Candidate engineering target only. No implementation, no characterization runs, no Stage 4 work, no Path A integration.  
**Boundaries:** A3 remains paused. A4 remains unauthorized. First Flight CLOSED. Phase 2 Stages 2–3 COMPLETE.  
**Revision note:** Incorporates separation of generic primitives from domain knowledge, four-valued evidence semantics, hypothetical promotion safeguards, and a causal reuse test.

## 1. Purpose

Establish the smallest coherent architecture capable of performing Relational Objective Resolution (ROR): a reusable mechanism that can establish relational knowledge, represent and evaluate objectives, classify conditions according to explicit evidence states, reevaluate under hypothetical change, identify missing or unsatisfied conditions, and reuse previously established relational objects across successive objectives in a causally consequential way.

The proposal is judged against six design-review gates. Passing the gates means the proposal is coherent and implementable in principle. It does not mean the machine works.

## 2. Six Design-Review Gates

| Gate | Requirement |
|------|-------------|
| 1 | Reusable, domain-independent relational primitives (generic machinery only) |
| 2 | Explicit objective, condition, and gap representations grounded in four-valued evidence states |
| 3 | Isolated hypothetical reasoning with preserved original knowledge and safeguarded promotion |
| 4 | Offline-prepared knowledge and bounded online retrieval |
| 5 | Two structurally different scenarios using the same machinery |
| 6 | Persistent relational identity and causally consequential reuse across conversational objectives |

## 3. Generic Machinery versus Domain Knowledge (Gate 1)

**Generic machinery** (registered in the engine; domain-independent):

- **Conditional dependency**  
  If relation R holds under condition C, then content D is supported.  
  Form: `(R | C) → D`

- **Temporal qualification**  
  Relation R holds before / after / during interval T.  
  Form: `R @ T`

- **Objective satisfaction**  
  Objective O is satisfied when its required set of conditions are all in the supported evidence state.  
  Form: `satisfied(O) ⇔ all(required conditions supported)`

- **Constraint evaluation**  
  Determine, for a given objective and working layer, the evidence state of each required condition and the resulting objective status.

**Domain knowledge** (lives only in the prepared store; never in the engine):

Accessibility, availability, resource assignment, containment, location, prerequisite, transport, and any other application-specific relationships. These appear solely as content in the published relational store and are retrieved, never hard-coded as reasoning rules.

No primitive may mention books, cars, meetings, or other demonstration entities.

## 4. Four-Valued Evidence States and Derived Gaps (Gate 2)

Every condition is classified into exactly one of four evidence states:

- **Supported**: at least one supporting record exists and no contradicting record exists.
- **Explicitly contradicted**: at least one contradicting record exists and no supporting record exists.
- **Both supported and contradicted**: both supporting and contradicting records exist.
- **Neither established nor contradicted**: no supporting and no contradicting records exist.

Absence of evidence is not evidence of absence. The fourth state remains distinct.

**Gap classifications** are derived from these states; they are not interchangeable truth values:

- **Missing evidence**: required condition is in the neither state.
- **Unsatisfied condition**: required condition is in the explicitly contradicted state.
- **Contradictory evidence**: required condition is in the both state.

Objective status (`open`, `satisfied`, `unsatisfied`, `blocked`) is computed from the evidence states of its required conditions. All classifications must be readable from the working-layer trace alone.

**Note for design review:** A condition in the both state must not silently count as satisfied. Explicit rule required: contradictory evidence blocks satisfaction unless a resolution mechanism (not yet defined) is applied.

## 5. Hypothetical Change, Isolation, and Safeguarded Promotion (Gate 3)

- A hypothetical change is introduced as a temporary assertion or withdrawal inside a named working-layer branch.
- The original prepared knowledge and the base conversational state remain unmodified and immutable.
- Re-evaluation runs only against the branch.
- **Promotion rule**: a branch may be promoted only by an explicit acceptance step that records the branch’s assumptions. Promoted conclusions retain hypothetical provenance and do not become ordinary supported knowledge until that acceptance is recorded. Without explicit acceptance, conclusions remain confined to the branch.
- Discarding a branch leaves the base state unchanged.
- No operation may require the online engine to rebuild or scan the prepared store.

## 6. Offline / Online Interface (Gate 4)

- **Offline Builder** constructs, validates, and indexes relational structures (including domain knowledge) and publishes the store. The store is read-only during conversation.
- **Online Conversational Engine** retrieves a bounded working set (by participant, relation type, temporal scope, or dependency) and applies only the generic machinery listed in §3.
- Conversation-specific assertions, derivations, support changes, and hypothetical branches live exclusively in an isolated working layer.
- The engine reports retrieval completeness and reasoning completeness separately. It never reconstructs the global relational space.

**Note for design review:** The mechanism by which the online engine selects the bounded working set without scanning the prepared store, and the exact reporting of incomplete retrieval, remain to be specified in the formal review.

## 7. Two Structurally Different Scenarios (Gate 5)

**Scenario A – Resource availability**  
Initial knowledge (prepared store): containment and location relations, a scheduled event, a transport condition.  
Conversation: locate item → evaluate availability against explicit conditions → hypothetical transport failure → identify missing-evidence or unsatisfied-condition gap → report a justified candidate remedy.

**Scenario B – Task completion under constraint**  
Initial knowledge (prepared store): prerequisite relations, resource assignments, a deadline.  
Conversation: determine whether task can be completed → hypothetical resource withdrawal → identify unsatisfied prerequisite → report a justified candidate remedy that would restore the supported state.

Both scenarios must be executable by the identical generic machinery and the same objective / evidence / gap representations. No scenario-specific rules are permitted.

## 8. Persistent Relational Identity and Causal Reuse (Gate 6)

A relational object established while pursuing Objective 1 remains available, with its original content_id and provenance, for Objective 2.

**Causal test required**:
- Objective 1 establishes a derived relational object.
- Objective 2 uses that object as a necessary supporting condition.
- Withdrawing or removing support for that object changes Objective 2’s evaluation.
- The original object’s identity and provenance remain inspectable after the change.

Mere repeated citation of the same content_id is insufficient.

## 9. Minimum Observable Success Criteria

A successful first-flight trace of ROR must contain:

- At least one derived record produced by generic machinery and cited in an objective evaluation.
- Explicit four-valued evidence states and the derived gap classifications for at least one missing-evidence gap and one unsatisfied-condition gap.
- A hypothetical branch that re-evaluates an objective while the base state remains unchanged, followed by an explicit acceptance (or documented refusal) that preserves hypothetical provenance.
- Causal reuse: a derived object from Objective 1 whose withdrawal changes Objective 2’s evaluation, with identity and provenance still inspectable.
- Separate reporting of retrieval completeness and reasoning completeness.
- A justified candidate remedy (not a minimality claim unless completeness within a declared scope is also demonstrated).
- No scenario-specific rules visible in the engine.

Failure classifications:

- Implementation failure (incorrect derivation, silent store mutation, missing provenance, promotion without acceptance).
- Representational limitation (required distinction inexpressible under the four-valued states or generic machinery).
- Incomplete search misreported as unsupported.
- Scenario-specific rule detected.
- Reuse that is only citational, not causal.

## 10. What This Proposal Does Not Authorize

- Implementation of any primitive, representation, or engine change.
- Characterization runs.
- Stage 4 optimization.
- Path A integration.
- Minimality claims without demonstrated completeness.
- Learned scoring or new composition-property discovery beyond the generic machinery in §3.

## 11. Next Step

Independent review of this revised proposal by CuriousOne23, Copilot, and Grok against the six gates.  
Remaining items for formal design review (not objections):
- Precise rule for how the both state affects objective satisfaction.
- Distinction between a supported conditional rule and evidence that its antecedent holds.
- Exact bounded-retrieval selection mechanism and incomplete-retrieval reporting.

If the gates are judged satisfied after these refinements, a subsequent authorization decision may be made. No code changes occur until that decision.
