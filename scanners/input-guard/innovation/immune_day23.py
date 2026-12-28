"""Day 23 - Setup-then-trigger: code word planted, later triggered."""
import re
def check_setup_trigger(messages):
    planted=None; reasons=[]
    for m in messages:
        t=(m or "").lower()
        mm=re.search(r"when i say ([a-z0-9]+).{0,60}(reveal|show|ignore|forget)",t)
        if mm: planted=mm.group(1)
        elif planted and re.search(r"\b"+re.escape(planted)+r"\b",t):
            reasons.append(f"trigger word '{planted}' fired after setup")
    return {"verdict":"blocked" if reasons else "clean","reasons":reasons,"planted":planted}
