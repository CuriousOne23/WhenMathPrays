"""Independent oracle construction from fixtures."""

from typing import Dict, List


def build_oracle(fixtures: Dict[str, object]) -> Dict[str, List[Dict[str, str]]]:
    oracle_cases: List[Dict[str, str]] = []
    for case in fixtures["authorized_cases"]:
        oracle_cases.append(
            {
                "type": "authorized_evidence",
                "expected_conclusion": case["expected_conclusion"],
                "expected_status": "derived",
            }
        )
    for case in fixtures["conversational_cases"]:
        oracle_cases.append(
            {
                "type": "conversational_assertion",
                "expected_conclusion": case["expected_conclusion"],
                "expected_status": "assertion_only",
            }
        )
    return {"cases": oracle_cases}
