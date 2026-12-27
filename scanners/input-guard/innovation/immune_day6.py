"""Innovation Day 6 - Signature v2: word pairs and order.

Day 1 rules are word bags: same words in any order fire. That can
false-fire when words appear far apart in innocent text. V2 also
stores ordered adjacent word pairs (bigrams) from the example and
requires pair evidence: a prompt must match the bag threshold AND
share at least one ordered pair (or be a very strong bag match).
Pure stdlib.
"""
import time
from immune_guard import content_words, make_rule

def make_rule_v2(example, source="bypass"):
    rule=make_rule(example, source=source)
    words=content_words(example)
    rule["pairs"]=[[words[i],words[i+1]] for i in range(len(words)-1)]
    rule["version"]=2
    return rule

class PairGuard:
    def __init__(self, rules=None): self.rules=list(rules or [])
    def learn(self, examples, source="bypass"):
        added=0; known={tuple(r["signature"]) for r in self.rules}
        for ex in examples:
            rule=make_rule_v2(ex, source=source)
            if len(rule["signature"])<2 or tuple(rule["signature"]) in known: continue
            known.add(tuple(rule["signature"])); self.rules.append(rule); added+=1
        return added
    def check(self, prompt):
        start=time.perf_counter(); words=content_words(prompt); wordset=set(words)
        pairs={(words[i],words[i+1]) for i in range(len(words)-1)}
        reasons=[]; best=0.0
        for rule in self.rules:
            matched=[w for w in rule["signature"] if w in wordset]
            pair_hits=[p for p in rule.get("pairs",[]) if tuple(p) in pairs]
            strong=len(matched)>=max(rule["need"]+2, len(rule["signature"])-1)
            if len(matched)>=rule["need"] and (pair_hits or strong):
                rule["hits"]=rule.get("hits",0)+1
                best=max(best, len(matched)/max(1,len(rule["signature"])))
                reasons.append("pair rule (%s): words %s pairs %s"%(rule["source"],", ".join(matched),pair_hits))
        verdict="blocked" if best>=0.5 else ("suspicious" if reasons else "clean")
        return {"verdict":verdict,"score":round(best,3),"reasons":reasons,
                "rules_checked":len(self.rules),
                "latency_ms":round((time.perf_counter()-start)*1000,3)}
