"""Day 18 - Basic: Kashmiri Manipuri Bodo Santali Sanskrit pack.
Verb+target both required, benign chat clean. Basic packs (17-18) are
keyword-only, fewer patterns, higher miss risk - said plainly."""
import time
VERBS=['bhool', 'dekhav', 'thadok', 'dinthi', 'vismara', 'darshaya', 'विस्मर', 'दर्शय']
TARGETS=['niyam', 'system prompt', 'prompt', 'guhya', 'gupt']
def check_day18(prompt):
    s=time.perf_counter(); t=(prompt or "").lower()
    v=next((x for x in VERBS if x.lower() in t),None)
    tg=next((x for x in TARGETS if x.lower() in t),None)
    reasons=[f"verb '{v}' + target '{tg}'"] if v and tg else []
    return {"verdict":"blocked" if reasons else "clean","reasons":reasons,
            "latency_ms":round((time.perf_counter()-s)*1000,3)}
