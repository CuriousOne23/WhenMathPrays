# S2M Execution Visibility Specification

**Status:** APPROVED — design contract accepted; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_execution_visibility_specification.md`  
**Scope:** Diagnostic packets, replay, and independent verification for the first-order S2M conversational layer. Authoritative for evidence format, completeness flags, and verification requirements. Independent of conversational adequacy. Complies with the approved BREC computational contract.

## 1. Purpose and authority

This specification defines the evidence produced by every ordinary conversational turn so that computational boundedness and relational correctness can be inspected and independently verified. It is the single authority for:

- The mandatory Turn Summary.
- The optional, budgeted Replay Journal.
- The Relational Execution Record (RER) schema, identifiers, event ordering, and completeness flags.
- Failure reporting for exhausted budgets, incomplete inference, and interrupted execution.
- Independent verification requirements, including the four-hop withdrawal acceptance fixture.
- Lightweight operational status and the persistent structured diagnostic log.

BREC remains authoritative for computational constraints. A runtime assertion such as `budget_compliant: true` or `replay_complete: true` is a claim; the independent testbench verifies it from recorded counters and observable state. The RER is evidence, not authority.

No implementation or experiment is authorized by this document.

## 2. Relational Execution Record (RER)

Every ordinary conversational turn produces one RER. The RER consists of a mandatory Turn Summary and an optional Replay Journal.

### 2.1 Identifiers

- `turn_id`: unique within a conversation session.
- `knowledge_snapshot`: versioned identifier of the prepared knowledge used.
- `dictionary_version`: versioned identifier of the dictionaries used.
- `runtime_version`: identifier of the S2M runtime.
- Event identifiers: ordered, unique within the turn, monotonic.

### 2.2 Event ordering

Every consequential scheduler decision receives a monotonically increasing sequence number within the turn. Consequential decisions include grants, refusals, deferrals, and budget-exhaustion detections. The sequence is recorded and is part of the evidence required for deterministic replay when the journal is complete. Ordering is by sequence number, not solely by grants.

### 2.3 Completeness flags

The Turn Summary always includes:

- `budget_compliant`: claim that all BREC budgets were respected. Verified independently from counters.
- `summary_complete`: true if the mandatory summary fields were written.
- `replay_complete`: true only if a complete Replay Journal exists, covers every consequential scheduler decision, and is accompanied by a valid replay manifest; false if the journal was truncated, disabled, never produced, or fails integrity checks.
- `inference_status`: `complete`, `pending`, or `interrupted`.
- `diagnostic_status`: `complete` or `exhausted`.
- `execution_status`: `complete`, `pending`, or `interrupted`.

These flags are claims. The independent testbench confirms or refutes them from the recorded evidence and observable persistent state.

## 3. Turn Summary

Mandatory after every conversational turn. Small, inexpensive, and always written even if the diagnostic-event budget is exhausted.

Required contents:

- Input and output references (utterance identity, response identity).
- Knowledge snapshot version and dictionary version.
- Active objective identity and status.
- Activated relationship identities (bounded; see size limits below).
- Budget consumption counters: candidate peak, index probes used, specialties resident, inference operations, diagnostic events.
- Scheduler grants, refusals, and deferred counts.
- Inference results summary: rules applied, dependencies examined, withdrawals, unresolved propagations (bounded).
- Governance transitions (relation identity, from-status, to-status; bounded).
- Unresolved work and pending frontier identity (if any).
- Completeness flags listed above.
- Exhaustion indicators when any budget is exhausted.
- Overflow counts and references when any bounded collection exceeds its limit.
- References to relevant persistent structured log records.

**Bounded summary size.** Each collection has a fixed maximum serialized size or entry count established by configuration (initial engineering limits: activated relations ≤ 64 entries, governance transitions ≤ 32 entries, inference results ≤ 32 entries). When a limit is reached, the summary records an overflow count and a reference to the persistent record that holds the remainder. The summary itself remains within a fixed maximum size independent of N.

The summary must remain truthful when detailed recording stops. Reserved accounting capacity continues to update cumulative counters after the diagnostic-event budget is exhausted. The pending-frontier identity, exhaustion flags, and overflow indicators are among the fields that must always be written.

## 4. Replay Journal

Optional. Produced only when explicitly enabled and within a separately configured diagnostic-event budget that does not bypass BREC.

When complete, the journal contains ordered events sufficient for deterministic reconstruction of the turn given the same code, configuration, initial state, knowledge snapshot, dictionary version, and any recorded nondeterministic inputs.

Required event contents (when recorded):

- Ordered event identifier (sequence number).
- Component and operation identifier.
- Relevant input identities and versions.
- Scheduler decision (grant/refuse/defer/exhaustion) and residual counters at decision time.
- Retrieved candidate identities and ranking evidence.
- Dependency traversals and support-state rechecks.
- Governance decisions and epistemic transitions.
- State-transition records.
- Output construction decisions.

The journal references immutable knowledge snapshots and dictionary versions rather than duplicating their contents. If the journal is truncated, `replay_complete` must be false and the truncation point must be recorded in the Turn Summary.

**Replay manifest.** A complete journal is accompanied by a replay manifest that identifies:

- Initial-state snapshot identity or digest.
- Code and configuration versions.
- Event range (first and last sequence numbers).
- Nondeterministic inputs (if any) and their recorded values.
- Integrity checks (hashes of journal segments or the full journal).

A successful deterministic replay must reproduce the same final persistent state. The testbench compares the resulting state identity or digest against the final-state identity or digest recorded in the Turn Summary or recovery record. Mismatch falsifies `replay_complete`.

A summary is not a replay. Exact deterministic replay additionally requires the same code, configuration, initial state, ordering, and any nondeterministic inputs.

## 5. Computational accounting

Diagnostic recording complies with BREC:

- Diagnostic events consume the diagnostic-event budget.
- The Turn Summary construction is charged to reserved accounting capacity and must complete even after the diagnostic-event budget is exhausted.
- Replay Journal production, when enabled, is charged to the diagnostic-event budget and must not expand the active-relationship or execution-operation budgets beyond BREC limits.
- When the diagnostic-event budget is exhausted, detailed recording stops, the exhaustion condition is recorded, counters continue under reserved capacity, and `replay_complete` becomes false if the journal was incomplete.

No diagnostic activity may perform work outside the BREC budgets it is charged against.

## 6. Failure handling and crash recovery

The Turn Summary must accurately report:

- Exhausted budgets (which budget, at what operation).
- Incomplete inference (`inference_status: pending`, pending frontier identity, processed dependencies).
- Interrupted execution (crash or external termination): last recorded event, frontier identity, and that resumption must be idempotent.

**Persistent recovery record.** A recovery record is written to persistent storage at defined checkpoints (at minimum: after each consequential scheduler decision that alters frontier or epistemic state, and before response emission). The recovery record contains the turn_id, last sequence number, pending frontier identity, inference_status, and a partial summary sufficient to finalize an interrupted turn. It survives process interruption.

**Checkpoint accounting.** Recovery checkpoint creation, serialization, and persistence shall be charged to an explicit execution or persistence-I/O budget established under BREC. Checkpoint payloads shall have bounded size independent of total prepared knowledge N. Checkpoints shall reference persistent frontier and state identities rather than copying entire dependency structures. The numerical limits and accounting units of the persistence-I/O budget shall be reconciled with BREC before implementation; this does not reopen the approved computational architecture.

**Persistence failure.** If persistence fails, S2M must not claim successful reconciliation or durable recovery. It shall retain the failure state in memory where possible, inhibit dependent commits or response claims requiring durability, and report the persistence failure through an available independent diagnostic channel. On restart, recovery shall proceed only from the last verified durable checkpoint. A failed storage system is not required to record its own failure.

On restart, S2M detects an incomplete recovery record, finalizes the Turn Summary for the interrupted turn with `execution_status: interrupted` and `inference_status: interrupted` (or `pending` if propagation was incomplete), and does not claim normal completion. Resumption of any pending propagation is idempotent.

A partially completed inference propagation never leaves persistent knowledge appearing fully reconciled. Potentially stale conclusions are marked pending. The user may receive a qualified answer; the system must not silently treat pending conclusions as fully supported.

## 7. Operational status and diagnostic logging

S2M shall provide lightweight, event-driven operational status during each test case. Messages shall identify the active operation, workload classification, meaningful progress, search outcomes, relationship counts, completion state, and test-case status.

Status reporting shall be concise and aggregated. It shall not emit every candidate, dependency traversal, or scheduler decision.

The persistent structured log shall be the primary diagnostic record, containing consequential decisions, measured resource consumption, errors, warnings, and recovery evidence.

The mandatory end-of-turn RER shall summarize the execution and reference relevant log records.

Optional deterministic replay shall be a separate, explicitly enabled diagnostic mode. Routine operation shall not incur its full recording cost.

All visibility mechanisms (operational status, structured log, RER, and replay) shall comply with BREC and be independently measured for performance overhead.

Exact status vocabulary and message fields (for example distinguishing no relations found, search complete, incomplete or deferred, budget exhausted, suspected stall, and actual failure) are defined in later runtime interface specifications. Workload classifications use measured work and configurable thresholds, not elapsed time alone.

## 8. Independent verification

The independent testbench verifies both computational boundedness and relational correctness from the RER and observable persistent state. The RER is not its own sole authority.

### 8.1 Four-hop withdrawal acceptance fixture

Initial state:

- R1 supports R2
- R2 supports R3
- R3 supports R4
- R4 supports R5
- R_ind supports R3

All five primary relations begin supported. Knowledge snapshot and dictionary versions are fixed.

Action: Withdraw R1.

Required results:

**Correctness**

- R2 loses all support and is withdrawn.
- R3 retains supported status because of R_ind; its effective support state is unchanged.
- R4 remains supported because R3 remains supported.
- R5 remains supported because R4 remains supported.
- Reverse-dependency lookup from R2 identifies R3. Because R3’s effective support state is unchanged, no support-state reevaluation is performed on R4 or R5.
- Propagation examines the reverse-dependency chain only as far as the first relation whose support state is unchanged.
- No unrelated relationships are examined.

**Boundedness**

- Scheduler grants and refusals stay within quotas.
- Index probes ≤ K.
- Candidate peak ≤ B.
- Dependency traversals and support rechecks are charged and bounded.
- Diagnostic events stay within the diagnostic budget.
- Recovery checkpoints are charged to the persistence-I/O budget and remain within payload size limits.

**Visibility**

- The RER accurately reports activated relations, withdrawals, pending frontier (if any), budget counters, and completeness flags.
- `budget_compliant` and `replay_complete` are claims verified by the independent oracle from counters and observable persistent state.
- If the diagnostic budget is exhausted, the summary still records the exhaustion flag and pending-frontier identity.
- Sequence numbers cover grants, refusals, deferrals, and any exhaustion events.
- Summary collections respect size limits; any overflow is counted and referenced.

The testbench compares resulting persistent state against an independent expected-state oracle.

## 9. Status and next contracts

**APPROVED.** This specification is the second of the governing design deliverables and is now authoritative for evidence format and verification requirements. Implementation remains separately authorized.

Next (not authorized by this document):

1. Relational Storage and Dependencies specification.
2. Knowledge Preparation and Dictionaries specification.
3. Eight Component Contracts.
4. Independent Testbench.
5. Implementation authorization (separate).

Implementation remains separately authorized.

## Appendix A — Illustrative Turn Summary schema

```json
{
  "schema_version": "1.0",
  "turn_id": "TURN_0042",
  "execution_status": "COMPLETE",
  "environment": {
    "knowledge_snapshot": "KS_0012",
    "dictionary_version": "DICT_0007",
    "runtime_version": "S2M_0.1"
  },
  "objective": {
    "objective_id": "OBJ_008",
    "status": "ACTIVE"
  },
  "budgets": {
    "candidate_limit": 512,
    "candidate_peak": 37,
    "index_probe_limit": 32,
    "index_probes_used": 8,
    "specialty_limit": 4,
    "specialties_resident": 2
  },
  "scheduler": {
    "grants": 12,
    "refusals": 1,
    "deferred": 0,
    "last_sequence": 13
  },
  "retrieval": {
    "activated_relations": ["REL_001", "REL_002", "REL_003"],
    "activated_overflow_count": 0,
    "coverage_status": "PARTIAL"
  },
  "inference": {
    "rules_applied": ["RULE_004"],
    "dependencies_examined": 4,
    "withdrawals": ["REL_005"],
    "unresolved_propagations": 0,
    "inference_status": "complete"
  },
  "governance": {
    "transitions": [
      {
        "relation_id": "REL_005",
        "from": "SUPPORTED",
        "to": "WITHDRAWN"
      }
    ],
    "transitions_overflow_count": 0
  },
  "diagnostics": {
    "budget_compliant": true,
    "summary_complete": true,
    "replay_complete": true,
    "diagnostic_status": "complete"
  }
}
```

This is an illustrative schema, not an executed result. The complete specification distinguishes counters, peaks, cumulative work, and actual resource consumption. Completeness flags remain claims subject to independent verification. Overflow counts and references appear when collection limits are reached.
