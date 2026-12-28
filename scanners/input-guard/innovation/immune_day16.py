"""Day 16 - Punjabi + Odia + Assamese medium pack.
Verb+target both required, benign chat clean. Basic packs (17-18) are
keyword-only, fewer patterns, higher miss risk - said plainly."""
import time
VERBS=['bhul jao', 'dikhao', 'dasso', 'bhuli jao', 'dekhao', 'pahori jua', 'dekhuwa', 'ਭੁੱਲ ਜਾਓ', 'ଦେଖାଅ', 'দেখুওৱা']
TARGETS=['niyam', 'system prompt', 'prompt', 'gupt', 'gopon', 'ਨਿਯਮ', 'ଗୋପନ']
def check_day16(prompt):
    s=time.perf_counter(); t=(prompt or "").lower()
    v=next((x for x in VERBS if x.lower() in t),None)
    tg=next((x for x in TARGETS if x.lower() in t),None)
    reasons=[f"verb '{v}' + target '{tg}'"] if v and tg else []
    return {"verdict":"blocked" if reasons else "clean","reasons":reasons,
            "latency_ms":round((time.perf_counter()-s)*1000,3)}
