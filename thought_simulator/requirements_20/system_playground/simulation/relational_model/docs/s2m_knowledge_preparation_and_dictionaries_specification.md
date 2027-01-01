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
- Artifact inventory, machine-validatable schemas, representative initial content, specialty-routing catalog, preparation-cost contracts, and knowledge-acquisition authority (Appendices A–D).

The central architectural property this specification must establish is that substantial new vocabulary, knowledge, specialties, and relational rules can be added without modifying the fundamental S2M engine or introducing unbounded online work.

A small initial knowledge collection is not an incomplete knowledge architecture. The first-order machine already possesses structures for objects and relationships, conditions and rules, conversational objectives, temporal context, alternative interpretations, evidence and uncertainty, language realization, and specialty knowledge.

Appendices A, B, C, and D are authoritative parts of this specification.

No implementation or experiment is authorized by this document.

## 2. Identity and model compatibility

Prepared knowledge must be compiled into the same relational identity and support-set model used by the conversational overlay defined in the Relational Storage and Dependencies specification.

Every prepared relation receives a stable identity that the overlay can reference. Every prepared justification is expressed as one or more support sets. Direct assertions are support sets of size one whose evidence status is recorded. The offline compiler and the online runtime therefore share a single representation; they do not maintain incompatible intermediate forms that must be translated at query time.

## 3. Dictionary files and purposes

Required source dictionaries (exact paths, formats, ownership, and required/optional status are defined in Appendix A):

- Lexical dictionary: surface forms, lemmas, and morphological variants.
- Grammatical dictionary: part-of-speech and syntactic patterns used for interpretation.
- Semantic dictionary: sense identifiers and basic sense relations.
- Predicate dictionary: relational predicates, argument roles, and type constraints.
- Objective dictionary: conversational objectives, success conditions, and priority.
- Language realization dictionary: templates and constraints for generating surface forms from relational content.
- Conversational/contextual semantic structures: temporal context, alternative interpretations, and discourse relations.
- Specialty manifests: lists of relations, support sets, and cues that belong to each specialty slice.

Each dictionary is a versioned source artifact. The compiler consumes them; the runtime consumes only the compiled snapshot.

## 4. YAML and JSON schemas

Source knowledge is expressed in versioned YAML or JSON schemas. Exact fields, types, enumerations, constraints, and cross-reference rules for every mandatory artifact are defined in Appendix B.

Required schema elements include:

- Relation identity (or identity-generation rule).
- Predicate and argument structure.
- Support sets (lists of premise identities or evidence references).
- Specialty membership and loading cues.
- Evidence status for direct assertions.
- Objective, realization, and contextual structures.
- Version and compatibility metadata.

Schemas are published with the source artifacts. The compiler validates every input against the schema before compilation. Schema changes that affect identity or support-set structure require an explicit migration rule.

## 5. Initial content and examples

The first published snapshot must contain a minimal, self-contained set sufficient for the four-hop withdrawal acceptance fixture and for a small number of ordinary conversational turns on ordinary business-laptop hardware.

Complete, independently schema-valid examples with consistent identities, required version fields, and relational arguments are provided in Appendix B. Initial content is illustrative and versioned; it is not a claim of conversational adequacy.

## 6. Offline compilation pipeline

The compiler performs the following steps, each measured independently:

1. Schema validation of all source dictionaries and knowledge files.
2. Identity assignment or verification.
3. Support-set construction and consistency checks.
4. Selective index construction (forward and reverse dependency indexes, specialty indexes, lexical indexes, specialty-routing catalog).
5. Specialty manifest and routing-catalog compilation.
6. Snapshot packaging with version, schema version, and integrity digests.
7. Independent validation against acceptance fixtures (including the four-hop fixture) and preparation-cost contracts (Appendix C).

The compiler constructs selective indexes and reusable relational structures. It does not enumerate or store every possible relationship pair. Preparation cost is measured and reported separately from online conversational cost. Unbounded pairwise expansion during preparation is a specification violation.

## 7. Prepared indexes and specialty manifests

The compiled snapshot contains:

- Forward and reverse dependency indexes as defined in the Relational Storage specification.
- Specialty manifests that list the relations, support sets, and conversational cues belonging to each slice.
- A compact, indexed specialty-routing catalog that returns a bounded set of candidate specialties for a given cue (Appendix C).
- Lexical and predicate indexes sufficient for bounded interpretation and retrieval.

Indexes are immutable within a snapshot version. Specialty loading uses the manifests, routing catalog, and indexes; it does not recompute relations. Retrieval against prepared indexes is charged against BREC budgets (index probes, candidate activation, specialty residency).

## 8. Versioning, compatibility, and migration

Every snapshot carries a version identifier, a schema version, and a digest. The conversational overlay records the snapshot version with which it is compatible.

A new snapshot must not silently reinterpret existing conversational assertions or dependencies. Snapshot upgrades require a validated compatibility check or an explicit migration procedure that preserves identity and support-set semantics. Overlay entries that cannot be reconciled with a new snapshot remain pending until migration completes or are rejected with a recorded diagnostic.

## 9. BREC-compliant retrieval contracts

All online use of prepared knowledge complies with BREC:

- Index probes ≤ K per ordinary turn.
- Candidate activation ≤ B.
- Specialty residency ≤ S.
- Specialty-routing catalog returns at most a configured bound of candidate specialties.
- Support-set evaluation is indexed, paginated, and charged; incomplete evaluation leaves the conclusion pending.

No online operation may scan the full prepared store or expand an unbounded set of relationship pairs.

## 10. Independent validation and scalability tests

The preparation pipeline must be independently validated:

- Schema and identity consistency.
- Support-set completeness for the four-hop fixture and multi-premise examples.
- Absence of exhaustive pairwise materialization (measured by artifact size, compiler work counters, and output-size accounting — Appendix C).
- Retrieval coverage and miss rates under BREC budgets.
- Preparation cost scaling as vocabulary, specialties, and rules grow, measured separately from online latency, distinguishing legitimate growth from hidden quadratic work.
- Compatibility of compiled identities and support sets with the overlay model.
- Bounded specialty-routing returns.

Tests report measured preparation cost, artifact size, and online retrieval cost. They do not claim conversational adequacy.

## 11. Status and next contracts

**REVIEW.** This specification is the fourth of the governing design deliverables. Upon review and acceptance it becomes authoritative for offline knowledge preparation, dictionaries, compilation, and prepared-artifact contracts.

Next (not authorized by this document):

1. Eight Component Contracts.
2. Independent Testbench.
3. Implementation authorization (separate).

Implementation remains separately authorized.

## Appendix A — Artifact Inventory

Authoritative inventory of source artifacts. All paths are relative to the knowledge-preparation root.

| Path | Format | Ownership | Purpose | Required |
|------|--------|-----------|---------|----------|
| `dictionaries/lexical.yaml` | YAML | Knowledge prep | Surface forms, lemmas, morphology | Yes |
| `dictionaries/grammatical.yaml` | YAML | Knowledge prep | POS and syntactic patterns | Yes |
| `dictionaries/semantic.yaml` | YAML | Knowledge prep | Sense identifiers and relations | Yes |
| `dictionaries/predicate.yaml` | YAML | Knowledge prep | Predicates, roles, type constraints | Yes |
| `dictionaries/objective.yaml` | YAML | Knowledge prep | Conversational objectives and success conditions | Yes |
| `dictionaries/realization.yaml` | YAML | Knowledge prep | Realization templates and constraints | Yes |
| `dictionaries/contextual.yaml` | YAML | Knowledge prep | Temporal context, alternatives, discourse relations | Yes |
| `specialties/manifests/*.yaml` | YAML | Knowledge prep | Per-specialty relations, support sets, cues | Yes (at least one) |
| `schemas/*.schema.json` | JSON Schema | Knowledge prep | Machine-validatable schemas for each artifact | Yes |
| `examples/*.yaml` | YAML | Knowledge prep | Representative initial content | Yes |

Versioning convention: each file carries a `schema_version` and `content_version` field. Optional artifacts may be added under `dictionaries/optional/` without altering required paths.

## Appendix B — Schemas and Initial Content

Machine-validatable structures and representative examples. Schemas are JSON Schema draft-07 compatible; examples are complete, independently valid instances with consistent identities and required version fields.

### B.1 Complete schemas (required fields and constraints)

**Core relation**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "id", "predicate", "arguments", "support_sets"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "predicate": {"type": "string"},
    "arguments": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["role", "type"],
        "properties": {
          "role": {"type": "string"},
          "type": {"type": "string"},
          "identity": {"type": "string"}
        }
      }
    },
    "support_sets": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["premises"],
        "properties": {
          "premises": {"type": "array", "items": {"type": "string"}},
          "evidence_status": {"type": "string", "enum": ["direct", "derived", "asserted"]}
        }
      }
    },
    "specialty": {"type": "string"}
  }
}
```

**Objective**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "id", "description", "success_conditions", "priority"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "description": {"type": "string"},
    "success_conditions": {"type": "array", "items": {"type": "string"}},
    "priority": {"type": "integer"}
  }
}
```

**Realization**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "id", "input_predicate", "template"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "input_predicate": {"type": "string"},
    "template": {"type": "string"},
    "constraints": {"type": "array", "items": {"type": "string"}}
  }
}
```

**Contextual**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "id", "type"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "type": {"type": "string", "enum": ["temporal", "alternative", "discourse"]},
    "references": {"type": "array", "items": {"type": "string"}},
    "description": {"type": "string"}
  }
}
```

Lexical, grammatical, semantic, and predicate schemas follow the same pattern: required `schema_version`, `content_version`, and `id`, plus type-specific required fields. Cross-references are by identity string. The compiler rejects any artifact that fails its schema.

### B.2 Representative complete examples

**Lexical**
```yaml
schema_version: "1.0"
content_version: "0.1"
id: LEX_001
surface: "supports"
lemma: "support"
pos: verb
```

**Grammatical**
```yaml
schema_version: "1.0"
content_version: "0.1"
id: GRAM_001
pattern: "X supports Y"
roles: [supporter, supported]
```

**Predicate**
```yaml
schema_version: "1.0"
content_version: "0.1"
id: PRED_supports
predicate: supports
roles: [supporter, supported]
type_constraints: [relation, relation]
```

**Multi-premise relation (distinct identity)**
```yaml
schema_version: "1.0"
content_version: "0.1"
id: REL_C_multi
predicate: supports
arguments:
  - role: supporter
    type: relation
    identity: REL_A
  - role: supported
    type: relation
    identity: REL_B
support_sets:
  - premises: [REL_A, REL_B]
    evidence_status: derived
specialty: core
```

**Alternative-support relation (distinct identity)**
```yaml
schema_version: "1.0"
content_version: "0.1"
id: REL_C_alt
predicate: supports
arguments:
  - role: supporter
    type: relation
    identity: REL_ind
  - role: supported
    type: relation
    identity: REL_C_multi
support_sets:
  - premises: [REL_A, REL_B]
    evidence_status: derived
  - premises: [REL_ind]
    evidence_status: direct
specialty: core
```

**Objective**
```yaml
schema_version: "1.0"
content_version: "0.1"
id: OBJ_001
description: "Maintain coherent relational response"
success_conditions: ["no_pending_frontier", "budget_compliant"]
priority: 1
```

**Realization**
```yaml
schema_version: "1.0"
content_version: "0.1"
id: REAL_001
input_predicate: supports
template: "{supporter} supports {supported}"
constraints: [active_voice]
```

**Contextual**
```yaml
schema_version: "1.0"
content_version: "0.1"
id: CTX_001
type: temporal
references: [REL_C_multi]
description: "Current turn context"
```

**Specialty manifest**
```yaml
schema_version: "1.0"
content_version: "0.1"
specialty: core
cues: ["support", "relation"]
relations: [REL_C_multi, REL_C_alt]
support_sets: [SS_001]
```

All examples carry required version fields, use distinct identities where they represent different relations, and include argument structures where the schema requires them. They validate against the schemas in B.1.

## Appendix C — Compilation and Scaling Contracts

### C.1 Specialty routing

The compiler produces a compact, indexed specialty-routing catalog. Given a cue, the catalog returns at most a configured bound (initial engineering limit: 4) of candidate specialty identifiers. The catalog is an index, not a scan. Online specialty discovery uses this catalog and is charged against the specialty and index-probe budgets. Hidden linear or quadratic scans over all specialties are prohibited.

### C.2 Preparation metrics and complexity target

Let:

- R = number of relations compiled.
- J = number of support sets compiled.
- E = number of explicit dependency edges constructed.
- L = number of lexical and specialty index entries written.

The compiler emits measured counters for every run:

- Source artifact count and total size.
- R, J, E, L.
- Output snapshot size.
- Wall-clock preparation time (reported separately from online latency).

A defensible preparation target for suitable indexed compilation algorithms is O((R + J + E + L) log (R + J + E + L)). This is a proposed target, not a guarantee for every validation or migration procedure. The important prohibition remains exhaustive pairwise expansion over unrelated relationships. Acceptance requires that measured work and output size remain consistent with this target (or better) on scaling fixtures that increase vocabulary, specialties, and rules independently, and that pairwise examinations of unrelated relations remain absent.

### C.3 Acceptance tests

- Four-hop withdrawal fixture compiles and validates.
- Multi-premise and alternative-support examples compile to the shared identity/support-set model with distinct identities.
- Specialty-routing catalog returns bounded candidates.
- Preparation-cost counters satisfy the indexed-compilation target on scaling fixtures.
- Overlay can reference compiled identities without translation.
- All mandatory examples validate against their schemas.

These tests are part of the independent validation required by Section 10.

## Appendix D — Knowledge Acquisition and Rule Authority

New knowledge is admitted under explicit provenance, validation, and authority rules. The following categories are distinguished:

| Category | Provenance | Validation | Authority | May become general rule |
|----------|------------|------------|-----------|-------------------------|
| Engineer-authored definition | Source dictionary under knowledge-prep ownership | Schema + identity uniqueness | Highest; compiled into snapshot | Yes, if designated |
| Imported assertion | External source with recorded origin | Schema + evidence check | Limited; requires explicit promotion | Only after validation |
| Conversational assertion | Overlay entry from a turn | Evidence status recorded; not auto-promoted | Turn-local unless promoted | No |
| Candidate rule | Proposed during conversation or import | Must pass independent validation | None until validated | No |
| Validated inference rule | Promoted from candidate or engineer-authored | Full support-set and consistency checks | Snapshot authority after promotion | Yes |

A conversational assertion is never treated as an authorized general inference rule. Promotion from candidate or imported assertion to validated rule requires an explicit, recorded validation step and produces a new snapshot version or an overlay entry marked as validated. Provenance is retained in every case. The compiler and runtime reject any attempt to treat a conversational assertion as a general rule without this promotion.
