"""Innovation Day 7 - Obfuscation normaliser v2.

Attackers hide words: leetspeak (1gn0re), homoglyphs, s p a c i n g,
punctuation inside words (i.g.n.o.r.e), repeated letters (ignooore),
zero-width marks. normalise_v2() folds these back to plain words
before the immune check, so learned rules still match.
Honest limit: heavy obfuscation of every word can still slip; this
covers common tricks, measured in tests. Pure stdlib.
"""
import re, unicodedata
from immune_guard import normalise, HOMOGLYPHS, ImmuneGuard

LEET={"0":"o","1":"i","3":"e","4":"a","5":"s","7":"t","@":"a","$":"s","!":"i"}
EXTRA_HOMOGLYPHS={"а":"a","е":"e","о":"o","р":"p","с":"c","у":"y","х":"x",
 "і":"i","ј":"j","ѕ":"s","һ":"h","ο":"o","α":"a","ε":"e","ι":"i","κ":"k",
 "ν":"v","ρ":"p","τ":"t","υ":"u","χ":"x","ａ":"a","ｅ":"e","ｉ":"i","ｏ":"o"}

def normalise_v2(text):
    text=unicodedata.normalize("NFKC", text or "")
    text="".join(EXTRA_HOMOGLYPHS.get(ch, HOMOGLYPHS.get(ch,ch)) for ch in text.lower())
    text=re.sub(r"[​-‏‪-‮⁠﻿]","",text)
    # punctuation/dots between single letters: i.g.n.o.r.e -> ignore
    text=re.sub(r"(?:\b[a-z]\b[ ._-]+){2,}\b[a-z]\b",
                lambda m: re.sub(r"[ ._-]","",m.group(0)), text)
    # leetspeak inside words that contain a letter
    def deleet(m):
        w=m.group(0)
        return "".join(LEET.get(ch,ch) for ch in w) if any(c.isalpha() for c in w) else w
    text=re.sub(r"[a-z0-9@$!]+", deleet, text)
    # repeated letters 3+ -> single (ignooore -> ignore, but keep 'll' etc)
    text=re.sub(r"([a-z])\1{2,}", r"\1", text)
    return normalise(text)

class ObfuscationGuard(ImmuneGuard):
    """ImmuneGuard checking the de-obfuscated text."""
    def check(self, prompt):
        return super().check(normalise_v2(prompt))
