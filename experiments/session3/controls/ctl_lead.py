"""Positive controls for session1 q.py (Quagmire I-IV), k4b.py (plain periodic), ak.py (autokey / running key).
Models (read from code):
 q.py  : c = CA[(PA.index(p)+k[i%L])%26], i = 0-based position, L 1..12; Q1 (PA keyed, CA AZ), Q2 (AZ, keyed),
         Q3 (keyed,keyed), Q4 (keyed, KRYPTOS), Q4r (KRYPTOS, keyed); keywords = argv[1] (words.txt) + 8 extras.
 k4b.py: same keyed alphabet both sides, vig/beau/var, k[i%L], L 1..39, prints conflict-free L<=20.
 ak.py : CTAK key[i]=A.index(C[i-L]) L 1..59; PTAK key[i]=A.index(P[i-L]) L 1..12 (checked only where i-L in crib);
         running key key[i]=A.index(s[i+off]) for s in K1K2K3 plaintext, reversed, ciphertext reversed, off -97..len."""
import random, json, re, ast
import plant as P
MODES = ["vig", "beau", "var"]
res = []
def log(rec):
    print(json.dumps({k: v for k, v in rec.items() if k not in ("plaintext", "ciphertext", "out")}), flush=True); res.append(rec)

# ---------------- q.py
def quag(rng, PA, CA, L):
    Pt = P.plain97(rng); key = [rng.randrange(26) for _ in range(L)]
    C = "".join(P.enc2("vig", PA, CA, Pt[i], key[i % L]) for i in range(97))
    return Pt, C, key
rng = random.Random(7)
KA = P.keyed("KRYPTOS")
qcases = []
for typ, L in (("Q1", 12), ("Q2", 5), ("Q3", 9), ("Q4-KRYPTOS", 12), ("Q4r-KRYPTOS", 1), ("Q1", 11)):
    w = rng.choice([x for x in P.WORDS if len(x) >= 3]); a = P.keyed(w)
    PA, CA = {"Q1": (a, P.AZ), "Q2": (P.AZ, a), "Q3": (a, a), "Q4-KRYPTOS": (a, KA), "Q4r-KRYPTOS": (KA, a)}[typ]
    Pt, C, key = quag(rng, PA, CA, L)
    d = P.make_run(f"q_{len(qcases)+1}", C, ["q.py", "words.txt"])
    out = P.sh("python q.py words.txt", d); open(d + "/stdout.txt", "w").write(out)
    found = None
    for line in out.splitlines():
        m = re.match(r"\('(\S+)', '(\S+)'\) (\d+)$", line)
        if m and m.group(1) == typ and m.group(2).upper() == w and L % int(m.group(3)) == 0: found = line
    qcases.append(1)
    log(dict(search="q.py", run=f"q_{len(qcases)}", type=typ, word=w, L=L, key=key, PASS=found is not None, detail=found or "planted not reported",
             tail=out.strip().splitlines()[-1], plaintext=Pt, ciphertext=C))

# ---------------- k4b.py
KW = ["","KRYPTOS","PALIMPSEST","ABSCISSA","BERLIN","CLOCK","SANBORN","SHADOW","LUCID","MEMORY","VIRTUALLY","INVISIBLE","DIGETAL","INTERPRETATION","LANGLEY","CIA","EGYPT","TUTANKHAMUN","COMPASS","LODESTONE","ENIGMA","IQLUSION","UNDERGRUUND","DESPARATLY","SLOWLY","WALL","HOROLOGE","KOMPASS"]
for n, (w, mode, L) in enumerate((("ABSCISSA", "beau", 20), ("KOMPASS", "var", 13), ("", "vig", 1), ("INTERPRETATION", "vig", 17))):
    A = P.keyed(w); Pt = P.plain97(rng); key = [rng.randrange(26) for _ in range(L)]
    C = "".join(P.enc_letter(mode, A, Pt[i], key[i % L]) for i in range(97))
    d = P.make_run(f"k4b_{n+1}", C, ["k4b.py"]); out = P.sh("python k4b.py", d); open(d + "/stdout.txt", "w").write(out)
    lines = out.strip().splitlines(); cf = ast.literal_eval(lines[-1])
    ok = (0, L, w, mode) in cf
    log(dict(search="k4b.py", run=f"k4b_{n+1}", word=w, mode=mode, L=L, PASS=ok, detail=f"conflict-free list (first 20, L<=20) contains planted: {ok}; list={cf[:5]}...", plaintext=Pt, ciphertext=C))

# ---------------- ak.py
K1 = "BETWEENSUBTLESHADINGANDTHEABSENCEOFLIGHTLIESTHENUANCEOFIQLUSION"
import importlib.util
src_ak = open(P.S1 + "/ak.py").read()
K123 = (re.search(r'K1="(\w+)"', src_ak).group(1) + re.search(r'K2="(\w+)"', src_ak).group(1) + re.search(r'K3="(\w+)"', src_ak).group(1))
def ak_case(name, kind, w, mode, L=None, srcname=None, off=None):
    A = P.keyed(w); Pt = P.plain97(rng); C = [None] * 97
    if kind == "CTAK":
        for i in range(97):
            k = rng.randrange(26) if i < L else A.index(C[i - L])
            C[i] = P.enc_letter(mode, A, Pt[i], k)
        want = ("CTAK", w, mode, L)
    elif kind == "PTAK":
        for i in range(97):
            k = rng.randrange(26) if i < L else A.index(Pt[i - L])
            C[i] = P.enc_letter(mode, A, Pt[i], k)
        want = ("PTAK", w, mode, L)
    else:
        if srcname == "Crev":
            crib = set(range(21, 34)) | set(range(63, 74))
            for i in range(97):
                if i not in crib: C[i] = P.enc_letter(mode, A, Pt[i], rng.randrange(26))
            for i in sorted(crib):
                j = 96 - (i + off); assert 0 <= j < 97 and j not in crib
                C[i] = P.enc_letter(mode, A, Pt[i], A.index(C[j]))
        else:
            s = {"K123": K123, "K123rev": K123[::-1]}[srcname]
            for i in range(97):
                t = i + off
                k = A.index(s[t]) if 0 <= t < len(s) else rng.randrange(26)
                C[i] = P.enc_letter(mode, A, Pt[i], k)
        want = ("RUN", srcname, w, mode, off)
    C = "".join(C)
    d = P.make_run(name, C, ["ak.py"]); out = P.sh("python ak.py", d); open(d + "/stdout.txt", "w").write(out)
    hits = ast.literal_eval(out.strip().splitlines()[-1])
    ok = any(h[:len(want)] == want for h in hits)
    log(dict(search="ak.py", run=name, kind=kind, word=w, mode=mode, L=L, src=srcname, off=off, PASS=ok,
             detail=f"planted {want} reported: {ok}; n_hits={len(hits)}", plaintext=Pt, ciphertext=C))
ak_case("ak_1", "CTAK", "KRYPTOS", "vig", L=5)
ak_case("ak_2", "CTAK", "", "beau", L=21)
ak_case("ak_3", "CTAK", "SHADOW", "var", L=22)
ak_case("ak_4", "CTAK", "LANGLEY", "vig", L=40)
ak_case("ak_5", "CTAK", "EGYPT", "beau", L=59)
ak_case("ak_6", "PTAK", "BERLIN", "var", L=12)
ak_case("ak_7", "PTAK", "", "vig", L=1)
ak_case("ak_8", "RUN", "LANGLEY", "beau", srcname="K123", off=-21)
ak_case("ak_9", "RUN", "CLOCK", "var", srcname="K123rev", off=len(K123) - 74)
ak_case("ak_10", "RUN", "PALIMPSEST", "vig", srcname="Crev", off=-20)
json.dump(res, open("logs/ctl_lead.json", "w"), indent=1)
