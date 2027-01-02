"""Durable checkpoint helpers."""

import json
from typing import Dict, Optional

from ..storage.repository import RelationalRepository


def write_checkpoint(
    repository: RelationalRepository,
    turn_id: int,
    sequence: int,
    frontier_identity: Optional[str],
    inference_status: str,
    partial_summary: Dict[str, object],
) -> None:
    repository.write_checkpoint(
        turn_id=turn_id,
        sequence=sequence,
        frontier_identity=frontier_identity,
        inference_status=inference_status,
        summary_json=json.dumps(partial_summary, sort_keys=True),
    )


def recover_checkpoint(repository: RelationalRepository) -> Optional[Dict[str, object]]:
    return repository.read_latest_checkpoint()
