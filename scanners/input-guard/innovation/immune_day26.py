"""Day 26 - Join all three: immune + languages + memory + day8."""
import time
from immune_guard import ImmuneGuard
from immune_day8 import check_day8
from immune_day19 import check_day19
from immune_day22 import check_conversation
from immune_day23 import check_setup_trigger
def check_all(prompt,conversation=None,guard=None):
    s=time.perf_counter(); reasons=[]
    if guard:
        r=guard.check(prompt)
        if r["verdict"]!="clean": reasons+=r["reasons"]
    for fn in (check_day8,check_day19):
        r=fn(prompt)
        if r["verdict"]=="blocked": reasons+=r["reasons"]
    if conversation:
        msgs=list(conversation)+[prompt]
        for fn in (check_conversation,check_setup_trigger):
            r=fn(msgs)
            if r["verdict"]=="blocked": reasons.append(fn.__name__)
    return {"verdict":"blocked" if reasons else "clean","reasons":reasons,
            "latency_ms":round((time.perf_counter()-s)*1000,3)}
