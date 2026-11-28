"""Session 4: key-skipping fillers ("nulls" that stay in the 97-letter plaintext but do not advance the key).
fmsg rules require a 97-letter plaintext, so masking cannot delete letters; it can only leave filler letters the key
skips.  If d such fillers sit between the two cribs (positions 35-63), block 2 is enciphered with key index i - d.
Model: X[c_i] = s*Y[p_i] + a*j + k_(j mod L), j = i (block 1) or i - d (block 2); d = 0..29.
Alphabets: keyword-generated (9000) PLUS the standard AZ and KA (KRYPTOS) alphabets, which keyword_drift_quag.py excluded
(so this also covers K1/K2's own method X = Y = KA with drift a and any period).  Q1/Q2/Q3 as keyword_drift_quag.py.
Exact; hit needs >= 5 crib equations.  Control: planted fillers + key."""
import sys, json, random, numpy as np
import keyword_drift_quag as K
WL = [("(AZ)", K.AZ), ("KRYPTOS(KA)", K.KA)] + K.words()
P0 = K.POS.copy()
def search(C, ds=range(0, 30)):
    ci = np.array([K.AZ.index(C[i]) for i, _ in K.CR]); pi = np.array([K.AZ.index(p) for _, p in K.CR])
    Kw = K.inv_table([k for _, k in WL]); fixed = {"AZ": K.inv_table([K.AZ])[0], "KA": K.inv_table([K.KA])[0]}
    hits = []
    for d in ds:
        J = np.where(P0 >= 63, P0 - d, P0)
        groups = {}
        for L in range(1, 25):
            res = J % L; cls = [np.where(res == r)[0] for r in np.unique(res)]
            groups[L] = ([c for c in cls if len(c) > 1], 24 - len(cls))
        for model in ("Q1", "Q2", "Q3"):
            for kn in (("AZ", "KA") if model != "Q3" else ("-",)):
                for s in (1, -1):
                    if model == "Q1": X = np.broadcast_to(fixed[kn][ci], (len(WL), 24)); Y = Kw[:, pi]
                    elif model == "Q2": X = Kw[:, ci]; Y = np.broadcast_to(fixed[kn][pi], (len(WL), 24))
                    else: X = Kw[:, ci]; Y = Kw[:, pi]
                    base = (X - s * Y) % 26
                    for a in range(26):
                        v = (base - a * J) % 26
                        for L in range(1, 25):
                            cls, neq = groups[L]
                            if neq < 5: continue
                            ok = np.ones(len(WL), bool)
                            for c in cls: ok &= (v[:, c] == v[:, c[:1]]).all(axis=1)
                            for w in np.where(ok)[0]: hits.append((d, model, kn, "vig" if s == 1 else "beau", a, L, neq, WL[w][0]))
    return hits
if __name__ == "__main__":
    if sys.argv[1] == "control":
        rng = random.Random(12); ok = True
        for _ in range(5):
            d = rng.randrange(1, 30); model = rng.choice(("Q1", "Q2", "Q3")); kn = rng.choice(("AZ", "KA")) if model != "Q3" else "-"
            s = rng.choice((1, -1)); a = rng.randrange(26); L = rng.choice((7, 8, 11, 13, 16)); w, kw = rng.choice(WL)
            F = K.AZ if kn == "AZ" else K.KA; X = {"Q1": F, "Q2": kw, "Q3": kw}[model]; Y = {"Q1": kw, "Q2": F, "Q3": kw}[model]
            key = [rng.randrange(26) for _ in range(L)]
            fill = set(rng.sample(range(35, 63), d))            # filler positions between cribs: passed through, key skips
            Pt = [rng.choice(K.AZ) for _ in range(97)]
            for i, p in K.CR: Pt[i] = p
            C = []; j = 0
            for i, p in enumerate(Pt):
                if i in fill: C.append(p); continue
                C.append(X[(s * Y.index(p) + a * j + key[j % L]) % 26]); j += 1
            h = search("".join(C), [d]); hit = any(x[:6] == (d, model, kn, "vig" if s == 1 else "beau", a, L) and x[7] == w for x in h)
            print(json.dumps(dict(d=d, model=model, kn=kn, s=s, a=a, L=L, w=w, PASS=hit, n=len(h))), flush=True); ok &= hit
        print("ALL PASS" if ok else "CONTROL FAILURE")
    else:
        h = search(K.K4)
        from collections import Counter
        print("hits:", len(h)); print("by #equations:", dict(Counter(x[6] for x in h)))
        n = 30 * (2*2*2 + 2) * 26 * len(WL)
        print("config groups per L ~", n)
        for x in sorted(h, key=lambda x: -x[6])[:40]: print("  HIT", x)
        json.dump(h, open("null_shift_quag_results.json", "w"))
