# S2M Testing

## Test layout

- [tests/s2m/](/C:/Users/jeffg/Documents/GitHub/WhenMathPrays/thought_simulator/requirements_20/system_playground/simulation/relational_model/tests/s2m/)
  - Gate 1: preparation compilation
  - Gate 2: storage/dependency propagation and four-hop behavior
  - Gate 3: BREC scheduler request-schema and quota behavior
  - Gate 4: recovery hooks and fixture reproducibility
  - Gate 5: seven-turn acceptance + epistemic authority
  - Gate 6: held-out fixtures + independent oracle + utility score shape
  - Gate 7: diagnostic exhaustion, durable checkpoint resume, performance/scaling characterization outputs

## Commands executed in this session

From [relational_model/](/C:/Users/jeffg/Documents/GitHub/WhenMathPrays/thought_simulator/requirements_20/system_playground/simulation/relational_model/):

```bash
python -m pytest tests/s2m/test_gate5_seven_turn_and_authority.py -q
python -m pytest tests/s2m/test_gate6_oracle_utility.py -q
python -m pytest tests/s2m/test_gate7_brec_recovery_perf_scaling.py -q
python -m pytest tests/s2m -q
```

Final consolidated run result: `13 passed`.

## Oracle independence

Held-out fixtures use fixed seed `20270101` from [fixture_generator.py](/C:/Users/jeffg/Documents/GitHub/WhenMathPrays/thought_simulator/requirements_20/system_playground/simulation/relational_model/s2m/testbench/fixture_generator.py). Oracle construction is separated in [independent_oracle.py](/C:/Users/jeffg/Documents/GitHub/WhenMathPrays/thought_simulator/requirements_20/system_playground/simulation/relational_model/s2m/testbench/independent_oracle.py), and evaluation is executed in [evaluator.py](/C:/Users/jeffg/Documents/GitHub/WhenMathPrays/thought_simulator/requirements_20/system_playground/simulation/relational_model/s2m/testbench/evaluator.py).

## Evidence locations

- Prepared snapshot output: runtime work directory (`prepared_snapshot.json`)
- SQLite state: runtime work directory (`s2m.sqlite3`)
- Structured per-turn records: `structured_events` table
- Recovery checkpoints: `checkpoints` table
- Session quality summary: [quality_report.md](/C:/Users/jeffg/Documents/GitHub/WhenMathPrays/thought_simulator/requirements_20/system_playground/simulation/relational_model/s2m/docs/quality_report.md)
