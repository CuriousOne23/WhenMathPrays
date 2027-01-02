"""Fixture and oracle evaluator."""

from typing import Dict, List

from ..models import Relation
from ..runtime.conversation_engine import S2MConversationEngine


def run_cases(engine: S2MConversationEngine, fixtures: Dict[str, object], oracle: Dict[str, object]) -> Dict[str, object]:
    transcripts: List[Dict[str, object]] = []
    passed = 0
    failed = 0
    oracle_index = {entry["expected_conclusion"]: entry for entry in oracle["cases"]}
    for case in fixtures["authorized_cases"] + fixtures["conversational_cases"]:
        expected_relation_id = case["expected_conclusion"]
        if case["type"] == "authorized_evidence":
            rel_on = Relation(
                relation_id=f"REL_seed_on_{case['premise_subject']}_{case['premise_middle']}",
                predicate="on",
                subject=case["premise_subject"],
                object_value=case["premise_middle"],
                source="prepared",
                epistemic_status="TB",
                support_state="supported",
                evidence_source="direct_evidence",
            )
            rel_in = Relation(
                relation_id=f"REL_seed_in_{case['premise_middle']}_{case['premise_target']}",
                predicate="in",
                subject=case["premise_middle"],
                object_value=case["premise_target"],
                source="prepared",
                epistemic_status="TB",
                support_state="supported",
                evidence_source="direct_evidence",
            )
            engine.repository.upsert_relation(rel_on, "KS_0001", turn_id=0)
            engine.repository.upsert_relation(rel_in, "KS_0001", turn_id=0)
            engine.handle_turn(f"infer location of {case['premise_subject']}.")

        case_responses = []
        for utterance in case["utterances"]:
            case_responses.append(engine.handle_turn(utterance)["response"])
        derived = engine.repository.relation(expected_relation_id)
        expected_status = oracle_index[expected_relation_id]["expected_status"]
        if expected_status == "derived":
            success = derived is not None and derived["epistemic_status"] == "TB"
        else:
            success = derived is None or derived["epistemic_status"] != "TB"
        if success:
            passed += 1
        else:
            failed += 1
        transcripts.append({"case": case, "responses": case_responses, "passed": success, "derived": derived})
    return {
        "oracle_case_count": len(oracle["cases"]),
        "passed": passed,
        "failed": failed,
        "transcripts": transcripts,
    }
