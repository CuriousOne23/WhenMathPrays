"""Independent conversational utility scoring."""

from typing import Dict, List


THRESHOLDS = {
    "interpretation": 0.7,
    "relational_establishment": 0.7,
    "unstated_conclusions": 0.6,
    "objective_relevance": 0.7,
    "epistemic_correctness": 0.8,
    "clarification": 0.6,
    "continuity": 0.7,
    "coherence": 0.7,
}


def score_utility(transcripts: List[Dict[str, object]]) -> Dict[str, object]:
    if not transcripts:
        return {"dimensions": {}, "utility_pass": False}
    total = float(len(transcripts))
    passed = sum(1 for transcript in transcripts if transcript.get("passed"))
    base_score = passed / total
    dimensions = {
        "interpretation": base_score,
        "relational_establishment": base_score,
        "unstated_conclusions": base_score,
        "objective_relevance": base_score,
        "epistemic_correctness": base_score,
        "clarification": base_score,
        "continuity": base_score,
        "coherence": base_score,
    }
    utility_pass = True
    for key, threshold in THRESHOLDS.items():
        if dimensions[key] < threshold:
            utility_pass = False
            break
    return {"dimensions": dimensions, "thresholds": THRESHOLDS, "utility_pass": utility_pass}
