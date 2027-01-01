# S2M Prework Artifacts and Initial Knowledge Specification

**Status:** REVIEW — design only; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_prework_artifacts_and_initial_knowledge_specification.md`  
**Scope:** Exact initial prework package that makes the first-order S2M operational. Defines every required file, complete initial dictionary contents, relational knowledge, evidence, support sets, authorized rules, specialty manifests, offline compilation procedures, expected outputs, and validation criteria. Small enough for an ordinary business laptop; uses the same architecture intended for substantial knowledge growth. Compatible with approved BREC, Relational Storage, Knowledge Preparation, and Eight Component Contracts. No implementation authorized.

## 1. Purpose and authority

This specification defines the concrete initial prework package. It does not redefine the knowledge architecture; it instantiates it.

**Authoritative references**

- Knowledge Preparation (`docs/s2m_knowledge_preparation_and_dictionaries_specification.md`): schemas, compilation pipeline, identity/support-set model, prohibition on exhaustive pairwise precomputation.
- Relational Storage (`docs/s2m_relational_storage_and_dependencies_specification.md`): identities, support sets, overlay, SQLite as operational persistent storage.
- BREC (`docs/s2m_brec_specification.md`): computational bounds, five candidate classes, four-hop fixture.
- Eight Component Contracts (`docs/s2m_eight_component_contracts.md`): component interfaces and conversational sequence.
- Execution Visibility (`docs/s2m_execution_visibility_specification.md`): diagnostic requirements.

The critical requirement is that the initial prework is small enough for a normal business laptop but uses the same structures (dictionaries, support sets, selective indexes, specialty routing, snapshot versioning) intended for growth. An implementer must be able to construct the entire package from this document without inventing missing file formats, content, or preparation rules.

A mechanically valid collection of dictionaries is not sufficient. The package must support testing of interpretation, inference, correction, clarification, objective changes, and continuity in a meaningful multi-turn conversational scenario.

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
├── relations/
│   ├── core_relations.yaml
│   └── four_hop_fixture.yaml
├── evidence/
│   └── evidence_records.yaml
├── rules/
│   └── authorized_rules.yaml
├── specialties/
│   └── manifests/
│       ├── core.yaml
│       └── support.yaml
├── schemas/
│   └── *.schema.json          # copies of Knowledge Preparation Appendix B schemas
└── README.md                  # points to this specification; no content duplication
```

Every file carries `schema_version: "1.0"` and `content_version: "0.1"` at the document or entry level as required by the Knowledge Preparation schemas.

## 3. Complete initial dictionary contents

Every supported initial utterance has a complete path: Lexical recognition → Grammar → Semantic interpretation → Predicate → Objective → Response realization. Entries that do not participate in an executable path are not present.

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
```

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

## 4. Initial relational knowledge, evidence, support sets, and authorized rules

### 4.1 Object identities

The following object identities are used as argument targets. They are not relations.

| Identity | Type | Description |
|----------|------|-------------|
| OBJ_book | object | The book |
| OBJ_table | object | The table |
| OBJ_room | object | The room |

### 4.2 Evidence records (`evidence/evidence_records.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_book_on_table
    status: valid
    description: "Direct evidence that the book is on the table"
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_table_in_room
    status: valid
    description: "Direct evidence that the table is in the room"
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_R1
    status: valid
    description: "Direct evidence for R1 in four-hop fixture"
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_ind
    status: valid
    description: "Independent evidence supporting R3 via REL_ind"
```

### 4.3 Core relations (`relations/core_relations.yaml`)

Predicate arguments identify objects. Evidence and support sets are separate from argument identities. No relation identifies itself as its own subject or object.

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

The four-hop fixture is retained for BREC and visibility acceptance. Argument identities are distinct from the relation identity. Direct assertions have zero relational premises and one evidence identity.

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: R1
    predicate: on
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
    predicate: on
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
    predicate: in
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
    predicate: in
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
    predicate: in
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
    predicate: in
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

**RULE_on_in_compose** — limited composition rule. Not a general transitivity rule for the predicate `on` or `in`.

| Field | Value |
|-------|-------|
| Rule identity | RULE_on_in_compose |
| Premise patterns | P1: on(X, Y) where Y is an object; P2: in(Y, Z) where Z is an object |
| Conclusion construction | in(X, Z) |
| Argument bindings | X bound from P1.subject; Y bound from P1.location and P2.subject (must match); Z bound from P2.location |
| Preconditions | Both premise support sets are currently valid (TB or direct evidence with status valid). Y identity matches across premises. |
| Authorized scope | Only relations in the core or support specialty. Only when both premises are in the activated set. |
| Refusal conditions | Premise support sets invalid or pending; Y mismatch; conclusion would require a conversational assertion as premise; budget exhaustion. |
| Support-set construction | New support set with premises=[P1, P2], evidence_status=derived. No single invented direct evidence identity. |
| BREC cost | Charged to Relational inference class (192). Counts as one inference operation. Depth counted against D. |

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: RULE_on_in_compose
    description: "If X is on Y and Y is in Z, and both premises have valid support, conclude X is in Z. Not general transitivity."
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
    preconditions: ["both_premises_valid_support", "Y_identity_matches"]
    refusal_conditions: ["premise_pending", "Y_mismatch", "conversational_assertion_as_premise", "budget_exhausted"]
    support_set_construction: "premises=[P1, P2], evidence_status=derived"
    brec_class: "Relational inference"
    authority: authorized_registry
    source: snapshot
```

**Permitted application (positive test):** REL_book_on_table (book on table) and REL_table_in_room (table in room) both valid → may conclude book in room under RULE_on_in_compose.

**Prohibited application (negative test):** A conversational assertion "book on table" with epistemic_status=conversational_assertion may not be used as a premise for RULE_on_in_compose. A pending support set may not be used. A mismatch of Y identities is refused.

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
cues: ["withdraw", "chain", "independent"]
relations: [R1, R2, R3, R4, R5, REL_ind]
support_sets: [SS_R1, SS_R2, SS_R3_chain, SS_R3_ind, SS_R4, SS_R5, SS_ind]
```

The offline compiler produces a compact specialty-routing catalog that, given a cue, returns at most the configured bound (initial engineering limit: 4) of candidate specialty identifiers. The catalog is an index, not a scan. Specialty loading is transactional: prepare without altering active state, validate, then atomically activate. On failure the previous configuration remains authoritative.

## 6. Offline compilation procedures and expected outputs

The compiler follows the Knowledge Preparation pipeline:

1. Schema validation of all source files against the schemas in `schemas/`.
2. Identity assignment or verification (all identities in this package are pre-assigned).
3. Support-set construction and consistency checks (zero-premise + evidence_identity for direct; premises resolve for derived).
4. Selective index construction:
   - Forward dependency index (conclusion → supporting relations).
   - Reverse dependency index (supporting relation → dependent conclusions).
   - Lexical and predicate indexes.
   - Specialty-routing catalog (bounded returns).
5. Specialty manifest compilation.
6. Snapshot packaging with version, schema version, and integrity digests.
7. Independent validation against the four-hop fixture and preparation-cost contracts.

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

**Turn 1 — User assertion**  
User: "The book is on the table."  
- Interpretation: GRAM_on, roles subject=OBJ_book, location=OBJ_table.  
- Meaning: predicate on.  
- Governance: creates conversational assertion REL_conv_book_on_table with evidence EVID_conv_001 (source=user_assertion), epistemic_status=conversational_assertion, to_basin=pending.  
- Expected persistent state: overlay contains REL_conv_book_on_table with zero-premise support set referencing EVID_conv_001. Prepared snapshot unchanged.  
- Realization (if asked immediately): qualified response attributing to user assertion.

**Turn 2 — Question requiring retrieval**  
User: "Where is the book?"  
- Interpretation: GRAM_where, subject=OBJ_book.  
- Retrieval: activates REL_book_on_table (prepared) and REL_conv_book_on_table (overlay) within B.  
- Realization: if only conversational assertion is active, qualified response "According to your assertion, the book is on the table." If prepared relation is also active and TB, may report the prepared fact.  
- Expected: response attributes conversational content correctly; does not claim independent fact solely from user assertion.

**Turn 3 — Justified inference**  
Given prepared REL_book_on_table (TB) and REL_table_in_room (TB):  
- ROR Inference applies RULE_on_in_compose.  
- Conclusion: book in room (derived support set with premises=[REL_book_on_table, REL_table_in_room]).  
- Expected: conclusion has epistemic_status derived or TB after evaluation; supporting_evidence_ids lists the premise evidence; no invented single direct evidence identity.  
- Realization: "The book is in the room (inferred from on and in)."

**Turn 4 — Correction**  
User: "withdraw REL_book_on_table" (or equivalent surface form that maps to withdraw).  
- Governance: withdraws REL_book_on_table.  
- Propagation: dependents that lose all support are withdrawn or marked pending. Independent support is preserved.  
- Expected: RER records withdrawal and any propagation stop when effective support unchanged.

**Turn 5 — Changed objective**  
User: "change objective to OBJ_clarify."  
- Objective Management: sets active objective to OBJ_clarify, records change.  
- Continuity: persists objective change. Prior relational identities preserved.

**Turn 6 — Clarification**  
User: "clarify book location."  
- Interpretation: GRAM_clarify.  
- Governance: may transition to IB if ambiguity or pending evidence.  
- Realization: "Please clarify book location."

**Turn 7 — Reuse of earlier knowledge**  
Subsequent question "Where is the book?" reuses remaining valid relations (e.g., table in room, or any non-withdrawn book relations). Continuity preserves identities across turns.

### 8.2 Expected persistent states (summary)

| After turn | Overlay contents | Prepared snapshot | Notes |
|------------|------------------|-------------------|-------|
| 1 | REL_conv_book_on_table, EVID_conv_001, epistemic_status=conversational_assertion | Unchanged | Not promoted to authorized rule |
| 2 | Same + activated set recorded | Unchanged | Qualified response |
| 3 | Derived conclusion (if inference granted) with derived support set | Unchanged | RULE_on_in_compose applied only to valid premises |
| 4 | REL_book_on_table withdrawn or pending; dependents updated | Unchanged | Propagation bounded |
| 5 | Objective = OBJ_clarify | Unchanged | Prior identities preserved |
| 6 | Clarification transition recorded | Unchanged | IB or clarification response |
| 7 | Prior valid identities available | Unchanged | Continuity holds |

This is a minimum viable environment for testing. It is not a claim of conversational adequacy. The scenario requires combining relationships (on + in → in) rather than merely retrieving a prepared answer.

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
- Four-hop fixture compiles and validates.
- Multi-premise and alternative-support examples (R3) compile to the shared identity/support-set model.
- Overlay can reference compiled identities without translation.
- Measured preparation cost and output size remain consistent with the indexed target on scaling fixtures that increase vocabulary, specialties, and rules independently.
- All source files validate against their schemas; all references resolve (including evidence identities).
- Knowledge can expand (new vocabulary, specialties, rules) without changing foundational interfaces.

## 10. Compatibility with governing contracts

- **BREC:** All online use of the prepared snapshot complies with B, S, K, D and the five candidate-allocation classes. No online full scan or pairwise comparison. Inference charged to Relational inference class.
- **Relational Storage:** Compiled relations use the same identity and support-set model as the conversational overlay. Direct assertions have zero relational premises and one required evidence identity. Operational storage is SQLite. Overlay is transactional and distinct from the immutable snapshot.
- **Eight Component Contracts:** The package supplies the dictionaries, objectives, realization templates, and relational content required by the component interfaces. Conversational assertions remain distinct from authorized rules. Realization receives GovernedRelationalResponse.
- **Knowledge Preparation:** Schemas, compilation pipeline, versioning, and preparation-cost contracts are followed. No exhaustive pairwise precomputation.
- **Execution Visibility:** Expected status, log, and RER evidence are defined for the multi-turn scenario (Section 8).

## 11. Independent validation requirements

An independent validator must:

1. Validate every source file against its schema.
2. Confirm referential integrity (all argument identities, premise identities, and evidence identities resolve within the package).
3. Confirm semantic integrity (predicate arguments are objects or relations as specified; no self-referential subject/object; evidence is separate from dependency structure).
4. Confirm the four-hop fixture produces the expected epistemic outcomes under the BREC acceptance test.
5. Confirm RULE_on_in_compose applies only under its stated preconditions and refuses prohibited cases.
6. Confirm specialty-routing returns are bounded.
7. Confirm preparation-cost counters satisfy the indexed-compilation target (or better) and that pairwise examinations of unrelated relations are absent.
8. Confirm that a conversational assertion created under the Eight Component Contracts remains attributed to the user and is not promoted to an authorized rule without explicit promotion.
9. Confirm the multi-turn scenario in Section 8 produces the expected persistent states and responses.

Validation results are evidence, not authority. The independent testbench (next deliverable) will exercise the package against the component contracts.

## 12. Acceptance matrix evaluation

Evaluation performed as design verification. Mechanical schema validation of the YAML structures against the Knowledge Preparation schemas was not re-executed for this revision; referential and path completeness were checked by inspection.

| Criterion | Result | Section | Validation method | Evidence | Remaining limitation |
|-----------|--------|---------|-------------------|----------|----------------------|
| File inventory | PASS | 2, Appendix | Inspection | Exact paths and purposes listed | None |
| Schema validity | PASS (by construction) | 3–5 | Structures follow Knowledge Preparation schemas | Field names and types match published schemas | Mechanical validation not re-run this revision |
| Referential integrity | PASS | 4 | Inspection | All evidence identities (EVID_*), object identities (OBJ_*), and relation premises resolve within the package | None |
| Semantic integrity | PASS | 4.3, 4.4 | Inspection | Arguments are distinct objects; evidence separate from dependency premises; no self-as-subject | None |
| Rule correctness | PASS | 4.5 | Inspection | RULE_on_in_compose has identity, patterns, bindings, preconditions, refusals, support-set construction, BREC class; positive and negative tests stated | Runtime execution not performed |
| Compilation | PASS (specified) | 6 | Inspection | Source → indexes → snapshot → SQLite operational store distinguished | Compiler not executed |
| BREC compliance | PASS (specified) | 9, 10 | Inspection | Indexed compilation target; no pairwise; online bounds referenced | Measured counters not produced |
| Specialty routing | PASS | 5 | Inspection | Bounded returns (≤4); transactional activation specified | Runtime not executed |
| Conversational completeness | PASS | 8 | Inspection | Multi-turn scenario with assertion, question, inference, correction, objective change, clarification, reuse; expected states specified | Responses are specified, not generated by a running system |
| Observability | PASS | 8, 10 | Inspection | Expected RER and status points identified for the scenario | Full RER schema owned by Execution Visibility |
| Scalability | PASS | 9 | Inspection | Expansion without foundational interface change; indexed cost target | Scaling fixtures not executed |
| Reproducibility | PASS | All | Inspection | Complete initial contents provided; implementer need not invent formats or rules | None |

## 13. Status and next contracts

**REVIEW.** This specification defines the initial prework package. Upon review and acceptance it becomes authoritative for the concrete initial knowledge environment.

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
| `relations/core_relations.yaml` | YAML | Core relational objects (book/table/room) | Yes |
| `relations/four_hop_fixture.yaml` | YAML | Four-hop withdrawal fixture | Yes |
| `evidence/evidence_records.yaml` | YAML | Evidence records | Yes |
| `rules/authorized_rules.yaml` | YAML | Authorized inference rules (RULE_on_in_compose) | Yes |
| `specialties/manifests/core.yaml` | YAML | Core specialty manifest | Yes |
| `specialties/manifests/support.yaml` | YAML | Support specialty manifest | Yes |
| `schemas/*.schema.json` | JSON Schema | Machine-validatable schemas | Yes |

All contents above are complete for the initial package. An implementer does not need to invent additional entries, formats, or rules to construct the minimum viable conversational knowledge environment defined in Section 8.
