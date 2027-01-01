# Relational Architecture Comparative Proposal

**Status:** PROPOSED — comparative investigation only  
**Date:** 2027-01-01  
**Track:** B — Architectural contribution  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Scope:** Relational-model architecture. Not an ROR implementation requirement.  
**Authorization:** Documentation only. No TB/IB implementation. No new software project. No experimental execution.  
**Boundaries:** Stage 4 optimization not authorized. Path A integration not authorized. A3 paused. A4 unauthorized.

## 1. Purpose

Identify the engineering distinction TS proposes, against mechanisms that already exist, without a historical survey.

The question is not whether relational reasoning is possible. It is whether a particular organization of known mechanisms was missed or poorly covered, and what would demonstrate that.

## 2. Proposed contribution

Thought Simulator investigates whether explicit relational objects, their dependencies, and their transformations can be orchestrated into a persistent, information-directed reasoning system that delivers substantial reasoning utility with less computational cost and less manual knowledge engineering than existing approaches.

The claim is orchestration, not a new principle. It is hypothetical. It has to be, because the claim is that this joint was not seen clearly or not carried through.

Stated tightly:

A relational object established while pursuing an objective keeps a stable identity, can change significance with the next objective, and can be revised or reused without an engineer rewriting the rule and without rebuilding the whole knowledge store.

## 3. What already exists

| Approach | Covered well | Left loose |
|---|---|---|
| Soar and related architectures | Learning inside an engineered representation; chunking; reusable procedures | Derived structure was usually a procedure or chunk, not a relational object whose significance changes with the objective. Chunk utility was a standing problem. |
| Truth-maintenance systems | Dependency, withdrawal, revision | Maintained truth of propositions. Did not treat the established relationship as the reusable object of the next objective. |
| Inductive logic programming | Discovery of relational rules from examples | Expensive, and dependent on background knowledge an engineer had shaped. Discovery, not governed reuse of what was just established. |
| Neural systems | Broad performance; continuous composition; in-context adaptation | Composition is not exposed as stable, withdrawable, contradictable relational objects. Durable change is offline and costly. In-chat adaptation mostly dies with the context. |

Neural systems are compositional. The proposed difference is not that they cannot compose. It is that TS would make the composition explicit, identifiable, revisable, and governable. Whether that is cheaper is Track A’s question, not this document’s finding.

Earlier systems did learn, and some were built for inspectable, relevance-directed reasoning. This proposal does not claim otherwise.

## 4. The joint under investigation

Five requirements. Evidence is stated separately from the requirement.

| Requirement | Evidence |
|---|---|
| Stable relational identity and provenance | Demonstrated narrowly in ROR |
| Objective-dependent significance | Demonstrated narrowly in ROR |
| Withdrawal distinct from contradiction | Demonstrated narrowly in ROR |
| Cumulative reuse across reasoning contexts | Partial. Shown inside one session. Promotion into durable prepared knowledge not shown. |
| Efficient selection of relevant knowledge | Not characterized. Track A. |

Truth Basins and Inquiry Basins are a candidate governing framework for this joint. They are not implemented. Separating established knowledge from hypotheses is not, by itself, a distinction: truth-maintenance systems investigated related separations.

The candidate mechanism, still a hypothesis:

Can a compact governing framework support the continuous construction, investigation, acceptance, revision, and reuse of relational knowledge without extensive manual maintenance of domain-specific rules?

## 5. What would distinguish it

A comparative investigation, not an implementation, has to answer:

1. What precise mechanism does TS propose that is not equivalent to chunking, truth maintenance, or relational rule induction?
2. What equivalent mechanism already exists, and what documented limitation does it have?
3. What capability or cost advantage would the TS mechanism provide if the limitation is real?
4. What experiment would separate the TS mechanism from that alternative?

Until those four have answers, TB/IB remains a name. No implementation follows from this proposal.

## 6. What is not known

- The cost of useful reasoning, as distinct from watts, tokens, and rough estimates.
- Whether a structure established in a session can become a durable governed construct without an engineer rewriting the rule and without a full rebuild.
- Whether explicit relational composition is cheaper than existing machinery for comparable useful work.
- Whether biology’s small power budget says anything quantitative about either system. It shows that current implementations are not the only possible realization. It does not describe the cost of cognition.

## 7. Lifecycle

| Stage | Status |
|---|---|
| Proposal and scope | This document |
| Claims and evidence requirements | Sections 2, 4, 5 |
| Approval | Pending |
| Execution record | Not applicable until a distinguishing experiment is specified and separately authorized |
| Closeout | Not started |

## 8. Out of scope

A new software project. An engine change. TB/IB implementation. Remedy search. Rule discovery. Treating ROR’s first flight as evidence of the contribution. Any claim that the cost of cognition has been described.

A separate implementation project is justified only if this investigation produces an approved specification requiring machinery that cannot reasonably remain within ROR. That decision follows the investigation. It does not precede it.
