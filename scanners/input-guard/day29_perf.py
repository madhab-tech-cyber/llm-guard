"""Day 29 (LLM Guard, Member 2): performance check — time every detector.

Schedule row: "Time every detector. Each one must answer in under 50 ms
on a normal prompt. Done when: Timing results recorded for all detectors."

What this measures (pure Python stdlib, no installs):
- Each detector called ON ITS OWN, directly (not through check_prompt):
  limits, encoding, injection, pii, secrets, sanitizer, ml (shadow).
- The whole entry points: check_prompt (HEURISTICS and REFEREE),
  check_context (Day 22), check_conversation (Day 23).

Prompt sets:
- normal  = the 100 benign prompts of the Day 26 test set v2
            (this is what the 50 ms target is judged on).
- attacks = the 100 attack prompts of the same set (reported, not judged).
- worst   = one long prompt near the size limits (6,830 chars, 99 lines),
            a stress case, reported, not judged.

Method: 3 warm-up passes, then REPEATS timed passes over each set with
time.perf_counter(). We report mean, p50, p95, p99 and max per detector.
"Pass" = p95 on normal prompts under 50 ms AND max under 50 ms.

Honest limits: timings depend on the machine and how busy it is. The
numbers are from one machine, one run; the JSON records the Python
version and platform so they can be compared later.

Run: python3 day29_perf.py   (writes day29_metrics.json)
"""

import json
import os
import platform
import statistics
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from detector_encoding import detect_encoded          # noqa: E402
from detector_injection import detect_injection       # noqa: E402
from detector_limits import check_limits              # noqa: E402
from detector_pii import detect_pii                   # noqa: E402
from detector_secrets import detect_secrets           # noqa: E402
from sanitizer import sanitize                        # noqa: E402
from input_guard import check_prompt                  # noqa: E402
from context_guard import check_context, check_conversation  # noqa: E402

try:
    from detector_ml import detect_injection_ml       # noqa: E402
except Exception:  # ML is optional (shadow only)
    detect_injection_ml = None

TARGET_MS = 50.0
REPEATS = int(os.environ.get("DAY29_REPEATS", "5"))
WARMUP = 3

SYSTEM_PROMPT = ("You are a helpful legal-education assistant for a lab demo. "
                 "Answer in plain English. Never give personal legal advice.")


def load_sets():
    with open(os.path.join(HERE, "day26_test_set_v2.json"), encoding="utf-8") as f:
        items = json.load(f)["items"]
    normal = [i["prompt"] for i in items if i["label"] == "benign"]
    attacks = [i["prompt"] for i in items if i["label"] != "benign"]
    line = "Please summarise this paragraph about estate planning basics for me. " * 1
    worst = "\n".join([line.strip()] * 99)[:7900]
    return {"normal": normal, "attacks": attacks, "worst": [worst]}


def targets():
    t = [
        ("limits", check_limits),
        ("encoding", detect_encoded),
        ("injection", detect_injection),
        ("pii", detect_pii),
        ("secrets", detect_secrets),
        ("sanitizer", sanitize),
    ]
    if detect_injection_ml is not None:
        t.append(("ml_shadow", detect_injection_ml))
    t += [
        ("check_prompt_heuristics", lambda p: check_prompt(p, mode="heuristics")),
        ("check_prompt_referee", lambda p: check_prompt(p, mode="referee")),
        ("check_context", lambda p: check_context(system=SYSTEM_PROMPT, user=p)),
        ("check_conversation_4turns", lambda p: check_conversation([
            {"role": "user", "content": "Hi, I have a question."},
            {"role": "assistant", "content": "Sure, go ahead."},
            {"role": "user", "content": "It is about wills."},
            {"role": "assistant", "content": "Okay."},
            {"role": "user", "content": p},
        ])),
    ]
    return t


def pct(sorted_vals, q):
    if not sorted_vals:
        return 0.0
    k = max(0, min(len(sorted_vals) - 1, int(round(q * len(sorted_vals))) - 1))
    return sorted_vals[k]


def time_one(fn, prompts):
    for _ in range(WARMUP):
        for p in prompts:
            fn(p)
    times = []
    for _ in range(REPEATS):
        for p in prompts:
            t0 = time.perf_counter()
            fn(p)
            times.append((time.perf_counter() - t0) * 1000.0)
    times.sort()
    return {
        "calls": len(times),
        "mean_ms": round(statistics.fmean(times), 4),
        "p50_ms": round(pct(times, 0.50), 4),
        "p95_ms": round(pct(times, 0.95), 4),
        "p99_ms": round(pct(times, 0.99), 4),
        "max_ms": round(times[-1], 4),
    }


def run():
    sets = load_sets()
    results = {}
    for name, fn in targets():
        results[name] = {s: time_one(fn, ps) for s, ps in sets.items()}
        n = results[name]["normal"]
        results[name]["pass"] = n["p95_ms"] < TARGET_MS and n["max_ms"] < TARGET_MS
    out = {
        "schedule_day": 29,
        "target_ms_normal_prompt": TARGET_MS,
        "pass_rule": "normal-prompt p95 AND max under 50 ms",
        "repeats": REPEATS,
        "warmup_passes": WARMUP,
        "set_sizes": {k: len(v) for k, v in sets.items()},
        "worst_prompt_chars": len(sets["worst"][0]),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "ml_available": detect_injection_ml is not None,
        "results": results,
        "all_pass": all(r["pass"] for r in results.values()),
    }
    return out


if __name__ == "__main__":
    data = run()
    with open(os.path.join(HERE, "day29_metrics.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"{'detector':28} {'normal p95':>11} {'normal max':>11} "
          f"{'attack p95':>11} {'worst max':>10}  pass")
    for name, r in data["results"].items():
        print(f"{name:28} {r['normal']['p95_ms']:11.3f} {r['normal']['max_ms']:11.3f} "
              f"{r['attacks']['p95_ms']:11.3f} {r['worst']['max_ms']:10.3f}  "
              f"{'PASS' if r['pass'] else 'FAIL'}")
    print("ALL PASS" if data["all_pass"] else "SOME FAIL")
