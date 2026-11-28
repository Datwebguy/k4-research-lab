"""Session 4, lead L1/L2 (reports/SOURCE_REGISTER.md section 6): K4 = OBKR + three carved lines of 31 letters.

Model.  Plaintext P (97 letters, cribs at 0-based 21-33 and 63-73).  A transposition pi maps plaintext position i to the
ciphertext position pi(i) holding its (substituted) letter: C[pi(i)] = E_{key(idx)}(P[i]).
  idx = i       ("sub-then-transpose": substitution indexed by plaintext position)
  idx = pi(i)   ("transpose-then-sub": substitution indexed by ciphertext position)
OBKR handling:  'fix'  - positions 0-3 untouched, pi permutes the 93-letter body 4..96 only;
                'drop' - OBKR is a null/indicator; plaintext is the 93-letter body, crib positions shifted by -4.
Permutations pi: built from the 3x31 and 31x3 grids (write row-major, read by one of 16 routes) as single
routes, pairwise compositions (K3 used two grid rotations), and inverses.
Substitution tests (exact, no scoring):
  ARB(P)  periodic with an ARBITRARY alphabet per residue class: consistent iff no two crib positions with equal
          idx mod P have (same p, different c) or (different p, same c).
  TAB(P)  periodic key over a KNOWN tableau: vig/beau/var x {AZ/AZ, KA/KA, AZ-plain/KA-cipher, KA-plain/AZ-cipher}.
Null: the same tests on uniformly random permutations of the body.  Positive control: planted plaintext + random
grid route + random known-tableau periodic key; the search must report it.
Usage: python layout_grid.py control | real"""
import sys, json, random, itertools
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
CRIB = {}
for s, w in ((21, "EASTNORTHEAST"), (63, "BERLINCLOCK")):
    for j, ch in enumerate(w): CRIB[s + j] = ch
TABS = [(m, pa, ca) for m in ("vig", "beau", "var") for pa, ca in ((AZ, AZ), (KA, KA), (AZ, KA), (KA, AZ))]

def routes(W, H):
    """16 routes over a full W x H grid: rows / columns, each with row flip, column flip, and reversal (dedup)."""
    out = []
    for base in ("rows", "cols", "brows", "bcols"):
        for fr in (0, 1):
            for fc in (0, 1):
                seq = []
                if base in ("rows", "brows"):
                    for r in range(H):
                        cs = range(W) if not (base == "brows" and r % 2) else range(W - 1, -1, -1)
                        seq += [(r, c) for c in cs]
                else:
                    for c in range(W):
                        rs = range(H) if not (base == "bcols" and c % 2) else range(H - 1, -1, -1)
                        seq += [(r, c) for r in rs]
                seq = [((H - 1 - r) if fr else r) * W + ((W - 1 - c) if fc else c) for r, c in seq]
                out.append(seq)
    uniq = []
    for s in out:
        if s not in uniq: uniq.append(s)
    return uniq

def base_perms(n=93):
    """single routes: write row-major in grid W x H, read along route -> perm 'read order' r; as a map
    plaintext-body-position -> cipher-body-position we take both r and its inverse."""
    P = {}
    for W, H in ((31, 3), (3, 31)):
        for k, seq in enumerate(routes(W, H)):
            inv = [0] * n
            for j, cell in enumerate(seq): inv[cell] = j
            P[f"{W}x{H}r{k}"] = seq; P[f"{W}x{H}r{k}i"] = inv
    return P

def compose(a, b): return [b[a[i]] for i in range(len(a))]

def all_perms():
    B = base_perms(); names = list(B); out = {}
    for n in names: out[n] = B[n]
    for n1, n2 in itertools.product(names, names):
        out[n1 + "*" + n2] = compose(B[n1], B[n2])
    # dedupe by value
    seen = {}; res = {}
    for k, v in out.items():
        t = tuple(v)
        if t not in seen: seen[t] = k; res[k] = v
    return res

def frames(body_perm, mode):
    """return (pairs, key-index function) for the 24 cribs: list of (idx_plain, idx_cipher, p, c)"""
    out = []
    for i, p in CRIB.items():
        if mode == "fix":
            ci = 4 + body_perm[i - 4]; pi_ = i
        else:  # drop: plaintext = body; crib positions -4; cipher index in 97-frame = 4 + perm
            ci = 4 + body_perm[i - 4]; pi_ = i - 4
        out.append((pi_, ci, p))
    return out

def tests(C, body_perm, mode, maxP=26):
    """returns dict of passing tests: ('ARB', idxmodel, P) and ('TAB', idxmodel, tab, P)"""
    fr = frames(body_perm, mode); res = []
    for im in ("plain", "cipher"):
        rows = [((pi_ if im == "plain" else (ci if mode == "fix" else ci - 4)), p, C[ci]) for pi_, ci, p in fr]
        for P in range(2, maxP + 1):
            ok = True; fwd = {}; bwd = {}
            for idx, p, c in rows:
                r = idx % P
                if fwd.setdefault((r, p), c) != c or bwd.setdefault((r, c), p) != p: ok = False; break
            if not ok: continue
            res.append(("ARB", im, P))
            for t, (m, pa, ca) in enumerate(TABS):
                kv = {}; good = True
                for idx, p, c in rows:
                    x, y = pa.index(p), ca.index(c)
                    k = {"vig": y - x, "beau": y + x, "var": x - y}[m] % 26
                    if kv.setdefault(idx % P, k) != k: good = False; break
                if good: res.append(("TAB", im, t, P))
    return res

def encrypt(Pt, body_perm, mode, im, tab, key):
    m, pa, ca = TABS[tab]; C = [None] * 97
    if mode == "fix":
        for i in range(4): C[i] = Pt[i]  # OBKR region: leave as plaintext letters (irrelevant to cribs)
        for i in range(4, 97):
            ci = 4 + body_perm[i - 4]; idx = i if im == "plain" else ci
            x = pa.index(Pt[i]); k = key[idx % len(key)]
            C[ci] = ca[{"vig": x + k, "beau": k - x, "var": x - k}[m] % 26]
    return "".join(C)

if __name__ == "__main__":
    perms = all_perms(); print("distinct permutations:", len(perms), flush=True)
    if sys.argv[1] == "control":
        rng = random.Random(4); names = list(perms); ok_all = True
        text = ("THEREMAINSOFTHEOLDWALLSTOODINSHADOWNEARTHEWATERANDNOONEWHOPASSEDBYCOULDSEETHEMARKSLEFTONTHESTONEBY"
                "THEMENWHOCAMEBEFORE")
        for trial in range(6):
            nm = rng.choice(names); im = rng.choice(["plain", "cipher"]); tab = rng.randrange(12); L = rng.randrange(3, 14)
            key = [rng.randrange(26) for _ in range(L)]
            Pt = list(text[:97]);
            for i, ch in CRIB.items(): Pt[i] = ch
            C = encrypt(Pt, perms[nm], "fix", im, tab, key)
            hits = tests(C, perms[nm], "fix")
            found = any(h[0] == "TAB" and h[1] == im and h[2] == tab and h[3] % L == 0 for h in hits) and \
                    any(h[0] == "TAB" and h[1] == im and h[2] == tab and h[3] == L for h in hits)
            print(json.dumps(dict(trial=trial, perm=nm, im=im, tab=tab, L=L, PASS=found)), flush=True); ok_all &= found
        print("ALL PASS" if ok_all else "CONTROL FAILURE")
    else:
        rng = random.Random(11); summary = {}
        for mode in ("fix", "drop"):
            arb = {}; tab = []
            for nm, bp in perms.items():
                for h in tests(K4, bp, mode):
                    if h[0] == "ARB": arb[(h[1], h[2])] = arb.get((h[1], h[2]), 0) + 1
                    else: tab.append((nm, h))
            # null: random permutations of the body, same count
            narb = {}; ntab = 0; NN = len(perms)
            for _ in range(NN):
                bp = list(range(93)); rng.shuffle(bp)
                for h in tests(K4, bp, mode):
                    if h[0] == "ARB": narb[(h[1], h[2])] = narb.get((h[1], h[2]), 0) + 1
                    else: ntab += 1
            print(f"== mode {mode}: {len(perms)} layout permutations vs {NN} random permutations")
            print(" ARB (arbitrary alphabet, periodic) passes per (index model, period): layout / random")
            for im in ("plain", "cipher"):
                print("  ", im, " ".join(f"{P}:{arb.get((im,P),0)}/{narb.get((im,P),0)}" for P in range(2, 27)))
            print(" TAB (known tableau periodic) passes, layout:", len(tab), " random:", ntab)
            for nm, h in tab: print("   TABHIT", mode, nm, h)
            summary[mode] = dict(arb={f"{k[0]}-{k[1]}": v for k, v in arb.items()},
                                 narb={f"{k[0]}-{k[1]}": v for k, v in narb.items()}, tab=[(n, list(h)) for n, h in tab], ntab=ntab)
        json.dump(summary, open("layout_grid_results.json", "w"), indent=0)
