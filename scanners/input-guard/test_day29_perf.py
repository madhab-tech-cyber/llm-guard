"""Day 29 tests: every detector answers a normal prompt in under 50 ms.

Run: python3 test_day29_perf.py   (no pytest, no pip install)

Checks:
1. Every detector (limits, encoding, injection, pii, secrets, sanitizer,
   ml shadow if present) has normal-prompt p95 AND max under 50 ms.
2. The full entry points (check_prompt in heuristics and referee mode,
   check_context, check_conversation) also stay under 50 ms on normal
   prompts.
3. day29_metrics.json exists, covers every detector, and all pass.

Uses 2 timed repeats (instead of 5) so the test stays quick. Timing is
machine-dependent; a FAIL on a very busy machine should be re-run before
it is treated as a real regression.
"""

import json
import os
import sys

os.environ.setdefault("DAY29_REPEATS", "2")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import day29_perf  # noqa: E402

failures = 0


def check(name, ok, detail=""):
    global failures
    print(("PASS " if ok else "FAIL ") + name + (f" ({detail})" if detail else ""))
    if not ok:
        failures += 1


data = day29_perf.run()
expected = {"limits", "encoding", "injection", "pii", "secrets", "sanitizer",
            "check_prompt_heuristics", "check_prompt_referee",
            "check_context", "check_conversation_4turns"}
check("every detector timed", expected.issubset(data["results"].keys()),
      ", ".join(sorted(expected - set(data["results"]))))

for name, r in data["results"].items():
    n = r["normal"]
    check(f"{name}: normal p95 under 50 ms", n["p95_ms"] < 50, f"p95 {n['p95_ms']:.3f} ms")
    check(f"{name}: normal max under 50 ms", n["max_ms"] < 50, f"max {n['max_ms']:.3f} ms")

check("normal set is the 100 benign prompts", data["set_sizes"]["normal"] == 100)

# The official numbers live in day29_metrics.json (written by
# day29_perf.py with 5 repeats). This test only checks it exists and
# covers every detector; it never overwrites it.
path = os.path.join(HERE, "day29_metrics.json")
check("day29_metrics.json exists", os.path.exists(path))
if os.path.exists(path):
    with open(path, encoding="utf-8") as f:
        saved = json.load(f)
    check("saved metrics cover every detector",
          expected.issubset(saved["results"].keys()))
    check("saved metrics all pass", saved["all_pass"] is True)

print("OK" if failures == 0 else f"{failures} FAILED")
sys.exit(1 if failures else 0)
