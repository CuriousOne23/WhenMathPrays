"""Seven-turn acceptance scenario runner."""

from typing import Dict, List

from ..runtime.conversation_engine import S2MConversationEngine


SEVEN_TURN_SCENARIO = [
    "The book is on the table.",
    "Where is the book?",
    "infer location of book.",
    "withdraw REL_book_on_table.",
    "change objective to OBJ_clarify.",
    "clarify book.",
    "Where is the book?",
]


def run_seven_turn_scenario(engine: S2MConversationEngine) -> Dict[str, object]:
    responses: List[str] = []
    summaries: List[Dict[str, object]] = []
    for utterance in SEVEN_TURN_SCENARIO:
        outcome = engine.handle_turn(utterance)
        responses.append(outcome["response"])
        summaries.append(outcome["summary"])
    states = {
        "REL_book_on_table": engine.repository.relation("REL_book_on_table"),
        "REL_book_in_room": engine.repository.relation("REL_book_in_room"),
    }
    return {"responses": responses, "summaries": summaries, "states": states}
