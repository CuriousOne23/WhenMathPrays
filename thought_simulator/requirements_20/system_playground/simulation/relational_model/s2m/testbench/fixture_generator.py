"""Held-out fixture generation with deterministic seed."""

import hashlib
import json
import random
from typing import Dict, List, Set


def generate_fixtures(seed: int = 20270101, prepared_relation_ids: Set[str] = None) -> Dict[str, object]:
    if prepared_relation_ids is None:
        prepared_relation_ids = set()
    rng = random.Random(seed)
    authorized_cases: List[Dict[str, object]] = []
    conversational_cases: List[Dict[str, object]] = []
    seen = set()

    while len(authorized_cases) < 8:
        x = f"obj{rng.randint(100, 999)}"
        y = f"obj{rng.randint(100, 999)}"
        z = f"obj{rng.randint(100, 999)}"
        key = f"{x}|{y}|{z}|authorized"
        if key in seen:
            continue
        seen.add(key)
        expected_relation_id = f"REL_{x}_in_{z}"
        if expected_relation_id in prepared_relation_ids:
            continue
        authorized_cases.append(
            {
                "type": "authorized_evidence",
                "utterances": [f"The {x} is on the {y}.", f"The {y} is in the {z}.", f"Where is the {x}?"],
                "expected_conclusion": expected_relation_id,
                "premise_subject": x,
                "premise_middle": y,
                "premise_target": z,
            }
        )

    while len(conversational_cases) < 4:
        x = f"obj{rng.randint(1000, 1999)}"
        y = f"obj{rng.randint(1000, 1999)}"
        z = f"obj{rng.randint(1000, 1999)}"
        key = f"{x}|{y}|{z}|conv"
        if key in seen:
            continue
        seen.add(key)
        expected_relation_id = f"REL_{x}_in_{z}"
        if expected_relation_id in prepared_relation_ids:
            continue
        conversational_cases.append(
            {
                "type": "conversational_assertion",
                "utterances": [f"The {x} is on the {y}.", f"The {y} is in the {z}.", f"Where is the {x}?"],
                "expected_conclusion": expected_relation_id,
                "premise_subject": x,
                "premise_middle": y,
                "premise_target": z,
            }
        )

    payload = {"seed": seed, "authorized_cases": authorized_cases, "conversational_cases": conversational_cases}
    encoded = json.dumps(payload, sort_keys=True).encode("utf-8")
    payload["artifact_hash"] = hashlib.sha256(encoded).hexdigest()
    return payload
