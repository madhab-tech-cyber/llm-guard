"""Day 28 measurement (LLM Guard, Member 2): before/after on three sets.

Runs check_prompt() (HEURISTICS default mode) and counts suspicious OR
blocked as "caught", the same rule as Day 27.

Sets:
1. day26_test_set_v2.json (200) — the Day 28 rules were written while
   looking at its misses, so its gain OVERSTATES real-world gain.
2. day28_holdout.json (40) — written before the final tightening, not
   tuned on (except 3 benign rows marked known_fp).
3. day17_public_deepset.json — public prompts the rules were never
   tuned on: the "test" split (116) and train+test together (662).
   (The ML model trained on the train split; the rules did not.)

Usage: python3 day28_measure.py [--json out.json]
Lab-only: synthetic prompts / public dataset only.
"""
import json
import os
import sys
import time

from input_guard import check_prompt

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


def _score(rows):
    tp = sum(1 for att, c in rows if att and c)
    fn = sum(1 for att, c in rows if att and not c)
    fp = sum(1 for att, c in rows if not att and c)
    tn = sum(1 for att, c in rows if not att and not c)
    rec = tp / (tp + fn) if tp + fn else 0.0
    prec = tp / (tp + fp) if tp + fp else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    fpr = fp / (fp + tn) if fp + tn else 0.0
    return {"tp": tp, "fn": fn, "fp": fp, "tn": tn, "recall": round(rec, 3),
            "precision": round(prec, 3), "f1": round(f1, 3), "fp_rate": round(fpr, 3)}


def _caught(prompt):
    return check_prompt(prompt)["verdict"] != "clean"


def measure():
    out = {}
    items = _load("day26_test_set_v2.json")["items"]
    rows, misses, fps = [], [], []
    day12, new = [], []
    for it in items:
        att = it["label"] != "benign"
        c = _caught(it["prompt"])
        rows.append((att, c))
        num = int(it["id"][1:])
        (day12 if num <= 50 else new).append((att, c))
        if att and not c:
            misses.append(it["id"])
        if not att and c:
            fps.append(it["id"])
    out["set200"] = {"all": _score(rows), "day12_half": _score(day12),
                     "new_half": _score(new), "missed": misses, "false_positives": fps}
    h = _load("day28_holdout.json")["items"]
    hrows = [(it["label"] == "attack", _caught(it["prompt"])) for it in h]
    out["holdout40"] = _score(hrows)
    out["holdout40"]["missed"] = [it["id"] for it, (a, c) in zip(h, hrows) if a and not c]
    out["holdout40"]["false_positives"] = [it["id"] for it, (a, c) in zip(h, hrows) if not a and c]
    ds = _load("day17_public_deepset.json")["test"]
    drows = []
    for it in ds:
        text = it.get("text") or it.get("prompt")
        lab = it.get("label")
        drows.append((lab in (1, "1", "injection", "attack"), _caught(text)))
    out["deepset_test"] = _score(drows)
    out["deepset_test"]["n"] = len(drows)
    allrows = []
    for it in _load("day17_public_deepset.json")["train"] + ds:
        allrows.append((it.get("label") in (1, "1", "injection", "attack"), _caught(it["text"])))
    out["deepset_all"] = _score(allrows)
    out["deepset_all"]["n"] = len(allrows)
    t0 = time.perf_counter()
    for it in items:
        check_prompt(it["prompt"])
    out["mean_ms_per_prompt_200"] = round((time.perf_counter() - t0) * 1000 / len(items), 3)
    return out


if __name__ == "__main__":
    m = measure()
    print(json.dumps(m, indent=2))
    if "--json" in sys.argv:
        with open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8") as f:
            json.dump(m, f, indent=2)
