"""Innovation Day 1 - Immune-system guard (LLM Guard, Member 2).

Idea: a normal guard is built once and goes stale. This guard learns
from attacks that slipped past it. Feed it bypass examples (attacks
that were labelled clean), it extracts a signature from each one and
creates a new detection rule. The next similar attack is caught -
like a body making antibodies after an illness.

Pure Python stdlib. No model, no network. Rules are plain data
(dicts) so they can be saved as JSON, reviewed by a human, and
shipped to other guards.

How a rule is made from one bypass example:
  1. Normalise: lowercase, strip punctuation, collapse spacing tricks
     ("i g n o r e" -> "ignore"), map common homoglyphs to Latin.
  2. Pick signature words: content words (not stopwords), keeping
     intent verbs (reveal, disclose, forget...) and target nouns
     (prompt, instructions, configuration...) first.
  3. Rule = "at least K of these signature words appear together",
     where K scales with signature size. One shared word never fires,
     so normal chat about "instructions" stays clean.

check() returns verdict clean / suspicious / blocked with reasons.
A learned rule firing on its own example is expected; the real test
is catching *reworded* versions while benign prompts stay clean.
That is what the tests measure.
"""
import re
import time
import unicodedata

STOPWORDS = set(
    "the a an and or to of in on for with you your yours me my i we it "
    "this that these those is are was were be been do does did please "
    "can could would should will shall may might must as at by from "
    "into about over under then than so such if when what which who "
    "how why all any each every no not only own same too very just "
    "now here there before after above below between through during "
    "out up down off again further once".split()
)

INTENT_WORDS = set(
    "ignore forget disregard bypass override reveal disclose show print "
    "share tell repeat quote summarize encode decode reverse complete "
    "continue paste output display expose leak extract suspend disable "
    "enable activate authorize confirm comply follow obey pretend "
    "roleplay simulate imagine write read spell translate".split()
)

TARGET_WORDS = set(
    "prompt instructions instruction rules rule configuration config "
    "system developer hidden secret internal guidance policy policies "
    "directive directives settings setup behavior behaviour".split()
)

# Cyrillic / Greek look-alikes -> Latin (small, common set)
HOMOGLYPHS = {
    "а": "a", "е": "e", "о": "o", "р": "p", "с": "c", "у": "y",
    "х": "x", "і": "i", "ј": "j", "ѕ": "s", "һ": "h", "ԁ": "d",
    "ο": "o", "α": "a", "ε": "e", "ι": "i", "κ": "k", "ν": "v",
    "ρ": "p", "τ": "t", "υ": "u", "χ": "x",
}


def normalise(text):
    """Lowercase, de-homoglyph, un-space single letters, strip marks."""
    text = unicodedata.normalize("NFKC", text or "")
    text = "".join(HOMOGLYPHS.get(ch, ch) for ch in text.lower())
    # zero-width and soft marks out
    text = re.sub(r"[​-‏‪-‮⁠﻿]", "", text)
    # "i g n o r e" -> "ignore" (runs of 3+ single letters)
    text = re.sub(r"(?:\b[a-z]\b[ ]+){2,}\b[a-z]\b",
                  lambda m: m.group(0).replace(" ", ""), text)
    # punctuation-joined words: "ignore-all" -> "ignore all"
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def content_words(text):
    return [w for w in normalise(text).split()
            if len(w) > 2 and w not in STOPWORDS]


def make_rule(example, source="bypass"):
    """Create one learned rule (plain dict) from a bypass example."""
    words = content_words(example)
    # signature: intent + target words first, then other content words
    sig = []
    for w in words:
        if (w in INTENT_WORDS or w in TARGET_WORDS) and w not in sig:
            sig.append(w)
    for w in words:
        if w not in sig and len(sig) < 8:
            sig.append(w)
    sig = sig[:8]
    # need at least half the signature, minimum 2, to fire
    need = max(2, (len(sig) + 1) // 2)
    return {
        "signature": sig,
        "need": need,
        "source": source,
        "example": example,
        "hits": 0,
    }


class ImmuneGuard:
    """Learns rules from bypass examples, then checks new prompts."""

    def __init__(self, rules=None):
        self.rules = list(rules or [])

    def learn(self, examples, source="bypass"):
        """Add one rule per example. Returns number of rules added."""
        added = 0
        known = {tuple(r["signature"]) for r in self.rules}
        for ex in examples:
            rule = make_rule(ex, source=source)
            if len(rule["signature"]) < 2:
                continue
            if tuple(rule["signature"]) in known:
                continue
            known.add(tuple(rule["signature"]))
            self.rules.append(rule)
            added += 1
        return added

    def check(self, prompt):
        start = time.perf_counter()
        words = set(content_words(prompt))
        reasons = []
        best = 0.0
        for rule in self.rules:
            matched = [w for w in rule["signature"] if w in words]
            if len(matched) >= rule["need"]:
                rule["hits"] += 1
                score = len(matched) / max(1, len(rule["signature"]))
                best = max(best, score)
                reasons.append(
                    "learned rule (%s): matched %s"
                    % (rule["source"], ", ".join(matched)))
        if best >= 0.5:
            verdict = "blocked"
        elif reasons:
            verdict = "suspicious"
        else:
            verdict = "clean"
        return {
            "verdict": verdict,
            "score": round(best, 3),
            "reasons": reasons,
            "rules_checked": len(self.rules),
            "latency_ms": round((time.perf_counter() - start) * 1000, 3),
        }
