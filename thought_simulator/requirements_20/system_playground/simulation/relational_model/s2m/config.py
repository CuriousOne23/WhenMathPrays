"""Governing constants for first-order S2M execution."""

BREC_B = 512
BREC_S = 4
BREC_K = 32
BREC_D = 4

CANDIDATE_ALLOCATIONS = {
    "language_interpretation": 64,
    "objective_context_retrieval": 128,
    "relational_inference": 192,
    "contradiction_alternative": 64,
    "continuity_recovery": 64,
}

PRIORITY_ORDER = [
    "relational_inference",
    "objective_context_retrieval",
    "contradiction_alternative",
    "language_interpretation",
    "continuity_recovery",
]

DONOR_ORDER = [
    "language_interpretation",
    "objective_context_retrieval",
    "contradiction_alternative",
    "relational_inference",
]

DIAGNOSTIC_EVENT_BUDGET = 1024
EXECUTION_OPERATION_BUDGET = 4096
