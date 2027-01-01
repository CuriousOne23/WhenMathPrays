# ROR Selectivity and Scaling Experimental Authorization

**Status:** AUTHORIZED — CuriousOne23 approved on 2027-01-01  
**Date:** 2027-01-01  
**Track:** A — Engineering efficiency  
**Collaborators:** CuriousOne23, Copilot, Grok  
**Baseline:** ROR first execution, closed and accepted. Closeout: `docs/ror_first_execution_closeout.md`  
**Proposal:** `docs/ror_selectivity_scaling_proposal.md` (revised with three protocol clarifications)  
**Scope:** Characterize the existing ROR machine. No new reasoning capability. No engine optimization.  
**Authorization:** Experimental execution of the selectivity and scaling characterization under the revised proposal.  
**Boundaries:** Stage 4 optimization not authorized. Path A integration not authorized. A3 paused. A4 unauthorized. No remedy search. No rule discovery. No TB/IB. No neural comparison. No phone-class hardware.

## 1. Purpose

Authorize execution of the characterization that asks whether online work of the current ROR machine tracks the relevant relational set rather than the total prepared store, and whether that cost grows with relevant complexity.

This is an efficiency characterization of existing machinery. It is not a claim of new cognitive principle, architectural novelty, or advantage over other systems.

## 2. What authorization covers

Authorized work is limited to:

1. Using the existing ROR engine and prepared store.
2. Building declared indexes on participant, relation type, and dependency if needed for the harness.
3. Exposing counters for the four measurements if they are absent (index entries inspected, records returned, candidates evaluated, records used).
4. Generating fixtures and oracles with the fixture, not by inspection.
5. Running Dimension A (relevant core fixed, distractors stepped 10²–10⁵) and Dimension B (total store fixed at largest publishable from A, relevant set stepped 10/100/1000 with increasing depth/branching).
6. Running the non-selective control and the assertion-only control.
7. Recording the four counts per hop and in total, retrieval bound, truncation events, oracle checks, and secondary hardware timings separately from online work.
8. Stopping and reporting on any of the named stopping conditions (unpublishable store, systematic truncation below relevant set, oracle/engine disagreement on fixed core, store mutation).

Authorization does not cover changes to derivation semantics, addition of reasoning rules, engine optimization, remedy search, rule discovery, TB/IB implementation, Path A integration, or any claim beyond the recorded curves and oracle outcomes.

## 3. Protocol constraints that remain binding

- Multi-hop selection proceeds only from records established by a prior hop. The harness does not insert expected intermediates.
- Retrieval bound is declared and recorded per configuration before the run. Truncation is recorded and is not treated as successful scaling.
- Four counts are recorded separately. Offline publish/index time is reported separately from online retrieval and reasoning time.
- Oracle is generated with the fixture. A run whose oracle cannot be checked is an experimental failure.
- Both flat and steep curves are successful experiments. Growth with total store or unselectable relevance is an architectural bottleneck, not experimental failure.
- Stopping is a result. It is not grounds for an engine change inside this authorization.

## 4. What this document does not do

- It does not authorize Stage 4, Path A integration, A3, A4, remedy search, rule discovery, or TB/IB.
- It does not revise the first-execution closeout or evidence.
- It does not claim that the machinery scales efficiently. That claim requires the authorized runs and their recorded curves.
- It does not establish superiority over existing architectures.

## 5. Decision recorded

CuriousOne23 authorized experimental execution of Track A under the revised proposal on 2027-01-01.

Execution record path: `experiments/ror/results/`.
