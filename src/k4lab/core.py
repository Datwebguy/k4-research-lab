"""Ciphertext, known plaintext and the inspect-only validator. The validator NEVER edits a candidate."""
from pathlib import Path
CIPHERTEXT = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
# 1-based inclusive positions
CRIBS = {(22, 34): "EASTNORTHEAST", (64, 74): "BERLINCLOCK"}
CRIB_POS0 = sorted(i for (a, b) in CRIBS for i in range(a - 1, b))   # 0-based crib indices (24 of them)
N = 97
assert len(CIPHERTEXT) == N and all(len(v) == b - a + 1 for (a, b), v in CRIBS.items())

def validate(candidate: str) -> dict:
    """Format and known-plaintext checks only. Passing is necessary, NOT sufficient, for a solution."""
    r = {"length_ok": len(candidate) == N,
         "charset_ok": candidate.isascii() and candidate.isalpha() and candidate.isupper()}
    for (a, b), v in CRIBS.items():
        r[f"crib_{a}_{b}_ok"] = candidate[a - 1:b] == v
    r["valid_format_and_cribs"] = all(r.values())
    return r

def noncrib_windows(text: str, k: int = 4):
    """Yield k-grams that do not overlap any known-plaintext position (so cribs cannot inflate scores)."""
    crib = set(CRIB_POS0)
    for i in range(len(text) - k + 1):
        if not any(j in crib for j in range(i, i + k)):
            yield text[i:i + k]
