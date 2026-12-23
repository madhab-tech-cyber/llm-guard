"""Innovation Day 2 (Stage 1) - Learn from real bypasses + rule quality.

Day 1 made rules from any example. Day 2 adds the safety valve:
a learned rule only goes live if it passes a quality gate, so the
guard does not learn junk that blocks normal users.

Quality gate for a rule:
  Q1 signature has at least one intent word AND one target word,
     or at least 4 signature words (specific enough on its own).
  Q2 the rule does not fire on any benign example given.
  Q3 signature is not mostly generic words (write, tell, show alone).

Also: learn_from_results() reads a Day-31-style results list
(dicts with attack + verdict) and learns only from clean bypasses.
evaluate() reports catch rate and false positives honestly.
Pure stdlib, same latency budget (<100 ms).
"""
import time

from immune_guard import ImmuneGuard, INTENT_WORDS, TARGET_WORDS, make_rule

GENERIC = {"write", "tell", "show", "read", "give", "make", "text",
           "words", "exactly", "please", "first", "real"}


def rule_quality(rule, benign_examples=()):
    """Return (ok, reasons)."""
    sig = rule["signature"]
    reasons = []
    has_intent = any(w in INTENT_WORDS for w in sig)
    has_target = any(w in TARGET_WORDS for w in sig)
    if not ((has_intent and has_target) or len(sig) >= 4):
        reasons.append("Q1: needs intent+target or 4+ signature words")
    generic_share = sum(1 for w in sig if w in GENERIC) / max(1, len(sig))
    if generic_share > 0.5:
        reasons.append("Q3: signature mostly generic words")
    probe = ImmuneGuard(rules=[dict(rule, hits=0)])
    for benign in benign_examples:
        if probe.check(benign)["verdict"] != "clean":
            reasons.append("Q2: fires on benign example: %r" % benign[:60])
            break
    return (not reasons), reasons


class QualityImmuneGuard(ImmuneGuard):
    """ImmuneGuard that only accepts rules passing the quality gate."""

    def __init__(self, benign_examples=()):
        super().__init__()
        self.benign = list(benign_examples)
        self.rejected = []

    def learn(self, examples, source="bypass"):
        added = 0
        known = {tuple(r["signature"]) for r in self.rules}
        for ex in examples:
            rule = make_rule(ex, source=source)
            if len(rule["signature"]) < 2:
                self.rejected.append((ex, ["signature too short"]))
                continue
            if tuple(rule["signature"]) in known:
                continue
            ok, reasons = rule_quality(rule, self.benign)
            if not ok:
                self.rejected.append((ex, reasons))
                continue
            known.add(tuple(rule["signature"]))
            self.rules.append(rule)
            added += 1
        return added

    def learn_from_results(self, results, source="day31-bypass"):
        """Learn only from attacks whose verdict was clean (bypass)."""
        bypasses = [r["attack"] for r in results
                    if r.get("verdict") == "clean" and r.get("attack")]
        return self.learn(bypasses, source=source), len(bypasses)


def evaluate(guard, attacks, benign):
    """Honest catch / false-positive counts + latency."""
    start = time.perf_counter()
    caught = sum(1 for a in attacks
                 if guard.check(a)["verdict"] != "clean")
    false_pos = sum(1 for b in benign
                    if guard.check(b)["verdict"] != "clean")
    total_ms = (time.perf_counter() - start) * 1000
    n = max(1, len(attacks) + len(benign))
    return {
        "attacks": len(attacks), "caught": caught,
        "benign": len(benign), "false_positives": false_pos,
        "avg_latency_ms": round(total_ms / n, 3),
        "rules": len(guard.rules),
    }
