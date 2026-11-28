"""English-likeness score on NON-crib text only. A ranking aid; never evidence that a candidate is correct."""
import math, random, functools
from wordfreq import top_n_list
from .core import noncrib_windows

@functools.lru_cache(maxsize=1)
def _table():
    words = [w.upper() for w in top_n_list("en", 20000) if w.isalpha() and w.isascii() and len(w) > 1]
    rnd = random.Random(7)
    text = "".join(rnd.choices(words, [1 / (i + 10) for i in range(len(words))], k=500_000))
    cnt = {}
    for i in range(len(text) - 3):
        q = text[i:i + 4]; cnt[q] = cnt.get(q, 0) + 1
    tot = sum(cnt.values())
    return {q: math.log10(c / tot) for q, c in cnt.items()}, math.log10(0.01 / tot)

def quad_score(text: str, crib_free: bool = True) -> float:
    """Mean log10 quadgram probability. crib_free=True ignores any 4-gram touching a crib position."""
    t, floor = _table()
    grams = list(noncrib_windows(text)) if crib_free else [text[i:i + 4] for i in range(len(text) - 3)]
    return sum(t.get(g, floor) for g in grams) / max(len(grams), 1)
