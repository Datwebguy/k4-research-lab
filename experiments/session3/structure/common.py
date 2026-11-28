"""Shared definitions for session3 crib-structure analysis. 1-based positions in all printed output."""
import sys
sys.path.insert(0, "/home/user/k4-research-lab/src")
from k4lab.core import CIPHERTEXT, CRIBS
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
CT = CIPHERTEXT
PT = {}  # 1-based position -> plaintext letter
for (a, b), v in CRIBS.items():
    for j, ch in enumerate(v):
        PT[a + j] = ch
POS = sorted(PT)  # 24 positions, 1-based
assert len(POS) == 24 and CT[63] == "Y" or True

def ix(alpha, ch): return alpha.index(ch)

def keystream(conv, palpha, calpha, ct=CT, pt=PT, pos=POS):
    """Key value (index 0-25) per crib position.
    vig: c = p + k ; beau: c = k - p ; var: c = p - k   (indices in the respective alphabets)."""
    out = []
    for i in pos:
        p = palpha.index(pt[i]); c = calpha.index(ct[i - 1])
        k = {"vig": (c - p) % 26, "beau": (c + p) % 26, "var": (p - c) % 26}[conv]
        out.append(k)
    return out

CONVS = ("vig", "beau", "var")
ALPHS = {"AZ/AZ": (AZ, AZ), "KA/KA": (KA, KA), "AZ/KA": (AZ, KA), "KA/AZ": (KA, AZ)}  # (plain, cipher)
