# R2/R3/R4 Correction Verification Matrix

**Date:** 2027-01-01  
**Scope:** Tiny-fixture verification only. No Dimension A/B execution.

| Req | Correction | Test | Result |
|-----|------------|------|--------|
| R2 | pair_evaluations counted | positive pair evaluations counted | PASS |
| R2 | cost not concealed | negative pair count not concealed | PASS |
| R2 | boundary | zero pairs on empty store | PASS |
| R3 | exact objective provenance | positive exact objective provenance | PASS |
| R3 | unexpected support detected | negative unexpected asserted support fails | PASS |
| R3 | missing conclusion fails | negative missing intermediate | PASS |
| R3 | withdrawal | negative withdrawal changes status | PASS |
| R4 | nonselective performs reasoning | positive nonselective status from evaluation | PASS |
| R4 | assertion-only from engine state | positive status computed, not hard-coded | PASS |
| R4 | assertion-only cannot satisfy | negative | PASS |
| R4 | same objective | boundary controls receive identical objective | PASS |
| R1 | regression | multi-hop + no engine-wide search | PASS |
| R5 | regression | no engine/store redefinition | PASS |

**14/14 PASS.**  
No scaling experiments were executed.
