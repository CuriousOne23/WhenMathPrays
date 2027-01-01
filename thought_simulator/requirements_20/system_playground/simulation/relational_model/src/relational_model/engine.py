    def promote_branch(self, name: str, acceptance_record: str):
        if name not in self.branches or self.branches[name]["promoted"]:
            return
        if not acceptance_record:
            self._refuse("missing_acceptance", [name])
            return
        snap = self.branches[name]["snapshot"]
        for rid, rec in snap.items():
            if rec.origin == "derived":
                if rid not in self.records:
                    transferred = deepcopy(rec)
                    transferred.provenance = f"promoted:{name}:{transferred.provenance}"
                    self.records[rid] = transferred
                else:
                    # Stamp existing derived records that are part of the accepted snapshot
                    self.records[rid].provenance = f"promoted:{name}:{self.records[rid].provenance}"
        self.branches[name]["promoted"] = True
        self.trace.append(
            {
                "event": "branch_promoted",
                "seq": self._next_seq(),
                "name": name,
                "acceptance": acceptance_record,
            }
        )