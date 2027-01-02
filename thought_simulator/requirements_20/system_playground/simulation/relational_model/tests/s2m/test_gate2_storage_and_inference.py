from pathlib import Path

from s2m.config import BREC_D
from s2m.main import build_engine
from s2m.runtime.inference import withdraw_relation
from s2m.execution.budgets import BrecBudgets


def test_four_hop_withdrawal_preserves_independent_support(tmp_path: Path):
    engine = build_engine(tmp_path)
    budgets = BrecBudgets()
    result = withdraw_relation(engine.repository, "R1", budgets, BREC_D)
    assert result["pending_frontier"] is None

    r2 = engine.repository.relation("R2")
    r3 = engine.repository.relation("R3")
    r4 = engine.repository.relation("R4")
    r5 = engine.repository.relation("R5")
    assert r2 is not None and r2["support_state"] == "withdrawn"
    assert r3 is not None and r3["support_state"] == "supported"
    assert r4 is not None and r4["support_state"] == "supported"
    assert r5 is not None and r5["support_state"] == "supported"
