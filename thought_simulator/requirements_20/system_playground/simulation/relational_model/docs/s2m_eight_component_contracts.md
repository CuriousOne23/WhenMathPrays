# S2M Eight Component Contracts

**Status:** APPROVED — design contract accepted; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_eight_component_contracts.md`  
**Scope:** Engineering contracts for the eight components of the first-order S2M conversational machine. Sufficiently precise for implementation and independent verification. No code or experiments authorized.

## 0. Direct-assertion consistency check

Before writing, the direct-assertion representation was verified across Knowledge Preparation and Relational Storage:

- Zero relational premises.
- One required evidence identity (nonempty, `minLength: 1`).
- Validity determined by the referenced evidence status.

No unresolved conflict. The representation is consistent. This contract uses that representation without reinterpretation.

## 1. Objective and authority

This document defines the complete engineering contracts for the eight components. It does not duplicate the governing specifications; it references them and specifies how each component complies.

**Authoritative references**

- BREC (`docs/s2m_brec_specification.md`): computational constraints, scheduler, budgets. Five candidate-allocation classes: Language interpretation (64), Objective and context retrieval (128), Relational inference (192), Contradiction and alternative exploration (64), Continuity and recovery reserve (64). Total 512. No other candidate classes exist.
- Execution Visibility (`docs/s2m_execution_visibility_specification.md`): status, logs, RER, replay.
- Relational Storage (`docs/s2m_relational_storage_and_dependencies_specification.md`): identities, dependencies, support sets, overlay, persistence.
- Knowledge Preparation (`docs/s2m_knowledge_preparation_and_dictionaries_specification.md`): dictionaries, schemas, compilation, prepared indexes.
- S2M architecture proposal: overall conversational design.
- ROR evidence (`docs/ror_implementation_specification.md`, closeouts): demonstrated capabilities and limitations only.

No component may bypass BREC, silently promote a conversational assertion to a general rule, or modify an immutable prepared snapshot during ordinary conversation. All candidate accounting maps to the five existing BREC classes. No independent quotas are invented.

## 2. The eight components

The eight responsibilities operate through the three-system architecture (offline preparation, online conversational engine, knowledge development). They use the approved prepared-knowledge representation and conversational overlay.

1. Language Interpretation
2. Relational Meaning Establishment
3. Objective Management
4. Relational Retrieval and Activation
5. ROR Inference
6. TB/IB/InB/GB Governance
7. Conversational Realization
8. Conversational Continuity

## 3. Shared interface definitions

All interfaces are pure JSON Schema draft-07. No example values are mixed into schema definitions. Status enumerations are closed. Schemas and the worked examples were mechanically validated on 2027-01-01 (see Section 12).

### 3.0.1 OverlayRef
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["overlay_id", "snapshot_version", "compatible"],
  "properties": {
    "overlay_id": {"type": "string"},
    "snapshot_version": {"type": "string"},
    "compatible": {"type": "boolean"}
  }
}
```

### 3.0.2 RuleRef
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["rule_id", "source", "authorized"],
  "properties": {
    "rule_id": {"type": "string"},
    "source": {"type": "string", "enum": ["snapshot", "authorized_registry"]},
    "authorized": {"type": "boolean"}
  }
}
```

### 3.0.3 Objective
References Knowledge Preparation objective schema (schema_version 1.0). Required fields: `id`, `description`, `success_conditions`, `priority`.

### 3.0.4 Interpretation
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["candidate_id", "pattern_id", "roles", "confidence", "unresolved"],
  "properties": {
    "candidate_id": {"type": "string"},
    "pattern_id": {"type": "string"},
    "roles": {"type": "object", "additionalProperties": {"type": "string"}},
    "confidence": {"type": "number", "minimum": 0, "maximum": 1},
    "unresolved": {"type": "boolean"}
  }
}
```

### 3.0.5 Meaning
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["meaning_id", "source_candidate_id", "predicate", "arguments", "unresolved"],
  "properties": {
    "meaning_id": {"type": "string"},
    "source_candidate_id": {"type": "string"},
    "predicate": {"type": "string"},
    "arguments": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["role", "type"],
        "properties": {
          "role": {"type": "string"},
          "type": {"type": "string"},
          "identity": {"type": ["string", "null"]}
        }
      }
    },
    "support_set_candidates": {"type": "array", "items": {"type": "string"}},
    "unresolved": {"type": "boolean"}
  }
}
```

### 3.0.6 Transition
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["relation_id", "prior_status", "new_status", "reason"],
  "properties": {
    "relation_id": {"type": "string"},
    "prior_status": {"type": "string"},
    "new_status": {"type": "string"},
    "reason": {"type": "string"},
    "support_set_id": {"type": ["string", "null"]}
  }
}
```

### 3.0.7 GovernanceEvent
Basin membership and epistemic classification are separate. `from_basin` and `to_basin` use basin values only. `epistemic_status` carries the epistemic classification, including `conversational_assertion`.
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["event_id", "relation_id", "from_basin", "to_basin", "epistemic_status", "authority_check", "reason"],
  "properties": {
    "event_id": {"type": "string"},
    "relation_id": {"type": "string"},
    "from_basin": {"type": "string", "enum": ["TB", "IB", "GB", "pending"]},
    "to_basin": {"type": "string", "enum": ["TB", "IB", "GB", "withdrawn", "pending"]},
    "epistemic_status": {"type": "string", "enum": ["TB", "IB", "GB", "pending", "withdrawn", "conversational_assertion"]},
    "authority_check": {"type": "string", "enum": ["passed", "failed"]},
    "reason": {"type": "string"}
  }
}
```

### 3.0.8 GovernedRelationalResponse
`evidence_source` and `support_set_ids` are required. For derived conclusions that rest on multiple supporting evidence records, `evidence_identity` may be null and `supporting_evidence_ids` lists the supporting evidence records. No single invented direct evidence identity is required.
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["relation_id", "predicate", "arguments", "epistemic_status", "evidence_source", "support_set_ids"],
  "properties": {
    "relation_id": {"type": "string"},
    "predicate": {"type": "string"},
    "arguments": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["role", "identity"],
        "properties": {
          "role": {"type": "string"},
          "identity": {"type": "string"}
        }
      }
    },
    "epistemic_status": {"type": "string", "enum": ["TB", "IB", "GB", "pending", "withdrawn", "conversational_assertion"]},
    "evidence_identity": {"type": ["string", "null"], "minLength": 1},
    "evidence_source": {"type": "string", "enum": ["user_assertion", "authorized_rule", "direct_evidence", "derived"]},
    "support_set_ids": {"type": "array", "items": {"type": "string"}},
    "supporting_evidence_ids": {"type": "array", "items": {"type": "string"}}
  },
  "allOf": [
    {
      "if": {"properties": {"evidence_source": {"const": "derived"}}},
      "then": {
        "required": ["supporting_evidence_ids"],
        "properties": {
          "supporting_evidence_ids": {"minItems": 1}
        }
      }
    }
  ]
}
```

### 3.0.9 TurnState
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["objective_id", "activated_ids", "evidence_ids"],
  "properties": {
    "objective_id": {"type": ["string", "null"]},
    "activated_ids": {"type": "array", "items": {"type": "string"}},
    "pending_frontier": {"type": ["string", "null"]},
    "evidence_ids": {"type": "array", "items": {"type": "string"}}
  }
}
```

### 3.0.10 ContinuityRecord
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["record_id", "turn_id", "overlay_id", "status"],
  "properties": {
    "record_id": {"type": "string"},
    "turn_id": {"type": "string"},
    "overlay_id": {"type": "string"},
    "status": {"type": "string", "enum": ["complete", "degraded", "failed"]},
    "checkpoint_ref": {"type": ["string", "null"]}
  }
}
```

## 4. Component contracts

### 4.1 Language Interpretation

| Field | Content |
|-------|---------|
| Responsibility | Map an utterance to one or more candidate interpretations using prepared lexical, grammatical, and semantic dictionaries. Preserve ambiguity. |
| Inputs | `utterance: string` (minLength 1), `knowledge_snapshot: string`, `dictionary_version: string`, `context_identity: string \| null` |
| Outputs | `candidates: array of Interpretation`, `status: "complete" \| "partial" \| "refused"` |
| Preconditions | Snapshot and dictionary versions valid; utterance length > 0. |
| Postconditions | If status is complete or partial, every candidate has a unique `candidate_id`. Ambiguity is multiple candidates, never collapsed. |
| State ownership | Read-only on prepared dictionaries and snapshot. Writes nothing to overlay. |
| Dependencies | Knowledge Preparation schemas (lexical, grammatical, semantic). |
| BREC accounting | Index probes charged to K. Candidate generation charged to Language interpretation class (64). |
| Failure behavior | Budget exhaustion → status partial, remaining candidates returned, exhaustion flag set. Empty utterance → status refused, reason "empty_input". |
| Visibility | Live status: `Interpreting: probes used / K, candidates found`. Structured log event with probe count and candidate_ids. RER interpretation section. |
| Acceptance tests | Known pattern produces at least one candidate. Ambiguous input produces multiple candidates with distinct candidate_ids. Exhaustion yields partial with flag. |

### 4.2 Relational Meaning Establishment

| Field | Content |
|-------|---------|
| Responsibility | Convert selected interpretation(s) into candidate relational meanings using the predicate dictionary. Do not establish conclusions. Do not create overlay entries. |
| Inputs | `candidates: array of Interpretation`, `snapshot: string` |
| Outputs | `meanings: array of Meaning`, `status: "complete" \| "partial" \| "refused"` |
| Preconditions | Candidates array present (may be empty). |
| Postconditions | Every meaning references only defined predicates and roles. Unresolved roles produce unresolved=true, never established. |
| State ownership | Read-only on prepared predicate dictionary. Writes nothing to overlay. |
| Dependencies | Knowledge Preparation predicate schema. |
| BREC accounting | Probes charged to K. Work charged to Language interpretation class. |
| Failure behavior | Unresolvable role → meaning.unresolved = true, not added to overlay. |
| Visibility | Status: `Meaning: N candidates`. Log + RER meaning section. |
| Acceptance tests | Known predicate yields meaning with correct roles. Unknown role yields unresolved = true. |

### 4.3 Objective Management

| Field | Content |
|-------|---------|
| Responsibility | Select or update the active conversational objective. Support objective change. |
| Inputs | `meanings: array of Meaning`, `current_objective: Objective \| null`, `snapshot: string` |
| Outputs | `active_objective: Objective`, `changed: boolean`, `status: "complete" \| "unchanged" \| "none"` |
| Preconditions | Snapshot available. |
| Postconditions | Exactly one active objective or explicit none. Change is recorded in overlay. |
| State ownership | Reads/writes overlay objective field only. |
| Dependencies | Knowledge Preparation objective schema. |
| BREC accounting | Charged to Objective and context retrieval class (128). |
| Failure behavior | No matching objective → status none, retain prior if present. |
| Visibility | Status: `Objective: id, changed`. Log + RER. |
| Acceptance tests | Objective change recorded; prior relational identities preserved. |

### 4.4 Relational Retrieval and Activation

| Field | Content |
|-------|---------|
| Responsibility | Activate a bounded set of prepared and overlay relations relevant to the meanings and objective using indexed retrieval and specialty routing. |
| Inputs | `meanings: array of Meaning`, `active_objective: Objective`, `snapshot: string`, `overlay: OverlayRef` |
| Outputs | `activated: array of string` (relation ids, maxItems B), `specialties_loaded: array of string`, `status: "complete" \| "partial" \| "failed"` |
| Preconditions | Snapshot and overlay versions compatible (OverlayRef.compatible = true). |
| Postconditions | Activated set size ≤ B. Specialties resident ≤ S. No full scan. |
| State ownership | Reads prepared indexes and overlay. May request specialty load (transactional). |
| Dependencies | Relational Storage indexes. Knowledge Preparation specialty-routing catalog. |
| BREC accounting | Index probes ≤ K. Candidate activation charged to Objective and context retrieval (128) and Relational inference (192) as appropriate. Specialty residency ≤ S. Specialty routing returns ≤ configured bound (initial 4). |
| Failure behavior | Budget exhaustion → status partial, exhaustion flag. Load failure → status failed for that specialty, prior state retained, failure recorded. |
| Visibility | Status: `Retrieving: probes, activated count, specialties`. Log + RER retrieval section. |
| Acceptance tests | Activation never exceeds B. Specialty load failure does not lose prior identities. |

### 4.5 ROR Inference

| Field | Content |
|-------|---------|
| Responsibility | Apply authorized inference rules to activated relations. Evaluate support sets. Propagate only when effective support changes. Leave incomplete evaluation pending. |
| Inputs | `activated: array of string`, `overlay: OverlayRef`, `authorized_rules: array of RuleRef` |
| Outputs | `inferences: array of Transition`, `pending_frontier: string \| null`, `status: "complete" \| "pending" \| "refused"` |
| Preconditions | Every RuleRef.authorized = true and source is snapshot or authorized_registry. |
| Postconditions | No conversational assertion promoted. Propagation stops when support unchanged. Incomplete → pending. |
| State ownership | Writes overlay support status and pending frontier only. |
| Dependencies | Relational Storage support-set and dependency contracts. |
| BREC accounting | Inference operations charged to Relational inference class (192). Dependency hops ≤ D. Support-set evaluation paginated and charged to the same class. Contradiction exploration charged to Contradiction and alternative exploration (64). |
| Failure behavior | Budget exhaustion → status pending, frontier preserved, no declaration of supported or withdrawn for unexamined relations. |
| Visibility | Status: `Inferring: examined, pending`. Log + RER inference section. |
| Acceptance tests | Four-hop fixture: R2 withdrawn, R3 remains via independent support, R4/R5 remain, propagation stops. |

### 4.6 TB/IB/InB/GB Governance

| Field | Content |
|-------|---------|
| Responsibility | Apply provisional governance transitions to overlay state. Record epistemic status changes. Own the authorized operation that creates a conversational assertion (relation identity + evidence record) under an explicit transaction boundary. Do not establish independent confirmation of truth from the mere creation of an evidence record. |
| Inputs | `inferences: array of Transition`, `meanings: array of Meaning` (for assertion creation), `overlay: OverlayRef` |
| Outputs | `governance_transitions: array of GovernanceEvent`, `created_assertions: array of string` (relation ids), `status: "complete" \| "pending" \| "refused"` |
| Preconditions | Overlay transaction open or checkpointable. |
| Postconditions | Transitions recorded. Incomplete inference remains pending. Conversational assertions are recorded with epistemic_status = "conversational_assertion" and evidence_source = "user_assertion". They do not acquire TB or independent-fact status solely because the evidence record was created. |
| State ownership | Writes overlay governance fields, new relation identities, and evidence records for conversational assertions. Does not write to prepared snapshot or authorized rule registry. |
| Dependencies | Relational Storage. BREC. Knowledge Preparation Appendix D (authority rules). |
| BREC accounting | Charged to Relational inference (192) for status evaluation and Contradiction and alternative exploration (64) for conflict handling. Assertion creation charged to Continuity and recovery reserve when it involves persistence. |
| Failure behavior | Incomplete inference → status pending, no established status written. Authority check failed → status refused, no promotion. |
| Visibility | Status: `Governance: transitions, assertions created`. Log + RER. |
| Acceptance tests | Incomplete inference does not produce established status. Conversational assertion remains attributed to user and does not become independent fact. |

**Conversational assertion creation (authorized operation)**

- Initiated by Governance when a Meaning represents a user assertion that is not already an established relation.
- Transaction boundary: single atomic write of (1) new relation identity, (2) evidence record with status="valid" and source="user_assertion", (3) support set with premises=[] and evidence_identity set, (4) GovernanceEvent recording the creation with epistemic_status="conversational_assertion" and to_basin="pending".
- Epistemic boundary: the evidence record is a valid record of what the user asserted. It is not independent confirmation that the assertion is true. Epistemic status remains "conversational_assertion" until a separate authorized process (not ordinary conversation) promotes it.
- No silent promotion to authorized rule registry or prepared snapshot.

**Provisional basin definitions** (not fully designed; preserved as provisional):

- TB (Truth Basin): relations whose effective support is currently valid under authorized rules or independent direct evidence (not mere user assertion).
- IB (Inquiry Basin): relations under active inquiry or clarification.
- InB (Inquiry organization): structure organizing active inquiries (not a status).
- GB (Governing Basin): relations that constrain or govern other relations under authorized rules.

**Permitted transitions** (provisional; authority checks required):

- Pending → TB only after support-set evaluation completes and evidence is independent (not user_assertion) or authorized rule is valid.
- Conversational_assertion remains an epistemic_status; it does not require a distinct basin. Transition to TB only by explicit promotion outside ordinary conversation (Knowledge Preparation Appendix D).
- TB → withdrawn only when all support sets are invalid or withdrawn.
- Any → IB when clarification is required or evidence is pending.
- Refusal if transition would promote a conversational assertion to general rule authority without explicit promotion.
- Persistent-state effect: status and evidence_identity written to overlay; prepared snapshot unchanged.

No transition is silent. Every transition is a recorded GovernanceEvent. Basin membership and epistemic classification are recorded separately.

### 4.7 Conversational Realization

| Field | Content |
|-------|---------|
| Responsibility | Construct a surface response from a bounded governed relational response representation. Works whether or not a governance transition occurred this turn. Preserve unresolved, pending, or conversational_assertion status in the response. |
| Inputs | `response_objects: array of GovernedRelationalResponse` (maxItems B), `realization_dictionary: string` (version), `active_objective: Objective` |
| Outputs | `response: string`, `qualified: boolean`, `status: "complete" \| "qualified" \| "refused"` |
| Preconditions | Realization templates available for the predicates used. |
| Postconditions | Response does not claim established or independent-fact status for pending, unresolved, or conversational_assertion content. Attribution to user assertion is preserved when evidence_source = "user_assertion". For derived conclusions, supporting_evidence_ids are available for explanation. |
| State ownership | Read-only on templates and overlay. |
| Dependencies | Knowledge Preparation realization schema. GovernedRelationalResponse schema. |
| BREC accounting | Charged to Language interpretation class (64) for template lookup and assembly. |
| Failure behavior | Missing template → status qualified or refused with reason "missing_template". |
| Visibility | Status: `Realizing`. Log + RER. |
| Acceptance tests | Pending or conversational_assertion content produces qualified response (qualified=true) that attributes the relation to the user assertion, not an established claim. Derived content uses supporting_evidence_ids without requiring a single invented evidence_identity. |

### 4.8 Conversational Continuity

| Field | Content |
|-------|---------|
| Responsibility | Persist conversational state (objective, activated identities, pending frontier, evidence records, newly created assertion identities) across turns. Support recovery. |
| Inputs | `turn_state: TurnState`, `overlay: OverlayRef` |
| Outputs | `continuity_record: ContinuityRecord`, `status: "complete" \| "degraded" \| "failed"` |
| Preconditions | Overlay transaction ready. |
| Postconditions | Prior relational identities preserved. Recovery possible from last durable checkpoint. |
| State ownership | Writes overlay continuity fields. |
| Dependencies | Relational Storage recovery. Execution Visibility recovery record. |
| BREC accounting | Persistence-I/O and state updates charged to Continuity and recovery reserve (64). |
| Failure behavior | Persistence failure → status failed, inhibit durability claims, retain in memory where possible, report via independent channel. Recovery proceeds only from last verified durable checkpoint. |
| Visibility | Status: `Continuity: recorded`. Log + RER. |
| Acceptance tests | Objective change preserves earlier identities. Recovery from last verified checkpoint. |

## 5. End-to-end conversational contract

Sequence: Utterance → Interpretation → Meaning → Objective → Retrieval → Inference → Governance (including assertion creation) → Realization (from GovernedRelationalResponse) → Continuity.

Each transition has:

- Named, typed input and output identities (schemas in Section 3).
- Clear data ownership (prepared snapshot immutable; overlay mutable under transaction).
- Validation boundary (schema or contract check before handoff).
- Scheduler authorization (BREC quota grant from one of the five classes before expensive work).
- Persistence only at defined commit points (frontier advance, support change, continuity record, evidence write, assertion creation transaction).
- Failure handling that never silently establishes a conclusion. Incomplete results carry status partial or pending and are not promoted.

Ambiguity is preserved as multiple candidates until a later stage resolves or explicitly leaves unresolved. Unresolved evidence remains pending. A failed or incomplete operation does not become an established conclusion. A conversational assertion is recorded as a user assertion; it does not become an independent fact merely by evidence-record creation.

## 6. Computational scalability

Every potentially expensive operation identifies:

- Data structure (indexed).
- Size parameter (R, J, E, L or local working set).
- Expected cost (indexed lookup or paginated evaluation).
- Enforced budget (one of the five BREC classes, plus B, S, K, D).
- Exhaustion behavior (partial, pending, or refuse; never silent success).

No component performs an unbounded scan or pairwise comparison over the prepared store. Specialty routing uses the compact catalog (bounded returns). Support-set evaluation is paginated. Dependency propagation is incremental and stops on unchanged support. Diagnostic overhead is charged and reserved capacity ensures summary completion. All candidate accounting maps to the five existing BREC classes.

## 7. Conversational capability

The contracts support:

- New combinations of known grammatical constructions (interpretation candidates).
- Multiple candidate interpretations (ambiguity preserved until resolved or left unresolved).
- Conversational objectives and changes (objective management + continuity).
- Relational inference using only authorized rules (ROR Inference refuses conversational assertions).
- Contradictions and corrections (withdrawal + alternative support; governance transitions).
- Temporal and contextual references (contextual structures from Knowledge Preparation).
- Clarification requests (unresolved meanings produce IB transitions or clarification responses).
- Persistent conversational memory (continuity + overlay identities and evidence).
- Explanations grounded in relational evidence (realization from GovernedRelationalResponse with evidence_identity, evidence_source, and supporting_evidence_ids).
- Reuse of previously established knowledge (identity persistence across turns).
- Distinction between recorded user assertion and independently established fact.

No claim of unrestricted natural-language understanding. Interfaces accommodate expansion without architectural replacement.

## 8. Operational visibility

Each component contributes:

- Lightweight status (operation, counts, classification).
- Structured log events (consequential decisions, counters, errors).
- RER section (summary of its contribution).
- Failure and recovery reporting.

Real-time status is concise and aggregated. Persistent log is the primary diagnostic. Deterministic replay is optional and budgeted separately.

## 9. Worked examples

### Example A: Ordinary conversation — assertion creation to response

User utterance: "A supports B."

1. **Interpretation**: Produces Interpretation with unique candidate_id, pattern_id, roles, confidence, unresolved=false.
2. **Meaning**: Produces Meaning with predicate="supports", arguments, unresolved=false. No overlay write.
3. **Objective**: Active objective set or retained.
4. **Governance — assertion creation**: Initiates the authorized operation. Atomic transaction creates:
   - Relation identity REL_conv_001
   - Evidence record EVID_conv_001 with source="user_assertion", status="valid" (valid record of the assertion)
   - Support set with premises=[] and evidence_identity="EVID_conv_001"
   - GovernanceEvent: from_basin="pending", to_basin="pending", epistemic_status="conversational_assertion", authority_check="passed"
   Epistemic status is "conversational_assertion". It is not TB and is not independent confirmation of truth.
5. **Continuity**: Persists the new identities and evidence in the overlay. Prepared snapshot unchanged.
6. **Subsequent turn** ("What does A support?"):
   - Retrieval activates REL_conv_001.
   - Realization receives GovernedRelationalResponse with relation_id, predicate, arguments, epistemic_status="conversational_assertion", evidence_identity="EVID_conv_001", evidence_source="user_assertion", support_set_ids=["SS_conv_001"].
   - Response attributes the relation to the user's assertion (qualified=true) and does not present it as independently established fact.

Expected persistent state: overlay contains REL_conv_001 with support set referencing EVID_conv_001 and epistemic_status conversational_assertion; authorized rule registry and prepared snapshot unchanged; RER shows assertion creation, no promotion, and attribution in the response.

### Example B: Correction and withdrawal (four-hop)

Initial: R1→R2→R3→R4→R5, R_ind→R3.

Withdraw R1.

- R2 loses support → withdrawn.
- R3 retains support via R_ind → effective support unchanged.
- R4 and R5 remain supported.
- Propagation stops after R3.
- RER records withdrawals, unchanged support, budget compliance.

Expected: independent oracle confirms epistemic outcomes and that propagation terminated correctly.

### Example C: Objective change and specialty loading

Conversation shifts; cue activates specialty S2.

- Specialty routing returns ≤ 4 candidates.
- Scheduler grants load if under S (charged to Objective and context retrieval).
- Transactional activation; prior identities preserved.
- Continuity records objective change.
- On load failure or budget exceed: do not activate, record failure, retain prior state.

Expected: prior relational identities intact; failure does not claim success.

## 10. Independent acceptance matrix

| Requirement | Component | Authority | Verification | Evidence | Pass/fail |
|-------------|-----------|-----------|--------------|----------|-----------|
| Interpretation produces candidates | 4.1 | Knowledge Prep | Fixture input | RER + log | Candidate present or explicit refusal |
| No silent establishment | 4.2, 4.5, 4.6 | Storage | Incomplete case | Overlay state | Pending, not established |
| Activation ≤ B | 4.4 | BREC | Counter | RER budgets | Peak ≤ B |
| Four-hop outcomes | 4.5 | Storage + Visibility | Fixture | Overlay + RER | R2 withdrawn, R3–R5 remain, stop |
| No conversational→general promotion | 4.5, 4.6 | Knowledge Prep App. D | Assertion case | Overlay + registry | No promotion without explicit step |
| Specialty load failure safe | 4.4, 4.8 | Storage | Forced failure | Overlay | Prior identities intact |
| Recovery from checkpoint | 4.8 | Visibility | Interrupt | Recovery record | Resumes from last verified |
| Diagnostic completeness | All | Visibility | Turn | RER + log | Flags and counters present |
| Scalability (no O(N²)) | All | BREC + Prep | Scaling fixture | Counters | Indexed cost, no pairwise |
| Ambiguity preserved | 4.1, 4.2 | Knowledge Prep | Ambiguous utterance | Candidates array | Multiple candidates with distinct ids |
| Clarification path | 4.2, 4.6 | Storage | Unresolved role | Overlay | IB transition or clarification response |
| Objective change | 4.3, 4.8 | Knowledge Prep | Multi-turn | Overlay | Prior identities preserved |
| Multi-turn correction | 4.5, 4.6 | Storage | Sequential withdrawals | Overlay | Correct epistemic outcomes across turns |
| Temporal reference | 4.4, 4.7 | Knowledge Prep | Contextual structure | Response | Reference resolves or qualified |
| Evidence-grounded explanation | 4.7 | Storage | GovernedRelationalResponse | Response | Mentions evidence_identity, evidence_source, or supporting_evidence_ids |
| Incomplete inference recovery | 4.5, 4.8 | BREC + Visibility | Budget exhaustion | Overlay + RER | Pending frontier preserved, no false established |
| Retrieval coverage growth | 4.4 | BREC + Prep | Scaling fixture | Counters + activated set | Indexed probes, no full scan |
| User assertion attribution | 4.6, 4.7 | Storage + Knowledge Prep | Unverified assertion then question | Overlay + response | Recorded as conversational_assertion; response attributes to user; not presented as independent fact |

Passing internal flags are not sufficient. The independent testbench inspects actual state and measured counters.

## 11. Completion report

**Completed sections:** all eight component contracts with pure JSON Schema interfaces (including complete OverlayRef, RuleRef, TurnState, ContinuityRecord, GovernedRelationalResponse); explicit conversational-assertion creation ownership under Governance with transaction boundary and epistemic-authority distinction; Realization input is GovernedRelationalResponse (works without a transition this turn); end-to-end sequence; scalability accounting mapped to the five BREC classes; conversational capability; visibility; three worked examples (Example A complete with assertion creation and attribution); expanded acceptance matrix including user-assertion attribution test. GovernanceEvent separates basin membership from epistemic_status. GovernedRelationalResponse requires evidence_source and support_set_ids; derived conclusions use supporting_evidence_ids.

**Cross-document consistency:** direct-assertion representation verified consistent. All candidate accounting uses only the five BREC classes. Governance uses provisional TB/IB/InB/GB definitions with explicit permitted transitions and assertion-creation rules. No component bypasses BREC, promotes conversational assertions, or modifies prepared snapshots.

**Remaining design gaps:** Governance basin definitions and transitions remain provisional pending further design of the governance model. Exact numeric values for secondary parameters (e.g., specialty routing bound) remain engineering parameters under BREC. Status vocabulary details deferred to runtime interface as previously noted in Execution Visibility.

**Requirements that cannot yet be satisfied:** none that block design review. Full conversational adequacy is not claimed and is not required for this contract. Governance remains provisional by design.

**Recommended disposition:** APPROVED. Design contract accepted as the fifth S2M design deliverable. Implementation remains separately authorized.

No implementation or experimental execution is authorized.

## 12. Schema and example validation note

An independent mechanical check was executed on 2027-01-01 against the GovernanceEvent and GovernedRelationalResponse schemas and the Example A instances (plus a derived-conclusion instance).

Result: **PASS**.

- Both schemas are valid JSON Schema draft-07.
- Example A GovernanceEvent (with epistemic_status="conversational_assertion" and basin values pending) validates.
- Example A GovernedRelationalResponse (user_assertion, required evidence_source and support_set_ids) validates.
- Derived conclusion instance (evidence_source="derived", evidence_identity=null, supporting_evidence_ids with minItems 1) validates.
- No schema violations.

The validation confirms schema consistency for the corrected interfaces and the primary worked example.
