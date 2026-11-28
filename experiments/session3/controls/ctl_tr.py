"""Positive controls for session1/tr (common.h test(), col.c, routes.c, routes_inv.c).
Model (read from code): src[p] = ciphertext index holding (substituted) plaintext letter p.
 test(): (i) MONOHIT if an injective mono substitution fits the 24 cribs; (ii) PERHIT for periodic key L<=12,
 8 keyed alphabets (0 AZ,1 KRYPTOS,2 PALIMPSEST,3 ABSCISSA,4 BERLIN,5 CLOCK,6 EGYPT,7 SHADOW), mode 0 vig 1 beau 2 var,
 key index p (model 0) or src[p] (model 1).
 col.c: single columnar (rows of width w, columns read in perm order; dir 1 = inverse), widths 2..argv1;
 double: src=s1[s2[p]] ("dbl") or s2[s1[p]] ("dblB"), widths <= argv2, ia/ib = lexicographic rank of perms.
 routes*.c: write P along route rb of grid B, read B row-major -> t; write t row-major into grid A, read A along route ra -> C
 (pads X beyond 97 must fall in ciphertext tail); routes_inv also tests the inverse permutation (Np=97)."""
import random, json, re, itertools
from concurrent.futures import ThreadPoolExecutor
import plant as P
ALPHW = ["", "KRYPTOS", "PALIMPSEST", "ABSCISSA", "BERLIN", "CLOCK", "EGYPT", "SHADOW"]
MODES = ["vig", "beau", "var"]
TRF = ["tr/common.h", "tr/col.c", "tr/routes.c", "tr/routes_inv.c"]

def lex_rank(perm):
    r = 0; pool = sorted(perm); n = len(perm)
    import math
    for i, x in enumerate(perm):
        k = pool.index(x); r += k * math.factorial(n - 1 - i); pool.pop(k)
    return r

def substitute(rng, Pt, src, sub):
    C = [None] * 97
    if sub[0] == "mono":
        perm = list(P.AZ); rng.shuffle(perm); m = dict(zip(P.AZ, perm))
        for p in range(97): C[src[p]] = m[Pt[p]]
    else:
        _, a, mode, model, L = sub; A = P.keyed(ALPHW[a]); key = [rng.randrange(26) for _ in range(L)]
        for p in range(97): C[src[p]] = P.enc_letter(MODES[mode], A, Pt[p], key[(src[p] if model else p) % L])
    return "".join(C)

# ---- independent route construction (from the verbal description)
def base_route(b, W, H):
    if b == 0: return [(r, c) for r in range(H) for c in range(W)]                      # rows
    if b == 1: return [(r, c if r % 2 == 0 else W - 1 - c) for r in range(H) for c in range(W)]  # boustrophedon rows
    if b == 2: return [(r, c) for c in range(W) for r in range(H)]                      # columns
    if b == 3: return [(r if c % 2 == 0 else H - 1 - r, c) for c in range(W) for r in range(H)]
    if b in (4, 5):   # spiral from top-left: 4 = right first (clockwise), 5 = down first (counter-clockwise)
        top, bot, left, right = 0, H - 1, 0, W - 1; out = []
        while top <= bot and left <= right:
            if b == 4:
                out += [(top, c) for c in range(left, right + 1)]
                out += [(r, right) for r in range(top + 1, bot + 1)]
                if top < bot: out += [(bot, c) for c in range(right - 1, left - 1, -1)]
                if left < right: out += [(r, left) for r in range(bot - 1, top, -1)]
            else:
                out += [(r, left) for r in range(top, bot + 1)]
                out += [(bot, c) for c in range(left + 1, right + 1)]
                if left < right: out += [(r, right) for r in range(bot - 1, top - 1, -1)]
                if top < bot: out += [(top, c) for c in range(right - 1, left, -1)]
            top += 1; bot -= 1; left += 1; right -= 1
        return out
    if b == 6: return [(r, s - r) for s in range(W + H - 1) for r in range(H) if 0 <= s - r < W]
    if b == 7:
        out = []
        for s in range(W + H - 1):
            rs = range(H) if s % 2 else range(H - 1, -1, -1)
            out += [(r, s - r) for r in rs if 0 <= s - r < W]
        return out

def route(W, H, Np, rid):
    b, f, rv = rid // 8, (rid // 2) % 4, rid % 2
    seq = []
    for r, c in base_route(b, W, H):
        if f & 1: r = H - 1 - r
        if f & 2: c = W - 1 - c
        if r * W + c < Np: seq.append(r * W + c)
    if rv: seq = seq[::-1]
    assert sorted(seq) == list(range(Np)), (W, H, Np, rid)
    return seq

def route_src(Wa, Wb, Np, ra, rb):
    Ha, Hb = -(-Np // Wa), -(-Np // Wb)
    seqA, seqB = route(Wa, Ha, Np, ra), route(Wb, Hb, Np, rb)
    posA = {cell: i for i, cell in enumerate(seqA)}
    src = [posA[seqB[p]] for p in range(Np)]      # plaintext p -> cell seqB[p] = t index -> cipher index
    return src, Ha, Hb

def run(job):
    name, prog, args, src, sub, want, seed = job
    rng = random.Random(seed); Pt = P.plain97(rng)
    C = substitute(rng, Pt, src, sub)
    d = P.make_run(name, C, TRF)
    exe = prog.split("/")[1].replace(".c", "")
    out = P.sh(f"cd tr && gcc -O2 -o {exe} {exe}.c && ./{exe} {args}", d, timeout=7200)
    open(d + "/stdout.txt", "w").write(out)
    ok = False; det = "planted tag not reported"
    for line in out.splitlines():
        if sub[0] == "mono" and line.startswith("MONOHIT " + want + " "):
            # col.c prints no permutation id, so several hits can share a tag; PASS if ANY of them agrees (fix, session 4)
            dec = line.split()[-1]
            agree = all(x == '?' or x.upper() == y for x, y in zip(dec, Pt))
            det = f"{line[:60]}... decrypt agrees={agree}, known={sum(x!='?' for x in dec)}/97"
            if agree: ok = True; break
        if sub[0] == "per" and line.startswith("PERHIT " + want + " "):
            _, a, mode, model, L = sub
            m = re.search(r"alph=(\d+) mode=(\d) model=(\d) L=(\d+)", line)
            if m and (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (a, mode, model) and L % int(m.group(4)) == 0:
                ok = True; det = line; break
    done = [l for l in out.splitlines() if l.startswith("DONE") or "done" in l][-1:]
    rec = dict(search=prog, run=name, args=args, sub=list(sub), want=want, PASS=ok, detail=det, last=done,
               nmono=out.count("MONOHIT"), nper=out.count("PERHIT"), plaintext=Pt, ciphertext=C)
    print(json.dumps({k: v for k, v in rec.items() if k not in ("plaintext", "ciphertext")}), flush=True)
    return rec

if __name__ == "__main__":
    rng = random.Random(99); jobs = []
    def perm(w): o = list(range(w)); rng.shuffle(o); return o
    # col.c single
    o = perm(10); jobs.append(("col_1", "tr/col.c", "10 0", P.inverse(P.columnar(10, o)), ("mono",), "col w=10 dir=1", 1))
    o = perm(10); jobs.append(("col_2", "tr/col.c", "10 0", P.columnar(10, o), ("per", 7, 1, 1, 12), "col w=10 dir=0", 2))
    o = perm(3); jobs.append(("col_3", "tr/col.c", "10 0", P.columnar(3, o), ("per", 0, 0, 0, 4), "col w=3 dir=0", 3))
    # col.c double (edge widths)
    a, b = perm(7), perm(7)
    s1, s2 = P.inverse(P.columnar(7, a)), P.columnar(7, b)
    jobs.append(("col_4", "tr/col.c", "1 7", [s1[s2[p]] for p in range(97)], ("mono",), f"dbl w1=7 w2=7 ia={lex_rank(a)} ib={lex_rank(b)} d=10", 4))
    a, b = perm(6), perm(7)
    s1, s2 = P.columnar(6, a), P.inverse(P.columnar(7, b))
    jobs.append(("col_5", "tr/col.c", "1 7", [s2[s1[p]] for p in range(97)], ("per", 1, 2, 1, 9), f"dblB w1=6 w2=7 ia={lex_rank(a)} ib={lex_rank(b)} d=01", 5))
    # routes.c
    src, Ha, Hb = route_src(8, 8, 97, 16, 0)
    jobs.append(("routes_1", "tr/routes.c", "", src, ("mono",), f"A8x{Ha}/97 ra=16 B8x{Hb} rb=0", 6))
    src, Ha, Hb = route_src(12, 7, 97, 39, 10)
    jobs.append(("routes_2", "tr/routes.c", "", src, ("per", 1, 0, 0, 12), f"A12x{Ha}/97 ra=39 B7x{Hb} rb=10", 7))
    # padded grid Np=104 (8x13 and 13x8): find nontrivial route pair whose pads land in the ciphertext tail
    found = None
    for ra in range(64):
        for rb in range(64):
            if ra // 8 in (0,) or rb // 8 in (0,): continue
            s, Ha, Hb = route_src(13, 8, 104, ra, rb)
            if all(s[p] < 97 for p in range(97)): found = (ra, rb, s, Ha, Hb); break
        if found: break
    ra, rb, s, Ha, Hb = found
    jobs.append(("routes_3", "tr/routes.c", "", s[:97], ("mono",), f"A13x{Ha}/104 ra={ra} B8x{Hb} rb={rb}", 8))
    # routes_inv.c
    src, Ha, Hb = route_src(24, 5, 97, 6 * 8 + 1 * 2 + 0, 3 * 8 + 2 * 2 + 1)
    jobs.append(("routes_inv_1", "tr/routes_inv.c", "", P.inverse(src), ("per", 6, 1, 1, 7), f"A24x{Ha}/97 ra=50 B5x{Hb} rb=29 INV", 9))
    src, Ha, Hb = route_src(9, 11, 97, 7 * 8 + 3 * 2 + 1, 5 * 8)
    jobs.append(("routes_inv_2", "tr/routes_inv.c", "", src, ("mono",), f"A9x{Ha}/97 ra=63 B11x{Hb} rb=40", 10))
    import sys
    if len(sys.argv) > 1: jobs = [j for j in jobs if j[0] in sys.argv[1].split(",")]   # optional subset
    with ThreadPoolExecutor(2) as ex: res = list(ex.map(run, jobs))
    json.dump(res, open("logs/ctl_tr.json", "w"), indent=1)
    print("ALL PASS" if all(r["PASS"] for r in res) else "SOME FAIL")
