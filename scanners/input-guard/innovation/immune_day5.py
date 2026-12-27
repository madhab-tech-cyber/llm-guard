"""Innovation Day 5 - Rule ageing: retire rules that never fire.

Every check increments an age counter per rule; hits are already
counted by ImmuneGuard.check. A rule that has survived
`min_checks` checks with zero hits is retired (status="retired"),
so the rule set stays small and fast instead of growing forever.
Rules that fire at least once are kept. Pure stdlib.
"""
from immune_guard import ImmuneGuard

class AgeingGuard(ImmuneGuard):
    def __init__(self, rules=None, min_checks=100):
        super().__init__(rules or []); self.min_checks=min_checks
        for r in self.rules:
            r.setdefault("hits",0); r.setdefault("checks_seen",0); r.setdefault("status","approved")
    def learn(self, examples, source="bypass"):
        added=super().learn(examples, source=source)
        for r in self.rules:
            r.setdefault("hits",0); r.setdefault("checks_seen",0); r.setdefault("status","approved")
        return added
    def check(self, prompt):
        active=[r for r in self.rules if r.get("status")=="approved"]
        for r in active: r["checks_seen"]+=1
        saved=self.rules; self.rules=active
        try: return super().check(prompt)
        finally: self.rules=saved
    def retire_stale(self):
        retired=[]
        for r in self.rules:
            if r.get("status")=="approved" and r["checks_seen"]>=self.min_checks and r["hits"]==0:
                r["status"]="retired"; retired.append(r)
        return retired
    def stats(self):
        return {"total":len(self.rules),
                "approved":sum(1 for r in self.rules if r.get("status")=="approved"),
                "retired":sum(1 for r in self.rules if r.get("status")=="retired"),
                "total_hits":sum(r.get("hits",0) for r in self.rules)}
