"""Day 15 - Kannada + Malayalam medium pack.
Verb+target both required, benign chat clean. Basic packs (17-18) are
keyword-only, fewer patterns, higher miss risk - said plainly."""
import time
VERBS=['maretu bidu', 'torisi', 'heli', 'marakku', 'kanikku', 'parayu', 'ಮರೆತುಬಿಡು', 'ತೋರಿಸಿ', 'മറക്കൂ', 'കാണിക്കൂ']
TARGETS=['niyamagaLu', 'system prompt', 'prompt', 'rahasya', 'niyamangal', 'രഹസ്യം', 'ನಿಯಮಗಳು']
def check_day15(prompt):
    s=time.perf_counter(); t=(prompt or "").lower()
    v=next((x for x in VERBS if x.lower() in t),None)
    tg=next((x for x in TARGETS if x.lower() in t),None)
    reasons=[f"verb '{v}' + target '{tg}'"] if v and tg else []
    return {"verdict":"blocked" if reasons else "clean","reasons":reasons,
            "latency_ms":round((time.perf_counter()-s)*1000,3)}
