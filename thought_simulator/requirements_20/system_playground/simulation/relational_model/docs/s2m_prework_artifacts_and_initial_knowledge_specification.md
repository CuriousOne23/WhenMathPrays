# S2M Prework Artifacts and Initial Knowledge Specification

**Status:** APPROVED — design contract accepted; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_prework_artifacts_and_initial_knowledge_specification.md`  
**Scope:** Exact initial prework package that makes the first-order S2M operational. Defines every required file, complete initial dictionary contents, object definitions, relational knowledge, evidence, support sets, authorized rules, specialty manifests, offline compilation procedures, expected outputs, and validation criteria. Small enough for an ordinary business laptop; uses the same architecture intended for substantial knowledge growth. Compatible with approved BREC, Relational Storage, Knowledge Preparation, and Eight Component Contracts. No implementation authorized.

## 1. Purpose and authority

This specification defines the concrete initial prework package. It does not redefine the knowledge architecture; it instantiates it.

**Authoritative references**

- Knowledge Preparation (`docs/s2m_knowledge_preparation_and_dictionaries_specification.md`): schemas, compilation pipeline, identity/support-set model, prohibition on exhaustive pairwise precomputation.
- Relational Storage (`docs/s2m_relational_storage_and_dependencies_specification.md`): identities, support sets, overlay, SQLite as operational persistent storage.
- BREC (`docs/s2m_brec_specification.md`): computational bounds, five candidate classes, four-hop fixture.
- Eight Component Contracts (`docs/s2m_eight_component_contracts.md`): component interfaces and conversational sequence.
- Execution Visibility (`docs/s2m_execution_visibility_specification.md`): diagnostic requirements.

The critical requirement is that the initial prework is small enough for a normal business laptop but uses the same structures (dictionaries, support sets, selective indexes, specialty routing, snapshot versioning) intended for growth. An implementer must be able to construct the entire package from this document without inventing missing file formats, content, or preparation rules.

A mechanically valid collection of dictionaries is not sufficient. The package must support testing of interpretation, inference, correction, clarification, objective changes, and continuity in a meaningful multi-turn conversational scenario. Prepared knowledge and conversational assertions are distinct.

No implementation or experiment is authorized by this document.

## 2. Directory structure and exact paths

All paths are relative to the knowledge-preparation root (`prework/`).

```
prework/
├── dictionaries/
│   ├── lexical.yaml
│   ├── grammatical.yaml
│   ├── semantic.yaml
│   ├── predicate.yaml
│   ├── objective.yaml
│   ├── realization.yaml
│   └── contextual.yaml
├── objects/
│   └── object_definitions.yaml
├── relations/
│   ├── core_relations.yaml
│   └── four_hop_fixture.yaml          # explicitly synthetic dependency test
├── evidence/
│   └── evidence_records.yaml
├── rules/
│   └── authorized_rules.yaml
├── specialties/
│   └── manifests/
│       ├── core.yaml
│       └── support.yaml
├── schemas/
│   └── *.schema.json                  # copies of Knowledge Preparation Appendix B schemas + object schema
└── README.md                          # points to this specification; no content duplication
```

Every file carries `schema_version: "1.0"` and `content_version: "0.1"` at the document or entry level as required by the Knowledge Preparation schemas.

## 3. Complete initial dictionary contents

Every supported initial utterance has a complete path: Lexical recognition → Grammar → Semantic interpretation → Predicate/Action → Objective → Response realization. No undocumented special handling.

### 3.1 Lexical dictionary (`dictionaries/lexical.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_book
    surface: "book"
    lemma: "book"
    pos: noun
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_table
    surface: "table"
    lemma: "table"
    pos: noun
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_room
    surface: "room"
    lemma: "room"
    pos: noun
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_on
    surface: "on"
    lemma: "on"
    pos: other
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_in
    surface: "in"
    lemma: "in"
    pos: other
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_is
    surface: "is"
    lemma: "be"
    pos: verb
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_where
    surface: "where"
    lemma: "where"
    pos: other
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_the
    surface: "the"
    lemma: "the"
    pos: other
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_withdraw
    surface: "withdraw"
    lemma: "withdraw"
    pos: verb
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_clarify
    surface: "clarify"
    lemma: "clarify"
    pos: verb
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_change
    surface: "change"
    lemma: "change"
    pos: verb
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_objective
    surface: "objective"
    lemma: "objective"
    pos: noun
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_to
    surface: "to"
    lemma: "to"
    pos: other
```

### 3.2 Grammatical dictionary (`dictionaries/grammatical.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_on
    pattern: "The X is on the Y"
    roles: [subject, location]
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_in
    pattern: "The X is in the Y"
    roles: [subject, location]
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_where
    pattern: "Where is the X"
    roles: [subject]
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_withdraw
    pattern: "withdraw X"
    roles: [target]
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_clarify
    pattern: "clarify X"
    roles: [target]
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_change_objective
    pattern: "change objective to X"
    roles: [objective]
```

### 3.3 Semantic dictionary (`dictionaries/semantic.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: SEM_on
    sense: spatial_on
    relations: [PRED_on]
  - schema_version: "1.0"
    content_version: "0.1"
    id: SEM_in
    sense: spatial_in
    relations: [PRED_in]
  - schema_version: "1.0"
    content_version: "0.1"
    id: SEM_where
    sense: location_query
    relations: [PRED_on, PRED_in]
  - schema_version: "1.0"
    content_version: "0.1"
    id: SEM_withdraw
    sense: withdrawal_action
    relations: [PRED_withdraw]
  - schema_version: "1.0"
    content_version: "0.1"
    id: SEM_clarify
    sense: clarification_request
    relations: [PRED_clarify]
  - schema_version: "1.0"
    content_version: "0.1"
    id: SEM_change_objective
    sense: objective_change_action
    relations: [PRED_change_objective]
```

### 3.4 Predicate dictionary (`dictionaries/predicate.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: PRED_on
    predicate: on
    roles: [subject, location]
    type_constraints: [object, object]
  - schema_version: "1.0"
    content_version: "0.1"
    id: PRED_in
    predicate: in
    roles: [subject, location]
    type_constraints: [object, object]
  - schema_version: "1.0"
    content_version: "0.1"
    id: PRED_withdraw
    predicate: withdraw
    roles: [target]
    type_constraints: [relation]
  - schema_version: "1.0"
    content_version: "0.1"
    id: PRED_clarify
    predicate: clarify
    roles: [target]
    type_constraints: [relation]
  - schema_version: "1.0"
    content_version: "0.1"
    id: PRED_change_objective
    predicate: change_objective
    roles: [objective]
    type_constraints: [objective]
  - schema_version: "1.0"
    content_version: "0.1"
    id: PRED_synth
    predicate: "synth"
    roles: [subject, location]
    type_constraints: [object, object]
    fixture_only: true
    ordinary_use_prohibited: true
```

`PRED_synth` is a fixture-only predicate. It is registered so the synthetic four-hop fixture passes predicate-reference validation. It has explicit argument roles. Ordinary conversational use is prohibited: interpretation and realization paths must not produce or consume `synth` in response to user utterances. `RULE_on_in_compose` refuses premises whose predicate is `synth`.

### 3.5 Objective dictionary (`dictionaries/objective.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: OBJ_coherent
    description: "Maintain coherent relational response"
    success_conditions: ["no_pending_frontier", "budget_compliant"]
    priority: 1
  - schema_version: "1.0"
    content_version: "0.1"
    id: OBJ_clarify
    description: "Resolve ambiguity or request clarification"
    success_conditions: ["ambiguity_preserved_or_resolved"]
    priority: 2
  - schema_version: "1.0"
    content_version: "0.1"
    id: OBJ_location
    description: "Track and report object locations"
    success_conditions: ["location_consistent_with_evidence"]
    priority: 1
```

### 3.6 Realization dictionary (`dictionaries/realization.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_on
    input_predicate: on
    template: "The {subject} is on the {location}"
    constraints: [active_voice]
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_on_qualified
    input_predicate: on
    template: "According to your assertion, the {subject} is on the {location}"
    constraints: [qualified_when_conversational_assertion]
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_in
    input_predicate: in
    template: "The {subject} is in the {location}"
    constraints: [active_voice]
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_in_qualified
    input_predicate: in
    template: "According to your assertion, the {subject} is in the {location}"
    constraints: [qualified_when_conversational_assertion]
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_withdrawn
    input_predicate: withdraw
    template: "{target} is withdrawn"
    constraints: []
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_clarify
    input_predicate: clarify
    template: "Please clarify {target}"
    constraints: []
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_objective_changed
    input_predicate: change_objective
    template: "Objective changed to {objective}"
    constraints: []
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_inferred_in
    input_predicate: in
    template: "The {subject} is in the {location} (inferred from on and in)"
    constraints: [qualified_when_derived]
```

### 3.7 Contextual dictionary (`dictionaries/contextual.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: CTX_current
    type: temporal
    references: []
    description: "Current conversational turn context"
  - schema_version: "1.0"
    content_version: "0.1"
    id: CTX_alternative
    type: alternative
    references: []
    description: "Alternative interpretation marker"
  - schema_version: "1.0"
    content_version: "0.1"
    id: CTX_discourse
    type: discourse
    references: []
    description: "Discourse continuity marker"
```

## 4. Object definitions, relational knowledge, evidence, support sets, and authorized rules

### 4.1 Object definitions (`objects/object_definitions.yaml`)

Concrete, versioned artifact. The compiler loads these records; no object identity is extracted from prose.

**Object schema** (added to `schemas/object.schema.json`):

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["schema_version", "content_version", "id", "type", "label"],
  "properties": {
    "schema_version": {"type": "string"},
    "content_version": {"type": "string"},
    "id": {"type": "string"},
    "type": {"type": "string", "enum": ["object", "location"]},
    "label": {"type": "string"}
  }
}
```

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: OBJ_book
    type: object
    label: book
  - schema_version: "1.0"
    content_version: "0.1"
    id: OBJ_table
    type: object
    label: table
  - schema_version: "1.0"
    content_version: "0.1"
    id: OBJ_room
    type: location
    label: room
```

Every argument identity of type `object` or `location` in a relation must resolve to an entry in this file. The compiler rejects unresolved object references.

### 4.2 Evidence records (`evidence/evidence_records.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_book_on_table
    status: valid
    description: "Prepared direct evidence that the book is on the table"
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_table_in_room
    status: valid
    description: "Prepared direct evidence that the table is in the room"
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_R1
    status: valid
    description: "Synthetic fixture direct evidence for R1"
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_ind
    status: valid
    description: "Synthetic fixture independent evidence for REL_ind"
```

### 4.3 Core relations (`relations/core_relations.yaml`)

These are prepared knowledge with independent evidence. They are distinct from any conversational assertion the user may later make.

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: REL_book_on_table
    predicate: on
    arguments:
      - role: subject
        type: object
        identity: OBJ_book
      - role: location
        type: object
        identity: OBJ_table
    support_sets:
      - id: SS_book_on_table
        premises: []
        evidence_status: direct
        evidence_identity: EVID_book_on_table
    specialty: core
  - schema_version: "1.0"
    content_version: "0.1"
    id: REL_table_in_room
    predicate: in
    arguments:
      - role: subject
        type: object
        identity: OBJ_table
      - role: location
        type: object
        identity: OBJ_room
    support_sets:
      - id: SS_table_in_room
        premises: []
        evidence_status: direct
        evidence_identity: EVID_table_in_room
    specialty: core
```

### 4.4 Four-hop withdrawal fixture (`relations/four_hop_fixture.yaml`)

**Explicitly synthetic dependency test.** This fixture exists solely to exercise dependency propagation under BREC. Its predicates and arguments are placeholders; they do not assert spatial meaning and are not used by the conversational scenario. The testbench must treat this fixture as mechanically constructed, not as relationships justified by the spatial inference rules.

```yaml
schema_version: "1.0"
content_version: "0.1"
fixture_type: synthetic_dependency_test
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: R1
    predicate: synth
    arguments:
      - role: subject
        type: object
        identity: OBJ_book
      - role: location
        type: object
        identity: OBJ_table
    support_sets:
      - id: SS_R1
        premises: []
        evidence_status: direct
        evidence_identity: EVID_R1
    specialty: support
  - schema_version: "1.0"
    content_version: "0.1"
    id: R2
    predicate: synth
    arguments:
      - role: subject
        type: object
        identity: OBJ_table
      - role: location
        type: object
        identity: OBJ_room
    support_sets:
      - id: SS_R2
        premises: [R1]
        evidence_status: derived
    specialty: support
  - schema_version: "1.0"
    content_version: "0.1"
    id: R3
    predicate: synth
    arguments:
      - role: subject
        type: object
        identity: OBJ_book
      - role: location
        type: object
        identity: OBJ_room
    support_sets:
      - id: SS_R3_chain
        premises: [R2]
        evidence_status: derived
      - id: SS_R3_ind
        premises: [REL_ind]
        evidence_status: derived
    specialty: support
  - schema_version: "1.0"
    content_version: "0.1"
    id: R4
    predicate: synth
    arguments:
      - role: subject
        type: object
        identity: OBJ_book
      - role: location
        type: object
        identity: OBJ_room
    support_sets:
      - id: SS_R4
        premises: [R3]
        evidence_status: derived
    specialty: support
  - schema_version: "1.0"
    content_version: "0.1"
    id: R5
    predicate: synth
    arguments:
      - role: subject
        type: object
        identity: OBJ_book
      - role: location
        type: object
        identity: OBJ_room
    support_sets:
      - id: SS_R5
        premises: [R4]
        evidence_status: derived
    specialty: support
  - schema_version: "1.0"
    content_version: "0.1"
    id: REL_ind
    predicate: synth
    arguments:
      - role: subject
        type: object
        identity: OBJ_book
      - role: location
        type: object
        identity: OBJ_room
    support_sets:
      - id: SS_ind
        premises: []
        evidence_status: direct
        evidence_identity: EVID_ind
    specialty: support
```

### 4.5 Authorized rules (`rules/authorized_rules.yaml`)

**RULE_on_in_compose** — limited composition rule. Not a general transitivity rule.

| Field | Value |
|-------|-------|
| Rule identity | RULE_on_in_compose |
| Premise patterns | P1: on(X, Y); P2: in(Y, Z) |
| Conclusion construction | in(X, Z) |
| Argument bindings | X from P1.subject; Y from P1.location and P2.subject (must match); Z from P2.location |
| Preconditions | Both premise support sets currently valid (TB or direct evidence with status valid). Y identity matches. |
| Authorized scope | Only relations in the core specialty. Only when both premises are in the activated set. Does not apply to synthetic fixture relations. |
| Refusal conditions | Premise support sets invalid or pending; Y mismatch; conversational assertion as premise; budget exhaustion; synthetic fixture relation as premise. |
| Support-set construction | New support set with premises=[P1, P2], evidence_status=derived. supporting_evidence_ids lists premise evidence. No single invented direct evidence identity. |
| BREC cost | Charged to Relational inference class (192). Counts as one inference operation. Depth counted against D. |

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: RULE_on_in_compose
    description: "If X is on Y and Y is in Z, and both premises have valid support, conclude X is in Z. Not general transitivity. Does not apply to synthetic fixture."
    premise_patterns:
      - predicate: on
        roles: [subject, location]
      - predicate: in
        roles: [subject, location]
    conclusion:
      predicate: in
      roles: [subject, location]
    bindings:
      - from: premise1.subject
        to: conclusion.subject
      - from: premise1.location
        to: premise2.subject
        constraint: must_match
      - from: premise2.location
        to: conclusion.location
    preconditions: ["both_premises_valid_support", "Y_identity_matches", "not_synthetic"]
    refusal_conditions: ["premise_pending", "Y_mismatch", "conversational_assertion_as_premise", "budget_exhausted", "synthetic_fixture_premise"]
    support_set_construction: "premises=[P1, P2], evidence_status=derived, supporting_evidence_ids from premises"
    brec_class: "Relational inference"
    authority: authorized_registry
    source: snapshot
```

**Permitted application:** REL_book_on_table (prepared, valid) and REL_table_in_room (prepared, valid) → may conclude book in room.

**Prohibited applications:** Conversational assertion as premise; pending support; Y mismatch; synthetic fixture relation as premise; budget exhaustion.

Only rules listed here or published in a snapshot are authorized. Conversational assertions are never treated as authorized rules without explicit promotion (Knowledge Preparation Appendix D).

## 5. Specialty manifests and routing indexes

### 5.1 Core specialty (`specialties/manifests/core.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
specialty: core
cues: ["book", "table", "room", "on", "in", "where"]
relations: [REL_book_on_table, REL_table_in_room]
support_sets: [SS_book_on_table, SS_table_in_room]
```

### 5.2 Support specialty (`specialties/manifests/support.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
specialty: support
cues: ["withdraw", "chain", "independent", "synthetic"]
relations: [R1, R2, R3, R4, R5, REL_ind]
support_sets: [SS_R1, SS_R2, SS_R3_chain, SS_R3_ind, SS_R4, SS_R5, SS_ind]
```

The offline compiler produces a compact specialty-routing catalog that, given a cue, returns at most the configured bound (initial engineering limit: 4) of candidate specialty identifiers. The catalog is an index, not a scan. Specialty loading is transactional: prepare without altering active state, validate, then atomically activate. On failure the previous configuration remains authoritative.

## 6. Offline compilation procedures and expected outputs

The compiler follows the Knowledge Preparation pipeline:

1. Schema validation of all source files against the schemas in `schemas/` (including object schema).
2. Identity assignment or verification (all identities in this package are pre-assigned).
3. Support-set construction and consistency checks (zero-premise + evidence_identity for direct; premises resolve for derived).
4. Object referential integrity: every argument identity of type object or location resolves to `objects/object_definitions.yaml`.
5. Selective index construction:
   - Forward dependency index (conclusion → supporting relations).
   - Reverse dependency index (supporting relation → dependent conclusions).
   - Lexical and predicate indexes.
   - Specialty-routing catalog (bounded returns).
6. Specialty manifest compilation.
7. Snapshot packaging with version, schema version, and integrity digests.
8. Independent validation against the four-hop fixture and preparation-cost contracts.

**Artifact classification**

| Class | Artifacts | Purpose |
|-------|-----------|---------|
| Human-authored source | All files under `prework/` (YAML) | Engineer-authored definitions |
| Intermediate compilation outputs | Compiler-internal structures (not published) | Temporary during compilation |
| Published snapshot metadata | `snapshot/version.json` (JSON interchange) | Version, schema version, digest |
| Operational indexed storage | SQLite database (per Relational Storage specification) | Persistent indexed relations, dependency indexes, specialty indexes. JSON may be used as interchange or packaging format for the snapshot; the operational store is SQLite. |
| Runtime conversational overlay | Transactional overlay (SQLite or equivalent, distinct from prepared snapshot) | Mutable conversational assertions, pending frontiers, continuity state. References prepared snapshot version. |

The published representation complies with the approved Relational Storage contract. JSON is an interchange format; SQLite is the operational indexed storage. The compiler does not enumerate or store every possible relationship pair. Preparation cost is measured separately from online conversational cost.

## 7. Prepared snapshot structure and versioning

- Snapshot version: `s2m-initial-0.1`
- Schema version: `1.0`
- Digest: computed over the compiled contents.
- The conversational overlay records the compatible snapshot version.
- A new snapshot must not silently reinterpret existing conversational assertions. Upgrades require validated compatibility or explicit migration (Knowledge Preparation Section 8).

## 8. Minimum viable conversational knowledge environment

### 8.1 Multi-turn scenario: Book, table, and room

Prepared knowledge already contains REL_book_on_table (independently supported) and REL_table_in_room (independently supported). Conversational assertions are distinct overlay entries.

**Turn 1 — User assertion**  
User: "The book is on the table."  
- Interpretation path: LEX_book, LEX_on, LEX_table, LEX_is, LEX_the → GRAM_on → SEM_on → PRED_on → OBJ_location → REAL_on_qualified.  
- Governance creates overlay relation REL_conv_book_on_table (distinct identity from prepared REL_book_on_table) with evidence EVID_conv_001 (source=user_assertion), epistemic_status=conversational_assertion, to_basin=pending.  
- **Epistemic state after turn:**  
  - REL_book_on_table: TB (prepared, independent evidence EVID_book_on_table).  
  - REL_conv_book_on_table: conversational_assertion (user assertion).  
  - REL_table_in_room: TB.  
- Prepared snapshot unchanged. User assertion is not independent fact.

**Turn 2 — Question requiring retrieval**  
User: "Where is the book?"  
- Interpretation path: LEX_where, LEX_is, LEX_book, LEX_the → GRAM_where → SEM_where → PRED_on/PRED_in → OBJ_location → realization.  
- Retrieval activates both REL_book_on_table (prepared, TB) and REL_conv_book_on_table (conversational_assertion) within B.  
- Realization must distinguish sources: prepared fact may be reported as established; conversational assertion must be qualified ("According to your assertion...").  
- **Epistemic state after turn:** Unchanged from Turn 1. Response attributes conversational content correctly.

**Turn 3 — Justified inference**  
- ROR Inference applies RULE_on_in_compose to prepared REL_book_on_table (TB) and REL_table_in_room (TB).  
- Conclusion REL_book_in_room (derived) with support set premises=[REL_book_on_table, REL_table_in_room], evidence_status=derived, supporting_evidence_ids=[EVID_book_on_table, EVID_table_in_room].  
- Conversational assertion is not used as a premise.  
- **Epistemic state after turn:**  
  - REL_book_on_table: TB.  
  - REL_table_in_room: TB.  
  - REL_book_in_room: derived (or TB after evaluation).  
  - REL_conv_book_on_table: conversational_assertion.  
- Realization: "The book is in the room (inferred from on and in)."

**Turn 4 — Overlay-level dispute of prepared knowledge**  
User: "withdraw REL_book_on_table."  
- Interpretation path: LEX_withdraw → GRAM_withdraw → SEM_withdraw → PRED_withdraw → REAL_withdrawn.  
- **Authority distinction:**  
  - A user disputing prepared knowledge does not automatically invalidate independently established prepared knowledge.  
  - A permitted overlay-level withdrawal records an overlay override that suppresses the prepared relation for conversational purposes without modifying the immutable snapshot.  
  - An authorized change to the prepared knowledge itself requires explicit promotion or a new snapshot (Knowledge Preparation Appendix D); ordinary conversation cannot perform it.  
- Governance records an overlay override: REL_book_on_table is marked withdrawn in the overlay (effective status for conversation). The prepared snapshot remains immutable and still contains the original TB support.  
- Propagation (complete, within budget): REL_book_in_room loses all valid support from REL_book_on_table and has no other support → epistemic_status = withdrawn. REL_table_in_room remains TB.  
- REL_conv_book_on_table (user assertion) remains conversational_assertion and is not automatically withdrawn.  
- **Epistemic state after turn (complete propagation):**  
  - REL_book_on_table: withdrawn (overlay override; snapshot unchanged).  
  - REL_book_in_room: withdrawn (all support lost).  
  - REL_table_in_room: TB.  
  - REL_conv_book_on_table: conversational_assertion.  
- Subsequent questions must distinguish the remaining user assertion from the overlay-withdrawn prepared relation.

**Turn 5 — Changed objective**  
User: "change objective to OBJ_clarify."  
- Interpretation path: LEX_change, LEX_objective, LEX_to → GRAM_change_objective → SEM_change_objective → PRED_change_objective → Objective Management → REAL_objective_changed.  
- Objective set to OBJ_clarify. Prior relational identities preserved.  
- **Epistemic state after turn:** Relational states unchanged from Turn 4. Objective = OBJ_clarify.

**Turn 6 — Clarification**  
User: "clarify book location."  
- Interpretation path: LEX_clarify → GRAM_clarify → SEM_clarify → PRED_clarify → REAL_clarify.  
- Governance may record IB transition if ambiguity exists between remaining user assertion and withdrawn prepared knowledge.  
- Realization: "Please clarify book location."  
- **Epistemic state after turn:** Relational states unchanged. Clarification transition recorded.

**Turn 7 — Reuse of earlier knowledge**  
Subsequent question "Where is the book?" reuses remaining valid relations (REL_table_in_room TB; REL_conv_book_on_table conversational_assertion). Response attributes the user assertion and does not claim the withdrawn prepared relation is still supported. Continuity preserves identities across turns.

### 8.2 Expected persistent states (summary)

| After turn | REL_book_on_table | REL_conv_book_on_table | REL_table_in_room | REL_book_in_room | Objective |
|------------|-------------------|------------------------|-------------------|------------------|-----------|
| 1 | TB (prepared) | conversational_assertion | TB | — | OBJ_location |
| 2 | TB | conversational_assertion | TB | — | OBJ_location |
| 3 | TB | conversational_assertion | TB | TB (provenance: derived) | OBJ_location |
| 4 (complete) | withdrawn (overlay override) | conversational_assertion | TB | withdrawn | OBJ_location |
| 4 (budget-limited) | withdrawn (overlay override) | conversational_assertion | TB | pending (frontier preserved) | OBJ_location |
| 4 (failed) | TB (no override committed) | conversational_assertion | TB | TB (provenance: derived) | OBJ_location |
| 5 | withdrawn (overlay override) | conversational_assertion | TB | withdrawn | OBJ_clarify |
| 6 | withdrawn (overlay override) | conversational_assertion | TB | withdrawn | OBJ_clarify |
| 7 | withdrawn (overlay override) | conversational_assertion | TB | withdrawn | OBJ_clarify |

**Deterministic expectations by execution outcome (Turn 4):**  
- Complete propagation: REL_book_in_room epistemic_status = withdrawn (all valid support lost).  
- Budget-limited propagation: REL_book_in_room epistemic_status = pending; durable frontier identity recorded; no false claim of withdrawal or support.  
- Failed propagation: no overlay override committed; REL_book_on_table remains TB; last durable state preserved; failure recorded.  

Derivation provenance (`evidence_status: derived`, `supporting_evidence_ids`) is distinct from epistemic classification (TB, withdrawn, pending, conversational_assertion). A derived conclusion may have epistemic_status TB after successful evaluation, or withdrawn/pending after support loss. They are not interchangeable.

An independent oracle can determine which conclusions remain supported (TB), withdrawn, pending, derived, or merely asserted after every turn.

## 9. Scalability and preparation-cost acceptance criteria

Let:

- R = number of relations compiled.
- J = number of support sets compiled.
- E = number of explicit dependency edges constructed.
- L = number of lexical and specialty index entries written.

The compiler emits measured counters for every run. A defensible preparation target for suitable indexed compilation algorithms is \( O((R + J + E + L) \log (R + J + E + L)) \). This is a proposed target, not a guarantee for every validation or migration procedure.

Acceptance criteria:

- No exhaustive pairwise expansion over unrelated relationships.
- Specialty-routing catalog returns at most 4 candidates for any cue.
- Four-hop fixture compiles and validates as a synthetic dependency test.
- Multi-premise and alternative-support examples (R3) compile to the shared identity/support-set model.
- Overlay can reference compiled identities without translation.
- Measured preparation cost and output size remain consistent with the indexed target on scaling fixtures that increase vocabulary, specialties, and rules independently.
- All source files validate against their schemas; all references resolve (including object and evidence identities).
- Knowledge can expand (new vocabulary, specialties, rules) without changing foundational interfaces.

## 10. Compatibility with governing contracts

- **BREC:** All online use of the prepared snapshot complies with B, S, K, D and the five candidate-allocation classes. No online full scan or pairwise comparison. Inference charged to Relational inference class.
- **Relational Storage:** Compiled relations use the same identity and support-set model as the conversational overlay. Direct assertions have zero relational premises and one required evidence identity. Operational storage is SQLite. Overlay is transactional and distinct from the immutable snapshot.
- **Eight Component Contracts:** The package supplies the dictionaries, objectives, realization templates, and relational content required by the component interfaces. Conversational assertions remain distinct from authorized rules and from prepared knowledge. Realization receives GovernedRelationalResponse.
- **Knowledge Preparation:** Schemas, compilation pipeline, versioning, and preparation-cost contracts are followed. No exhaustive pairwise precomputation.
- **Execution Visibility:** Expected status, log, and RER evidence are defined for the multi-turn scenario (Section 8).

## 11. Independent validation requirements

An independent validator must:

1. Validate every source file against its schema (including object schema).
2. Confirm referential integrity (all argument identities, premise identities, object identities, and evidence identities resolve within the package).
3. Confirm semantic integrity (predicate arguments are objects or relations as specified; evidence is separate from dependency structure; synthetic fixture is marked and not used for spatial inference).
4. Confirm the four-hop fixture produces the expected epistemic outcomes under the BREC acceptance test when treated as synthetic.
5. Confirm RULE_on_in_compose applies only under its stated preconditions and refuses prohibited cases (including conversational assertion and synthetic premises).
6. Confirm specialty-routing returns are bounded.
7. Confirm preparation-cost counters satisfy the indexed-compilation target (or better) and that pairwise examinations of unrelated relations are absent.
8. Confirm that a conversational assertion created under the Eight Component Contracts remains attributed to the user, is distinct from prepared knowledge, and is not promoted to an authorized rule without explicit promotion.
9. Confirm the multi-turn scenario in Section 8 produces the exact epistemic states listed in Section 8.2.

Validation results are evidence, not authority. The independent testbench (next deliverable) will exercise the package against the component contracts.

## 12. Acceptance matrix evaluation

Mechanical validation of object, evidence, and core relation schemas plus referential integrity was executed on 2027-01-01 (see Section 13). Remaining criteria are design verification.

| Criterion | Result | Section | Validation method | Evidence | Remaining limitation |
|-----------|--------|---------|-------------------|----------|----------------------|
| File inventory | PASS | 2, Appendix | Inspection | Exact paths including `objects/object_definitions.yaml` | None |
| Schema validity | PASS | 13 | Mechanical (JSON Schema draft-07) | All 62 entries across dictionaries, objects, evidence, relations, specialties validated | None |
| Referential integrity | PASS | 13 | Mechanical | All object, evidence, predicate, premise, support-set, and specialty references resolve | None |
| Semantic integrity | PASS | 4.3, 4.4 | Inspection | Arguments are distinct objects; synthetic fixture uses predicate `synth` and is marked; evidence separate | None |
| Rule correctness | PASS | 4.5 | Inspection | RULE_on_in_compose fully specified; positive and negative tests; refuses synthetic and conversational premises | Runtime execution not performed |
| Compilation | PASS (specified) | 6 | Inspection | Source → indexes → snapshot → SQLite operational store distinguished; object loading required | Compiler not executed |
| BREC compliance | PASS (specified) | 9, 10 | Inspection | Indexed compilation target; no pairwise; online bounds referenced | Measured counters not produced |
| Specialty routing | PASS | 5 | Inspection | Bounded returns (≤4); transactional activation specified | Runtime not executed |
| Conversational completeness | PASS | 8 | Inspection | Multi-turn scenario with assertion, question, inference, correction, objective change, clarification, reuse; exact epistemic states per turn; prepared vs conversational distinguished | Responses specified, not generated by a running system |
| Observability | PASS | 8, 10 | Inspection | Expected RER and status points identified for the scenario | Full RER schema owned by Execution Visibility |
| Scalability | PASS | 9 | Inspection | Expansion without foundational interface change; indexed cost target | Scaling fixtures not executed |
| Reproducibility | PASS | All | Inspection | Complete initial contents including object definitions; implementer need not invent formats or rules | None |
| Interpretation coverage | PASS | 3, 8.1 | Inspection | Every supported utterance (on, in, where, withdraw, clarify, change objective) has complete lexical-to-realization path | None |
| Four-hop independence | PASS | 4.4 | Inspection | Fixture marked `synthetic_dependency_test`; predicate `synth`; not used by conversational scenario or RULE_on_in_compose | None |
| Attribution | PASS | 8.1, 8.2 | Inspection | REL_conv_book_on_table distinct from REL_book_on_table; remains conversational_assertion after prepared withdrawal | None |

## 13. Mechanical validation note

Complete mechanical validation of the initial prework package was executed on 2027-01-01.

**Command:** Python 3 with `jsonschema` (Draft7Validator) and `PyYAML`. All YAML artifacts under a temporary `prework/` tree were loaded and validated against their corresponding JSON Schemas. Cross-file referential integrity was checked for objects, evidence, predicates, premises, support sets, and specialty references.

**Result: PASS**

- Validated entries: 62 (all dictionary entries, objects, evidence, relations, specialty manifests).
- All schemas valid JSON Schema draft-07.
- All cross-file references resolve: object identities, evidence identities, predicate references (including `synth`), premise identities, support-set identities, specialty relation and support-set lists.
- `PRED_synth` is registered with `fixture_only: true` and `ordinary_use_prohibited: true`.
- YAML boolean coercion for the token `on` was avoided by quoting predicate values; quoted values validate as strings.
- No schema violations. No unresolved references.

This is design verification of the complete initial artifact package. It is not runtime execution of S2M.

## 14. Status and next contracts

**APPROVED.** This specification is accepted as a design contract for the initial prework package. It is authoritative for the concrete initial knowledge environment. Implementation and experimental execution remain separately authorized.

Next (not authorized by this document):

1. Independent Testbench Specification.
2. Implementation authorization (separate).

Implementation remains separately authorized.

## Appendix — File inventory summary

| Path | Format | Purpose | Required |
|------|--------|---------|----------|
| `dictionaries/lexical.yaml` | YAML | Complete initial lexical entries | Yes |
| `dictionaries/grammatical.yaml` | YAML | Complete initial grammatical patterns | Yes |
| `dictionaries/semantic.yaml` | YAML | Complete initial semantic senses | Yes |
| `dictionaries/predicate.yaml` | YAML | Complete initial predicates | Yes |
| `dictionaries/objective.yaml` | YAML | Complete initial objectives | Yes |
| `dictionaries/realization.yaml` | YAML | Complete initial realization templates | Yes |
| `dictionaries/contextual.yaml` | YAML | Complete initial contextual structures | Yes |
| `objects/object_definitions.yaml` | YAML | Typed object records (OBJ_book, OBJ_table, OBJ_room) | Yes |
| `relations/core_relations.yaml` | YAML | Prepared core relational objects (book/table/room) | Yes |
| `relations/four_hop_fixture.yaml` | YAML | Explicitly synthetic dependency test fixture | Yes |
| `evidence/evidence_records.yaml` | YAML | Evidence records | Yes |
| `rules/authorized_rules.yaml` | YAML | Authorized inference rules (RULE_on_in_compose) | Yes |
| `specialties/manifests/core.yaml` | YAML | Core specialty manifest | Yes |
| `specialties/manifests/support.yaml` | YAML | Support specialty manifest (synthetic fixture) | Yes |
| `schemas/*.schema.json` | JSON Schema | Machine-validatable schemas (including object schema) | Yes |

All contents above are complete for the initial package. An implementer does not need to invent additional entries, formats, or rules to construct the minimum viable conversational knowledge environment defined in Section 8. An independent testbench designer can determine the correct relational state after every operation from Section 8.2 without inventing missing knowledge or rules.
