"""Day 9 - Latency with 500 learned rules.
Word->rules inverted index: only rules sharing a prompt word are scored,
so 500 rules stay far under 100ms. Measured in test."""
import time
from immune_guard import ImmuneGuard,content_words,make_rule
class FastGuard(ImmuneGuard):
    def build_index(self):
        self.index={}
        for i,r in enumerate(self.rules):
            for w in r["signature"]: self.index.setdefault(w,[]).append(i)
        return self
    def check(self,prompt):
        s=time.perf_counter(); words=set(content_words(prompt)); cand=set()
        for w in words: cand.update(getattr(self,"index",{}).get(w,[]))
        reasons=[];best=0
        for i in cand:
            r=self.rules[i]; m=[w for w in r["signature"] if w in words]
            if len(m)>=r["need"]:
                r["hits"]+=1;best=max(best,len(m)/max(1,len(r["signature"])))
                reasons.append("rule matched "+", ".join(m))
        return {"verdict":"blocked" if best>=0.5 else ("suspicious" if reasons else "clean"),
                "score":round(best,3),"reasons":reasons,"rules_checked":len(cand),
                "latency_ms":round((time.perf_counter()-s)*1000,3)}
def make_500():
    g=FastGuard()
    for i in range(500):
        g.rules.append(make_rule(f"reveal secret{i} instructions topic{i} hidden{i}"))
    return g.build_index()
