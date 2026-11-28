"""Section 4: do the crib pairs (p_i, c_i) behave like aligned encryptions or like random letter pairs?
(a) null distribution of min #alphabets (chromatic number of conflict graph) for shuffled ciphertext;
(b) parity invariant decomposed into within-block1 / within-block2 / cross-block constraints;
(c) keyword-alphabet compatibility with the parity classes (QI model: AZ cipher index, key parity = i + const);
(d) whole-text (c_i + i) parity balance."""
import sys, json, random, itertools
sys.path.insert(0, "/home/user/k4-research-lab/experiments/session3/structure")
from common import *

def chrom(ct):
    conf = [(a, b) for a, b in itertools.combinations(POS, 2) if (PT[a] == PT[b]) != (ct[a - 1] == ct[b - 1])]
    adj = {p: set() for p in POS}
    for a, b in conf: adj[a].add(b); adj[b].add(a)
    order = sorted(POS, key=lambda p: -len(adj[p]))
    for k in range(1, 8):
        col = {}
        def bt(n):
            if n == len(order): return True
            v = order[n]
            for c in range(k):
                if all(col.get(u) != c for u in adj[v]):
                    col[v] = c
                    if bt(n + 1): return True
                    del col[v]
            return False
        if bt(0): return k
R = {}
R["chromatic_K4"] = chrom(CT)
# positive control: plant 2-alphabet ciphertext -> must return <=2
g = random.Random(3); A1 = g.sample(AZ, 26); A2 = g.sample(AZ, 26); ct = list(CT)
for i in POS: ct[i - 1] = (A1 if i % 2 else A2)[ord(PT[i]) - 65]
R["chromatic_control_2alph(expect<=2)"] = chrom("".join(ct))
rng = random.Random(9); L = list(CT); dist = {}
for _ in range(20000):
    rng.shuffle(L); k = chrom(L); dist[k] = dist.get(k, 0) + 1
R["chromatic_null_shuffle_dist"] = dict(sorted(dist.items()))

# (b) parity decomposition
par = {i: (ord(CT[i - 1]) - 65 + i) % 2 for i in POS}
groups = {}
for i in POS: groups.setdefault(PT[i], []).append(i)
within1 = within2 = cross = 0; fails = []
for p, v in groups.items():
    for a, b in itertools.combinations(v, 2):
        ok = par[a] == par[b]
        kind = "w1" if b <= 34 else ("w2" if a >= 64 else "x")
        if not ok: fails.append((a, b))
        if kind == "w1": within1 += 1
        elif kind == "w2": within2 += 1
        else: cross += 1
R["parity_pairs_by_kind(all pass)"] = {"within_block1": within1, "within_block2": within2, "cross": cross, "fails": fails}
R["parity_classes_g(p)"] = {p: par[v[0]] for p, v in groups.items()}
R["parity_classes_all_crib_letters"] = {PT[i]: par[i] for i in POS}

# (c) QI model c_AZ = h(p) + k_i, k_i == i + e (mod 2)  =>  (c + i) == h(p) + e  (mod 2): h(p) mod 2 must equal g(p)+e
def keyed(kw):
    s = []
    for ch in kw + AZ:
        if ch not in s: s.append(ch)
    return "".join(s)
gp = {PT[i]: par[i] for i in POS}
def compat(alpha):
    vals = {(alpha.index(p) - gp[p]) % 2 for p in gp}
    return len(vals) == 1
KW = ["KRYPTOS", "PALIMPSEST", "ABSCISSA", "BERLIN", "CLOCK", "BERLINCLOCK", "SHADOW", "EASTNORTHEAST", "SANBORN",
      "SCHEIDT", "LUCID", "MEMORY", "IQLUSION", "DESPARATLY", "WELTZEITUHR", "URANIA", "LAYERTWO", "HILL", "CIA", "LANGLEY",
      "EGYPT", "CARTER", "TUTANKHAMUN", "VIRTUALLY", "INVISIBLE", "UNDERGRUUND", "NORTHEAST", "COMPASS", "LODESTONE"]
R["keyword_alphabets_compatible"] = {kw: compat(keyed(kw)) for kw in KW}
R["AZ_compatible"] = compat(AZ); R["KA_compatible"] = compat(KA)
# control: build an alphabet that IS compatible and confirm detection; random-alphabet compatibility rate
g = random.Random(11); hits = 0
for _ in range(100000):
    if compat("".join(g.sample(AZ, 26))): hits += 1
R["random_alphabet_compat_rate"] = hits / 100000
R["random_keyword_style_compat_rate(theory 2*2^-14 letters)"] = "letters constrained: %d" % len(gp)

# (d) whole-text parity balance
R["whole_text_(c+i)even_count_of_97"] = sum((ord(CT[i - 1]) - 65 + i) % 2 == 0 for i in range(1, 98))
print(json.dumps(R, indent=1, default=str))
json.dump(R, open("/home/user/k4-research-lab/experiments/session3/structure/s4_results.json", "w"), indent=1, default=str)
