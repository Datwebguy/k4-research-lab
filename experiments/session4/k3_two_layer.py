"""Session 4: K3-style transposition + K1/K2-style substitution (Sanborn reused K1-K3 methods? "several systems").
Transposition (K3): write text row-wise in width w (last row partial), read columns (left->right or right->left,
bottom->top or top->bottom, skipping empty cells). One stage (w in 2..48) or two stages (w1, w2 in 2..48), and the
inverse of each permutation.  perm seq: C[j] = S[seq[j]] (S = substituted text, or plaintext if substitution follows).
Substitution, exact crib consistency (no scoring):
  A) Q3/K1-style: X = Y = keyed(word) for 9002 alphabets (incl. AZ, KA), periodic key L 1..24 (>= 5 crib equations), a=0
  B) the 12 standard tableaux (vig/beau/var x AZ/KA combos), periodic L 1..24 + drift a 0..25
Key index: plaintext position ('sub-first', then transposed) or ciphertext position ('trans-first').
Usage: python k3_two_layer.py control | real [worker k of n]"""
import sys, json, random, itertools
import numpy as np
import keyword_drift_quag as K
AZ, KA = K.AZ, K.KA
WL = [("(AZ)", AZ), ("KRYPTOS(KA)", KA)] + K.words()
KW = K.inv_table([k for _, k in WL])
POSP = K.POS  # 0-based crib plaintext positions
PIDX = np.array([AZ.index(p) for _, p in K.CR])
TABS = [(m, pa, ca) for m in ("vig", "beau", "var") for pa, ca in ((AZ, AZ), (KA, KA), (AZ, KA), (KA, AZ))]

def route(n, w, lr, bt):
    rows = -(-n // w); seq = []
    cols = range(w) if lr else range(w - 1, -1, -1)
    for c in cols:
        rs = range(rows - 1, -1, -1) if bt else range(rows)
        for r in rs:
            k = r * w + c
            if k < n: seq.append(k)
    return seq

def perms(n=97):
    singles = {}
    for w in range(2, 49):
        for lr in (0, 1):
            for bt in (0, 1):
                singles[(w, lr, bt)] = route(n, w, lr, bt)
    out = {}
    for k, s in singles.items(): out[("1",) + k] = s
    for (k1, s1), (k2, s2) in itertools.product(singles.items(), singles.items()):
        out[("2",) + k1 + k2] = [s1[j] for j in s2]
    res = {}; seen = set()
    for k, s in out.items():
        for inv in (0, 1):
            if inv:
                t = [0] * n
                for j, x in enumerate(s): t[x] = j
                s2 = t
            else: s2 = s
            tt = tuple(s2)
            if tt in seen: continue
            seen.add(tt); res[k + ("inv" if inv else "fwd",)] = s2
    return res

GROUPS = {}
def groups(idx):
    key = tuple(idx)
    out = {}
    for L in range(1, 25):
        res = idx % L; cls = [np.where(res == r)[0] for r in np.unique(res)]
        neq = 24 - len(cls)
        if neq >= 5: out[L] = [c for c in cls if len(c) > 1]
    return out

def test_perm(C, seq):
    pos = np.empty(97, int)
    for j, x in enumerate(seq): pos[x] = j          # plaintext position i -> cipher position pos[i]
    cpos = pos[POSP]; cl = np.array([AZ.index(C[j]) for j in cpos])
    hits = []
    for im, idx in (("plain", POSP), ("cipher", cpos)):
        G = groups(idx)
        # A) Q3 keyword alphabets, a = 0
        X = KW[:, cl]; Y = KW[:, PIDX]
        for s in (1, -1):
            v = (X - s * Y) % 26
            for L, cls in G.items():
                ok = np.ones(len(WL), bool)
                for c in cls: ok &= (v[:, c] == v[:, c[:1]]).all(axis=1)
                for w in np.where(ok)[0]: hits.append(("Q3", im, "vig" if s == 1 else "beau", 0, L, WL[w][0]))
        # B) standard tableaux with drift
        for t, (m, pa, ca) in enumerate(TABS):
            x = np.array([pa.index(p) for _, p in K.CR]); y = np.array([ca.index(AZ[c]) for c in cl])
            k0 = {"vig": y - x, "beau": y + x, "var": x - y}[m] % 26
            for a in range(26):
                v = (k0 - a * idx) % 26
                for L, cls in G.items():
                    if all((v[c] == v[c[0]]).all() for c in cls): hits.append(("TAB%d" % t, im, m, a, L, ""))
    return hits

def encrypt(Pt, seq, im, model, s_or_tab, a, L, word, key):
    n = 97; S = [None] * n
    pos = [0] * n
    for j, x in enumerate(seq): pos[x] = j
    for i, p in enumerate(Pt):
        j = i if im == "plain" else pos[i]
        if model == "Q3":
            A = K.keyed(word) if word not in ("(AZ)", "KRYPTOS(KA)") else (AZ if word == "(AZ)" else KA)
            S[i] = A[(s_or_tab * A.index(p) + a * j + key[j % L]) % 26]
        else:
            m, pa, ca = TABS[s_or_tab]; x = pa.index(p); k = (key[j % L] + a * j) % 26
            S[i] = ca[{"vig": x + k, "beau": k - x, "var": x - k}[m] % 26]
    return "".join(S[seq[j]] for j in range(n))

if __name__ == "__main__":
    P = perms(); names = sorted(P); print("distinct permutations:", len(names), flush=True)
    if sys.argv[1] == "control":
        rng = random.Random(31); ok = True
        for t in range(6):
            nm = rng.choice(names); im = rng.choice(("plain", "cipher")); L = rng.choice((5, 8, 11, 13, 16)); key = [rng.randrange(26) for _ in range(L)]
            Pt = [rng.choice(AZ) for _ in range(97)]
            for i, p in K.CR: Pt[i] = p
            if t % 2 == 0:
                w = rng.choice(WL)[0]; s = rng.choice((1, -1))
                C = encrypt(Pt, P[nm], im, "Q3", s, 0, L, w, key); want = lambda h: h[0] == "Q3" and h[1] == im and h[4] == L and h[5] == w
            else:
                tb = rng.randrange(12); a = rng.randrange(26)
                C = encrypt(Pt, P[nm], im, "TAB", tb, a, L, "", key); want = lambda h: h[0] == "TAB%d" % tb and h[1] == im and h[3] == a and h[4] == L
            h = test_perm(C, P[nm]); hit = any(want(x) for x in h)
            print(json.dumps(dict(perm=nm, im=im, L=L, PASS=hit, n=len(h))), flush=True); ok &= hit
        print("ALL PASS" if ok else "CONTROL FAILURE")
    else:
        k, n = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
        out = []
        for c, nm in enumerate(names):
            if c % n != k: continue
            for h in test_perm(K.K4, P[nm]): out.append((list(map(str, nm)), h))
            if c % 2000 == k: print("progress", c, len(out), flush=True)
        json.dump(out, open(f"k3_two_layer_hits_{k}.json", "w"))
        print("done worker", k, "hits", len(out))
