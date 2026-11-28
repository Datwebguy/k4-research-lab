"""Session 4: periodic Quagmire I / II with a progressive drift, decided exactly by union-find with offsets mod 26.
Model (0-based i, r = i mod L, letters as indices, a = drift 0..25, sign s = +1 vig / -1 beau):
  QI  : X[c_i] = s*Y[p_i] + a*i + k_r      X in {AZ, KA} known, Y arbitrary permutation, k free
  QII : X[c_i] = s*Y[p_i] + a*i + k_r      Y in {AZ, KA} known, X arbitrary permutation, k free
Each crib gives one equation between two unknown nodes:
  QI : node Y[p] (coefficient s) and node k_r  ->  s*Y[p] + k_r = X[c_i] - a*i
  QII: node X[c] and node k_r                  ->  X[c] - k_r = s*Y[p_i] + a*i
(For beau in QI substitute Y' = -Y, still an arbitrary permutation, so s can be folded into Y; kept explicit for clarity.)
Union-find with offsets detects contradictions; then the free alphabet must be injective inside each component (two
letters in one component with equal offset -> contradiction).  Across components the free shifts are chosen by a small
backtracking search so that the alphabet stays injective (exact).  a=0 reproduces plain periodic Quagmire I/II, an
independent check of session3/shift/quag_exact.py.
Positive control: planted encryptions; null: shuffled ciphertexts."""
import sys, random, json
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
CR = [(21 + i, ch) for i, ch in enumerate("EASTNORTHEAST")] + [(63 + i, ch) for i, ch in enumerate("BERLINCLOCK")]

class UF:
    def __init__(s): s.par = {}; s.off = {}          # value(node) = value(root) + off[node]
    def find(s, x):
        if x not in s.par: s.par[x] = x; s.off[x] = 0
        if s.par[x] == x: return x, 0
        r, o = s.find(s.par[x]); s.par[x] = r; s.off[x] = (s.off[x] + o) % 26; return r, s.off[x]
    def union(s, x, y, d):  # constraint value(x) - value(y) = d
        rx, ox = s.find(x); ry, oy = s.find(y)
        if rx == ry: return (ox - oy - d) % 26 == 0
        s.par[rx] = ry; s.off[rx] = (oy + d - ox) % 26; return True

def decide(C, model, A, sign, a, L):
    uf = UF()
    for i, p in CR:
        r = ("k", i % L)
        if model == "QI":
            # sign*Y[p] + k = X[c] - a i ; with Y' = sign*Y: value(Y'p) - value(-k)... use node for -k: m_r = -k_r
            # Y'[p] - m_r = X[c] - a i
            if not uf.union(("y", p), ("m", i % L), (A.index(C[i]) - a * i) % 26): return False
        else:
            # X[c] - k_r = sign*Y[p] + a i
            if not uf.union(("x", C[i]), r, (sign * A.index(p) + a * i) % 26): return False
    tag = "y" if model == "QI" else "x"
    comps = {}
    for n in list(uf.par):
        if n[0] == tag:
            rt, o = uf.find(n); comps.setdefault(rt, []).append(o)
    groups = []
    for offs in comps.values():
        if len(set(offs)) != len(offs): return False      # two letters forced equal
        groups.append(sorted(offs))
    # choose a shift per component so that all letter values are distinct (backtracking; exact)
    groups.sort(key=len, reverse=True); used = set()
    def bt(j):
        if j == len(groups): return True
        for t in range(26):
            vals = {(o + t) % 26 for o in groups[j]}
            if vals & used: continue
            used.update(vals)
            if bt(j + 1): return True
            used.difference_update(vals)
        return False
    return bt(0)

def search(C, Ls=range(1, 27)):
    hits = []
    for model in ("QI", "QII"):
        for kn, A in (("AZ", AZ), ("KA", KA)):
            for sign in (1, -1):
                for a in range(26):
                    for L in Ls:
                        if decide(C, model, A, sign, a, L): hits.append((model, kn, "vig" if sign == 1 else "beau", a, L))
    return hits

def encrypt(Pt, model, A, sign, a, L, S, key):
    out = []
    for i, p in enumerate(Pt):
        if model == "QI":
            x = (sign * S[AZ.index(p)] + a * i + key[i % L]) % 26; out.append(A[x])
        else:
            x = (sign * A.index(p) + a * i + key[i % L]) % 26; out.append(AZ[S.index(x)])
    return "".join(out)

if __name__ == "__main__":
    if sys.argv[1] == "control":
        rng = random.Random(21); ok = True
        for t in range(10):
            model = rng.choice(("QI", "QII")); kn = rng.choice(("AZ", "KA")); A = AZ if kn == "AZ" else KA
            sign = rng.choice((1, -1)); a = rng.randrange(26); L = rng.choice((8, 11, 12, 13, 16, 19, 23))
            S = list(range(26)); rng.shuffle(S); key = [rng.randrange(26) for _ in range(L)]
            Pt = [rng.choice(AZ) for _ in range(97)]
            for i, p in CR: Pt[i] = p
            C = encrypt(Pt, model, A, sign, a, L, S, key)
            hit = decide(C, model, A, sign, a, L)
            # sanity: perturbing one crib cipher letter in a constrained way should usually break it
            print(json.dumps(dict(model=model, kn=kn, sign=sign, a=a, L=L, PASS=hit))); ok &= hit
        print("ALL PASS" if ok else "CONTROL FAILURE")
    else:
        h = search(K4)
        from collections import Counter
        print("configs", 2 * 2 * 2 * 26 * 26, "consistent:", len(h))
        print("by period L:", dict(sorted(Counter(x[4] for x in h).items())))
        print("a=0 (plain periodic Quagmire I/II):", sorted({(x[0], x[1], x[2], x[4]) for x in h if x[3] == 0}))
        print("small-L (<=16) with drift a>0:", [x for x in h if x[4] <= 16 and x[3] > 0])
        rng = random.Random(9); n = Counter()
        for _ in range(30):
            s = list(K4); rng.shuffle(s)
            for x in search("".join(s), range(1, 17)): n[x[4]] += 1
        print("null (30 shuffles, L<=16): mean consistent per L", {k: v / 30 for k, v in sorted(n.items())})
