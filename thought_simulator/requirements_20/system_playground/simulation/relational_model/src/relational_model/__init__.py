"""Standalone relational model for first-flight demonstrations.

No imports from pathA_short_sim or any TS category/cue/tuple machinery.
"""

from .objects import RelationalRecord, make_content_id
from .registry import REGISTRY
from .engine import RelationalEngine

__all__ = ["RelationalRecord", "make_content_id", "REGISTRY", "RelationalEngine"]
