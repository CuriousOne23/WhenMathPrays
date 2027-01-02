from pathlib import Path

from s2m.execution.budgets import BrecBudgets
from s2m.main import build_engine, resume_engine
from s2m.runtime.conversation_engine import S2MConversationEngine
from s2m.testbench.performance import measure_turns
from s2m.testbench.scaling import characterize_scaling


class TinyDiagnosticBudget(BrecBudgets):
    def __init__(self):
        BrecBudgets.__init__(self, diagnostic_event_limit=1)


def test_diagnostic_exhaustion_sets_summary_flag(tmp_path: Path):
    base_engine = build_engine(tmp_path)
    engine = S2MConversationEngine(base_engine.repository, budget_type=TinyDiagnosticBudget)
    outcome = engine.handle_turn("Where is the book?")
    assert outcome["summary"]["diagnostic_status"] == "exhausted"
    assert outcome["summary"]["budget_compliant"] is False


def test_durable_checkpoint_resume(tmp_path: Path):
    engine = build_engine(tmp_path)
    first = engine.handle_turn("withdraw R1.")
    assert first["summary"]["summary_complete"] is True
    engine.repository.close()

    resumed = resume_engine(tmp_path)
    recovered = resumed.recover()
    assert recovered is not None
    assert recovered["turn_id"] >= 1


def test_performance_and_scaling_characterization(tmp_path: Path):
    engine = build_engine(tmp_path)
    utterances = ["Where is the book?"] * 35
    perf = measure_turns(engine, utterances, warmup_turns=5, required_timed_turns=30)
    assert perf["valid_timed_turns"] == 30
    assert perf["median_seconds"] >= 0.0
    assert perf["peak_memory_bytes"] > 0

    scaling = characterize_scaling(engine, points=[10, 25, 50])
    assert len(scaling["samples"]) == 3
