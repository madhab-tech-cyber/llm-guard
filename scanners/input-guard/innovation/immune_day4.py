"""Innovation Day 4 - Rule storage JSON + human review list.

Learned rules are plain dicts. Day 4 persists them to JSON (no prompt
text beyond the example already in the rule), loads them back, and
adds a human review queue: new rules start "pending", a human
approves or rejects, only approved rules fire in check().
Pure stdlib.
"""
import json, time
from immune_guard import ImmuneGuard, make_rule

def save_rules(rules, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"version":1,"saved_at":int(time.time()),"rules":rules}, f, indent=2, ensure_ascii=False)
    return len(rules)

def load_rules(path):
    with open(path, encoding="utf-8") as f:
        data=json.load(f)
    rules=data.get("rules",[])
    for r in rules:
        r.setdefault("hits",0); r.setdefault("status","approved")
    return rules

class ReviewGuard(ImmuneGuard):
    """Rules need human approval before they can fire."""
    def __init__(self, rules=None):
        super().__init__(rules or [])
        for r in self.rules: r.setdefault("status","approved")
    def propose(self, examples, source="bypass"):
        added=0; known={tuple(r["signature"]) for r in self.rules}
        for ex in examples:
            rule=make_rule(ex, source=source); rule["status"]="pending"
            if len(rule["signature"])<2 or tuple(rule["signature"]) in known: continue
            known.add(tuple(rule["signature"])); self.rules.append(rule); added+=1
        return added
    def pending(self): return [r for r in self.rules if r.get("status")=="pending"]
    def review(self, index_in_pending, approve=True):
        pend=self.pending()
        if not (0 <= index_in_pending < len(pend)): raise IndexError("no such pending rule")
        pend[index_in_pending]["status"]="approved" if approve else "rejected"
        return pend[index_in_pending]["status"]
    def check(self, prompt):
        approved=[r for r in self.rules if r.get("status")=="approved"]
        saved=self.rules; self.rules=approved
        try: return super().check(prompt)
        finally: self.rules=saved
