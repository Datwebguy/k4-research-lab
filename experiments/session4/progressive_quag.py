"""Session 4: progressive (polynomial-in-position) key over ONE arbitrary mixed alphabet -- the family that produces the
crib parity pattern (reports/CRIB_STRUCTURE.md section 2) exactly.
Models (0-based i, letters as indices; f(i) = a*i + b*i^2 mod 26, constant term absorbed into the free alphabet):
  PQ1-vig : X[c_i] = Y[p_i] + f(i)     X known (AZ or KA), Y ARBITRARY permutation    (Quagmire-I-like)
  PQ1-beau: X[c_i] = f(i) - Y[p_i]
  PQ2-vig : X[c_i] = Y[p_i] + f(i)     Y known (AZ or KA), X ARBITRARY                (Quagmire-II-like)
  PQ2-beau: X[c_i] = f(i) - Y[p_i]
Exact consistency (no scoring): for PQ1 the value v_i = +-(X[c_i] - f(i)) must give Y[p] a single value per plaintext
letter and distinct values for distinct letters; for PQ2, u_i = Y[p_i] +- f(i) must give X[c] a single value per cipher
letter and distinct values for distinct cipher letters.  Predicted parity pattern holds for X=AZ, a odd (PQ1).
Positive control: plant with random a, b, alphabet; the search must report it.  Null: shuffled ciphertexts."""
import sys, random, json
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
CR = [(21 + i, ch) for i, ch in enumerate("EASTNORTHEAST")] + [(63 + i, ch) for i, ch in enumerate("BERLINCLOCK")]

def consistent(pairs):
    """pairs (letter, value): letter->value function must be injective."""
    f = {}; g = {}
    for l, v in pairs:
        if f.setdefault(l, v) != v or g.setdefault(v, l) != l: return False
    return True

def search(C, quad=True):
    hits = []
    for model in ("PQ1", "PQ2"):
        for kn, A in (("AZ", AZ), ("KA", KA)):
            for sign in ("vig", "beau"):
                for a in range(26):
                    for b in (range(26) if quad else (0,)):
                        pr = []
                        for i, p in CR:
                            f = (a * i + b * i * i) % 26
                            if model == "PQ1":
                                x = A.index(C[i]); v = (x - f) % 26 if sign == "vig" else (f - x) % 26
                                pr.append((p, v))
                            else:
                                y = A.index(p); u = (y + f) % 26 if sign == "vig" else (f - y) % 26
                                pr.append((C[i], u))
                        if consistent(pr): hits.append((model, kn, sign, a, b))
    return hits

if __name__ == "__main__":
    if sys.argv[1] == "control":
        rng = random.Random(2); ok = True
        for t in range(8):
            model = rng.choice(("PQ1", "PQ2")); kn = rng.choice(("AZ", "KA")); A = AZ if kn == "AZ" else KA
            sign = rng.choice(("vig", "beau")); a = rng.randrange(26); b = rng.randrange(26)
            S = list(range(26)); rng.shuffle(S)
            Pt = [rng.choice(AZ) for _ in range(97)]
            for i, p in CR: Pt[i] = p
            C = []
            for i in range(97):
                f = (a * i + b * i * i) % 26
                if model == "PQ1":
                    y = S[AZ.index(Pt[i])]; x = (y + f) % 26 if sign == "vig" else (f - y) % 26; C.append(A[x])
                else:
                    y = A.index(Pt[i]); u = (y + f) % 26 if sign == "vig" else (f - y) % 26; C.append(AZ[S.index(u)])
            h = search("".join(C)); hit = (model, kn, sign, a, b) in h
            print(json.dumps(dict(model=model, kn=kn, sign=sign, a=a, b=b, PASS=hit, nhits=len(h)))); ok &= hit
        print("ALL PASS" if ok else "CONTROL FAILURE")
    else:
        h = search(K4); print("configs", 2 * 2 * 2 * 26 * 26, "consistent:", len(h)); print(h)
        rng = random.Random(9); n = []
        for _ in range(200):
            s = list(K4); rng.shuffle(s); n.append(len(search("".join(s))))
        print("null (200 shuffles): mean consistent", sum(n) / len(n), "P(>=1)", sum(x > 0 for x in n) / len(n))
