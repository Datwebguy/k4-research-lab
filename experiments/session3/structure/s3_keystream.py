"""Section 3: internal structure of the 24-letter keystream fragments under {vig,beau,var} x {AZ/AZ,KA/KA,AZ/KA,KA/AZ}.
Every statistic is compared with the same statistic (max over all 12 variants) on random ciphertexts
(shuffles of K4's 97 letters) carrying the same cribs. Positive control: plant a structured key and recover the signal."""
import sys, json, random, itertools
import numpy as np
from wordfreq import top_n_list
sys.path.insert(0, "/home/user/k4-research-lab/experiments/session3/structure")
from common import *

B1 = [i for i in POS if i <= 34]; B2 = [i for i in POS if i >= 64]
WORDS = set()
for lang in ("en", "de"):
    for w in top_n_list(lang, 50000):
        w = w.upper().replace("Ä", "AE").replace("Ö", "OE").replace("Ü", "UE").replace("ß", "SS")
        if w.isascii() and w.isalpha() and len(w) >= 4: WORDS.add(w)
MAXW = 13

def longest_ap(seq, idxmap=None, dset=None):
    v = [idxmap[x] for x in seq] if idxmap else seq
    best = 1
    for s in range(len(v) - 1):
        d = (v[s + 1] - v[s]) % 26
        if dset is not None and d not in dset: continue
        L = 2
        while s + L < len(v) and (v[s + L] - v[s + L - 1]) % 26 == d: L += 1
        best = max(best, L)
    return best

KAI = {ch: KA.index(ch) for ch in AZ}; AZI = {ch: AZ.index(ch) for ch in AZ}
TAB_D = {0, 1, 2, 24, 25}

def stats(k):
    """k: dict pos->key value 0..25"""
    v = [k[i] for i in POS]
    out = {}
    out["equal_pairs"] = sum(k[a] == k[b] for a, b in itertools.combinations(POS, 2))
    out["adjacent_doubles"] = sum(k[i] == k[i + 1] for i in POS if i + 1 in k)
    out["longest_AP_any_d"] = max(longest_ap([k[i] for i in B1]), longest_ap([k[i] for i in B2]))
    tab = 0; word = 0; wordstr = ""
    for rend in (AZ, KA):
        s1 = "".join(rend[k[i]] for i in B1); s2 = "".join(rend[k[i]] for i in B2)
        for idx in (AZI, KAI):
            tab = max(tab, longest_ap(list(s1), idx, TAB_D), longest_ap(list(s2), idx, TAB_D))
        for s in (s1, s2, s1[::-1], s2[::-1]):
            for a in range(len(s)):
                for L in range(4, min(MAXW, len(s) - a) + 1):
                    if s[a:a + L] in WORDS and L > word: word = L; wordstr = s[a:a + L]
    out["longest_tableau_line_run"] = tab
    out["longest_word"] = word
    D = [(k[i + 42] - k[i]) % 26 for i in range(22, 33)]
    S = [(k[i + 42] + k[i]) % 26 for i in range(22, 33)]
    out["offset42_diff_mode"] = max(D.count(x) for x in D)
    out["offset42_sum_mode"] = max(S.count(x) for x in S)
    # best other offset for comparison: mode of diffs at offset d among overlapping crib pairs, d in 30..52
    mir = 0
    for s in range(44, 150):
        mir = max(mir, sum(k[a] == k[s - a] for a in POS if s - a in k and a < s - a))
    out["mirror_equal_max"] = mir
    return out, wordstr

def all_variants(ct):
    res = {}; words = {}
    for n, (pa, ca) in ALPHS.items():
        for cv in CONVS:
            k = dict(zip(POS, keystream(cv, pa, ca, ct=ct)))
            res[f"{n}_{cv}"], words[f"{n}_{cv}"] = stats(k)
    return res, words

obs, obsw = all_variants(CT)
keys = list(next(iter(obs.values())).keys())
R = {"observed": obs, "observed_words": obsw}
R["observed_max_over_variants"] = {s: max(obs[v][s] for v in obs) for s in keys}
R["observed_argmax_variant"] = {s: [v for v in obs if obs[v][s] == R["observed_max_over_variants"][s]] for s in keys}
# offset 42 diffs and sums printed explicitly
R["offset42"] = {}
for n, (pa, ca) in ALPHS.items():
    for cv in CONVS:
        k = dict(zip(POS, keystream(cv, pa, ca)))
        R["offset42"][f"{n}_{cv}"] = {"diff": "".join(AZ[(k[i + 42] - k[i]) % 26] for i in range(22, 33)),
                                      "sum": "".join(AZ[(k[i + 42] + k[i]) % 26] for i in range(22, 33))}
rng = random.Random(2024); NS = 20000
L = list(CT); nulls = {s: [] for s in keys}; nulls_v = {s: [] for s in keys}
for t in range(NS):
    rng.shuffle(L); r, _ = all_variants("".join(L))
    for s in keys:
        nulls[s].append(max(r[v][s] for v in r))
        nulls_v[s].append(r["AZ/AZ_vig"][s])
R["null_n"] = NS
R["p_max_over_variants(>=obs)"] = {s: sum(x >= R["observed_max_over_variants"][s] for x in nulls[s]) / NS for s in keys}
R["p_AZvig_only(>=obs)"] = {s: sum(x >= obs["AZ/AZ_vig"][s] for x in nulls_v[s]) / NS for s in keys}
R["null_mean_max"] = {s: float(np.mean(nulls[s])) for s in keys}

# positive control: ciphertext built with AZ Vigenere and a key that is (a) period-7 keyword -> equal_pairs high,
# (b) progressive key k_i = 3i -> longest_AP high, (c) key = English running text -> words found.
ctrl = {}
def mk(keyf):
    return "".join(AZ[(ord(PT.get(i, "X")) - 65 + keyf(i)) % 26] for i in range(1, 98))
ctrl["period7_equal_pairs"] = all_variants(mk(lambda i: [10, 17, 24, 15, 19, 14, 18][i % 7]))[0]["AZ/AZ_vig"]["equal_pairs"]
ctrl["progressive_longest_AP"] = all_variants(mk(lambda i: 3 * i))[0]["AZ/AZ_vig"]["longest_AP_any_d"]
run = ("THEQUICKBROWNFOXJUMPSOVERTHELAZYDOGANDKEEPSONRUNNINGUNTILTHESUNGOESDOWNBEHINDTHEMOUNTAINSWHEREITSLEEPS" * 2)
ctrl["runningkey_longest_word"] = all_variants(mk(lambda i: ord(run[i - 1]) - 65))[0]["AZ/AZ_vig"]["longest_word"]
ctrl["offset42_diff_mode_for_key_with_k[i+42]=k[i]+5"] = all_variants(mk(lambda i: (7 * i * i + (5 if i > 50 else 0)) % 26 if i <= 50 else (7 * (i - 42) ** 2 + 5) % 26))[0]["AZ/AZ_vig"]["offset42_diff_mode"]
R["positive_controls"] = ctrl
print(json.dumps(R, indent=1, default=str))
json.dump(R, open("/home/user/k4-research-lab/experiments/session3/structure/s3_results.json", "w"), indent=1, default=str)
