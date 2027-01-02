from pathlib import Path

from s2m.main import build_engine
from s2m.testbench.scenarios import run_seven_turn_scenario


def test_seven_turn_acceptance_scenario(tmp_path: Path):
    engine = build_engine(tmp_path)
    outcome = run_seven_turn_scenario(engine)
    responses = outcome["responses"]
    states = outcome["states"]

    assert "Recorded assertion" in responses[0]
    assert "book is on table" in responses[1]
    assert "Derived REL_book_in_room" in responses[2]
    assert "Withdrawal applied for REL_book_on_table." == responses[3]
    assert "Objective changed to OBJ_clarify." == responses[4]
    assert "Please clarify the context for book." == responses[5]
    assert "book is on table (conversational_assertion)" in responses[6]

    assert states["REL_book_on_table"] is not None
    assert states["REL_book_on_table"]["support_state"] == "withdrawn"
    assert states["REL_book_in_room"] is not None
    assert states["REL_book_in_room"]["support_state"] == "withdrawn"


def test_conversational_assertions_do_not_produce_tb_inference(tmp_path: Path):
    engine = build_engine(tmp_path)
    engine.handle_turn("The cup is on the tray.")
    engine.handle_turn("The tray is in the room.")
    outcome = engine.handle_turn("infer location of cup.")
    assert outcome["response"] == "No authorized TB-premise inference available."
    assert engine.repository.relation("REL_cup_in_room") is None
