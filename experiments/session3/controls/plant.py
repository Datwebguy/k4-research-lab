"""Planted-instance toolkit for session-3 positive controls.
Everything here is written from the *model description* (not copied from the session-1 code):
plaintext = English-like 97 letters with EASTNORTHEAST at 1-based 22-34 and BERLINCLOCK at 1-based 64-74
(0-based 21..33 and 63..73); encryption conventions:
  vig : c = p + k      beau: c = k - p      var : c = p - k     (indices in the stated alphabet, mod 26)
Run copies: every session-1 source file is copied verbatim into a run dir, the ONLY edit being the K4
ciphertext literal replaced by the planted ciphertext (same length, 97 letters)."""
import os, random, shutil, subprocess, json
HERE = os.path.dirname(os.path.abspath(__file__))
S1 = os.path.normpath(os.path.join(HERE, "..", "..", "session1"))
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CRIBS = ((21, "EASTNORTHEAST"), (63, "BERLINCLOCK"))
WORDS = [l.strip().upper() for l in open(os.path.join(S1, "words.txt")) if l.strip().isalpha()]

def keyed(w):
    a = ""
    for ch in w.upper() + AZ:
        if ch.isalpha() and ch not in a: a += ch
    return a

def english(rng, n):
    wt = [1 / (i + 10) for i in range(len(WORDS))]
    s = ""
    while len(s) < n: s += "".join(rng.choices(WORDS, wt, k=20))
    return s[:n]

def plain97(rng):
    p = list(english(rng, 97))
    for s, w in CRIBS:
        for i, ch in enumerate(w): p[s + i] = ch
    p = "".join(p)
    assert p[21:34] == "EASTNORTHEAST" and p[63:74] == "BERLINCLOCK" and len(p) == 97
    return p

def enc_letter(mode, A, pch, k):
    """encrypt one plaintext letter with shift k (int) in alphabet A (same alphabet both sides)."""
    q = A.index(pch)
    x = {"vig": q + k, "beau": k - q, "var": q - k}[mode] % 26
    return A[x]

def enc2(mode, PA, CA, pch, k):
    """two-alphabet form: c-index (in CA) = f(p-index (in PA), k)"""
    q = PA.index(pch)
    x = {"vig": q + k, "beau": k - q, "var": q - k}[mode] % 26
    return CA[x]

def columnar(w, order):
    """plaintext written in rows of width w (0-based p -> row p//w, col p%w); ciphertext = columns read in
    the sequence `order` (order[k] = k-th column read), each top to bottom. Returns src with
    src[p] = ciphertext index of plaintext letter p."""
    src = [None] * 97; ci = 0
    for col in order:
        for p in range(col, 97, w):
            src[p] = ci; ci += 1
    assert sorted(src) == list(range(97))
    return src

def inverse(src):
    inv = [0] * len(src)
    for p, i in enumerate(src): inv[i] = p
    return inv

def make_run(name, ct, files, subdirs=()):
    """copy listed session1 files into runs/<name>/ replacing the K4 literal by ct."""
    assert len(ct) == 97 and ct.isalpha() and ct.isupper()
    d = os.path.join(HERE, "runs", name)
    if os.path.exists(d): shutil.rmtree(d)
    os.makedirs(d)
    for f in files:
        srcf = os.path.join(S1, f); dst = os.path.join(d, f)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if f.endswith((".py", ".c", ".h")):
            t = open(srcf).read()
            n = t.count(K4)
            t = t.replace(K4, ct)
            open(dst, "w").write(t)
        else:
            shutil.copy(srcf, dst)
    shutil.copy(os.path.join(HERE, "lib", "quad.pkl"), os.path.join(d, "quad.pkl"))
    json.dump({"ciphertext": ct}, open(os.path.join(d, "planted.json"), "w"))
    return d

def sh(cmd, cwd, timeout=7200):
    r = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True, timeout=timeout)
    return r.stdout + ("\n[stderr]\n" + r.stderr if r.stderr.strip() else "")
