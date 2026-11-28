"""Shared helpers for session2 position-class-alphabet experiments."""
import sys, itertools, math
sys.path.insert(0, "/home/user/k4-research-lab/src")
import numpy as np
from k4lab.core import CIPHERTEXT, CRIBS, CRIB_POS0, N, validate
from k4lab.scoring import _table, quad_score

CT = [ord(c) - 65 for c in CIPHERTEXT]
PT_CRIB = {}   # 0-based pos -> plain letter idx
for (a, b), v in CRIBS.items():
    for j, ch in enumerate(v):
        PT_CRIB[a - 1 + j] = ord(ch) - 65
CRIBSET = sorted(PT_CRIB)
NONCRIB_WIN = np.array([s for s in range(N - 3) if not any(j in PT_CRIB for j in range(s, s + 4))], dtype=np.int64)

def quad_table():
    t, floor = _table()
    arr = np.full(26 ** 4, floor, dtype=np.float64)
    for q, v in t.items():
        arr[((ord(q[0]) - 65) * 26 + ord(q[1]) - 65) * 676 + (ord(q[2]) - 65) * 26 + ord(q[3]) - 65] = v
    return arr
TABLE = quad_table()

def canon(cls):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in cls)

def is_prime(n):
    return n > 1 and all(n % p for p in range(2, int(n ** .5) + 1))
FIBS = {1, 2}
a, b = 1, 2
while b < 200: a, b = b, a + b; FIBS.add(b)
INDS = {
    "fib": lambda i: i in FIBS, "prime": is_prime,
    "tri": lambda i: any(k * (k + 1) // 2 == i for k in range(20)),
    "sq": lambda i: int(i ** .5) ** 2 == i, "pow2": lambda i: i > 0 and i & (i - 1) == 0,
}

def class_functions():
    """dict name -> canonical partition tuple (deduped)."""
    out = {}
    def add(name, f):
        for off in (0, 1):
            cls = canon([f(i + off) for i in range(N)])
            nm = f"{name}|o{off}"
            if len(set(cls)) >= 3 and cls not in seen:
                seen[cls] = nm; out[nm] = cls
    seen = {}
    for m in range(3, 49): add(f"mod{m}", lambda i, m=m: i % m)          # includes grid columns w=3..48 and col-major rows
    for b in range(2, 33):
        for k in list(range(3, 9)) + [0]:
            add(f"blk{b}_k{k}", lambda i, b=b, k=k: (i // b) % k if k else i // b)  # k=0: every block its own alphabet = grid rows (row-major w=b) / col-major columns
    for w in range(2, 49):
        add(f"diag{w}", lambda i, w=w: i // w + i % w)
        for k in range(3, 7): add(f"diag{w}_k{k}", lambda i, w=w, k=k: (i // w + i % w) % k)
    for nm, f in INDS.items():
        for m in range(1, 9): add(f"{nm}_x_mod{m}", lambda i, f=f, m=m: (int(f(i)), i % m))
    for c in range(1, 128):
        for m in range(3, 17): add(f"xor{c}_mod{m}", lambda i, c=c, m=m: (i ^ c) % m)
    for mask in range(1, 128):
        add(f"and{mask}", lambda i, mask=mask: i & mask)
        for m in range(1, 9): add(f"pop{mask}_x_mod{m}", lambda i, mask=mask, m=m: (bin(i & mask).count("1") & 1, i % m))
    return out

def consistent(cls):
    """Exact: within a class, plain->cipher and cipher->plain are both functions on crib letters."""
    p2c, c2p = {}, {}
    for i, p in PT_CRIB.items():
        c = cls[i]
        if p2c.setdefault((c, p), CT[i]) != CT[i]: return False
        if c2p.setdefault((c, CT[i]), p) != p: return False
    return True
