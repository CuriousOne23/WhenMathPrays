# S2M Prework Artifacts and Initial Knowledge Specification

**Status:** REVIEW — design only; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_prework_artifacts_and_initial_knowledge_specification.md`  
**Scope:** Exact initial prework package that makes the first-order S2M operational. Defines every required file, complete initial dictionary contents, relational knowledge, evidence, support sets, authorized rules, specialty manifests, offline compilation procedures, expected outputs, and validation criteria. Small enough for an ordinary business laptop; uses the same architecture intended for substantial knowledge growth. Compatible with approved BREC, Relational Storage, Knowledge Preparation, and Eight Component Contracts. No implementation authorized.

## 1. Purpose and authority

This specification defines the concrete initial prework package. It does not redefine the knowledge architecture; it instantiates it.

**Authoritative references**

- Knowledge Preparation (`docs/s2m_knowledge_preparation_and_dictionaries_specification.md`): schemas, compilation pipeline, identity/support-set model, prohibition on exhaustive pairwise precomputation.
- Relational Storage (`docs/s2m_relational_storage_and_dependencies_specification.md`): identities, support sets, overlay, persistence.
- BREC (`docs/s2m_brec_specification.md`): computational bounds, five candidate classes, four-hop fixture.
- Eight Component Contracts (`docs/s2m_eight_component_contracts.md`): component interfaces and conversational sequence.
- Execution Visibility (`docs/s2m_execution_visibility_specification.md`): diagnostic requirements.

The critical requirement is that the initial prework is small enough for a normal business laptop but uses the same structures (dictionaries, support sets, selective indexes, specialty routing, snapshot versioning) intended for growth. An implementer must be able to construct the entire package from this document without inventing missing file formats, content, or preparation rules.

A mechanically valid collection of dictionaries is not sufficient. The package must support testing of interpretation, inference, correction, clarification, objective changes, and continuity.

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

### 3.1 Lexical dictionary (`dictionaries/lexical.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_supports
    surface: "supports"
    lemma: "support"
    pos: verb
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_withdraw
    surface: "withdraw"
    lemma: "withdraw"
    pos: verb
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_what
    surface: "what"
    lemma: "what"
    pos: other
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_clarify
    surface: "clarify"
    lemma: "clarify"
    pos: verb
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_objective
    surface: "objective"
    lemma: "objective"
    pos: noun
  - schema_version: "1.0"
    content_version: "0.1"
    id: LEX_specialty
    surface: "specialty"
    lemma: "specialty"
    pos: noun
```

### 3.2 Grammatical dictionary (`dictionaries/grammatical.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_supports
    pattern: "X supports Y"
    roles: [supporter, supported]
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_withdraw
    pattern: "withdraw X"
    roles: [target]
  - schema_version: "1.0"
    content_version: "0.1"
    id: GRAM_question
    pattern: "what does X support"
    roles: [supporter]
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
    id: SEM_support
    sense: support_relation
    relations: [PRED_supports]
  - schema_version: "1.0"
    content_version: "0.1"
    id: SEM_withdraw
    sense: withdrawal_action
    relations: [PRED_withdraw]
  - schema_version: "1.0"
    content_version: "0.1"
    id: SEM_question
    sense: support_query
    relations: [PRED_supports]
```

### 3.4 Predicate dictionary (`dictionaries/predicate.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: PRED_supports
    predicate: supports
    roles: [supporter, supported]
    type_constraints: [relation, relation]
  - schema_version: "1.0"
    content_version: "0.1"
    id: PRED_withdraw
    predicate: withdraw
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
    id: OBJ_specialty
    description: "Load specialty knowledge when cued"
    success_conditions: ["specialty_loaded_or_failure_recorded"]
    priority: 3
```

### 3.6 Realization dictionary (`dictionaries/realization.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_supports
    input_predicate: supports
    template: "{supporter} supports {supported}"
    constraints: [active_voice]
  - schema_version: "1.0"
    content_version: "0.1"
    id: REAL_supports_qualified
    input_predicate: supports
    template: "According to your assertion, {supporter} supports {supported}"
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

### 4.1 Evidence records (`evidence/evidence_records.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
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
    description: "Independent evidence supporting REL_C via REL_ind"
  - schema_version: "1.0"
    content_version: "0.1"
    id: EVID_R1
    status: valid
    description: "Direct evidence for R1 in four-hop fixture"
```

### 4.2 Core relations (`relations/core_relations.yaml`)

Direct assertions use zero relational premises and one required evidence identity. Validity depends on evidence status.

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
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
```

### 4.3 Four-hop withdrawal fixture (`relations/four_hop_fixture.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: R1
    predicate: supports
    arguments:
      - role: supporter
        type: relation
        identity: R1
      - role: supported
        type: relation
        identity: R2
    support_sets:
      - id: SS_R1
        premises: []
        evidence_status: direct
        evidence_identity: EVID_R1
    specialty: support
  - schema_version: "1.0"
    content_version: "0.1"
    id: R2
    predicate: supports
    arguments:
      - role: supporter
        type: relation
        identity: R2
      - role: supported
        type: relation
        identity: R3
    support_sets:
      - id: SS_R2
        premises: [R1]
        evidence_status: derived
    specialty: support
  - schema_version: "1.0"
    content_version: "0.1"
    id: R3
    predicate: supports
    arguments:
      - role: supporter
        type: relation
        identity: R3
      - role: supported
        type: relation
        identity: R4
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
    predicate: supports
    arguments:
      - role: supporter
        type: relation
        identity: R4
      - role: supported
        type: relation
        identity: R5
    support_sets:
      - id: SS_R4
        premises: [R3]
        evidence_status: derived
    specialty: support
  - schema_version: "1.0"
    content_version: "0.1"
    id: R5
    predicate: supports
    arguments:
      - role: supporter
        type: relation
        identity: R5
      - role: supported
        type: relation
        identity: R4
    support_sets:
      - id: SS_R5
        premises: [R4]
        evidence_status: derived
    specialty: support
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
        identity: R3
    support_sets:
      - id: SS_ind
        premises: []
        evidence_status: direct
        evidence_identity: EVID_ind
    specialty: support
```

### 4.4 Authorized rules (`rules/authorized_rules.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
entries:
  - schema_version: "1.0"
    content_version: "0.1"
    id: RULE_support_trans
    description: "If A supports B and B supports C, and both support sets are valid, then a derived support may be considered under authorized evaluation."
    premises: [supports, supports]
    conclusion: supports
    authority: authorized_registry
    source: snapshot
```

Only rules listed here or published in a snapshot are authorized. Conversational assertions are never treated as authorized rules without explicit promotion (Knowledge Preparation Appendix D).

## 5. Specialty manifests and routing indexes

### 5.1 Core specialty (`specialties/manifests/core.yaml`)

```yaml
schema_version: "1.0"
content_version: "0.1"
specialty: core
cues: ["support", "relation", "what"]
relations: [REL_A, REL_B]
support_sets: [SS_A, SS_B]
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

The offline compiler produces a compact specialty-routing catalog that, given a cue, returns at most the configured bound (initial engineering limit: 4) of candidate specialty identifiers. The catalog is an index, not a scan.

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

**Expected compiled snapshot structure** (immutable within a version):

```
snapshot/
├── version.json              # snapshot_version, schema_version, digest
├── relations.json            # compiled relations with support sets
├── evidence.json             # evidence records
├── indexes/
│   ├── forward_dependency.json
│   ├── reverse_dependency.json
│   ├── lexical.json
│   ├── predicate.json
│   └── specialty_routing.json
├── specialties/
│   ├── core.json
│   └── support.json
└── authorized_rules.json
```

The compiler does not enumerate or store every possible relationship pair. Preparation cost is measured separately from online conversational cost.

## 7. Prepared snapshot structure and versioning

- Snapshot version: `s2m-initial-0.1`
- Schema version: `1.0`
- Digest: computed over the compiled contents.
- The conversational overlay records the compatible snapshot version.
- A new snapshot must not silently reinterpret existing conversational assertions. Upgrades require validated compatibility or explicit migration (Knowledge Preparation Section 8).

## 8. Minimum viable conversational knowledge environment

The initial package supports the following test scenarios without additional invented content:

| Scenario | Required content | Expected capability |
|----------|------------------|---------------------|
| Interpretation | Grammatical patterns GRAM_supports, GRAM_question, GRAM_withdraw | Produce Interpretation candidates |
| Meaning establishment | Predicate PRED_supports | Produce Meaning without establishing conclusions |
| Inference | Authorized rule RULE_support_trans; four-hop support sets | Apply only authorized rules; leave incomplete pending |
| Correction / withdrawal | Four-hop fixture with independent support REL_ind | R2 withdrawn; R3–R5 remain; propagation stops |
| Clarification | GRAM_clarify; objective OBJ_clarify | Produce clarification response or IB transition |
| Objective change | Objectives OBJ_coherent, OBJ_clarify, OBJ_specialty | Record change; preserve prior identities |
| Continuity | Continuity structures in Eight Component Contracts | Persist overlay state across turns |
| User assertion attribution | Realization template REAL_supports_qualified | Attribute conversational assertion to user; do not claim independent fact |
| Specialty loading | Manifests core and support; routing catalog | Bounded specialty discovery; failure retains prior state |

This is a minimum viable environment for testing. It is not a claim of conversational adequacy.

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

## 10. Compatibility with governing contracts

- **BREC:** All online use of the prepared snapshot complies with B, S, K, D and the five candidate-allocation classes. No online full scan or pairwise comparison.
- **Relational Storage:** Compiled relations use the same identity and support-set model as the conversational overlay. Direct assertions have zero relational premises and one required evidence identity.
- **Eight Component Contracts:** The package supplies the dictionaries, objectives, realization templates, and relational content required by the component interfaces. Conversational assertions remain distinct from authorized rules.
- **Knowledge Preparation:** Schemas, compilation pipeline, versioning, and preparation-cost contracts are followed. No exhaustive pairwise precomputation.

## 11. Independent validation requirements

An independent validator must:

1. Validate every source file against its schema.
2. Confirm referential integrity (all argument identities, premise identities, and evidence identities resolve within the package).
3. Confirm the four-hop fixture produces the expected epistemic outcomes under the BREC acceptance test.
4. Confirm specialty-routing returns are bounded.
5. Confirm preparation-cost counters satisfy the indexed-compilation target (or better) and that pairwise examinations of unrelated relations are absent.
6. Confirm that a conversational assertion created under the Eight Component Contracts remains attributed to the user and is not promoted to an authorized rule without explicit promotion.

Validation results are evidence, not authority. The independent testbench (next deliverable) will exercise the package against the component contracts.

## 12. Status and next contracts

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
| `relations/core_relations.yaml` | YAML | Core relational objects | Yes |
| `relations/four_hop_fixture.yaml` | YAML | Four-hop withdrawal fixture | Yes |
| `evidence/evidence_records.yaml` | YAML | Evidence records | Yes |
| `rules/authorized_rules.yaml` | YAML | Authorized inference rules | Yes |
| `specialties/manifests/core.yaml` | YAML | Core specialty manifest | Yes |
| `specialties/manifests/support.yaml` | YAML | Support specialty manifest | Yes |
| `schemas/*.schema.json` | JSON Schema | Machine-validatable schemas | Yes |

All contents above are complete for the initial package. An implementer does not need to invent additional entries, formats, or rules to construct the minimum viable conversational knowledge environment defined in Section 8.
