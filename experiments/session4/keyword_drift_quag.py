"""Session 4: Quagmire I/II/III with KEYWORD-generated mixed alphabets, periodic key of length L, and progressive
drift a.  Few free parameters, so exact crib consistency is selective (unlike free alphabets, see drift_quag.py).
Model (0-based i, r = i mod L): X[c_i] = s*Y[p_i] + a*i + k_r (mod 26), s = +1 vig / -1 beau.
  Q1: Y = keyed(word), X in {AZ, KA}       Q2: Y in {AZ, KA}, X = keyed(word)       Q3: X = Y = keyed(word)
Consistency: v_i = X[c_i] - s*Y[p_i] - a*i must be constant on each residue class r.  The number of independent
equations is 24 - (#residue classes hit by the cribs); a hit is reported only with >= MINEQ equations.
Words: experiments/session1/words.txt (10k common English) + thematic list.  Registry #4 covered a=0, L<=12 for
Quagmire I-IV with ~9500 keywords; this extends to drift a=1..25 and L=13..26.
Positive control: planted encryptions with random word/a/L.  Usage: python keyword_drift_quag.py control | real"""
import sys, json, random
import numpy as np
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
CR = [(21 + i, ch) for i, ch in enumerate("EASTNORTHEAST")] + [(63 + i, ch) for i, ch in enumerate("BERLINCLOCK")]
POS = np.array([i for i, _ in CR]); MINEQ = 5
THEME = ["KRYPTOS", "PALIMPSEST", "ABSCISSA", "BERLIN", "CLOCK", "BERLINCLOCK", "WELTZEITUHR", "URANIA", "SANBORN",
         "SCHEIDT", "SHADOW", "EGYPT", "LANGLEY", "ILLUSION", "IQLUSION", "LUCID", "MEMORY", "TUTANKHAMUN", "CARTER",
         "HOWARDCARTER", "NORTHEAST", "EASTNORTHEAST", "COMPASS", "KOMPASS", "LODESTONE", "MAGNETIC", "LAYERTWO",
         "INVISIBLE", "UNDERGROUND", "ALEXANDERPLATZ", "MENGENLEHREUHR", "OBKR", "YAR", "HILL", "DIGETAL", "VIRTUALLY",
         "DESPARATLY", "ENIGMA", "QUAGMIRE", "VIGENERE", "MASKING", "WEBSTER", "CIA", "AGENCY", "DELIVERINGAMESSAGE"]

def keyed(w):
    a = ""
    for ch in w + AZ:
        if ch not in a: a += ch
    return a

def words():
    W = [l.strip().upper() for l in open("../session1/words.txt") if l.strip().isalpha()]
    out = []; seen = set()
    for w in THEME + W:
        k = keyed(w)
        if k not in seen and k not in (AZ, KA): seen.add(k); out.append((w, k))
    return out

def inv_table(alphs):  # (W,26): index of each letter in each alphabet
    return np.array([[a.index(ch) for ch in AZ] for a in alphs], dtype=np.int64)

def search(C, WL):
    cidx = np.array([AZ.index(C[i]) for i, _ in CR]); pidx = np.array([AZ.index(p) for _, p in CR])
    Kw = inv_table([k for _, k in WL]); hits = []
    fixed = {"AZ": inv_table([AZ])[0], "KA": inv_table([KA])[0]}
    groups = {}
    for L in range(1, 27):
        res = POS % L; cls = [np.where(res == r)[0] for r in np.unique(res)]
        groups[L] = ([c for c in cls if len(c) > 1], 24 - len(cls))
    for model in ("Q1", "Q2", "Q3"):
        for kn in (("AZ", "KA") if model != "Q3" else ("-",)):
            for s in (1, -1):
                if model == "Q1": X = np.broadcast_to(fixed[kn][cidx], (len(WL), 24)); Y = Kw[:, pidx]
                elif model == "Q2": X = Kw[:, cidx]; Y = np.broadcast_to(fixed[kn][pidx], (len(WL), 24))
                else: X = Kw[:, cidx]; Y = Kw[:, pidx]
                base = (X - s * Y) % 26
                for a in range(26):
                    v = (base - a * POS) % 26
                    for L in range(1, 27):
                        cls, neq = groups[L]
                        if neq < MINEQ: continue
                        ok = np.ones(len(WL), bool)
                        for c in cls: ok &= (v[:, c] == v[:, c[:1]]).all(axis=1)
                        for w in np.where(ok)[0]: hits.append((model, kn, "vig" if s == 1 else "beau", a, L, neq, WL[w][0]))
    return hits

def encrypt(Pt, model, kn, s, a, L, kw, key):
    F = AZ if kn == "AZ" else KA; K = keyed(kw)
    X = {"Q1": F, "Q2": K, "Q3": K}[model]; Y = {"Q1": K, "Q2": F, "Q3": K}[model]
    return "".join(X[(s * Y.index(p) + a * i + key[i % L]) % 26] for i, p in enumerate(Pt))

if __name__ == "__main__":
    WL = words(); print("distinct keyword alphabets:", len(WL), flush=True)
    if sys.argv[1] == "control":
        rng = random.Random(5); ok = True
        for t in range(8):
            model = rng.choice(("Q1", "Q2", "Q3")); kn = rng.choice(("AZ", "KA")) if model != "Q3" else "-"
            s = rng.choice((1, -1)); a = rng.randrange(26); L = rng.choice((8, 11, 12, 13, 16, 19, 20, 22)); w = rng.choice(WL)[0]
            key = [rng.randrange(26) for _ in range(L)]
            Pt = [rng.choice(AZ) for _ in range(97)]
            for i, p in CR: Pt[i] = p
            h = search(encrypt(Pt, model, kn, s, a, L, w, key), WL)
            hit = any(x[0] == model and x[1] == kn and x[2] == ("vig" if s == 1 else "beau") and x[3] == a and x[4] == L and x[6] == w for x in h)
            print(json.dumps(dict(model=model, kn=kn, s=s, a=a, L=L, w=w, PASS=hit, nhits=len(h))), flush=True); ok &= hit
        print("ALL PASS" if ok else "CONTROL FAILURE")
    else:
        h = search(K4, WL)
        from collections import Counter
        print("hits (>= %d equations):" % MINEQ, len(h)); print("by (L, #eq):", dict(sorted(Counter((x[4], x[5]) for x in h).items())))
        for x in sorted(h, key=lambda x: -x[5])[:30]: print("  HIT", x)
        rng = random.Random(3); nn = []
        for _ in range(5):
            s = list(K4); rng.shuffle(s); nn.append(len(search("".join(s), WL)))
        print("null (5 shuffles): hits", nn)
        json.dump(dict(hits=h, null=nn), open("keyword_drift_quag_results.json", "w"))
