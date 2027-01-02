"""Performance characterization hooks."""

import tracemalloc
import time
from statistics import median
from typing import Dict, Iterable, List

from ..runtime.conversation_engine import S2MConversationEngine


def measure_turns(
    engine: S2MConversationEngine,
    utterances: Iterable[str],
    warmup_turns: int = 5,
    required_timed_turns: int = 30,
) -> Dict[str, float]:
    utterance_list = list(utterances)
    if len(utterance_list) < warmup_turns + required_timed_turns:
        raise ValueError("insufficient utterances for required warmup + timed samples")
    tracemalloc.start()
    for warmup in utterance_list[:warmup_turns]:
        engine.handle_turn(warmup)
    timings: List[float] = []
    failed_turns = 0
    for utterance in utterance_list[warmup_turns : warmup_turns + required_timed_turns]:
        start = time.perf_counter()
        outcome = engine.handle_turn(utterance)
        end = time.perf_counter()
        if outcome["summary"]["execution_status"] == "complete":
            timings.append(end - start)
        else:
            failed_turns += 1
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    if not timings:
        return {
            "median_seconds": 0.0,
            "p95_seconds": 0.0,
            "valid_timed_turns": 0,
            "failed_or_incomplete_turns": failed_turns,
            "peak_memory_bytes": peak,
        }
    ordered = sorted(timings)
    p95_index = int(0.95 * (len(ordered) - 1))
    return {
        "median_seconds": median(timings),
        "p95_seconds": ordered[p95_index],
        "valid_timed_turns": len(timings),
        "failed_or_incomplete_turns": failed_turns,
        "peak_memory_bytes": peak,
    }
