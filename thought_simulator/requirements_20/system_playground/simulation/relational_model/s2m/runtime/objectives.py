"""Objective management component."""

from typing import Optional


class ObjectiveManager:
    def __init__(self):
        self.active_objective: Optional[str] = "OBJ_location"

    def set_objective(self, objective: str) -> str:
        self.active_objective = objective
        return objective
