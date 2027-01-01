# ROR Selectivity and Scaling — Closeout

**Classification:** PARTIAL CHARACTERIZATION CLOSED  
**Date:** 2027-01-01  
**Track:** A — Engineering efficiency  
**Status:** Experimental execution completed within achieved bounds. Computational bottleneck observed. Full proposed scaling range not achieved.  
**This is not a successful completion of the full approved characterization.**

**Acceptance:** Accepted 2027-01-01. Closeout classification PARTIAL CHARACTERIZATION CLOSED is the authoritative Track A status. Index and README synchronized. No further Track A execution is authorized by this acceptance.

## A. Authorization and scope

**Original experimental question.** Does the online computational cost of the current ROR machine track relevant relational knowledge rather than the total prepared store, and does that cost grow with relevant complexity?

**Approved protocol.** Dimension A: fixed relevant core, distractors stepped through 10², 10³, 10⁴, 10⁵. Dimension B: total store fixed at the largest size Dimension A can publish, relevant set stepped through 10, 100, 1,000 with increasing depth and branching. Non-selective and assertion-only controls. Four independent counts. Oracle generated with the fixture. Stopping conditions named.

**Execution boundaries.** Verified harness only. No engine or PreparedStore changes. No optimization. No Path A integration. No Stage 4. No A3 or A4. No Track B implementation.

**Verified apparatus.** `experiments/ror/run_selectivity_scaling_corrected.py` and `experiments/ror/test_selectivity_measurement.py`. Tiny-fixture verification reported 37/37 PASS before execution. Execution evidence: `experiments/ror/results/ror_selectivity_scaling_execution.md`.

## B. Dimension A results

Recorded exactly from the execution evidence.

| Distractors | Bound | Achieved | Truncated | Oracle | Pair evaluations | Online reasoning |
|---|---|---|---|---|---|---|
| 100 | 1,000 | Yes | False | PASS | 35,445 | 0.135 s |
| 1,000 | 1,000 | Yes | True | PASS | 3,393,278 | 10.02 s |
| 10,000 | 1,000 | No | Not established | Not established | Not measured | Not measured |
| 100,000 | 1,000 | No, not attempted | Not established | Not established | Not measured | Not measured |

The 10,000-distractor configuration exceeded the practical execution period without completing. The 100,000 configuration was not attempted after that failure.

Largest completed store: approximately 1,003 records.

## C. Dimension B results

Achieved configurations only. These are not the proposal sizes.

| Depth | Distractors | Bound | Achieved | Truncated | Oracle | Pair evaluations | Online reasoning |
|---|---|---|---|---|---|---|---|
| 3 | 997 | 3 | Yes | True | PASS | 88 | 0.022 s |
| 5 | 995 | 5 | Yes | True | PASS | 1,155 | 0.099 s |
| 8 | 992 | 8 | Yes | True | PASS | 15,088 | 0.930 s |

Proposal relevant-set sizes (10, 100, 1,000) were not attempted. Dimension A did not achieve a store large enough to hold those relevant sets at fixed total.

## D. Analysis

Between the achieved 100- and 1,000-distractor Dimension A configurations:

- Pair evaluations increased from 35,445 to 3,393,278, a factor of approximately 95.7.
- Online reasoning time increased from 0.135 s to 10.02 s, a factor of approximately 74.2.

These observations are consistent with substantial, approximately quadratic candidate-pair growth over the measured range. Two achieved points do not establish a general asymptotic scaling law.

The bottleneck is observed under the declared shared-key indexing and the current pairing algorithm. Online cost tracked the eligible set inside shared buckets, not the fixed relevant core.

## E. Truncation and oracle interpretation

A passing objective oracle does not establish complete retrieval coverage when truncation occurred.

Dimension A at 1,000 distractors: oracle PASS, truncated True.  
Dimension B at all three achieved steps: oracle PASS, truncated True.

Truncation was recorded. It did not trigger a stop because the bound was not below the relevant-set size. Truncated configurations are not classified as successful complete scaling.

## F. Limitations

- Dimension A did not complete through 10⁵ distractors.
- Dimension B did not reach the proposed relevant-set sizes.
- No comparison with competing architectures.
- No energy-efficiency measurement.
- No claim of general cognitive validity.
- No optimization or alternative indexing experiment.
- No claim that the complete proposed scaling characterization succeeded.

## G. Next research question

Recorded without authorizing implementation:

Can improved indexing or candidate-pair selection reduce online computational work so that it tracks the relevant relational set rather than the total prepared store, while preserving derivation semantics, provenance, and objective correctness?

Indexing improvements and pairing-algorithm improvements are distinct. Neither is authorized by this closeout.

## References

- Proposal: `docs/ror_selectivity_scaling_proposal.md`
- Authorization: `docs/ror_selectivity_scaling_authorization.md`
- Execution evidence: `experiments/ror/results/ror_selectivity_scaling_execution.md`
- Harness: `experiments/ror/run_selectivity_scaling_corrected.py`
- Testbench: `experiments/ror/test_selectivity_measurement.py`
- ROR first execution closeout (unchanged): `docs/ror_first_execution_closeout.md`
