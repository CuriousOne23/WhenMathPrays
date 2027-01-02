"""Scaling characterization for prepared distractor growth."""

import time
from typing import Dict, List

from ..models import Relation
from ..runtime.conversation_engine import S2MConversationEngine


def characterize_scaling(engine: S2MConversationEngine, points: List[int]) -> Dict[str, object]:
    samples: List[Dict[str, object]] = []
    for point in points:
        for index in range(point):
            relation = Relation(
                relation_id=f"REL_distractor_{point}_{index}",
                predicate="on",
                subject=f"d{point}_{index}",
                object_value=f"t{point}_{index}",
                source="prepared",
                epistemic_status="TB",
                support_state="supported",
                evidence_source="direct_evidence",
            )
            engine.repository.upsert_relation(relation, "KS_0001", turn_id=0)
        start = time.perf_counter()
        engine.handle_turn("Where is the book?")
        elapsed = time.perf_counter() - start
        samples.append({"prepared_relationships": point, "latency_seconds": elapsed})
    return {"samples": samples}
