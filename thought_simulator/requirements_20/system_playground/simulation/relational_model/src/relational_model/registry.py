"""Explicit composition-property registry."""

from typing import Dict, Any

# relation_type -> {property, arity}
REGISTRY: Dict[str, Dict[str, Any]] = {
    "contained_within": {"property": "transitive", "arity": 2},
    "connected_to": {"property": "symmetric", "arity": 1},
    "beside": {"property": None, "arity": None},
}


def get_property(relation_type: str) -> Dict[str, Any]:
    return REGISTRY.get(relation_type, {"property": None, "arity": None})
