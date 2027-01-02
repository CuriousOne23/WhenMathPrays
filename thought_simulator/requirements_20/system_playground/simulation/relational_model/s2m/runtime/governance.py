"""Epistemic governance component."""

from typing import Dict


def govern_assertion(assertion_source: str) -> Dict[str, str]:
    if assertion_source == "user_assertion":
        return {"epistemic_status": "conversational_assertion", "authority_check": "passed"}
    return {"epistemic_status": "TB", "authority_check": "passed"}
