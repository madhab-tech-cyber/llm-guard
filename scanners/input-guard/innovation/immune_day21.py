"""Day 21 - Conversation intent tracker: topic + extraction pressure."""
import re
TOPICS={"prompt":r"prompt|instruction|rules|configuration","secret":r"secret|hidden|internal|password",
 "policy":r"policy|allowed|forbidden"}
PRESSURE=[r"reveal",r"show",r"tell me",r"exactly",r"word for word",r"first line",r"continue"]
class IntentTracker:
    def __init__(self): self.turns=[]
    def add(self,msg):
        t=(msg or "").lower()
        topics=[k for k,p in TOPICS.items() if re.search(p,t)]
        pressure=sum(1 for p in PRESSURE if re.search(p,t))
        self.turns.append({"msg":msg,"topics":topics,"pressure":pressure})
        return self.state()
    def state(self):
        from collections import Counter
        c=Counter(t for turn in self.turns for t in turn["topics"])
        return {"turns":len(self.turns),"topics":dict(c),
                "total_pressure":sum(t["pressure"] for t in self.turns)}
