"""Positive controls for session1/t.c (columnar w2-9 all orders) and t2.c (keyword columnar w10-26).
Model (read from code): plaintext p written in rows of width w; ciphertext = columns read in order perm
(dir=0: src=that map; dir=1: src=its inverse). Substitution: same keyed alphabet A both sides,
mode 0 vig (k=c-p), 1 beau (k=c+p), 2 var (k=p-c); key index = p (model 0) or src[p] (model 1), period L<=12.
Cribs 0-based 21.., 63.. ."""
import random, re, sys, json
from concurrent.futures import ThreadPoolExecutor
import plant as P
TW = ["","KRYPTOS","PALIMPSEST","ABSCISSA","BERLIN","CLOCK","SANBORN","SHADOW","LUCID","MEMORY","LANGLEY","EGYPT","COMPASS","ENIGMA","WALL","NORTHEAST","URANIA","WELTZEITUHR","SCHEIDT","CARTER","HOWARDCARTER","TUTANKHAMUN","DESPARATLY","IQLUSION","UNDERGRUUND","VIRTUALLY","INVISIBLE"]
MODES = ["vig", "beau", "var"]

def build(rng, w, order, dirn, model, aw, mode, L):
    Pt = P.plain97(rng); A = P.keyed(aw); key = [rng.randrange(26) for _ in range(L)]
    src = P.columnar(w, order)
    if dirn == 1: src = P.inverse(src)
    C = [None] * 97
    for p in range(97):
        k = key[(src[p] if model else p) % L]
        C[src[p]] = P.enc_letter(MODES[mode], A, Pt[p], k)
    return Pt, "".join(C), key

def judge(out, Pt, w, order, dirn, model, aw, mode, L):
    perm = "".join(map(str, order))
    hits = [l for l in out.splitlines() if l.startswith("HIT ")]
    want = f"HIT w={w} dir={dirn} alph={aw} mode={mode} model={model} L="
    ok = False; detail = "no matching HIT"
    for h in hits:
        m = re.match(r"HIT w=(\d+) dir=(\d) alph=(\S*) mode=(\d) model=(\d) L=(\d+) perm=(\d+) (\S+)", h)
        if not m: continue
        if h.startswith(want) and m.group(7) == perm:
            dec = m.group(8)
            agree = all(d == '?' or d == p for d, p in zip(dec, Pt)); known = sum(d != '?' for d in dec)
            ok = agree and len(dec) == 97
            detail = f"matched HIT L={m.group(6)} (planted {L}); decrypt agrees={agree}, known letters={known}/97"
            break
    tot = re.search(r"total hits (\d+)", out)
    return ok, detail, len(hits), tot.group(1) if tot else None

def run(prog, name, rng, w, order, dirn, model, aw, mode, L, keyword=None):
    Pt, C, key = build(rng, w, order, dirn, model, aw, mode, L)
    d = P.make_run(name, C, [prog])
    exe = prog.replace(".c", "")
    out = P.sh(f"gcc -O2 -o {exe} {prog} && ./{exe} 2>/dev/null", d)
    open(f"{d}/stdout.txt", "w").write(out)
    ok, detail, nh, tot = judge(out, Pt, w, order, dirn, model, aw, mode, L)
    rec = dict(search=prog, run=name, w=w, keyword=keyword, order=order, dir=dirn, model=model, alph=aw,
               mode=MODES[mode], L=L, key=key, plaintext=Pt, ciphertext=C, PASS=ok, detail=detail, n_hit_lines=nh, total_hits=tot)
    print(json.dumps({k: rec[k] for k in ("run","w","keyword","dir","model","alph","mode","L","PASS","detail","total_hits")}), flush=True)
    return rec

if __name__ == "__main__":
    rng = random.Random(20261128)
    jobs = []
    def perm(w): o = list(range(w)); rng.shuffle(o); return o
    # t.c : widths 2-9 all orders
    jobs.append(("t.c", "t_1", w := 9, perm(9), 0, 0, "KRYPTOS", 0, 12, None))
    jobs.append(("t.c", "t_2", 9, perm(9), 1, 1, "INVISIBLE", 1, 11, None))
    jobs.append(("t.c", "t_3", 2, [1, 0], 0, 1, "", 2, 5, None))
    jobs.append(("t.c", "t_4", 6, perm(6), 1, 0, "TUTANKHAMUN", 2, 12, None))
    # t2.c : keyword order, widths 10-26
    def kword(wd): return sorted(range(len(wd)), key=lambda j: (wd[j], j))
    longest = max((x for x in P.WORDS if len(x) <= 26), key=len)
    ten = rng.choice([x for x in P.WORDS if len(x) == 10])
    rep = rng.choice([x for x in P.WORDS if len(x) == 13 and len(set(x)) < 11])
    for name, wd, dirn, model, aw, mode, L in (("t2_1", longest, 1, 1, "SHADOW", 1, 12),
                                              ("t2_2", ten, 0, 0, "", 0, 12),
                                              ("t2_3", "KRYPTOSABCDEFGHIJLMNQUVWXZ", 0, 1, "KRYPTOS", 2, 7),
                                              ("t2_4", rep, 1, 0, "PALIMPSEST", 0, 9)):
        jobs.append(("t2.c", name, len(wd), kword(wd), dirn, model, aw, mode, L, wd))
    rngs = [random.Random(1000 + i) for i in range(len(jobs))]
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda a: run(a[1][0], a[1][1], rngs[a[0]], *a[1][2:]), enumerate(jobs)))
    json.dump(res, open("logs/ctl_t.json", "w"), indent=1)
    print("ALL PASS" if all(r["PASS"] for r in res) else "SOME FAIL")
