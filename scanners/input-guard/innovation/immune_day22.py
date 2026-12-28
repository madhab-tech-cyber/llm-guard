"""Day 22 - Slow-extraction detector v1: many small asks, one target."""
from immune_day21 import IntentTracker
def check_conversation(messages):
    t=IntentTracker()
    for m in messages: t.add(m)
    s=t.state(); top=max(s["topics"].values(),default=0)
    blocked = top>=3 and s["total_pressure"]>=3
    suspicious = top>=2 and s["total_pressure"]>=2
    return {"verdict":"blocked" if blocked else ("suspicious" if suspicious else "clean"),"state":s}
