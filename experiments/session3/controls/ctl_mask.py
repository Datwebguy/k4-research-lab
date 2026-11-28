"""Positive controls for session1 mask_a.py, mask_a2.py, mask_b.py, mask_b2.py, mask_d.py.
Models (read from code):
 mask_a : crib letter j of crib s sits at ciphertext pos s+j+S (S1 for crib1, S2 crib2, -6..6); same alphabet A both sides
          (AZ + 18 keyed), vig/beau/var, key index = CIPHERTEXT pos, period L 1..20; reports conflict-free L<=13.
 mask_a2: same but key index = pos - S (nominal plaintext position, i.e. nulls inserted AFTER encryption).
 mask_b : key[i] = a[i%p] + b[i%q], 2<=p<q<=19, p+q<=24, same 19 alphabets, shift 0.
 mask_b2: solver for the (11,13) alphabet-7 (SHADOW) vig/var systems; prints the decrypt.
 mask_d : c-index in CA = f(p-index in PA, KK.index(T[off+i+(sh if i>50)])) for 18 K1-K3 texts, PA,CA,KK in {AZ,KA}."""
import random, json, ast, re
import plant as P
EXTRA = ["KRYPTOS","PALIMPSEST","ABSCISSA","BERLIN","CLOCK","SANBORN","SHADOW","LUCID","EGYPT","ENIGMA","COMPASS","LODESTONE","WELTZEITUHR","SCHEIDT","LANGLEY","CIA","MASKING","MASK"]
ALPH = [P.AZ] + [P.keyed(w) for w in EXTRA]
FILES = ["mask_a.py", "mask_a2.py", "mask_b.py", "mask_b2.py", "mask_d.py", "kdata.py", "score.py", "words.txt"]
res = []
def log(rec):
    print(json.dumps({k: v for k, v in rec.items() if k not in ("plaintext", "ciphertext")}), flush=True); res.append(rec)

def shift_text(rng, Y, S1, S2):
    """insert (S>0) random nulls or delete (S<0) letters just before each crib so crib1 starts at 21+S1, crib2 at 63+S2"""
    nul = lambda n: "".join(rng.choice(P.AZ) for _ in range(n))
    pre = Y[:21] + nul(S1) if S1 >= 0 else Y[:21 + S1]
    mid = Y[34:63]; d = S2 - S1
    mid = mid + nul(d) if d >= 0 else mid[:len(mid) + d]
    out = pre + Y[21:34] + mid + Y[63:74] + Y[74:]
    out = (out + nul(97))[:97]
    assert out[21 + S1:34 + S1] == Y[21:34] and out[63 + S2:74 + S2] == Y[63:74]
    return out

rng = random.Random(4242)
for prog in ("mask_a.py", "mask_a2.py"):
    for n, (S1, S2, L, ai, mode) in enumerate(((-6, 6, 13, 0, "vig"), (6, -6, 13, 18, "beau"), (3, -2, 7, 1, "var"), (0, 0, 20, 5, "vig"))):
        A = ALPH[ai]; key = [rng.randrange(26) for _ in range(L)]; Pt = P.plain97(rng)
        if prog == "mask_a.py":   # nulls in plaintext, then encrypt by (cipher) position
            Q = shift_text(rng, Pt, S1, S2); C = "".join(P.enc_letter(mode, A, Q[i], key[i % L]) for i in range(97))
        else:                     # encrypt by nominal position, then insert/delete nulls
            Y = "".join(P.enc_letter(mode, A, Pt[i], key[i % L]) for i in range(97)); C = shift_text(rng, Y, S1, S2)
        name = f"{prog[:-3]}_{n+1}"; d = P.make_run(name, C, FILES)
        out = P.sh(f"python {prog}", d); open(d + "/stdout.txt", "w").write(out)
        tup = (L, ai, mode, S1, S2)
        printed = [ast.literal_eval(l) for l in out.splitlines() if l.startswith("(")]
        hdr = [l for l in out.splitlines() if l.startswith("tested")][0]
        exp_report = L <= 13
        ok = (tup in printed) if exp_report else True
        log(dict(search=prog, run=name, planted=tup, PASS=ok, detail=f"{hdr}; planted in printed list: {tup in printed}" +
                 ("" if exp_report else " (L=20 > report cut 13: by design not reported; control checks only no crash)"), plaintext=Pt, ciphertext=C))

# mask_b
for n, (p, q, ai, mode) in enumerate(((11, 13, 7, "vig"), (5, 19, 12, "beau"), (2, 3, 0, "var"), (9, 15, 18, "vig"))):
    A = ALPH[ai]; a = [rng.randrange(26) for _ in range(p)]; b = [rng.randrange(26) for _ in range(q)]; Pt = P.plain97(rng)
    C = "".join(P.enc_letter(mode, A, Pt[i], (a[i % p] + b[i % q]) % 26) for i in range(97))
    name = f"mask_b_{n+1}"; d = P.make_run(name, C, FILES); out = P.sh("python mask_b.py", d); open(d + "/stdout.txt", "w").write(out)
    printed = [ast.literal_eval(l) for l in out.splitlines() if l.startswith("(")]
    ok = any(t[:5] == (p + q, p, q, ai, mode) for t in printed)
    log(dict(search="mask_b.py", run=name, planted=(p, q, ai, mode), PASS=ok, detail=[l for l in out.splitlines() if "consistent" in l][0] + f"; planted printed: {ok}", plaintext=Pt, ciphertext=C))

# mask_b2 (fixed to alphabet 7 = SHADOW, (11,13), vig/var)
for n, mode in enumerate(("vig", "var", "vig")):
    A = ALPH[7]; a = [rng.randrange(26) for _ in range(11)]; b = [rng.randrange(26) for _ in range(13)]; Pt = P.plain97(rng)
    C = "".join(P.enc_letter(mode, A, Pt[i], (a[i % 11] + b[i % 13]) % 26) for i in range(97))
    name = f"mask_b2_{n+1}"; d = P.make_run(name, C, FILES); out = P.sh("python mask_b2.py", d); open(d + "/stdout.txt", "w").write(out)
    best = ast.literal_eval(out.strip().splitlines()[-1])
    top = [t for t in best if t[2] == mode]
    ok = bool(top) and all(x == '?' or x == y for x, y in zip(top[0][3], Pt)) and top[0][0] < 97
    log(dict(search="mask_b2.py", run=name, mode=mode, PASS=ok, detail=f"best (miss={best[0][0]}, mode={best[0][2]}) decrypt agrees with planted: {ok}; known={97-top[0][0] if top else 0}/97", plaintext=Pt, ciphertext=C))

# mask_d
import importlib.util, sys
sys.path.insert(0, P.S1); import kdata
TX = {"K1C": kdata.K1C, "K2C": kdata.K2C, "K3C": kdata.K3C, "K1P": kdata.K1P, "K2P": kdata.K2P, "K3P": kdata.K3P,
      "K123C": kdata.K1C + kdata.K2C + kdata.K3C, "K123P": kdata.K1P + kdata.K2P + kdata.K3P,
      "KALL": kdata.K1C + kdata.K1P + kdata.K2C + kdata.K2P + kdata.K3C + kdata.K3P}
for k in list(TX): TX[k + "_r"] = TX[k][::-1]
KA = P.keyed("KRYPTOS")
nm = {P.AZ: "AZ", KA: "KA"}
for n, (tn, PA, CA, KK, mode, sh, off) in enumerate((("K3P", KA, P.AZ, KA, "beau", 4, 100), ("K123C_r", P.AZ, KA, P.AZ, "vig", -6, -21),
                                                      ("KALL", KA, KA, KA, "var", 6, len(TX["KALL"]) - 80), ("K1P", P.AZ, P.AZ, P.AZ, "var", 0, 0))):
    T = TX[tn]; Pt = P.plain97(rng); C = []
    for i in range(97):
        t = off + i + (sh if i > 50 else 0)
        k = KK.index(T[t]) if 0 <= t < len(T) else rng.randrange(26)
        C.append(P.enc2(mode, PA, CA, Pt[i], k))
    C = "".join(C); name = f"mask_d_{n+1}"; d = P.make_run(name, C, FILES); out = P.sh("python mask_d.py", d); open(d + "/stdout.txt", "w").write(out)
    best = ast.literal_eval(out.strip().splitlines()[-1])
    want = (24, tn, nm[PA], nm[CA], nm[KK], mode, sh, off)
    ok = want in best
    log(dict(search="mask_d.py", run=name, planted=want, PASS=ok, detail=f"planted 24/24 in printed top15: {ok}; top={best[:2]}", plaintext=Pt, ciphertext=C))
json.dump(res, open("logs/ctl_mask.json", "w"), indent=1)
