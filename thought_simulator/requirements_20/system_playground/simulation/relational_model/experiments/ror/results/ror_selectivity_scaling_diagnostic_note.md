# Diagnostic note — prior Track A run

The run recorded in `ror_selectivity_scaling_evidence.md` / `.json` is **preliminary diagnostic evidence only**.

It is not a protocol-compliant characterization. Defects identified on review:

1. Oracle flag was preset; no independent check of objective status, support IDs, withdrawal, or missing-record refusal.
2. `records_used` counted every retrieved containment record, not records appearing in support IDs of a derived conclusion.
3. Index-inspection counter incremented once per nonempty query, not by entries the walk touched.
4. Non-selective and assertion-only controls were omitted.
5. Multi-hop filtered on relation type; it did not drive engine derivation and therefore did not produce inspectable support chains.

Corrected apparatus (for review, not yet authorized for re-execution):

- `experiments/ror/run_selectivity_scaling_corrected.py`
- `experiments/ror/test_selectivity_measurement.py` (verification testbench; 6/6 passed on tiny fixtures)

Do not treat the earlier numbers as measurements of the claim under test.
