# S2M Eight Component Contracts

**Status:** REVIEW — design only; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_eight_component_contracts.md`  
**Scope:** Engineering contracts for the eight components of the first-order S2M conversational machine. Sufficiently precise for implementation and independent verification. No code or experiments authorized.

## 0. Direct-assertion consistency check

Before writing, the direct-assertion representation was verified across Knowledge Preparation and Relational Storage:

- Zero relational premises.
- One required evidence identity (nonempty).
- Validity determined by the referenced evidence status.

No unresolved conflict. The representation is consistent. This contract uses that representation without reinterpretation.

## 1. Objective and authority

This document defines the complete engineering contracts for the eight components. It does not duplicate the governing specifications; it references them and specifies how each component complies.

**Authoritative references**

- BREC (`docs/s2m_brec_specification.md`): computational constraints, scheduler, budgets.
- Execution Visibility (`docs/s2m_execution_visibility_specification.md`): status, logs, RER, replay.
- Relational Storage (`docs/s2m_relational_storage_and_dependencies_specification.md`): identities, dependencies, support sets, overlay, persistence.
- Knowledge Preparation (`docs/s2m_knowledge_preparation_and_dictionaries_specification.md`): dictionaries, schemas, compilation, prepared indexes.
- S2M architecture proposal: overall conversational design.
- ROR evidence (`docs/ror_implementation_specification.md`, closeouts): demonstrated capabilities and limitations only.

No component may bypass BREC, silently promote a conversational assertion to a general rule, or modify an immutable prepared snapshot during ordinary conversation.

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

## 3. Component contracts

Each contract uses the required fields. Interfaces reference existing schemas by identity and version where they exist; new interfaces define fields, types, and constraints.

### 3.1 Language Interpretation

| Field | Content |
|-------|---------|
| Responsibility | Map an utterance to one or more candidate interpretations using prepared lexical, grammatical, and semantic dictionaries. Preserve ambiguity. |
| Inputs | `utterance: string`, `knowledge_snapshot: version`, `dictionary_version: version`, `context_identity: optional string` |
| Outputs | `candidates: array of Interpretation` (each with `pattern_id`, `roles`, `confidence`, `unresolved: bool`), `status: complete\|partial\|refused` |
| Preconditions | Valid snapshot and dictionary versions; utterance nonempty. |
| Postconditions | At least one candidate or an explicit refusal with reason. Ambiguity preserved as multiple candidates. |
| State ownership | Read-only on prepared dictionaries and snapshot. Writes nothing to overlay. |
| Dependencies | Knowledge Preparation schemas (lexical, grammatical, semantic). BREC index-probe budget. |
| BREC accounting | Index probes against lexical/grammatical indexes charged to K. Candidate generation charged to interpretation quota (initial 64). |
| Failure behavior | On budget exhaustion: return partial candidates, set `status: partial`, record exhaustion. Refuse on empty input. |
| Visibility | Live status: `Interpreting: probes used / K, candidates found`. Log event with probe count and candidate identities. RER: interpretation section. |
| Acceptance tests | Given a known pattern, at least one candidate is produced. Ambiguous input yields multiple candidates. Exhaustion yields partial with flag. |

New interface `Interpretation`: `{pattern_id: string, roles: map, confidence: number, unresolved: bool}`.

### 3.2 Relational Meaning Establishment

| Field | Content |
|-------|---------|
| Responsibility | Convert selected interpretation(s) into candidate relational meanings using predicate dictionary and support-set structure. Do not establish conclusions. |
| Inputs | `candidates: array of Interpretation`, `snapshot: version` |
| Outputs | `meanings: array of Meaning` (each with `predicate`, `arguments`, `support_set_candidates`, `status`), `status` |
| Preconditions | At least one interpretation or explicit empty. |
| Postconditions | Meanings reference only defined predicates and argument roles. No silent promotion to established relation. |
| State ownership | Read-only on prepared predicate dictionary. Writes nothing. |
| Dependencies | Knowledge Preparation predicate schema. |
| BREC accounting | Probe charges against K. |
| Failure behavior | Unresolvable role → meaning marked unresolved, not established. |
| Visibility | Status: `Meaning: N candidates`. Log + RER meaning section. |
| Acceptance tests | Known predicate yields meaning with correct roles. Unknown role yields unresolved, not established. |

### 3.3 Objective Management

| Field | Content |
|-------|---------|
| Responsibility | Select or update the active conversational objective. Support objective change. |
| Inputs | `meanings: array`, `current_objective: optional Objective`, `snapshot: version` |
| Outputs | `active_objective: Objective`, `changed: bool`, `status` |
| Preconditions | Snapshot available. |
| Postconditions | Exactly one active objective or explicit none. Change is recorded. |
| State ownership | Reads/writes overlay objective state only. |
| Dependencies | Knowledge Preparation objective schema. |
| BREC accounting | Negligible; charged to context quota. |
| Failure behavior | No matching objective → retain prior or set none with status. |
| Visibility | Status: `Objective: id, changed`. Log + RER. |
| Acceptance tests | Objective change is recorded and prior identities preserved. |

### 3.4 Relational Retrieval and Activation

| Field | Content |
|-------|---------|
| Responsibility | Activate a bounded set of prepared and overlay relations relevant to the meanings and objective using indexed retrieval and specialty routing. |
| Inputs | `meanings`, `active_objective`, `snapshot`, `overlay` |
| Outputs | `activated: array of relation_id` (bounded), `specialties_loaded: array`, `status` |
| Preconditions | Snapshot and overlay versions compatible. |
| Postconditions | Activated set size ≤ B. Specialties resident ≤ S. No full scan. |
| State ownership | Reads prepared indexes and overlay. May request specialty load (transactional). |
| Dependencies | Relational Storage indexes. Knowledge Preparation specialty-routing catalog. BREC B, S, K. |
| BREC accounting | Index probes ≤ K. Candidate activation ≤ B. Specialty residency ≤ S. Specialty routing returns ≤ configured bound (initial 4). |
| Failure behavior | Budget exhaustion → partial activation, `status: partial`, exhaustion flag. Load failure → do not activate specialty, record failure. |
| Visibility | Status: `Retrieving: probes, activated count, specialties`. Log + RER retrieval section. |
| Acceptance tests | Activation never exceeds B. Specialty load failure does not lose prior identities. |

### 3.5 ROR Inference

| Field | Content |
|-------|---------|
| Responsibility | Apply authorized inference rules to activated relations. Evaluate support sets. Propagate only when effective support changes. Leave incomplete evaluation pending. |
| Inputs | `activated: array`, `overlay`, `authorized_rules` |
| Outputs | `inferences: array of transition`, `pending_frontier: optional`, `status` |
| Preconditions | Rules are from authorized registry or snapshot, not conversational assertions. |
| Postconditions | No conversational assertion promoted. Propagation stops when support unchanged. Incomplete → pending. |
| State ownership | Writes overlay support status and pending frontier only. |
| Dependencies | Relational Storage support-set and dependency contracts. BREC inference quota and D. |
| BREC accounting | Inference operations charged to inference quota (initial 192). Dependency hops ≤ D. Support-set evaluation paginated and charged. |
| Failure behavior | Budget exhaustion → mark pending, do not declare supported or withdrawn. |
| Visibility | Status: `Inferring: examined, pending`. Log + RER inference section. |
| Acceptance tests | Four-hop fixture: R2 withdrawn, R3 remains via independent support, R4/R5 remain, propagation stops. |

### 3.6 TB/IB/InB/GB Governance

| Field | Content |
|-------|---------|
| Responsibility | Apply governance transitions (trust, identity, inquiry, grounding basins) to overlay state. Record epistemic status changes. |
| Inputs | `inferences`, `overlay` |
| Outputs | `governance_transitions: array`, `status` |
| Preconditions | Overlay transaction open or checkpointable. |
| Postconditions | Transitions recorded. No silent establishment of conclusions from incomplete inference. |
| State ownership | Writes overlay governance fields. |
| Dependencies | Relational Storage. BREC. |
| BREC accounting | Charged to governance/continuity quota. |
| Failure behavior | Incomplete → pending, not established. |
| Visibility | Status: `Governance: transitions`. Log + RER. |
| Acceptance tests | Incomplete inference does not produce established status. |

### 3.7 Conversational Realization

| Field | Content |
|-------|---------|
| Responsibility | Construct a surface response from governed relational content using realization templates. Preserve unresolved status in the response if needed. |
| Inputs | `governed_content`, `realization_dictionary`, `active_objective` |
| Outputs | `response: string`, `qualified: bool`, `status` |
| Preconditions | Realization templates available. |
| Postconditions | Response does not claim established status for pending content. |
| State ownership | Read-only on templates and overlay. |
| Dependencies | Knowledge Preparation realization schema. |
| BREC accounting | Charged to realization quota. |
| Failure behavior | Missing template → qualified response or refusal with reason. |
| Visibility | Status: `Realizing`. Log + RER. |
| Acceptance tests | Pending content produces qualified response, not established claim. |

### 3.8 Conversational Continuity

| Field | Content |
|-------|---------|
| Responsibility | Persist conversational state (objective, activated identities, pending frontier) across turns. Support recovery. |
| Inputs | `turn_state`, `overlay` |
| Outputs | `continuity_record`, `status` |
| Preconditions | Overlay transaction ready. |
| Postconditions | Prior relational identities preserved. Recovery possible from last durable checkpoint. |
| State ownership | Writes overlay continuity fields. |
| Dependencies | Relational Storage recovery. Execution Visibility recovery record. |
| BREC accounting | Persistence-I/O charged to explicit budget. |
| Failure behavior | Persistence failure → inhibit durability claims, retain in memory where possible, report via independent channel. |
| Visibility | Status: `Continuity: recorded`. Log + RER. |
| Acceptance tests | Objective change preserves earlier identities. Recovery from last verified checkpoint. |

## 4. End-to-end conversational contract

Sequence: Utterance → Interpretation → Meaning → Objective → Retrieval → Inference → Governance → Realization → Continuity.

Each transition has:

- Named input/output identities.
- Clear data ownership (prepared snapshot immutable; overlay mutable under transaction).
- Validation boundary (schema or contract check).
- Scheduler authorization (BREC quota grant before expensive work).
- Persistence only at defined commit points (frontier advance, support change, continuity record).
- Failure handling that never silently establishes a conclusion.

Ambiguity is preserved as multiple candidates until a later stage resolves or explicitly leaves unresolved. Unresolved evidence remains pending. A failed or incomplete operation does not become an established conclusion.

## 5. Computational scalability

Every potentially expensive operation identifies:

- Data structure (indexed).
- Size parameter (R, J, E, L or local working set).
- Expected cost (indexed lookup or paginated evaluation).
- Enforced budget (B, S, K, D, inference quota, persistence-I/O).
- Exhaustion behavior (partial, pending, or refuse; never silent success).

No component performs an unbounded scan or pairwise comparison over the prepared store. Specialty routing uses the compact catalog (bounded returns). Support-set evaluation is paginated. Dependency propagation is incremental and stops on unchanged support. Diagnostic overhead is charged and reserved capacity ensures summary completion.

## 6. Conversational capability

The contracts support:

- New combinations of known grammatical constructions (interpretation candidates).
- Multiple candidate interpretations (ambiguity preserved).
- Conversational objectives and changes.
- Relational inference using only authorized rules.
- Contradictions and corrections (withdrawal + alternative support).
- Temporal and contextual references (contextual structures).
- Clarification requests (unresolved meanings).
- Persistent conversational memory (continuity + overlay).
- Explanations grounded in relational evidence (realization from governed content).
- Reuse of previously established knowledge (identity persistence).

No claim of unrestricted natural-language understanding. Interfaces accommodate expansion without architectural replacement.

## 7. Operational visibility

Each component contributes:

- Lightweight status (operation, counts, classification).
- Structured log events (consequential decisions, counters, errors).
- RER section (summary of its contribution).
- Failure and recovery reporting.

Real-time status is concise and aggregated. Persistent log is the primary diagnostic. Deterministic replay is optional and budgeted separately.

## 8. Worked examples

### Example A: Ordinary conversation

User: "A supports B." Then asks "What does A support?"

- Interpretation: pattern match → candidate with roles supporter=A, supported=B.
- Meaning: predicate supports, arguments A/B.
- Objective: maintain coherent response.
- Retrieval: activate REL_A, REL_B (within B).
- Inference: none required if direct.
- Realization: "A supports B."
- Continuity: identities persisted.

Expected: response produced; identities in overlay; no promotion of conversational assertion to general rule.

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
- Scheduler grants load if under S.
- Transactional activation; prior identities preserved.
- Continuity records objective change.
- On load failure or budget exceed: do not activate, record failure, retain prior state.

Expected: prior relational identities intact; failure does not claim success.

## 9. Independent acceptance matrix

| Requirement | Component | Authority | Verification | Evidence | Pass/fail |
|-------------|-----------|-----------|--------------|----------|-----------|
| Interpretation produces candidates | 3.1 | Knowledge Prep | Fixture input | RER + log | Candidate present or explicit refusal |
| No silent establishment | 3.2, 3.5, 3.6 | Storage | Incomplete case | Overlay state | Pending, not established |
| Activation ≤ B | 3.4 | BREC | Counter | RER budgets | Peak ≤ B |
| Four-hop outcomes | 3.5 | Storage + Visibility | Fixture | Overlay + RER | R2 withdrawn, R3–R5 remain, stop |
| No conversational→general promotion | 3.5 | Knowledge Prep App. D | Assertion case | Overlay + registry | No promotion without explicit step |
| Specialty load failure safe | 3.4, 3.8 | Storage | Forced failure | Overlay | Prior identities intact |
| Recovery from checkpoint | 3.8 | Visibility | Interrupt | Recovery record | Resumes from last verified |
| Diagnostic completeness | All | Visibility | Turn | RER + log | Flags and counters present |
| Scalability (no O(N²)) | All | BREC + Prep | Scaling fixture | Counters | Indexed cost, no pairwise |

Passing internal flags are not sufficient. The independent testbench inspects actual state and measured counters.

## 10. Completion report

**Completed sections:** all eight component contracts with required fields; end-to-end sequence; scalability accounting; conversational capability; visibility; three worked examples; acceptance matrix.

**Cross-document consistency:** direct-assertion representation verified consistent. Components reference BREC, Visibility, Storage, and Knowledge Preparation without duplication. No component bypasses BREC, promotes conversational assertions, or modifies prepared snapshots.

**Remaining design gaps:** exact numeric values for some secondary quotas (realization, continuity) remain engineering parameters to be set under BREC before implementation. Status vocabulary details deferred to runtime interface as previously noted in Execution Visibility.

**Requirements that cannot yet be satisfied:** none that block design review. Full conversational adequacy is not claimed and is not required for this contract.

**Recommended disposition:** REVIEW. Ready for design review against the five evaluation questions. Do not mark APPROVED without review.

No implementation or experimental execution is authorized.
