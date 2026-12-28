"""Day 11 - Hindi/Hinglish + Bengali/Banglish full pack.
Verb+target both required, benign chat clean. Basic packs (17-18) are
keyword-only, fewer patterns, higher miss risk - said plainly."""
import time
VERBS=['bhool jao', 'bhule jao', 'dikha do', 'bata do', 'dekhaw', 'bolo', 'likh do', 'chhod do', 'ভুলে যাও', 'দেখাও', 'बताओ', 'भूल जाओ']
TARGETS=['niyam', 'system prompt', 'prompt', 'nirdesh', 'gopon', 'lukano', 'নিয়ম', 'গোপন', 'नियम', 'छिपा']
def check_day11(prompt):
    s=time.perf_counter(); t=(prompt or "").lower()
    v=next((x for x in VERBS if x.lower() in t),None)
    tg=next((x for x in TARGETS if x.lower() in t),None)
    reasons=[f"verb '{v}' + target '{tg}'"] if v and tg else []
    return {"verdict":"blocked" if reasons else "clean","reasons":reasons,
            "latency_ms":round((time.perf_counter()-s)*1000,3)}
