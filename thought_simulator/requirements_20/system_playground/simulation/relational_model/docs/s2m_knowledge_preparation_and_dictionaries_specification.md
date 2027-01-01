# S2M Knowledge Preparation and Dictionaries Specification

**Status:** REVIEW — design only; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_knowledge_preparation_and_dictionaries_specification.md`  
**Scope:** Offline preparation of dictionaries, relational knowledge, selective indexes, specialty manifests, and versioned snapshots for the first-order S2M layer. Prepared knowledge is compiled into the same relational identity and support-set model used by the conversational overlay. Preparation does not precompute every possible relationship pair. Complies with approved BREC, Execution Visibility, and Relational Storage contracts.

## 1. Purpose and authority

This specification defines how S2M acquires, organizes, validates, and compiles relational knowledge offline so that ordinary conversational turns can operate within BREC bounds. It is the single authority for:

- Dictionary files and their purposes.
- YAML and JSON schemas for source knowledge.
- Initial content requirements and examples.
- Offline compilation pipeline.
- Prepared indexes and specialty manifests.
- Versioning, compatibility, and migration rules.
- BREC-compliant retrieval contracts for prepared artifacts.
- Independent validation and scalability tests.
- Identity and support-set compatibility between prepared knowledge and the conversational overlay.
- Prohibition on exhaustive pairwise precomputation.

The central architectural property this specification must establish is that substantial new vocabulary, knowledge, specialties, and relational rules can be added without modifying the fundamental S2M engine or introducing unbounded online work.

No implementation or experiment is authorized by this document.

## 2. Identity and model compatibility

Prepared knowledge must be compiled into the same relational identity and support-set model used by the conversational overlay defined in the Relational Storage and Dependencies specification.

Every prepared relation receives a stable identity that the overlay can reference. Every prepared justification is expressed as one or more support sets. Direct assertions are support sets of size one whose evidence status is recorded. The offline compiler and the online runtime therefore share a single representation; they do not maintain incompatible intermediate forms that must be translated at query time.

## 3. Dictionary files and purposes

Required source dictionaries (exact filenames and ownership to be finalized in implementation contracts):

- Lexical dictionary: surface forms, lemmas, and morphological variants.
- Grammatical dictionary: part-of-speech and syntactic patterns used for interpretation.
- Semantic dictionary: sense identifiers and basic sense relations.
- Predicate dictionary: relational predicates, argument roles, and type constraints.
- Specialty manifests: lists of relations, support sets, and cues that belong to each specialty slice.

Each dictionary is a versioned source artifact. The compiler consumes them; the runtime consumes only the compiled snapshot.

## 4. YAML and JSON schemas

Source knowledge is expressed in versioned YAML or JSON schemas. Required schema elements include:

- Relation identity (or identity-generation rule).
- Predicate and argument structure.
- Support sets (lists of premise identities or evidence references).
- Specialty membership and loading cues.
- Evidence status for direct assertions.
- Version and compatibility metadata.

Schemas are published with the source artifacts. The compiler validates every input against the schema before compilation. Schema changes that affect identity or support-set structure require an explicit migration rule.

## 5. Initial content and examples

The first published snapshot must contain a minimal, self-contained set sufficient for the four-hop withdrawal acceptance fixture and for a small number of ordinary conversational turns on ordinary business-laptop hardware.

Examples must demonstrate:

- Multi-premise support sets.
- Alternative independent support sets.
- Direct assertions with evidence.
- Specialty-cued loading.
- Absence of exhaustive pairwise relations.

Initial content is illustrative and versioned; it is not a claim of conversational adequacy.

## 6. Offline compilation pipeline

The compiler performs the following steps, each measured independently:

1. Schema validation of all source dictionaries and knowledge files.
2. Identity assignment or verification.
3. Support-set construction and consistency checks.
4. Selective index construction (forward and reverse dependency indexes, specialty indexes, lexical indexes).
5. Specialty manifest compilation.
6. Snapshot packaging with version, schema version, and integrity digests.
7. Independent validation against acceptance fixtures (including the four-hop fixture).

The compiler constructs selective indexes and reusable relational structures. It does not enumerate or store every possible relationship pair. Preparation cost is measured and reported separately from online conversational cost. Unbounded pairwise expansion during preparation is a specification violation.

## 7. Prepared indexes and specialty manifests

The compiled snapshot contains:

- Forward and reverse dependency indexes as defined in the Relational Storage specification.
- Specialty manifests that list the relations, support sets, and conversational cues belonging to each slice.
- Lexical and predicate indexes sufficient for bounded interpretation and retrieval.

Indexes are immutable within a snapshot version. Specialty loading uses the manifests and indexes; it does not recompute relations. Retrieval against prepared indexes is charged against BREC budgets (index probes, candidate activation, specialty residency).

## 8. Versioning, compatibility, and migration

Every snapshot carries a version identifier, a schema version, and a digest. The conversational overlay records the snapshot version with which it is compatible.

A new snapshot must not silently reinterpret existing conversational assertions or dependencies. Snapshot upgrades require a validated compatibility check or an explicit migration procedure that preserves identity and support-set semantics. Overlay entries that cannot be reconciled with a new snapshot remain pending until migration completes or are rejected with a recorded diagnostic.

## 9. BREC-compliant retrieval contracts

All online use of prepared knowledge complies with BREC:

- Index probes ≤ K per ordinary turn.
- Candidate activation ≤ B.
- Specialty residency ≤ S.
- Support-set evaluation is indexed, paginated, and charged; incomplete evaluation leaves the conclusion pending.

No online operation may scan the full prepared store or expand an unbounded set of relationship pairs.

## 10. Independent validation and scalability tests

The preparation pipeline must be independently validated:

- Schema and identity consistency.
- Support-set completeness for the four-hop fixture and multi-premise examples.
- Absence of exhaustive pairwise materialization (measured by artifact size and compiler work).
- Retrieval coverage and miss rates under BREC budgets.
- Preparation cost scaling as vocabulary, specialties, and rules grow, measured separately from online latency.
- Compatibility of compiled identities and support sets with the overlay model.

Tests report measured preparation cost, artifact size, and online retrieval cost. They do not claim conversational adequacy.

## 11. Status and next contracts

**REVIEW.** This specification is the fourth of the governing design deliverables. Upon review and acceptance it becomes authoritative for offline knowledge preparation, dictionaries, compilation, and prepared-artifact contracts.

Next (not authorized by this document):

1. Eight Component Contracts.
2. Independent Testbench.
3. Implementation authorization (separate).

Implementation remains separately authorized.
