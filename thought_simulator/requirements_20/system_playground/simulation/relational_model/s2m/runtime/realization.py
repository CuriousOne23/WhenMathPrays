"""Conversational realization component."""

from typing import Dict, List


def realize_query(subject: str, relations: List[Dict[str, object]]) -> str:
    if not relations:
        return f"I do not have a supported location for {subject}."
    location_parts: List[str] = []
    for relation in relations:
        if relation["predicate"] not in ("on", "in"):
            continue
        preposition = "on" if relation["predicate"] == "on" else "in"
        source = relation["epistemic_status"]
        location_parts.append(f"{subject} is {preposition} {relation['object_name']} ({source})")
    if location_parts:
        return "; ".join(location_parts[:2]) + "."
    return f"I found relations for {subject}, but no location relation."


def realize_clarification(subject: str) -> str:
    return f"Please clarify the context for {subject}."
