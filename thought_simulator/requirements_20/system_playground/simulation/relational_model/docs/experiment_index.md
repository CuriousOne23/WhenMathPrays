# Experiment Index

**Status:** Current as of 2027-01-02.

| Experiment | Status | Location |
|------------|--------|----------|
| First Flight | CLOSED | Evidence: `experiments/first_flight/results/first_flight_evidence.md`  
Specification: `docs/first_flight_specification.md` (Revision 5) |
| Phase 2 Boundary Characterization | Stages 2–3 COMPLETE (Stages 4–5 not authorized) | Evidence: `experiments/phase2/results/phase2_characterization_evidence.md`  
Proposal: `docs/phase2_boundary_characterization_proposal.md`  
Fixtures: `experiments/phase2/fixture_specification.md`  
Measurement procedure: `experiments/phase2/measurement_and_classification.md` |
| Relational Objective Resolution | FIRST EXECUTION CLOSED | Architecture: `docs/relational_objective_resolution_architecture_proposal.md`  
Implementation plan: `docs/ror_implementation_and_experimental_plan.md`  
Implementation specification: `docs/ror_implementation_specification.md`  
Stage B closeout: commit `0946303e7862b71f115f3dce56f945d9fb3ffc61`  
Execution authorization: `docs/ror_experimental_execution_authorization.md`  
Evidence: `experiments/ror/results/ror_first_execution_evidence.md`  
Closeout: `docs/ror_first_execution_closeout.md` |
| Relational Architecture Comparative | PROPOSED (Track B; no implementation) | Proposal: `docs/relational_architecture_comparative_proposal.md` |
| ROR Selectivity and Scaling | PARTIAL CHARACTERIZATION CLOSED (Track A) | Proposal: `docs/ror_selectivity_scaling_proposal.md`  
Authorization: `docs/ror_selectivity_scaling_authorization.md`  
Harness: `experiments/ror/run_selectivity_scaling_corrected.py`  
Execution evidence: `experiments/ror/results/ror_selectivity_scaling_execution.md`  
Closeout: `docs/ror_selectivity_scaling_closeout.md`  
Preliminary diagnostic (preserved): `experiments/ror/results/ror_selectivity_scaling_evidence.md` |
| S2M Bounded Relational Execution Contract | APPROVED (design contract accepted; no implementation authorized) | Specification: `docs/s2m_brec_specification.md` |
| S2M Execution Visibility | APPROVED (design contract accepted; no implementation authorized) | Specification: `docs/s2m_execution_visibility_specification.md` |
| S2M Relational Storage and Dependencies | APPROVED (design contract accepted; no implementation authorized) | Specification: `docs/s2m_relational_storage_and_dependencies_specification.md` |
| S2M Knowledge Preparation and Dictionaries | REVIEW (design only; no implementation authorized) | Specification: `docs/s2m_knowledge_preparation_and_dictionaries_specification.md` |
| S2M Eight Component Contracts | APPROVED (design contract accepted; no implementation authorized) | Specification: `docs/s2m_eight_component_contracts.md` |
| S2M Prework Artifacts and Initial Knowledge | APPROVED (design contract accepted; no implementation authorized) | Specification: `docs/s2m_prework_artifacts_and_initial_knowledge_specification.md` |
| S2M Independent Testbench | APPROVED (design contract accepted; no implementation authorized) | Specification: `docs/s2m_independent_testbench_specification.md` |
| S2M First-Order Implementation (this repository) | IN PROGRESS (implementation scaffold started under explicit user authorization in session) | Package: `s2m/`  
Tests: `tests/s2m/`  
Docs: `s2m/docs/` |

First Flight is closed. Phase 2 Stages 2–3 have been executed against the unmodified first-flight baseline. All 13 fixture configurations produced three complete passing runs (39 total). No resource failures were observed. Further stages require separate authorization.

## Next Research Direction

Two tracks. Agreement on direction is not authorization to execute.

**Track A — Engineering efficiency.** PARTIAL CHARACTERIZATION CLOSED. Computational bottleneck observed within achieved bounds; full proposed range not achieved. Closeout: `docs/ror_selectivity_scaling_closeout.md`. Execution evidence: `experiments/ror/results/ror_selectivity_scaling_execution.md`. Proposal and authorization preserved.

**Track B — Architectural contribution.** Comparative specification of the proposed relational lifecycle against existing mechanisms. Proposal: `docs/relational_architecture_comparative_proposal.md`. Status: PROPOSED. No implementation.

ROR first execution remains closed and accepted. Closeout: `docs/ror_first_execution_closeout.md`. That record is not revised by these proposals.

Boundaries: Stage 4 optimization not authorized, Path A integration not authorized, A3 paused, A4 unauthorized. No new software project.

### S2M First-Order Architecture Proposal

See [S2M First-Order Relational Conversation Architecture Proposal](s2m_first_order_architecture_proposal.md). This is a proposed design direction within ROR, not an executed experiment or implementation authorization. Closed ROR/Track A evidence, proposed Track B, and Path A boundaries remain unchanged. Development sequence now requires knowledge preparation and dictionaries as a prerequisite before implementation.

### S2M Bounded Relational Execution Contract (BREC)

See [S2M Bounded Relational Execution Contract](s2m_brec_specification.md). Status: APPROVED. Design contract accepted; no implementation authorized. Governing computational constraints for the first-order S2M layer (resource budgets, O(1) activation scheduler, incremental dependency traversal, exhaustion and recovery invariants, four-hop withdrawal acceptance fixture). Closed ROR/Track A evidence, proposed Track B, and Path A boundaries remain unchanged.

### S2M Execution Visibility

See [S2M Execution Visibility Specification](s2m_execution_visibility_specification.md). Status: APPROVED. Design contract accepted; no implementation authorized. Defines the mandatory Turn Summary, optional Replay Journal, RER schema and completeness flags, BREC-compliant diagnostic accounting, failure reporting, operational status, persistent structured log, and independent verification including the four-hop withdrawal fixture.

### S2M Relational Storage and Dependencies

See [S2M Relational Storage and Dependencies Specification](s2m_relational_storage_and_dependencies_specification.md). Status: APPROVED. Design contract accepted; no implementation authorized. Defines persistent relational identities, forward and reverse dependency indexes, support-set semantics, transactional inference, crash recovery, specialty loading, SQLite schema contracts, prepared-snapshot versus conversational-overlay distinction, and interaction with structured logs and recovery checkpoints. Implementation clarifications on bounded support-set evaluation and snapshot-overlay compatibility are recorded for later contracts.

### S2M Knowledge Preparation and Dictionaries

See [S2M Knowledge Preparation and Dictionaries Specification](s2m_knowledge_preparation_and_dictionaries_specification.md). Status: REVIEW. Design only; no implementation authorized. Defines dictionary files, YAML/JSON schemas, offline compilation into the shared identity and support-set model, selective indexes and specialty manifests, versioning and migration, BREC-compliant retrieval, and independent validation. Prohibits exhaustive pairwise precomputation. Establishes that new vocabulary, knowledge, specialties, and rules can be added without modifying the fundamental engine or introducing unbounded online work.

### S2M Eight Component Contracts

See [S2M Eight Component Contracts](s2m_eight_component_contracts.md). Status: APPROVED. Design contract accepted as the fifth S2M design deliverable; no implementation authorized. Engineering contracts for the eight components with pure JSON Schema interfaces. GovernanceEvent separates basin membership from epistemic_status (including conversational_assertion). GovernedRelationalResponse requires evidence_source and support_set_ids; derived conclusions use supporting_evidence_ids. Explicit conversational-assertion creation ownership under Governance with epistemic-authority boundaries. Realization driven by GovernedRelationalResponse. BREC-aligned accounting. Three worked examples. Expanded acceptance matrix. Mechanical schema and Example A validation PASS recorded in Section 12. Direct-assertion representation verified consistent.

### S2M Prework Artifacts and Initial Knowledge

See [S2M Prework Artifacts and Initial Knowledge Specification](s2m_prework_artifacts_and_initial_knowledge_specification.md). Status: APPROVED. Design contract accepted; no implementation authorized. Defines the exact initial prework package. PRED_synth registered as fixture-only with ordinary use prohibited. Overlay-level withdrawal of prepared knowledge defined with explicit authority (user dispute does not silently invalidate prepared knowledge; snapshot remains immutable). Deterministic epistemic outcomes for complete, budget-limited, and failed propagation; derivation provenance separated from epistemic classification. Complete mechanical validation of all initial YAML artifacts and cross-file references PASS (62 entries). Compatible with governing contracts.

### S2M Independent Testbench

See [S2M Independent Testbench Specification](s2m_independent_testbench_specification.md). Status: APPROVED. Design only; no implementation authorized. Defines independent tests for compilation, seven-turn conversation, evidence authority, inference, BREC limits, recovery, observability, and scalability. Adds held-out relational combinations with authorized-evidence vs conversational-assertion distinction, concrete reproducible fixture-generation contract including lexical entries for generated objects so ordinary-language references resolve, autonomous conversational operation selection, independent conversational utility scoring, and performance sample integrity (minimum 30 valid timed ordinary turns required; failed/incomplete turns reported and cannot silently replace samples; median ≤2.0 s and peak memory ≤2 GB are mandatory gates; p95 is characterization only). Oracle comparison required.

### S2M First-Order Functional Relational Reasoning Objective

See [S2M First-Order Functional Relational Reasoning Objective](s2m_first_order_functional_reasoning_objective.md).

**Status:** REVIEW. Proposed research and evaluation direction; no implementation authorized by this document.

Establishes functional relational thinking within S2M's defined knowledge and capability space as the primary first-order research objective, with answer accuracy characterized separately.

Proposes overlapping What, How, Why, and When organizing dimensions; general prework for accomplishing objectives and acquiring knowledge; object-centered capability assessment; prework-relative knowledge-gap identification; and an IB/TB/GB-governed conversational continuation cycle.

Functional evidence, epistemic integrity, and BREC compliance remain distinct. Existing Engineering andnding explicit review and approval.
