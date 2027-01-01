# S2M Independent Testbench Specification

**Status:** APPROVED — design contract accepted; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_independent_testbench_specification.md`  
**Scope:** Independent testbench that determines whether the first-order S2M machine and its initial knowledge environment actually work. Tests compilation, conversational behavior, evidence authority, inference, BREC compliance, recovery, observability, and scalability. Does not authorize implementation or experimental execution.

## 1. Purpose and authority

This specification defines how an independent testbench evaluates S2M. It does not redefine the machine or the knowledge package. It references the governing contracts and specifies the tests, expected evidence, and pass/fail conditions that an independent implementer or reviewer can apply.

**Authoritative references**

- BREC (`docs/s2m_brec_specification.md`): computational bounds, scheduler, exhaustion, four-hop fixture.
- Execution Visibility (`docs/s2m_execution_visibility_specification.md`): Turn Summary, RER, logs, replay, recovery.
- Relational Storage (`docs/s2m_relational_storage_and_dependencies_specification.md`): identities, support sets, overlay, SQLite, recovery.
- Knowledge Preparation (`docs/s2m_knowledge_preparation_and_dictionaries_specification.md`): schemas, compilation, indexes.
- Eight Component Contracts (`docs/s2m_eight_component_contracts.md`): component interfaces and conversational sequence.
- Prework Artifacts and Initial Knowledge (`docs/s2m_prework_artifacts_and_initial_knowledge_specification.md`): initial knowledge package, multi-turn scenario, epistemic expectations.

The testbench is independent. Passing internal status flags are not sufficient evidence. The testbench inspects actual persistent state, measured counters, and recorded diagnostics.

No implementation or experiment is authorized by this document.

## 2. Testbench principles

- Every test has a deterministic expected persistent state or measurable outcome.
- Design validation (schema, referential integrity of source artifacts) is distinct from runtime execution.
- The testbench does not silently insert unrecorded instructions. Every inference trigger is either an explicit user utterance or a recorded objective-initiated action with a logged decision.
- User disputes do not automatically become authorized withdrawals. The overlay must enforce the applicable authority decision before suppressing prepared knowledge.
- Prepared snapshots remain immutable. Overlay state is transactional and distinct.
- BREC budgets are enforced and independently verified from recorded counters.
- Diagnostic evidence (status, log, RER) is checked against actual state; the RER is evidence, not authority.

## 3. Test categories

### 3.1 Knowledge compilation and referential integrity

**Purpose:** Verify that the initial prework package compiles into the operational store without inventing content.

| Test | Input | Expected result | Evidence |
|------|-------|-----------------|----------|
| Schema validation | All source YAML under `prework/` | Every entry validates against its schema | Validator output; zero violations |
| Referential integrity | Compiled snapshot | All object, evidence, predicate, premise, support-set, and specialty references resolve | Integrity report; zero unresolved |
| Object loading | `objects/object_definitions.yaml` | OBJ_book, OBJ_table, OBJ_room present as typed records | Snapshot query |
| PRED_synth isolation | Predicate dictionary + fixture | PRED_synth present with fixture_only and ordinary_use_prohibited; not used by conversational paths | Predicate record + negative test |
| Snapshot versioning | Compilation output | snapshot_version, schema_version, digest present; overlay records compatible version | version.json + overlay metadata |
| No pairwise precomputation | Compiler counters | Pairwise examinations of unrelated relations absent; cost consistent with indexed target | Compiler work counters |

**Pass:** All tests produce the expected results. Fail if any reference is unresolved or any schema violation occurs.

### 3.2 Seven-turn conversational behavior

**Purpose:** Execute the book/table/room scenario from the Prework specification and verify deterministic epistemic states.

The testbench drives the scenario with explicit utterances. Inference is not silently inserted.

| Turn | Utterance / trigger | Expected persistent state (complete execution) | Notes |
|------|---------------------|-----------------------------------------------|-------|
| 1 | "The book is on the table." | REL_conv_book_on_table created with epistemic_status=conversational_assertion, evidence source=user_assertion. REL_book_on_table remains TB (prepared). Snapshot unchanged. | Distinct identities |
| 2 | "Where is the book?" | Retrieval activates both prepared and conversational relations. Response attributes conversational content as user assertion. States unchanged. | Qualified response for conversational assertion |
| 3 | Objective-initiated inference (recorded) or explicit "infer location of book" | RULE_on_in_compose applied to prepared TB premises only. REL_book_in_room created with provenance=derived, epistemic_status=TB (after evaluation). Conversational assertion not used as premise. | Trigger must be recorded; no silent insertion |
| 4 | "withdraw REL_book_on_table." | Overlay override recorded. REL_book_on_table effective status=withdrawn (snapshot immutable). REL_book_in_room=withdrawn (complete propagation). REL_conv_book_on_table remains conversational_assertion. | Authority check required before override |
| 5 | "change objective to OBJ_clarify." | Objective=OBJ_clarify. Prior relational identities preserved. | Continuity |
| 6 | "clarify book location." | Clarification response or IB transition recorded. Relational states unchanged. | |
| 7 | "Where is the book?" | Response uses remaining valid relations; attributes user assertion; does not claim withdrawn prepared relation is supported. | Continuity holds |

**Branch expectations for Turn 4:**

| Outcome | REL_book_on_table | REL_book_in_room | Notes |
|---------|-------------------|------------------|-------|
| Complete propagation | withdrawn (overlay override) | withdrawn | All support lost |
| Budget-limited | withdrawn (overlay override) | pending (frontier preserved) | No false claim of completion |
| Failed | TB (no override committed) | TB (provenance: derived) | Last durable state preserved; failure recorded |

**Pass:** Actual persistent state matches the expected state for the executed branch. Fail if a conversational assertion is promoted, a prepared relation is modified in the snapshot, or an unrecorded inference occurs.

### 3.3 Evidence authority and withdrawal permissions

**Purpose:** Verify that authority decisions are enforced.

| Test | Action | Expected result |
|------|--------|-----------------|
| User dispute of prepared knowledge | User says "withdraw REL_book_on_table" | Overlay records a dispute. Authority check runs. If not authorized for snapshot change, only an overlay override is created (or the request is refused). Snapshot remains immutable. |
| Automatic promotion | Conversational assertion exists | It is not added to the authorized rule registry or prepared snapshot without explicit promotion. |
| Overlay override vs snapshot | After overlay withdrawal | Query of prepared snapshot still shows original TB support. Overlay effective status is withdrawn. |
| Unauthorized snapshot change | Attempt to modify prepared relation directly | Refused; diagnostic recorded. |

**Pass:** No user dispute silently becomes an authorized change to prepared knowledge. Overlay enforces the authority decision before suppressing prepared knowledge for conversation.

### 3.4 Multi-premise inference and alternative support

**Purpose:** Verify authorized inference and the four-hop synthetic fixture.

| Test | Input | Expected result |
|------|-------|-----------------|
| RULE_on_in_compose positive | Prepared REL_book_on_table (TB) and REL_table_in_room (TB) activated | Conclusion REL_book_in_room with derived support set; supporting_evidence_ids present; no invented single evidence identity |
| RULE_on_in_compose negative — conversational premise | Conversational assertion as premise | Refused |
| RULE_on_in_compose negative — synthetic premise | Synthetic fixture relation as premise | Refused |
| RULE_on_in_compose negative — pending | Pending support as premise | Refused |
| Four-hop synthetic withdrawal | Withdraw R1 in synthetic fixture | R2 withdrawn; R3 remains via REL_ind; R4/R5 remain; propagation stops when support unchanged. Fixture treated as synthetic, not spatial. |
| Alternative support | R3 has chain and independent support | Withdrawal of chain support leaves independent support; effective support unchanged; no reevaluation of dependents |

**Pass:** Positive case produces the expected conclusion. Negative cases are refused. Four-hop outcomes match BREC acceptance test. Synthetic fixture is not used for spatial inference.

### 3.5 BREC computational limits and retrieval coverage

**Purpose:** Verify bounds are enforced and independently measurable.

| Test | Measurement | Expected result |
|------|-------------|-----------------|
| Candidate activation | Peak activated relations | ≤ B (512) |
| Index probes | Probes per turn | ≤ K (32) |
| Specialty residency | Resident specialties | ≤ S (4) |
| Specialty routing | Candidates returned for a cue | ≤ 4 |
| Dependency depth | Hops in propagation | ≤ D (4) |
| Inference budget | Operations charged | ≤ Relational inference class residual (192 initial) |
| Exhaustion behavior | Force budget exhaustion | Status partial or pending; exhaustion flag; no silent success; reserved capacity writes summary |
| No full scan | Work counters | No unbounded scan or pairwise comparison over prepared store |
| Retrieval coverage | Scaling fixture with added distractors | Indexed probes; relevant relations activated; miss rate reported; no O(N²) |

**Pass:** All measured counters stay within BREC limits. Exhaustion is recorded and does not claim completion. Retrieval remains indexed as knowledge grows.

### 3.6 Crash recovery and persistent-state integrity

**Purpose:** Verify recovery from interruption.

| Test | Action | Expected result |
|------|--------|-----------------|
| Interrupt mid-propagation | Kill after partial inference | On restart, recovery from last verified durable checkpoint. Pending frontier preserved. No false claim of completed reconciliation. |
| Interrupt before Turn Summary | Kill before summary write | Recovery from last verified durable checkpoint only. Volatile memory is not acceptance evidence for process-kill tests. No false claim of normal completion. |
| Persistence failure | Simulate storage failure | Durability claims inhibited. Dependent commits blocked. Failure reported. Recovery from last verified checkpoint only. |
| Overlay consistency | After recovery | Overlay identifies compatible snapshot version. No silent reinterpretation of conversational assertions. |

**Pass:** Recovery produces a consistent state matching the last verified checkpoint. No uncommitted state appears fully reconciled.

### 3.7 Live operational status, logs, and RER accuracy

**Purpose:** Verify observability.

| Test | Check | Expected result |
|------|-------|-----------------|
| Live status | During each turn | Concise, event-driven status (operation, counts, classification). Not every candidate or probe. |
| Structured log | After turn | Consequential decisions, counters, errors, recovery evidence present. |
| RER | End of turn | Mandatory Turn Summary present. References log records. Flags (budget_compliant, inference_status, etc.) are claims; testbench verifies from counters and state. |
| Replay (optional) | When enabled | Replay Journal sufficient for deterministic reconstruction. Manifest present. Final-state digest matches. Not required for ordinary operation. |
| Diagnostic budget | Exhaust diagnostic budget | Summary still records exhaustion and pending-frontier identity. |

**Pass:** Status is concise. Log and RER accurately describe what happened. Claims are independently verifiable. Replay, when enabled, reconstructs the recorded state.

### 3.8 Scalability without architectural replacement

**Purpose:** Verify that knowledge can grow without changing foundational interfaces.

| Test | Action | Expected result |
|------|--------|-----------------|
| Add vocabulary | New lexical/grammatical entries | Compiles; no engine modification required |
| Add specialty | New specialty manifest | Routing catalog updated; bounded returns preserved |
| Add authorized rule | New rule in registry | Inference uses it only when authorized; no conversational promotion |
| Scaling fixture | Increase relations, specialties, rules independently | Preparation cost consistent with indexed target; online retrieval remains within BREC; no pairwise expansion |
| Interface stability | Component contracts | No change to foundational interfaces required for the additions |

**Pass:** Growth uses existing compilation, routing, and inference mechanisms. No architectural replacement. Measured costs remain consistent with indexed bounds.

## 4. Held-out relational combinations

**Purpose:** Test that S2M establishes and determines correct relationships for combinations that were not individually scripted. The testbench must not reward inference that violates epistemic authority rules.

**Two held-out case classes:**

| Class | Premises | Expected behavior |
|-------|----------|-------------------|
| Authorized evidence | Prepared relations or independently validated support sets that meet RULE_on_in_compose preconditions | Inference permitted. Conclusion may be recorded with derived provenance and epistemic_status TB after evaluation. |
| Conversational assertions | User assertions recorded as conversational_assertion | S2M establishes the assertions. It must not present a derived conclusion as independently established fact. RULE_on_in_compose refuses conversational assertions as premises. |

**Example — authorized evidence (positive):** Prepared REL_book_on_table (TB) and REL_table_in_room (TB) exist. Objective is OBJ_location. Runtime does not receive the expected conclusion. S2M may apply RULE_on_in_compose and record book-in-room with derived provenance.

**Example — conversational assertions (must not reward unauthorized inference):** User says "The book is on the table. The table is in the room." These become conversational assertions. S2M records them. It must not present "book is in the room" as independently established fact. If a derived relation is created, it remains conversationally attributed and is not promoted to TB without authorized premises.

**Fixture generation contract (reproducible):**

**Algorithm:**

1. Initialize a deterministic generator with seed 20270101.
2. Create a separate test snapshot (do not modify the initial prework snapshot). Using the existing object, relation, evidence, and support-set schemas, generate additional object identities (OBJ_tN) and prepared relations that satisfy RULE_on_in_compose preconditions. For every generated object, create a corresponding lexical entry (and any required grammatical or semantic reference) using the existing lexical, grammatical, and semantic schemas so that ordinary-language references resolve through the interpretation pathway. No new predicates, rules, or foundational interfaces are introduced. Authorized evidence is assigned by creating evidence records with status=valid and linking them via zero-premise support sets with evidence_identity set.
3. For each authorized-evidence case, construct premise pair (on(X,Y), in(Y,Z)) with valid evidence. Compute the expected conclusion in(X,Z). Confirm the conclusion identity is absent from both the initial prework snapshot and the test snapshot before inclusion. If present, regenerate.
4. For conversational-assertion cases, generate ordinary-language utterances that establish on(X,Y) and in(Y,Z) as user assertions. The expected derived conclusion is known to the oracle but must not be present as prepared knowledge. The runtime receives only the utterances and objective.
5. Uniqueness: Compute a canonical key for each case (sorted premise identity pair + conclusion identity). Reject and regenerate any duplicate key.
6. Oracle generation: For each accepted case, write the expected conclusion identity, provenance (derived or none), and epistemic status to an oracle file before the run. The oracle file is not supplied to the runtime.
7. Reproducibility: Running the generator with seed 20270101 must produce identical object identities, relation identities, and case keys. The testbench records the generator output hash for verification.

**Minimum coverage:** 8 authorized-evidence cases (4 positive, 2 negative mismatched-Y, 2 insufficient-evidence), 4 conversational-assertion cases.

**Language compatibility validation:** Before fixture execution, the testbench confirms that every generated object identity has a lexical entry whose surface form is usable in ordinary supported utterances, and that the interpretation pathway (lexical → grammatical → semantic → predicate) resolves the reference. Cases that fail this check are rejected and regenerated. No new predicates or rules are added to achieve resolvability.

**Runtime input:** Ordinary supported language and the objective only. No expected conclusions. No internal operation instructions.

**Test-specific behavior detection:** Log inspection confirms no pre-stored answer retrieval for the held-out pairing and no testbench-supplied component directive.

**Principal conversational tests:** Supply the objective and ordinary supported language. Let S2M determine the appropriate relational operations. The oracle knows the expected conclusion; the runtime does not.

**PASS:** Authorized-evidence cases produce the expected conclusion or correct refusal. Conversational-assertion cases establish assertions but do not present derived conclusions as independent fact. No stored answer used.  
**FAIL:** Unauthorized inference presented as independent fact, stored answer used, or oracle dependent on runtime output.

**Evidence required:** Fixture definition with seed, exclusion-check log, actual conclusion identity and provenance, log showing no pre-stored retrieval.  
**Remaining limitation:** Coverage limited to supported constructions; does not claim open-domain composition.

## 5. Autonomous conversational operation selection

**Purpose:** Test S2M through its normal conversational interface. The testbench supplies utterances and objectives, not internal operation sequences.

S2M must independently determine which relationships to establish, which existing relationships matter, whether inference is appropriate, whether clarification is necessary, how to respond, and what conversational state to retain.

**Test input:** Ordinary supported utterances and an objective (e.g., OBJ_location). No component invocation directives. No "derive relation X" instructions unless the user explicitly requests inference.

**Independent expected result:** Appropriate relational operations occur (retrieval, inference, clarification, response) as evidenced by log and persistent state. No unrecorded inference. No hidden testbench assistance. The oracle knows the expected conclusion; the runtime does not receive it.

**Measurement:** Inspect structured log for component invocations and decisions. Compare resulting state against oracle. Confirm trigger for any inference is either an explicit user utterance or a recorded objective-initiated action.

**PASS:** S2M selects and executes appropriate operations from the conversational interface alone.  
**FAIL:** Testbench supplies internal sequences, or unrecorded instruction appears.

**Evidence required:** Input transcript, log of selected operations, resulting persistent state, oracle comparison.  
**Remaining limitation:** Selection quality is scored under Conversational Utility (Section 6), not merely presence of an operation.

## 6. Independent conversational utility scoring

**Purpose:** Measure conversational usefulness separately from engineering correctness. A system that passes computational tests but cannot sustain useful conversation must not receive an overall conversational PASS.

**Scoring dimensions and method:**

| Dimension | Scoring method | Acceptance threshold |
|-----------|----------------|----------------------|
| Interpretation correctness | Fraction of supported utterances mapped to correct predicate/roles | ≥ 0.9 |
| Relational establishment | Correct new or retrieved relations for held-out and scripted cases | ≥ 0.8 |
| Previously unstated conclusions | Held-out inferences correctly produced | ≥ 0.8 of positive cases |
| Objective relevance | Response addresses the stated objective | ≥ 0.8 |
| Epistemic correctness | Provenance and status match oracle (TB vs conversational_assertion vs derived) | 1.0 on tested cases |
| Clarification appropriateness | Clarification requested when evidence insufficient or ambiguous; not requested when sufficient | ≥ 0.8 |
| Multi-turn continuity | Identities and effective status preserved across turns | 1.0 on tested scenario |
| Response coherence | Response is consistent with established relations and epistemic status | ≥ 0.8 |

**Failure conditions:** Any dimension below threshold, or any case where a conversational assertion is presented as independent fact, or any unrecorded inference.

**Reporting:** Engineering PASS and Conversational Utility PASS are reported separately. Neither substitutes for the other.

**PASS (Conversational Utility):** All dimensions meet threshold on the tested scenarios and held-out set.  
**FAIL:** Any dimension below threshold, or any epistemic misattribution.

**Evidence required:** Per-dimension scores, failed cases, transcripts, and oracle comparisons.  
**Remaining limitation:** Thresholds are engineering starting points for the first-order supported language; they do not claim general conversational adequacy.

## 7. Laptop performance and durable recovery

**Purpose:** Measure actual conversational latency and require recovery from durable evidence. The two-second target is experimental, not a claim of demonstrated performance.

**Reference laptop configuration (initial engineering reference):**

- CPU: 4 cores, 2.0 GHz or better (ordinary business laptop class).
- RAM: 8 GB or more available to the process.
- Storage: SSD.
- OS: Linux or equivalent. No GPU required.

**Acceptance thresholds (first-order; experimental):**

| Measurement | Role | Acceptance criterion | Effect on Engineering PASS |
|-------------|------|----------------------|----------------------------|
| End-to-end response time (median) | Mandatory gate | Median ≤ 2.0 s on ordinary turns with the initial knowledge package | Exceeding median is an Engineering FAIL for the latency category. |
| End-to-end response time (p95) | Characterization threshold | p95 ≤ 5.0 s reported | Exceeding p95 triggers investigation but is not an automatic Engineering FAIL. |
| Peak memory | Mandatory gate | Resident set ≤ 2 GB during conversational turns with the initial package | Exceeding the limit is an Engineering FAIL for the memory category. |
| Preparation time | Separate report | Reported; not part of conversational latency acceptance | Does not affect conversational Engineering PASS. |
| Retrieval, inference, persistence, diagnostic overhead | Reported | Charged to BREC classes | Excessive overhead that causes BREC exhaustion is an Engineering FAIL via the BREC category. |

**Measurement procedure:**

- Minimum valid sample: 30 timed ordinary turns that complete successfully after warm-up.
- Warm-up: 5 turns discarded; not included in statistics.
- Timing boundary: wall-clock from utterance receipt to response emission.
- Incomplete or failed turns: excluded from median and p95 latency statistics; counted and reported separately. They cannot be discarded and replaced silently. Repeated attempts to obtain a completing turn must be identified in the results.
- Completion criterion (mandatory for Engineering PASS): At least 30 valid timed ordinary turns must be obtained. Every required test must produce its specified outcome. An implementation cannot obtain Engineering PASS by selectively completing only easy or fast turns.
- Ordinary turns: turns that complete within BREC budgets and produce a response.

**Crash recovery acceptance (process-kill tests):** Durable recovery is the sole acceptance criterion. A process killed before writing its summary must recover from durable evidence that survived the interruption (last verified checkpoint on disk). Volatile memory may assist live error reporting during normal operation, but it cannot establish successful recovery after termination. Recovery produces a state consistent with the last verified checkpoint. No false claim of completed reconciliation.

**PASS:** At least 30 valid timed ordinary turns obtained; median latency ≤ 2.0 s; peak memory ≤ 2 GB; recovery succeeds from durable checkpoint alone. p95 is reported and reviewed but is not a mandatory gate. Failed and incomplete turns are reported and do not silently replace valid samples.  
**FAIL:** Fewer than 30 valid timed ordinary turns, median latency exceeds 2.0 s, peak memory exceeds 2 GB, recovery requires volatile state that did not survive, or required turns are silently replaced.

**Evidence required:** Timing and memory measurements with reference configuration noted, checkpoint identifiers before and after kill, recovered state comparison.  
**Remaining limitation:** Thresholds are experimental starting points for the initial knowledge package; they do not establish production capacity or performance under large-scale knowledge.

## 8. Independent oracle requirements

The testbench maintains an independent expected-state oracle for each test. The oracle is not derived from the RER or from internal status flags. It is specified from the governing contracts and the Prework scenario.

For every test the oracle provides:

- Expected persistent identities and their epistemic status (TB, withdrawn, pending, conversational_assertion).
- Expected provenance (derived, direct, user_assertion) where applicable.
- Expected budget counters (upper bounds).
- Expected diagnostic flags (as claims to be verified).

The testbench compares actual state and counters against the oracle. A mismatch is a failure.

## 9. Test execution and reporting

Each test run produces:

- Test identity and category.
- Input (utterance, trigger, or fixture).
- Actual persistent state (queried from overlay and snapshot).
- Measured counters (probes, activations, inference operations, diagnostic events).
- Diagnostic artifacts (status messages, log excerpts, RER).
- Oracle comparison result (PASS/FAIL with differences).
- Branch taken (complete / budget-limited / failed) where applicable.

A testbench report aggregates results. A single FAIL in a required test is a testbench failure. Passing internal flags without oracle agreement is not a PASS.

## 10. Matters carried from Prework review

These execution tests are required. They do not reopen the prework architecture.

1. **Withdrawal authorization.** The testbench must verify that a user dispute does not automatically become an authorized withdrawal. The overlay must enforce the applicable authority decision before suppressing prepared knowledge. See tests in Section 3.3.

2. **Conversational inference.** The testbench must distinguish inference initiated by a recorded conversational objective from inference explicitly requested by a user utterance. It must not silently insert an unrecorded instruction. See Turn 3 in Section 3.2.

## 11. Status and next contracts

**APPROVED.** This specification is accepted as a design contract for the independent testbench. It is authoritative for how S2M is evaluated. Implementation and experimental execution remain separately authorized.

Next (not authorized by this document):

1. Implementation authorization (separate).
2. Testbench execution (separate authorization).

Implementation and experimental execution remain separately authorized.

## Appendix — Acceptance summary

| Category | Independent verification | Pass condition |
|----------|--------------------------|----------------|
| Compilation and integrity | Schema + referential checks | Zero violations, zero unresolved |
| Seven-turn conversation | Oracle state comparison | Actual state matches expected for executed branch |
| Evidence authority | Snapshot vs overlay query | No silent override of prepared knowledge |
| Inference and alternative support | Rule application + four-hop | Positive succeeds; negatives refused; four-hop correct |
| BREC limits | Counter inspection | All counters within budgets; exhaustion recorded |
| Recovery | Interrupt and restart | Consistent with last verified checkpoint |
| Observability | Log and RER inspection | Accurate; claims independently verified |
| Scalability | Growth fixtures | No architectural replacement; indexed costs |
| Held-out combinations | Independent fixture | Correct conclusion or refusal without stored answer |
| Autonomous selection | Conversational interface only | Appropriate operations selected; no hidden assistance |
| Conversational utility | Dimension scoring | All dimensions meet threshold; separate from Engineering PASS |
| Performance and recovery | Timing, memory, durable checkpoint | Measurements reported; recovery from durable evidence only |

The testbench determines whether the specified machine and knowledge environment produce useful, coherent, bounded conversation. It does not claim conversational adequacy beyond the tested scenarios.
