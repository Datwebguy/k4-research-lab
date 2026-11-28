"""Session 4, lead L3: the KRYPTOS tableau text itself as a running key (not covered by session1/mask_d.py, which used
K1-K3 plain/cipher texts only).
Tableau (reports/SOURCE_REGISTER.md section 3): line 1 and 28 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZABCD'; lines 2-27 = label L
(A..Z) + 30 letters KA[(k+j) mod 26], j=0..29; row N (line 15) has a 31st letter 'L'.
Model: c_i = E(p_i, k_i) with k_i = KK.index(T[off + i]) for a reading T of the tableau, alphabets (plain, cipher, key)
in {AZ, KA}^3, modes vig/beau/var, every offset that covers all 24 crib positions.  Exact: report configurations with
>= 10 of 24 crib keystream matches (24/24 = full fit).  Positive control: plant a K4-like ciphertext with one config."""
import sys, itertools, random, json
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
CR = [(21 + i, ch) for i, ch in enumerate("EASTNORTHEAST")] + [(63 + i, ch) for i, ch in enumerate("BERLINCLOCK")]

def tableau_lines(with_labels=True):
    hdr = "ABCDEFGHIJKLMNOPQRSTUVWXYZABCD"; L = [hdr]
    for k, lab in enumerate(AZ):
        body = "".join(KA[(k + j) % 26] for j in range(30)) + ("L" if lab == "N" else "")
        L.append((lab if with_labels else "") + body)
    L.append(hdr); return L

def readings():
    R = {}
    for lab in (True, False):
        Ls = tableau_lines(lab); tag = "lab" if lab else "nolab"
        R[f"rows_{tag}"] = "".join(Ls)
        R[f"mirror_{tag}"] = "".join(l[::-1] for l in Ls)            # read from the back of the plate
        w = max(len(l) for l in Ls)
        R[f"cols_{tag}"] = "".join(l[c] for c in range(w) for l in Ls if c < len(l))
        R[f"colsup_{tag}"] = "".join(l[c] for c in range(w) for l in Ls[::-1] if c < len(l))
    R["rowN"] = tableau_lines(False)[14]
    for k in list(R): R[k + "_rev"] = R[k][::-1]
    return R

def ks(mode, c, q): return {"vig": c - q, "beau": c + q, "var": q - c}[mode] % 26

def search(C, thresh=10):
    out = []; tot = 0
    for name, T in readings().items():
        for PA, CA, KK in itertools.product((AZ, KA), repeat=3):
            for mode in ("vig", "beau", "var"):
                kd = [ks(mode, CA.index(C[pos]), PA.index(ch)) for pos, ch in CR]
                for off in range(-21, len(T) - 73):
                    m = sum(1 for j, (pos, ch) in enumerate(CR) if 0 <= off + pos < len(T) and KK.index(T[off + pos]) == kd[j])
                    tot += 1
                    if m >= thresh: out.append((m, name, PA[:2], CA[:2], KK[:2], mode, off))
    return tot, sorted(out, reverse=True)

def enc(mode, PA, CA, p, k):
    x = PA.index(p); return CA[{"vig": x + k, "beau": k - x, "var": x - k}[mode] % 26]

if __name__ == "__main__":
    if sys.argv[1] == "control":
        rng = random.Random(3); R = readings(); allok = True
        for t in range(4):
            name = rng.choice(list(R)); PA, CA, KK = (rng.choice((AZ, KA)) for _ in range(3)); mode = rng.choice(("vig", "beau", "var"))
            T = R[name]; off = rng.randrange(0, len(T) - 97)
            Pt = [rng.choice(AZ) for _ in range(97)]
            for pos, ch in CR: Pt[pos] = ch
            C = "".join(enc(mode, PA, CA, Pt[i], KK.index(T[off + i])) for i in range(97))
            tot, h = search(C, 24); ok = any(x[1:] == (24, name, PA[:2], CA[:2], KK[:2], mode, off)[1:] for x in h)
            print(json.dumps(dict(name=name, mode=mode, off=off, PASS=ok, nfull=len(h)))); allok &= ok
        print("ALL PASS" if allok else "CONTROL FAILURE")
    else:
        tot, h = search(K4, 8)
        from collections import Counter
        print("tested", tot, "configs; full 24/24 fits:", sum(1 for x in h if x[0] == 24))
        print("distribution of best matches >=8:", dict(Counter(x[0] for x in h)))
        print("top:", h[:8])
        # null: same search on 20 shuffles of K4 -> distribution of the maximum
        rng = random.Random(5); mx = []
        for _ in range(20):
            s = list(K4); rng.shuffle(s); r = search("".join(s), 8)[1]; mx.append(r[0][0] if r else 7)
        print("null max over shuffles:", sorted(mx))
