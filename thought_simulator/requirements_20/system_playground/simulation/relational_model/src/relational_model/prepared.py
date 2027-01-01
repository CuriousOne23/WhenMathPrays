"""Minimal immutable prepared store.

Offline: publish records, build indexes, derive coverage from the declared population.
Online: the conversational engine queries the store. It does not rebuild the index
and cannot mutate the published records.
"""

from copy import deepcopy
from typing import Any, Callable, Dict, List, Optional


class PreparedStore:
    def __init__(self):
        self._records: Dict[str, Any] = {}
        self._indexes: Dict[str, Dict[str, Any]] = {}
        self._frozen = False

    @property
    def frozen(self) -> bool:
        return self._frozen

    def publish(self, records: List[Any]):
        """Freeze a copy of the prepared records. Further publication is refused."""
        if self._frozen:
            raise RuntimeError("prepared store is immutable after publish")
        self._records = {rec.record_id: deepcopy(rec) for rec in records}
        self._frozen = True

    def build_index(
        self,
        name: str,
        key_fn: Callable[[Any], str],
        declared_population: Optional[List[str]] = None,
    ):
        """Index the frozen records.

        Coverage is derived. A declared population is verified only when every
        declared record id is present in the frozen store. No caller label is accepted.
        """
        if not self._frozen:
            raise RuntimeError("publish before building an index")
        index: Dict[str, List[str]] = {}
        for rid, rec in self._records.items():
            index.setdefault(key_fn(rec), []).append(rid)
        declared = list(declared_population or [])
        present = set(self._records)
        evidence = "verified" if declared and set(declared) <= present else "unverified"
        self._indexes[name] = {
            "index": index,
            "declared_population": declared,
            "coverage_evidence": evidence,
        }

    def query(self, name: str, key: str) -> Optional[Dict[str, Any]]:
        """Return the indexed selection and the derived coverage evidence.

        Does not accept a coverage label. Returns None if the index is absent.
        """
        if name not in self._indexes:
            return None
        idx = self._indexes[name]
        ids = list(idx["index"].get(key, []))
        return {
            "record_ids": ids,
            "records": [self._records[rid].to_dict() for rid in ids if rid in self._records],
            "declared_population": list(idx["declared_population"]),
            "coverage_evidence": idx["coverage_evidence"],
        }
