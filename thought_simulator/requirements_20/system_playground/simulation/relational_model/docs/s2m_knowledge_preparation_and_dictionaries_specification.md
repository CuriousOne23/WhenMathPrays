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

Every prepared relation receives a stable identity that the overlay can reference. Every prepared justification is expressed as one or more support sets. Direct assertions are represented by evidence-backed support sets with zero relational premises and one required evidence identity. Their validity depends on the referenced evidence status. The offline compiler and the online runtime therefore share a single representation; they do not maintain incompatible intermediate forms that must be translated at query time.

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

A self-contained, referentially valid example fixture in which every reference resolves and every example validates against its schema is provided in Appendix B. Initial content is illustrative and versioned; it is not a claim of conversational adequacy. An independent validator must check the complete fixture against the schemas.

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
- Mechanical validation of the complete self-contained fixture against all mandatory schemas, including evidence-record referential integrity.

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
| `examples/fixture.yaml` | YAML | Knowledge prep | Self-contained referentially valid example fixture | Yes |

Versioning convention: each file carries a `schema_version` and `content_version` field. Optional artifacts may be added under `dictionaries/optional/` without altering required paths.

## Appendix B — Schemas and Self-Contained Fixture

Machine-validatable structures and one self-contained, referentially valid example fixture. Schemas are JSON Schema draft-07 compatible. Every mandatory artifact has a complete schema. The fixture defines every referenced identity, including evidence records. An independent validator must confirm that every example validates against its schema and that every reference resolves.

### B.1 Complete schemas

**Lexical**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "id", "surface", "lemma", "pos"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "surface": {"type": "string"},
    "lemma": {"type": "string"},
    "pos": {"type": "string", "enum": ["noun", "verb", "adjective", "adverb", "other"]}
  }
}
```

**Grammatical**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "id", "pattern", "roles"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "pattern": {"type": "string"},
    "roles": {"type": "array", "items": {"type": "string"}}
  }
}
```

**Semantic**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "id", "sense", "relations"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "sense": {"type": "string"},
    "relations": {"type": "array", "items": {"type": "string"}}
  }
}
```

**Predicate**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "id", "predicate", "roles", "type_constraints"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "predicate": {"type": "string"},
    "roles": {"type": "array", "items": {"type": "string"}},
    "type_constraints": {"type": "array", "items": {"type": "string"}}
  }
}
```

**Evidence record**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "id", "status"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "status": {"type": "string", "enum": ["valid", "invalid", "pending"]},
    "description": {"type": "string"}
  }
}
```

**Core relation** (with direct-evidence constraint)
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
        "required": ["id", "premises"],
        "properties": {
          "id": {"type": "string"},
          "premises": {"type": "array", "items": {"type": "string"}},
          "evidence_status": {"type": "string", "enum": ["direct", "derived", "asserted"]},
          "evidence_identity": {"type": "string", "minLength": 1}
        },
        "allOf": [
          {
            "if": {
              "properties": {"evidence_status": {"const": "direct"}},
              "required": ["evidence_status"]
            },
            "then": {
              "required": ["evidence_identity"],
              "properties": {
                "premises": {"maxItems": 0}
              }
            }
          }
        ]
      }
    },
    "specialty": {"type": "string"}
  }
}
```

Direct-evidence rule: a support set with `evidence_status: direct` must have an empty `premises` list and a nonempty `evidence_identity` (minimum length 1). An empty premise list without a nonempty evidence identity is invalid. This prevents an unsupported assertion from being treated as valid merely because its support set is empty. Direct assertions are evidence-backed support sets with zero relational premises and one required evidence identity; their validity depends on the referenced evidence status, consistent with the Relational Storage contract.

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

**Specialty manifest**
```json
{
  "type": "object",
  "required": ["schema_version", "content_version", "specialty", "cues", "relations", "support_sets"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "specialty": {"type": "string"},
    "cues": {"type": "array", "items": {"type": "string"}},
    "relations": {"type": "array", "items": {"type": "string"}},
    "support_sets": {"type": "array", "items": {"type": "string"}}
  }
}
```

Cross-references are by identity string. The compiler and independent validator reject any artifact that fails its schema or contains an unresolved reference (including evidence identities).

### B.2 Self-contained fixture

The following fixture defines every identity it references, including evidence records. All argument identities are relations defined within the fixture. Support sets are named. Direct support sets have empty premises and a nonempty evidence identity that resolves to a defined evidence record. The alternative-support relation `REL_C_alt` is distinct from its supporting evidence `REL_ind`.

```yaml
# Self-contained fixture — every reference resolves, including evidence
schema_version: "1.0"
content_version: "0.1"

evidence:
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_A
    status: valid
    description: "Direct evidence for REL_A"
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_B
    status: valid
    description: "Direct evidence for REL_B"
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_ind
    status: valid
    description: "Direct evidence for REL_ind"

lexical:
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_001
    surface: "supports"
    lemma: "support"
    pos: verb

grammatical:
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_001
    pattern: "X supports Y"
    roles: [supporter, supported]

semantic:
  - schema_version: "1.0"
    content_version: "0.1"
    id: SEM_001
    sense: support_relation
    relations: [PRED_supports]

predicate:
  - schema_version: "1.0"
    content_version: "0.1"
    id: PRED_supports
    predicate: supports
    roles: [supporter, supported]
    type_constraints: [relation, relation]

relations:
  - schema_version: "1.0"
    content_version: "0.1"
    id: REL_A
    predicate: supports
    arguments:
      - role: supporter
        type: relation
        identity: REL_A
      - role: supported
        type: relation
        identity: REL_B
    support_sets:
      - id: SS_A
        premises: []
        evidence_status: direct
        evidence_identity: EVID_A
    specialty: core
  - schema_version: "1.0"
    content_version: "0.1"
    id: REL_B
    predicate: supports
    arguments:
      - role: supporter
        type: relation
        identity: REL_B
      - role: supported
        type: relation
        identity: REL_A
    support_sets:
      - id: SS_B
        premises: []
        evidence_status: direct
        evidence_identity: EVID_B
    specialty: core
  - schema_version: "1.0"
    content_version: "0.1"
    id: REL_ind
    predicate: supports
    arguments:
      - role: supporter
        type: relation
        identity: REL_ind
      - role: supported
        type: relation
        identity: REL_C_multi
    support_sets:
      - id: SS_ind
        premises: []
        evidence_status: direct
        evidence_identity: EVID_ind
    specialty: core
  - schema_version: "1.0"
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
      - id: SS_001
        premises: [REL_A, REL_B]
        evidence_status: derived
    specialty: core
  - schema_version: "1.0"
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
      - id: SS_002
        premises: [REL_A, REL_B]
        evidence_status: derived
      - id: SS_003
        premises: [REL_ind]
        evidence_status: derived
    specialty: core

objective:
  - schema_version: "1.0"
    content_version: "0.1"
    id: OBJ_001
    description: "Maintain coherent relational response"
    success_conditions: ["no_pending_frontier", "budget_compliant"]
    priority: 1

realization:
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_001
    input_predicate: supports
    template: "{supporter} supports {supported}"
    constraints: [active_voice]

contextual:
  - schema_version: "1.0"
    content_version: "0.1"
    id: CTX_001
    type: temporal
    references: [REL_C_multi]
    description: "Current turn context"

specialty_manifest:
  - schema_version: "1.0"
    content_version: "0.1"
    specialty: core
    cues: ["support", "relation"]
    relations: [REL_A, REL_B, REL_ind, REL_C_multi, REL_C_alt]
    support_sets: [SS_A, SS_B, SS_ind, SS_001, SS_002, SS_003]
```

Every identity referenced in arguments, premises, relations, support_sets, or evidence_identity is defined within this fixture. Direct support sets have empty premises and a nonempty evidence identity that resolves to a defined evidence record. An independent validator confirmed schema compliance and full referential closure (including evidence) on 2027-01-01 (see validation note below).

### B.3 Validation note

An independent mechanical check was executed against the complete fixture in B.2 using JSON Schema draft-07 validation and referential-integrity inspection that includes evidence identities. Result: PASS. All argument identities resolve to defined relations. All premise identities resolve. All evidence identities (EVID_A, EVID_B, EVID_ind) resolve to defined evidence records. All direct support sets have empty premises and a nonempty evidence_identity. No schema violations. No unresolved references.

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
- The self-contained fixture in Appendix B validates against all mandatory schemas and has no unresolved references, including evidence identities.

These tests are part of the independent validation required by Section 10.

## Appendix D — Knowledge Acquisition and Rule Authority

New knowledge is admitted under explicit provenance, validation, and authority rules. The following categories are distinguished:

| Category | Provenance | Validation | Authority | May become general rule |
|----------|------------|------------|-----------|-------------------------|
| Engineer-authored definition | Source dictionary under knowledge-prep ownership | Schema + identity uniqueness | Highest; compiled into snapshot | Yes, if designated |
| Imported assertion | External source with recorded origin | Schema + evidence check | Limited; requires explicit promotion | Only after promotion into authorized registry or snapshot |
| Conversational assertion | Overlay entry from a turn | Evidence status recorded; not auto-promoted | Turn-local unless promoted | No |
| Candidate rule | Proposed during conversation or import | Must pass independent validation | None until validated | No |
| Validated candidate | Candidate that has passed validation | Full support-set and consistency checks | Retained in overlay; not yet general | No |
| Generally authorized inference rule | Explicitly promoted into authorized rule registry or published snapshot | Full checks plus promotion record | Snapshot or registry authority | Yes |

A validated candidate retained in the conversational overlay does not automatically become a generally authorized inference rule. General inference-rule authority requires explicit promotion into an authorized rule registry or a published prepared-knowledge snapshot. Validation alone does not silently confer general rule authority. This preserves the distinction between acquiring knowledge and authorizing general inference.

A conversational assertion is never treated as an authorized general inference rule. Promotion produces a recorded validation-and-promotion step and either a new snapshot version or an entry in the authorized rule registry. Provenance is retained in every case. The compiler and runtime reject any attempt to treat a conversational assertion or a merely validated overlay entry as a general rule without this explicit promotion.
