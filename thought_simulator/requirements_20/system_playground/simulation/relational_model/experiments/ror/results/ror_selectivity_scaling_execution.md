# ROR Selectivity Scaling — Experimental Execution Evidence

**Date:** 2027-01-01  
**Track:** A — Engineering efficiency  
**Authorization:** Experimental execution under verified harness. No engine changes.  
**Harness:** experiments/ror/run_selectivity_scaling_corrected.py  

## Dimension A — fixed relevant core (depth 3), stepped distractors

| Distractors | Bound | Achieved | Truncated | Oracle | Pair evaluations | Online reasoning (s) | Peak memory (KB) | Notes |
|---|---|---|---|---|---|---|---|---|
| 100 | 1000 | yes | false | pass | 35,445 | 0.135 | 1,570 | completed |
| 1,000 | 1000 | yes | true | pass | 3,393,278 | 10.02 | 14,487 | completed; truncation recorded, not a stop (bound not below relevant size) |
| 10,000 | 1000 | no | — | — | — | — | — | not achieved; shared-key pair evaluation did not complete within >10 min |
| 100,000 | 1000 | no | — | — | — | — | — | not attempted after 10,000 failed to complete |

**Status:** partial. Largest completed store ~1,003 records.  

## Dimension B — fixed total at largest A achieved (~1,000), increasing relevant depth

| Depth | Distractors | Bound | Achieved | Truncated | Oracle | Pair evaluations | Online reasoning (s) |
|---|---|---|---|---|---|---|---|
| 3 | 997 | 3 | yes | true | pass | 88 | 0.022 |
| 5 | 995 | 5 | yes | true | pass | 1,155 | 0.099 |
| 8 | 992 | 8 | yes | true | pass | 15,088 | 0.930 |

Proposal sizes (relevant 10 / 100 / 1,000) were not attempted. Dimension A did not achieve a store large enough to hold those relevant sets at fixed total.  

**Status:** completed for the achievable relevant steps.  

## Observations

- Pair evaluations grow sharply with shared-key store size in Dimension A (35k at 100 distractors, 3.4M at 1,000). Online cost is tracking the eligible set inside shared buckets, not remaining flat with the fixed relevant core.
- Truncation occurred at the 1,000-distractor step and on all Dimension B steps. It was recorded. It did not trigger a stop because the bound was not below the relevant-set size.
- No engine or harness modifications were made during execution.
- Partial evidence is preserved. Incomplete configurations are reported as not achieved.

## What this does not establish

- Full Dimension A curve through 10^5.
- Dimension B at proposal relevant sizes.
- Efficiency relative to other architectures.

