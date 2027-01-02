"""Runtime status messages."""

from typing import Dict


def status_message(operation: str, counters: Dict[str, int]) -> str:
    return (
        f"{operation}: probes={counters.get('probes', 0)} "
        f"activations={counters.get('activations', 0)} "
        f"inference_ops={counters.get('inference_ops', 0)}"
    )
