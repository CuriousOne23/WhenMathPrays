# S2M First-Order Relational Conversation Architecture Proposal

**Status:** PROPOSED — design only; implementation and experimental execution not authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_first_order_architecture_proposal.md`  
**Scope:** A small, scalable S2M conversational layer within the existing relational-model/ROR project. Preserve the closed ROR and Track A evidence and the separation from Path A.

## 1. Engineering objective

Build a locally executable first-order S2M that sustains coherent, objective-directed conversation through explicit relational interpretation, inference, revision and continuity. The engineering target is useful conversation, not proof of intelligence, consciousness, human-like desire or a universal philosophical definition of meaning. A normal business laptop, CPU-only, is the target environment. The first implementation should be small in capacity, not a disposable or fundamentally different architecture.

The first-order implementation shall use the same knowledge representation, preparation contracts, indexing architecture, and conversational interfaces intended for subsequent scaling. Initial limitations may restrict knowledge volume, vocabulary, and conversational breadth, but shall not require replacement of the fundamental architecture.

## 2. Working concepts

- **Meaning:** The establishment of sufficiently stable, identifiable relational objects within context. This is an operational hypothesis, not a universal scientific definition.
- **Significance:** The contribution or relevance of a relationship to the active conversational objective; significance can change while relational identity persists.
- **Conversation-driven objective:** The user's utterance supplies or revises the inquiry objective. No intrinsic desire or autonomous motivational mechanism is required for this first-order model.
- **Coherence:** User and TS can maintain, challenge and revise compatible interpretations across turns. Coherence does not require agreement or premature certainty.
- **Epistemic status:** Asserted, hypothesized, supported, contradicted, withdrawn or unresolved states are represented in persistent machinery, rather than relying on repetitive verbal disclaimers.

## 3. Proposed operating cycle

1. Interpret bounded language and grammar into candidate objects, relations, conditions and possible rules or objectives.
2. Preserve multiple interpretations when the evidence does not justify a unique one; request clarification when needed.
3. Establish the active conversational objective and relevant context.
4. Select candidate relational paths through inexpensive, indexed, objective-directed relevance mechanisms; record coverage and work.
5. Apply justified relational inference through ROR, preserving rule identity, dependencies, provenance, refusal and contradiction/withdrawal distinctions.
6. Evaluate objective satisfaction, significance and unresolved evidence.
7. Under governance, retain or revise relational and inquiry state incrementally, without destroying unrelated knowledge.
8. Realize a response and carry forward state into subsequent turns and changing objectives.

Interpretation of a user's relational assertion is distinct from discovery of a general inference rule. The ROR experiments applied engineer-registered rules; autonomous rule discovery was not demonstrated. Language can also communicate candidate conditional rules, but their acceptance and scope require separate validation.

## 4. Component boundaries and operating cycle

The proposed first-order system consists of six cooperating responsibilities, with explicit contracts and persistent state:

1. **Language interpretation:** Parse bounded grammar and conversational context into candidate relational objects, assertions, conditions, and objectives. Preserve ambiguity rather than silently inventing certainty.
2. **Meaning establishment:** Identify stable relational interpretations, their context, participants, provenance, and epistemic status. Stability is contextual and revisable.
3. **Objective and relevance management:** Derive the current objective from conversation; retrieve indexed, bounded relational neighborhoods according to their potential significance for that objective.
4. **ROR inference:** Apply authorized relational transformations, record supports and dependencies, propagate withdrawal, and preserve branch isolation. An explicitly engineered rule is not a discovered rule.
5. **TB/IB/InB/GB governance:** TB represents established relational foundations; IB supports provisional inquiry; InB represents reusable inquiry organization; GB governs authority, transition, contradiction, and revision. Exact transitions require explicit design and tests.
6. **Conversational realization and continuity:** Generate a response from governed relational state; preserve interpretations and unresolved questions across turns without repetitive verbal disclaimers.

The proposed cycle is: utterance -> grammatical candidates -> contextual relational paths -> objective-directed selection -> governed inference -> response -> incremental state update. A changed objective may change significance without erasing relational meaning. Clarification is a valid result when evidence cannot select one interpretation.

A conversation may communicate conditional rules or generalizations, which become candidate rules subject to testing and governance. This differs from autonomous discovery of rules from repeated observations and must not be confused with the already demonstrated application of coded rules.

## 5. Laptop-scale strategy, knowledge preparation, and observability

Prepare identities, indexes, relational associations, and reusable structures offline. Online, select indexed neighborhoods using the current conversational objective; use bounded path expansion, authorized inference, and incremental updates rather than all-pairs matching. Measure relevant relationships missed as well as time saved.

Knowledge preparation is a first-class subsystem. It must be fully specified before implementation begins and must define:

- File inventory and ownership: every required dictionary, YAML, JSON, and database artifact; exact filenames and directory locations; purpose and authoritative owner of each artifact.
- Formats and content: required fields and data types; lexical, grammatical, semantic, predicate, objective, and realization dictionaries; relational rules and specialty definitions; stable identities and cross-references; representative initial content.
- Offline preparation: source ingestion; schema and semantic validation; relational compilation; index construction; specialty preparation; versioned publication and rollback.
- Scalability: BREC-compatible index contracts; bounded online retrieval; incremental preparation and updates; knowledge growth without engine redesign; memory, storage, and preparation-cost measurements.
- Verification: schema validation; referential integrity; reproducible compilation; retrieval coverage; independent scalability testing.

The specification must distinguish knowledge representation from knowledge acquisition. Defining where relationships are stored is not sufficient. It must also describe how new relationships and candidate rules enter the system, how they are validated, and how established knowledge is revised.

Initial targets, not demonstrated results: CPU-only business laptop, 16 GB RAM or less, 100,000 prepared relationships, and under 2 seconds for bounded ordinary turns. Instrument stored/inspected relations, candidate paths, inferences, dependency updates, missed relevant paths, latency, peak memory, preparation and maintenance costs. Define timing boundaries and vary store size, branching, grammar breadth, and conversation history. Record scaling failures rather than assuming success.

## 6. Substantial first-order testbench

Test multi-turn conversation with changing objectives, ambiguity, clarification, corrections, contradictions, provisional hypotheses, preservation of unrelated knowledge, and later reuse. Require unanticipated combinations of supplied relations, not scripted responses. Independently check relational state, provenance, support, epistemic status, revisions, relevance coverage, and conversational coherence. Compare to assertion-only and broad-search baselines where appropriate. A fast but incoherent answer fails.

## 7. Development sequence

**PROPOSED DESIGN ONLY.** No implementation or experiment is authorized by this document. Preserve closed ROR and Track A evidence and keep Path A separate.

The first-order implementation shall use the same knowledge representation, preparation contracts, indexing architecture, and conversational interfaces intended for subsequent scaling. Initial limitations may restrict knowledge volume, vocabulary, and conversational breadth, but shall not require replacement of the fundamental architecture.

Governing development sequence (design deliverables):

| Order | Design deliverable | Purpose |
|-------|--------------------|---------|
| 1 | BREC | Establish bounded computation, scheduling, and recovery contracts. Design review passed. |
| 2 | Execution Visibility | Define diagnostic packets, replay, and independent verification. |
| 3 | Relational Storage and Dependencies | Define persistent identities, support graphs, indexes, and transactional state. |
| 4 | Knowledge Preparation and Dictionaries | Specify all offline knowledge, file formats, schemas, contents, compilation, and scalability. |
| 5 | Eight Component Contracts | Define how every conversational component uses the prepared knowledge and runtime services. |
| 6 | Independent Testbench | Verify correctness, computational bounds, and conversational utility. |
| 7 | Implementation Authorization | Begin coding only after the governing contracts are accepted. |

The objective is meaningful utility on modest hardware, not proof of human intelligence or autonomous rule discovery.
