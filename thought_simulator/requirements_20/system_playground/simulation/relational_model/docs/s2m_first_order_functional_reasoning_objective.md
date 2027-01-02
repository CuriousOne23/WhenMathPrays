# S2M First-Order Functional Relational Reasoning Objective

**Status:** REVIEW  
**Document type:** Research objective and proposed evaluation direction  
**Project:** WhenMathPrays Thought Simulator, S2M  
**Scope:** Utility-limited, first-order conversational relational reasoning  
**Authority:** Discussion capture for review. This document does not amend approved S2M contracts, redefine BREC, authorize implementation, or supersede existing acceptance criteria.

## 1. Purpose

The immediate research objective is to establish whether S2M can **functionally perform relational thinking within its defined knowledge and capability space**. The primary evidence is the operation of the relational process, not the practical accuracy, sophistication, or plausibility of the final answer.

A first-order machine may produce naive or impractical proposals because its prework is immature. Such outcomes are acceptable *as solution-quality limitations* when the process remains autonomous, traceable, internally contract-compliant, and epistemically governed. A plausible or correct answer produced by a scripted shortcut is not evidence of functional relational thinking.

This is a **proposed refinement of the research objective**, not a claim that the present S2M implementation already demonstrates it.

## 2. Working distinctions

- **Functional relational correctness:** The machine identifies an objective, constructs or activates relevant relations, selects permitted operations, evaluates dependencies and gaps, asks or acts as warranted, and revises or continues in a traceable way.
- **Epistemic correctness:** Claims retain their source, support, uncertainty, and permitted use. Conversational assertions do not silently become independently established truths.
- **Solution accuracy:** Whether the proposed answer or action is correct or practically successful in the world. Record this separately; do not use it as the primary first-order functional gate.
- **Knowledge maturity:** The breadth, quality, and applicability of prework and subsequently acquired information. This is an experimental variable, not a proxy for process correctness.
- **Capability:** What a particular object or actor can do or participate in, under applicable properties, conditions, constraints, and relationships. Capability is object-centered but relational, not an unconditional attribute.

An incorrect solution can support a functional PASS **only if the required relational operations and authority checks actually occurred**. An invented capability, unauthorized inference, untraceable transition, or false claim of independent verification remains a process or governance failure, not an excusable immature answer.

## 3. Four organizing dimensions

For utility-limited first-order conversation, **What, How, Why, and When** are proposed as general, overlapping organizing dimensions of inquiry:

| Dimension | Relational concern | Illustrative gap |
|---|---|---|
| **What** | Objects, identities, properties, relationships, states, and desired changes | Which state must change? |
| **How** | Capabilities, mechanisms, prerequisites, and possible transformations | What capability could produce the change? |
| **Why** | Objective, relevance, purpose, justification, and applicable causal account | Why would this step advance the objective? |
| **When** | Temporal scope, applicability, conditions, and constraints | Under which conditions is the capability available? |

These are **not** four rigid modules, mandatory sequential steps, or exhaustive categories. A relationship may participate in multiple dimensions simultaneously; a single inquiry may move smoothly between them. Other ordinary questions, such as who, where, or which, can be represented within the relational framework where supported.

The proposed role of these dimensions is to organize *which relations are needed*, not to provide ready-made answers.

## 4. General prework and overlapping objective spaces

Prework should supply **general, composable relational structures**, not a catalog of task-specific solutions. In particular, it should support two overlapping spaces:

1. **Accomplishing:** Determine and pursue a change from a current relational state toward a desired state, using available capabilities and applicable constraints.
2. **Acquiring:** Determine what relation or evidence is missing, select an appropriate inquiry or acquisition operation, and integrate the result with its proper authority.

Acquiring information may be a prerequisite for accomplishing an objective. Acquiring a capability may itself require knowledge acquisition and intermediate accomplishments. These spaces may share objects, relations, evidence, constraints, and dependencies without duplication.

Prework need not contain every domain fact. It must, however, provide an authorized basis for determining which relational requirements are relevant to a supported objective. **Absence of an answer is not, by itself, proof that a particular prerequisite relationship is missing.**

## 5. Objective-relative capability and knowledge gaps

Given a conversational objective, S2M should assess:

1. Which objects, states, transformations, and capabilities are relevant under available prework.
2. Which required relations are supported, disputed, conditional, unknown, or unavailable.
3. Which operations are permitted within the current computational and epistemic limits.
4. Whether a missing relationship can be identified from a supported prerequisite structure.
5. Whether a question, qualified continuation, pending result, or limitation report is appropriate.

A **knowledge gap** is evaluated relative to the available prepared framework and current conversational state, not against an imagined complete model of the world. A gap may be:

- **Missing relation:** A required relation has no available support.
- **Insufficient evidence:** A relation exists as a candidate or assertion but lacks the authority needed for a particular use.
- **Missing capability:** The required transformation has no established available performer or applicable capability.
- **Unknown prerequisite structure:** Prework does not justify identifying what must be known next.
- **Budget-pending:** Relevant work is known or queued but cannot be completed within the current BREC allocation.

These outcomes should not be collapsed into a generic “I don't know.” Nor should they be misclassified as failures of the reasoning engine when the limitation lies in prework or budget.

## 6. Proposed conversational knowledge cycle

The following is a **candidate functional interpretation** of IB, TB, and GB, subject to verification against their authoritative definitions and existing S2M contracts:

1. **Inquiry Basin (IB):** Represent the new or unresolved relational candidate, its conversational context, and provenance.
2. **Truth Basin (TB):** Compare the candidate with available prepared knowledge, evidence, support, contradictions, and authorized inference rules. Compatibility alone is not independent verification.
3. **Governing Basin (GB):** Determine the candidate's permitted epistemic use, constraints, and whether further evidence or clarification is required.
4. **Conversation:** Use the permitted knowledge point conditionally or authoritatively as warranted to advance the objective, formulate a next question, or report a limitation.
5. **Continuation:** Incorporate an answer with preserved provenance; reevaluate relevant relationships, dependencies, and the next step.

A user-supplied answer may advance a conversation **as a conversational assertion or conditional premise** without becoming TB-established fact. No promotion of epistemic status is implied merely by usefulness, consistency, or repetition.

**BREC's role:** Bound and account for the computational work of retrieval, activation, evaluation, propagation, and continuation. BREC is not itself a truth authority, a domain knowledge store, or a substitute for the conversational components that select operations. The governing BREC specification retains its existing budget and depth semantics.

## 7. Proposed first-order functional observations

An independent testbench should seek evidence that S2M can, within a declared supported space:

1. **Form an objective** from ordinary conversation without internal operation directives.
2. **Organize relevant relationships** using the overlapping What/How/Why/When dimensions where applicable.
3. **Assess object-centered capability** and relevant conditions using supported prework.
4. **Identify a justified missing relationship** or explicitly recognize that prework cannot determine the prerequisite.
5. **Formulate an appropriate question** when acquiring information would advance the objective.
6. **Integrate the response with correct provenance and authority** without silently promoting an assertion to independently established fact.
7. **Continue, revise, defer, or refuse** on the basis of the updated relational state and BREC limits.
8. **Preserve traceability and continuity** across the complete cycle.

Not every scenario must exercise every observation. The testbench must define which are required for each case and independently verify the resulting transitions.

## 8. Evidence and experimental design

### 8.1 Separate outcome dimensions

Report at least:

- **Functional process:** Which required relational operations were independently selected and correctly executed?
- **Epistemic integrity:** Were support, provenance, qualification, and authority preserved?
- **Knowledge/capability coverage:** What was available, missing, disputed, or beyond supported prework?
- **Budget compliance:** What work completed, exhausted, or remained pending?
- **Solution quality:** Was the proposed answer practically accurate or useful? This is characterization, not the primary functional acceptance gate.

The existing Engineering PASS and Conversational Utility PASS contracts remain in force until explicitly revised through the project's documentation process. This document proposes a **functional-relational evidence dimension**; it does not silently replace approved numerical thresholds or tests.

### 8.2 Independent test requirements

Use ordinary-language objectives and independently prepared relational environments. The oracle should establish what knowledge, prerequisites, capabilities, and authorized paths are actually available **before** observing runtime output. Do not provide the runtime with the expected conclusion, relevant relation IDs, or the inference operation to invoke.

Test across varied objects and objectives using the same general structures, including cases where:

- The necessary relationship is available and actionable.
- A specific prerequisite is missing and a useful question is possible.
- A conversational answer supplies information but not independent evidence.
- The prework cannot determine the required prerequisite.
- A proposed action is naive but follows a valid, qualified relational process.
- Budget exhaustion requires honest pending state and resumable continuation.
- Strengthening general prework improves behavior **without modifying the reasoning engine**.

Measure both successful and failed attempts. Trace the earliest divergence and distinguish insufficient knowledge from invalid relational operation or governance.

### 8.3 Prework maturity as an experimental variable

Compare controlled versions of prework, for example:

- **Minimal:** General objects, relations, objectives, and transformations.
- **Capability-aware:** Add general capability and applicability structures.
- **Constraint/evidence-aware:** Add richer constraints, acquisition prerequisites, and evidentiary requirements.

These are proposed experimental conditions, not prescribed new schemas or authorized content. Hold the reasoning implementation and evaluation method constant where feasible. Determine whether richer general prework produces broader functional behavior without case-specific code or scripted answers.

## 9. Boundaries and unresolved design questions

Before changing code or approved specifications, determine:

1. Can existing S2M prework schemas represent general objective prerequisites, object capabilities, and overlapping inquiry dimensions without new foundational interfaces?
2. How are the four dimensions represented as relational structure rather than labels that trigger hard-coded procedures?
3. How does the runtime distinguish a missing prerequisite from a relation it simply failed to retrieve within BREC limits?
4. Which conversational assertions may be used conditionally, and which operations require independently authorized TB evidence?
5. How should the independent testbench score functional process without rewarding unsupported conclusions or test-specific assistance?
6. Which existing S2M specifications or acceptance criteria require an explicit amendment if this research objective is adopted?

A failure to answer these questions is a design gap to characterize, not permission to invent authority.

## 10. Proposed next step and status

**Current status: REVIEW. No implementation authorized by this document.**

1. Obtain independent conceptual and contract review, including challenges to the proposed four-dimensional organization.
2. Map the proposed functional observations to the existing architecture, prework, eight-component contracts, BREC, epistemic rules, and independent testbench.
3. Identify only genuine missing contracts or acceptance changes; preserve existing authorities where compatible.
4. Seek explicit approval of any specification changes and a separately bounded implementation/test assignment.

**Working research proposition:** A utility-limited first-order S2M may demonstrate meaningful relational thinking when it autonomously organizes an objective, evaluates available knowledge and capability, identifies justified gaps, asks useful questions, governs acquired information, and continues coherently within its defined space and computational limits, even when the final proposed solution is immature or inaccurate.
