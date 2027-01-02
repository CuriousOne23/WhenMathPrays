from pathlib import Path

from s2m.main import build_engine
from s2m.runtime.inference import withdraw_relation
from s2m.execution.budgets import BrecBudgets
from s2m.testbench.fixture_generator import generate_fixtures


def test_withdrawal_writes_pending_frontier_checkpoint(tmp_path: Path):
    engine = build_engine(tmp_path)
    budgets = BrecBudgets(execution_operation_limit=1)
    result = withdraw_relation(engine.repository, "R1", budgets, depth_limit=4)
    assert result["pending_frontier"] is not None
    engine.handle_turn("Where is the book?")
    recovered = engine.recover()
    assert recovered is not None


def test_fixture_generation_is_reproducible():
    first = generate_fixtures(seed=20270101)
    second = generate_fixtures(seed=20270101)
    assert first["artifact_hash"] == second["artifact_hash"]
    assert len(first["authorized_cases"]) == 8
    assert len(first["conversational_cases"]) == 4
