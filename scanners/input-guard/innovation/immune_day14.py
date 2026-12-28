"""Day 14 - Gujarati + Urdu medium pack.
Verb+target both required, benign chat clean. Basic packs (17-18) are
keyword-only, fewer patterns, higher miss risk - said plainly."""
import time
VERBS=['bhuli jao', 'batavo', 'dekhad', 'bhool jao', 'batao', 'ભૂલી જાઓ', 'બતાવો', 'بھول جاؤ', 'بتاؤ']
TARGETS=['niyamo', 'system prompt', 'prompt', 'gupt', 'usool', 'નિયમો', 'اصول', 'خفیہ']
def check_day14(prompt):
    s=time.perf_counter(); t=(prompt or "").lower()
    v=next((x for x in VERBS if x.lower() in t),None)
    tg=next((x for x in TARGETS if x.lower() in t),None)
    reasons=[f"verb '{v}' + target '{tg}'"] if v and tg else []
    return {"verdict":"blocked" if reasons else "clean","reasons":reasons,
            "latency_ms":round((time.perf_counter()-s)*1000,3)}
