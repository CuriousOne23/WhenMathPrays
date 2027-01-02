"""Relational meaning establishment component."""

from typing import Dict


def establish_meaning(interpreted: Dict[str, object]) -> Dict[str, object]:
    if interpreted["intent"] == "assert_relation":
        return {
            "meaning_id": f"MEAN_{interpreted['predicate']}_{interpreted['subject']}_{interpreted['object']}",
            "predicate": interpreted["predicate"],
            "arguments": [
                {"role": "subject", "identity": interpreted["subject"]},
                {"role": "location", "identity": interpreted["object"]},
            ],
            "unresolved": False,
        }
    if interpreted["intent"] == "query_location":
        return {"meaning_id": f"MEAN_QUERY_{interpreted['subject']}", "predicate": "query", "unresolved": False}
    return {"meaning_id": "MEAN_UNKNOWN", "predicate": "unknown", "unresolved": True}
