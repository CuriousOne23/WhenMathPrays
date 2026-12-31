# Relational Model Phase 2: Boundary Characterization and Engineering Readiness

**Status:** PROPOSED — Stages 2–3 COMPLETE (original proposal preserved)  
**Date:** 2026-12-31  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Predecessor:** First-Flight experiment (CLOSED)  
**Scope:** Standalone relational model only  
**Boundaries:** A3 remains paused. A4 remains unauthorized. No Path A changes.

## Outcome Note (2026-12-31)

Stages 2–3 have been executed against the unmodified first-flight baseline and are COMPLETE.

- Evidence: `experiments/phase2/results/phase2_characterization_evidence.md`
- Final runner commit: `5d0574bae4cfe164264833fc4d65af09aa5fe7e7`
- Measurement JSON SHA-256: `a84b3f9942b16185feda85dc670cb9f47067a9aac730726331b3dbf58e0540b8`
- 13 fixture configurations, 39 complete passing runs, no incomplete runs, no resource failures.
- Stage 4 engineering remains unauthorized. No measured limitation on these fixtures currently justifies optimization.

The remainder of this document is the original proposal, preserved without rewriting.

## 1. Purpose

The first-flight experiment demonstrated that the standalone relational model can construct justified relational conclusions, preserve provenance, revise support status without asserting negation, refuse unsupported operations, and contribute derived relationships to an objective under controlled conditions.

Phase 2 shifts from demonstrating that the machinery operates to characterizing its operating limits and determining whether those limits can be engineered into a reliable, efficient instrument for relational investigation.

Characterization must precede engineering. We will measure what the present implementation can and cannot do before proposing changes.

## 2. Two Objectives

**A. Characterize the machine**  
Determine the current model’s capacity, composition boundaries, dependency behavior, computational cost, objective utility, and generalization under controlled stress.

**B. Engineer the machine**  
Use the characterization evidence to identify which limitations are conceptual, which are implementation defects, and which are resource constraints, then propose only those targeted improvements that improve measured behavior without compromising correctness or provenance.

## 3. Outcome Classifications (refined)

A refusal or unexpected result is not automatically a failed experiment. Every outcome will be classified as one of:

| Classification | Definition | Implication |
|----------------|------------|-------------|
| Expected refusal | The engine correctly rejects an operation that the current contract does not support | Success of the refusal rule |
| Implementation failure | The engine violates its declared operating contract (incorrect derivation, incorrect support status, missing history, unbounded growth, etc.) | Defect requiring correction against the existing contract |
| Representational limitation | The requested distinction cannot be expressed under the current contract | Possible basis for a minimal extension (not authorized in Phase 2) |
| Resource failure | The operation exceeds a pre-declared execution-time or memory boundary | Resource constraint; may motivate engineering after characterization |

These classifications will be recorded for every fixture.

## 4. Measurement Dimensions

| Investigation | Central Question | Measurements |
|---------------|------------------|--------------|
| Relational capacity | How much relational information can the model manage? | Record count, dependency count, memory |
| Composition boundaries | Which relationships can legitimately compose? | Successful derivations, refusals by reason, unsupported inferences |
| Dependency complexity | How correctly and completely does revision propagate? | Chain depth, branching, cycles, near-cycles, propagation correctness |
| Computational efficiency | How does cost change with scale? | Wall-clock time, memory, operations per derivation |
| Objective utility | Can derived relationships help accomplish tasks? | Objective completion, correctness of support status, evidence contribution |
| Generalization | Does the mechanism work beyond its development examples? | Held-out participants, held-out relation configurations, novel topologies |

These are measurement categories, not predicted results.

## 5. Measurement Boundaries (to be fixed before execution)

Before any characterization run the protocol will define:

- Start and end events for each timing measurement (e.g., from the first `add_asserted` of the fixture to the last objective evaluation or final refusal).
- Whether fixture construction and setup time are included or reported separately.
- How memory is measured (peak resident set size, or Python object count if resident set is unavailable).
- How repeated runs are aggregated (median and range of at least three runs for timing and memory).
- How incomplete or interrupted runs are recorded (partial trace preserved, marked incomplete, not treated as a successful characterization).

These boundaries will be stated in the fixture specification so that later efficiency comparisons are meaningful.

## 6. Minimum Utility Requirement

Phase 2 does not succeed merely because the model processes larger graphs.

**Utility requirement:** At least one controlled fixture must demonstrate an objective that can be satisfied using a derived relationship but cannot be satisfied using only the directly asserted relationships. The experiment must record the derived evidence responsible for the difference.

This fixture will be compared against the assertion-only baseline defined below. The comparison establishes an observable utility distinction, not merely a performance difference.

## 7. Proposed Experiment 1: Relational Capacity and Dependency Stress

Exercise the unmodified first-flight implementation across deterministic fixtures of increasing complexity:

- Long dependency chains (initial characterization points: depth 2, 5, 10, 20). These are starting points, not claimed capacity limits. If the machine performs comfortably at depth 20, a separately documented extension may be authorized later.
- Branching dependency graphs (one premise supporting multiple derivations; multiple premises supporting one derivation).
- Multiple independent derivations of the same content.
- Circular and near-circular support structures.
- Conflicting or unsupported premises.
- Repeated objective evaluations under changing support.
- Held-out participant and relation-type configurations that use the same registered properties.
- At least one utility fixture satisfying the requirement in Section 6.

For each fixture record:

- Expected versus observed relational content
- Derivation and refusal outcomes with reasons, classified per Section 3
- Support-state transitions and revision history
- Objective results (citing records and supported flag)
- Trace completeness
- Execution time and memory consumption under the boundaries of Section 5

All fixtures and expected outcomes will be defined before execution. Results will be preserved as inspectable artifacts.

## 8. Stages

| Stage | Action | Authorization |
|-------|--------|---------------|
| 1 | Define deterministic characterization fixtures, expected outcomes, measurement protocol, and classification rules | Design only |
| 2 | Run the unmodified first-flight model against the fixtures | Execution of characterization only |
| 3 | Record limitations, failure modes, scaling behavior, and classification into expected refusal / implementation failure / representational limitation / resource failure | Evidence record |
| 4 | Propose targeted engineering improvements justified by the Stage 3 evidence | Proposal only |
| 5 | Validate any approved improvements against the original baseline | Separate authorization required |

No Stage 4 or Stage 5 work begins until Stage 3 evidence is reviewed and accepted.

## 9. Comparison Points

- Unmodified first-flight implementation (baseline)
- A simpler assertion-only baseline that performs only direct assertions and refuses all composition (to isolate the cost and benefit of the composition machinery, and to support the utility requirement)
- Any later optimized implementation (only after Stage 4 authorization)

Objective utility and computational efficiency will be reported separately.

## 10. What This Phase Will Not Do

- Rewrite the engine before characterization
- Add a broad ontology or new relation types beyond the existing registry
- Introduce learning or adaptive mechanisms
- Claim that efficiency constitutes understanding of meaning or cognition
- Integrate with Path A or modify any Path A code or requirements
- Authorize A4 or reopen A3
- Treat depth-20 performance as a capacity limit without further documented extension

## 11. Deliverables for Agreement

Before any characterization run:

1. This Phase 2 protocol (refined)
2. Fixture specification (exact inputs, expected outputs, measurement points, utility fixture, classification rules)
3. Measurement and classification procedure (boundaries from Section 5; classifications from Section 3)
4. Evidence-record template

After the baseline run:

5. Characterization evidence record
6. Classified limitation summary
7. Engineering-readiness recommendation (or recommendation to stop)

## 12. Recommendation

Approve the drafting of the Phase 2 protocol and fixture specification as the next design step. No implementation changes and no characterization runs are authorized until those documents are reviewed and accepted.

A3 remains paused. A4 remains unauthorized. The relational model remains independent of Path A.
