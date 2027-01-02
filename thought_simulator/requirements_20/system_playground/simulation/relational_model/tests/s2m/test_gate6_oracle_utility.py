from pathlib import Path

from s2m.main import build_engine
from s2m.testbench.evaluator import run_cases
from s2m.testbench.fixture_generator import generate_fixtures
from s2m.testbench.independent_oracle import build_oracle
from s2m.testbench.utility import score_utility


def test_heldout_fixtures_with_independent_oracle(tmp_path: Path):
    engine = build_engine(tmp_path)
    fixtures = generate_fixtures(seed=20270101, prepared_relation_ids={"REL_book_in_room"})
    oracle = build_oracle(fixtures)
    evaluation = run_cases(engine, fixtures, oracle)
    assert evaluation["oracle_case_count"] == 12
    assert evaluation["passed"] + evaluation["failed"] == 12
    assert evaluation["passed"] >= 10


def test_utility_scoring_dimensions(tmp_path: Path):
    engine = build_engine(tmp_path)
    fixtures = generate_fixtures(seed=20270101, prepared_relation_ids={"REL_book_in_room"})
    oracle = build_oracle(fixtures)
    evaluation = run_cases(engine, fixtures, oracle)
    utility = score_utility(evaluation["transcripts"])
    assert set(utility["dimensions"].keys()) == {
        "interpretation",
        "relational_establishment",
        "unstated_conclusions",
        "objective_relevance",
        "epistemic_correctness",
        "clarification",
        "continuity",
        "coherence",
    }
    assert isinstance(utility["utility_pass"], bool)
