# S2M Relational Storage and Dependencies Specification

**Status:** REVIEW — design only; no implementation authorized  
**Date:** 2027-01-01  
**Location:** `docs/s2m_relational_storage_and_dependencies_specification.md`  
**Scope:** Persistent relational identities, forward and reverse dependency indexes, support-state management, transactional inference, crash recovery, specialty loading, and SQLite schema contracts for the first-order S2M layer. Complies with approved BREC and Execution Visibility contracts.

## 1. Purpose and authority

This specification defines the persistent storage of relational knowledge and the dependency structures that enable bounded, incremental inference. It is the single authority for:

- Persistent relational identities and their lifecycle.
- Forward and reverse dependency indexes.
- Support-state changes and alternative support.
- Transactional inference and resumable propagation.
- Crash recovery and durable commit boundaries.
- Specialty loading and unloading without loss of established knowledge.
- SQLite schema, indexes, and migration contracts.
- Interaction of the persistent structured log and recovery checkpoints with storage transactions.

BREC remains authoritative for computational bounds. Execution Visibility remains authoritative for evidence format and verification. No implementation or experiment is authorized by this document.

## 2. Persistent relational identities and lifecycle

Every relational object has a stable, immutable identity that persists across turns, specialty loads, and process restarts. Identity is independent of support status and of the specialty slice that currently holds it.

Lifecycle states include:

- Prepared: present in a published knowledge snapshot.
- Active: currently resident or referenced in the working set.
- Pending: support state under evaluation or propagation incomplete.
- Withdrawn: support withdrawn; identity retained for history and possible re-support.
- Archived: retained for audit; not eligible for ordinary activation.

Identities are never reused. Withdrawal does not delete the identity or its historical dependency records.

## 3. Forward and reverse dependency indexes

Two indexes are maintained for every published knowledge snapshot:

- Forward dependency index: from a supporting relation to the relations it supports.
- Reverse dependency index: from a supported relation to the relations that support it.

Both indexes are immutable within a knowledge snapshot version. Online updates occur only through a new snapshot publication or through explicit, transactional revision of support edges that does not alter historical snapshots.

Index lookups are charged against the BREC index-probe budget. Pagination is bounded. No exhaustive scan of either index is permitted during an ordinary turn.

## 4. Support-state changes and alternative support

A relation is supported if and only if at least one of its supporting relations is currently supported. Support is not transitive by automatic derivation; it is evaluated only through the reverse-dependency index.

When a supporting relation is withdrawn, the reverse-dependency index identifies dependents. For each dependent:

- If alternative support remains, the dependent’s effective support state is unchanged and propagation stops.
- If all support is lost, the dependent is marked pending or withdrawn and propagation continues under the inference budget.

Independent support (a supporting relation not itself dependent on the withdrawn chain) is recorded as an ordinary reverse-dependency edge. The four-hop fixture in Execution Visibility is the acceptance test for correct termination when alternative support exists.

## 5. Transactional inference and resumable propagation

Inference propagation is transactional. A propagation begins with a durable pending-frontier record. Each support-state reevaluation and each resulting epistemic transition is applied under a storage transaction that also advances the frontier.

Propagation is resumable: on restart the pending frontier is read and processing continues from the last committed dependency. Resumption is idempotent; a dependency is reevaluated only if its effective support state may have changed since the last evaluation.

No partial propagation may leave persistent knowledge appearing fully reconciled. Conclusions that depend on an incomplete frontier remain marked pending.

## 6. Crash recovery and durable commit boundaries

Durable commit boundaries are the storage transactions that advance the pending frontier or publish a support-state change. Recovery records required by Execution Visibility are written inside or immediately after these transactions and reference the frontier and state identities rather than copying structures.

On restart, recovery proceeds only from the last verified durable checkpoint. If a transaction failed before commit, the prior frontier remains the recovery point and no uncommitted state is treated as reconciled.

Persistence-I/O costs of recovery checkpoints and frontier updates are charged to the explicit persistence-I/O budget. Checkpoint payloads remain bounded independent of N.

## 7. Specialty loading and unloading

Specialty slices are loaded and unloaded by conversational cue under the resident-specialty budget. Loading a specialty adds its relations and dependency edges to the searchable indexes for the current knowledge snapshot; it does not alter established identities or previously committed support states.

Unloading a specialty removes it from the resident working set but retains all identities, dependency records, and support states in the persistent store. Previously established knowledge is never lost by unloading.

Specialty manifests are versioned and referenced by the knowledge snapshot. Loading is charged against the specialty and index-probe budgets.

## 8. SQLite schema, indexes, and migration contracts

The persistent store is a single SQLite database per knowledge snapshot (or a versioned set of databases). Required tables include:

- `relations`: identity, type, specialty, current support status, version.
- `forward_deps`: supporter_id, supported_id.
- `reverse_deps`: supported_id, supporter_id.
- `pending_frontier`: turn_id, last_sequence, frontier_identity, inference_status.
- `support_history`: relation_id, from_status, to_status, turn_id, sequence.

Indexes exist on identity columns and on the dependency foreign keys. All ordinary-turn queries use these indexes; no full-table scans are permitted under BREC.

Schema migrations are versioned, forward-only within a snapshot lineage, and recorded in a `schema_version` table. A published knowledge snapshot is immutable; revisions produce a new snapshot version.

## 9. Interaction with structured log and recovery checkpoints

The persistent structured log required by Execution Visibility records consequential decisions, resource counters, errors, and recovery evidence. Log records reference relation identities, frontier identities, and turn identifiers; they do not duplicate dependency graphs.

Recovery checkpoints and log writes that must be durable occur inside or immediately after the storage transactions that advance the frontier. They are charged to the persistence-I/O budget and must not create unnecessary disk overhead beyond that budget. Non-durable operational status messages are not written to the structured log.

Checkpoint or log-write failure follows the persistence-failure rules of Execution Visibility: no claim of durable reconciliation, in-memory retention where possible, independent diagnostic channel, and recovery only from the last verified durable checkpoint.

## 10. Compliance

All storage operations comply with BREC resource budgets (index probes, candidate activation, specialty residency, persistence-I/O) and with Execution Visibility evidence requirements (RER references, recovery records, completeness flags). Independent verification uses the four-hop fixture and observable persistent state.

## 11. Status and next contracts

**REVIEW.** This specification is the third of the governing design deliverables. Upon review and acceptance it becomes authoritative for persistent relational storage and dependency contracts.

Next (not authorized by this document):

1. Knowledge Preparation and Dictionaries specification.
2. Eight Component Contracts.
3. Independent Testbench.
4. Implementation authorization (separate).

Implementation remains separately authorized.
