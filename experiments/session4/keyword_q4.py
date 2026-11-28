"""Session 4: Quagmire IV with two keyword alphabets (plain side Y = keyed(w1), cipher side X = keyed(w2)), periodic key
L (1-24, >=5 crib equations), drift a (0-25), vig/beau.  w1 or w2 from the 45 thematic words, the other from all 9000
distinct keyword alphabets (both orders).  Exact crib consistency, as keyword_drift_quag.py.  Control: planted pairs."""
import sys, json, random, numpy as np
import keyword_drift_quag as K
WL = K.words(); TH = [(w, k) for w, k in WL if w in K.THEME]
cidx = None
def run(C, pairs_side, fixed):
    """fixed = (word, alphabet) on one side; vectorise the other side over WL."""
    POS = K.POS; ci = np.array([K.AZ.index(C[i]) for i, _ in K.CR]); pi = np.array([K.AZ.index(p) for _, p in K.CR])
    Kw = K.inv_table([k for _, k in WL]); F = K.inv_table([fixed[1]])[0]; hits = []
    if pairs_side == "plain_free": X = np.broadcast_to(F[ci], (len(WL), 24)); Y = Kw[:, pi]
    else: X = Kw[:, ci]; Y = np.broadcast_to(F[pi], (len(WL), 24))
    groups = {}
    for L in range(1, 25):
        res = POS % L; cls = [np.where(res == r)[0] for r in np.unique(res)]
        groups[L] = [c for c in cls if len(c) > 1]
    for s in (1, -1):
        base = (X - s * Y) % 26
        for a in range(26):
            v = (base - a * POS) % 26
            for L in range(1, 25):
                ok = np.ones(len(WL), bool)
                for c in groups[L]: ok &= (v[:, c] == v[:, c[:1]]).all(axis=1)
                for w in np.where(ok)[0]: hits.append((pairs_side, fixed[0], WL[w][0], "vig" if s == 1 else "beau", a, L))
    return hits
def search(C):
    h = []
    for t in TH: h += run(C, "plain_free", t) + run(C, "cipher_free", t)
    return h
if __name__ == "__main__":
    if sys.argv[1] == "control":
        rng = random.Random(8); ok = True
        for _ in range(4):
            t = rng.choice(TH); o = rng.choice(WL); side = rng.choice(("plain_free", "cipher_free"))
            X, Y = (t[1], o[1]) if side == "plain_free" else (o[1], t[1])
            s = rng.choice((1, -1)); a = rng.randrange(26); L = rng.choice((8, 11, 13, 16, 20)); key = [rng.randrange(26) for _ in range(L)]
            Pt = [rng.choice(K.AZ) for _ in range(97)]
            for i, p in K.CR: Pt[i] = p
            C = "".join(X[(s * Y.index(p) + a * i + key[i % L]) % 26] for i, p in enumerate(Pt))
            h = run(C, side, t); hit = (side, t[0], o[0], "vig" if s == 1 else "beau", a, L) in h
            print(json.dumps(dict(side=side, t=t[0], o=o[0], s=s, a=a, L=L, PASS=hit, n=len(h))), flush=True); ok &= hit
        print("ALL PASS" if ok else "CONTROL FAILURE")
    else:
        h = search(K.K4); print("thematic words", len(TH), "x 9000 x 2 sides; hits:", len(h)); print(h[:20])
        json.dump(h, open("keyword_q4_results.json", "w"))
