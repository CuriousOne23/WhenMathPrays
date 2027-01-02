"""Ordinary-language interpretation component."""

import re
from typing import Dict


ASSERT_ON = re.compile(r"^the ([a-z0-9_]+) is on the ([a-z0-9_]+)\.?$", re.IGNORECASE)
ASSERT_IN = re.compile(r"^the ([a-z0-9_]+) is in the ([a-z0-9_]+)\.?$", re.IGNORECASE)
WHERE_IS = re.compile(r"^where is the ([a-z0-9_]+)\??$", re.IGNORECASE)
WITHDRAW = re.compile(r"^withdraw ([A-Za-z0-9_]+)\.?$", re.IGNORECASE)
CHANGE_OBJECTIVE = re.compile(r"^change objective to ([A-Za-z0-9_]+)\.?$", re.IGNORECASE)
CLARIFY = re.compile(r"^clarify ([a-z0-9_]+)\.?$", re.IGNORECASE)
INFER_LOCATION = re.compile(r"^infer location of ([a-z0-9_]+)\.?$", re.IGNORECASE)


def interpret(utterance: str) -> Dict[str, object]:
    text = utterance.strip()
    match = ASSERT_ON.match(text)
    if match:
        return {"intent": "assert_relation", "predicate": "on", "subject": match.group(1), "object": match.group(2)}
    match = ASSERT_IN.match(text)
    if match:
        return {"intent": "assert_relation", "predicate": "in", "subject": match.group(1), "object": match.group(2)}
    match = WHERE_IS.match(text)
    if match:
        return {"intent": "query_location", "subject": match.group(1)}
    match = WITHDRAW.match(text)
    if match:
        return {"intent": "withdraw", "relation_id": match.group(1)}
    match = CHANGE_OBJECTIVE.match(text)
    if match:
        return {"intent": "change_objective", "objective": match.group(1)}
    match = CLARIFY.match(text)
    if match:
        return {"intent": "clarify", "subject": match.group(1)}
    match = INFER_LOCATION.match(text)
    if match:
        return {"intent": "infer_location", "subject": match.group(1)}
    return {"intent": "unknown", "utterance": text}
