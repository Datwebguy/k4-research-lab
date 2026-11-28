"""Seed experiment registry with session-1 results (all negative). Idempotent. Run from repo root."""
import sqlite3, sys; sys.path.insert(0, "src")
from k4lab import registry as R
c = R.connect()
E = [  # agent, family, hypothesis, params, result, status, space, script
("lead","polyalphabetic","plain periodic Vig/Beau/Var, direct",{"period":"1-39","alphabets":"AZ+9500 keyed"},"No consistent key with period<=20; period>=27 trivially fits (meaningless)","rejected","~9500 alph x3 modes x39","experiments/session1/k4b.py,q.py"),
("lead","transposition+periodic","columnar all orders w2-9 + periodic key<=12, 28 alphabets",{"widths":"2-9","key":"<=12"},"0 hits","rejected","~410k orders","experiments/session1/t.c"),
("lead","transposition+periodic","keyword-ordered columnar w10-26 (1353 words) + periodic key<=12",{"widths":"10-26"},"0 hits","rejected","1353 keywords","experiments/session1/t2.c"),
("lead","quagmire","Quagmire I-IV, ~9500 keywords, period<=12",{"period":"1-12"},"0 hits","rejected","~9482 words x4","experiments/session1/q.py"),
("lead","autokey/runningkey","ciphertext/plaintext autokey; running keys from K1-K3 text",{"primer":"<=59"},"0 hits","rejected",None,"experiments/session1/ak.py"),
("transposition","transposition+substitution","single columnar all orders w2-10 + mono/periodic<=12",{"widths":"2-10"},"0 hits","rejected","8.1M perms","experiments/session1/tr/col.c"),
("transposition","transposition+substitution","double columnar all orders up to (6,6),(6,7),(7,7) + mono/periodic",{"widths":"<=7"},"0 hits; (7,7) = 243,547,040 tested","rejected","2.8e8 perms","experiments/session1/tr/"),
("transposition","transposition+substitution","two-stage grid routes (K3-style) 146 grids x 64 routes",{"pad":"98-110 X"},"0 hits","rejected","7.4e7 perms","experiments/session1/tr/routes.c"),
("transposition","transposition","PURE transposition of ciphertext",{},"Impossible: cribs need 3 E, ciphertext has 2","rejected",None,"by counting"),
("digraph","playfair","Playfair any square, both parities",{},"Impossible: C[33]=P[33]=S, C[74]=P[74]=K (Playfair never maps a letter to itself)","rejected",None,"experiments/session1/dg1.py"),
("digraph","25-letter alphabets","5x5 Bifid/Two-square/Four-square, ADFGX, Nihilist",{},"Impossible: ciphertext uses all 26 letters / wrong alphabet","rejected",None,"by inspection"),
("digraph","hill","Hill n=2,3,4 exact vs cribs, all offsets, affine",{"n":"2-4"},"n=2,3 none; n=4 22 singular/gibberish combos (best score -7.5)","rejected","26^n rows","experiments/session1/dg_hill.py"),
("digraph","bifid/trifid","annealing over squares, periods 2-97",{"restarts":"60x20000"},"best 18/24 (bifid), 20/24 (trifid cribs); heuristic only","inconclusive",None,"experiments/session1/dg_bif.c"),
("digraph","keystream formulas","polynomial, number sequences, lags, recurrences, progressive keys, text windows",{},"best <13/24 (chance)","rejected",None,"experiments/session1/dg_*.py"),
("masking","nulls/shifted cribs","crib shifts -6..+6 each, 19 alphabets, periods 1-20",{"configs":192660},"None conflict-free at period<=13","rejected","192,660","experiments/session1/mask_a.py"),
("masking","two stacked periodic keys","a[i%p]+b[i%q], p+q<=24",{"systems":5928},"only (11,13) SHADOW fits = chance (24 unknowns/24 eqns), gibberish","rejected","5,928","experiments/session1/mask_b.py"),
("masking","running key","K1-K3 text (18 sources), 8 alphabet combos, offsets",{"configs":3440736},"best <9/24","rejected","3.4M","experiments/session1/mask_d.py"),
("researcher","generated key","ramp a*i+periodic<=13; two periodic p+q<=24; linear recurrence order<=6",{},"0 fits (validated on synthetic keys)","rejected",None,"experiments/session1/rs_*.py"),
("clock","thematic keystream","Mengenlehreuhr 23 channels x 86,400 starts x steps; number themes; World Clock zone offsets",{"series":"4.8e7+1.46e8+6.7e6"},"0 full-crib hits, 0 block hits (affine/functional/free alphabet)","rejected","~2e8 series","experiments/session1/clk_*.py"),
("gromark","gromark/vimark","lagged-Fibonacci Gromark, bases 3-12,26, primers L2-8, AZ or KRYPTOS alphabet either side",{},"ALL ZERO survivors (exhaustive, 24/24 cribs)","rejected","see log_gromark.md","experiments/session1/gm*.c"),
("gromark","vimark keyword","9168 keywords, all lag pairs, vig/beau/var, 3 alphabet types",{},"2.0e8 trials, best 9/24, none full (checker validated on synthetic)","rejected","2.0e8","experiments/session1/vim.c"),
("lead","structure","min substitution alphabets forced by 24 cribs",{},"3 (CP-SAT: 1 and 2 proved infeasible); E at 22,31,65 -> F,G,Y","completed",None,"scripts/crib_conflict.py"),
("gromark","structure","parity invariant: (cipher idx + position) mod 2 constant per repeated crib letter (AZ index)",{},"holds 13/13 with AZ index; eliminates short-lag AZ Gromark families","completed",None,"experiments/session1/gm_parity.py"),
("gromark","generalized gromark free alphabets","lagged-Fibonacci keys, bases 3-12/26, primer L2-8, both alphabets free; crib-constrained annealing, crib-free score",{"trials":"2.3e10"},"Control reproduces Bean's 39 base-10 primers. Best real-survivor score -4.80 (not annealed: L8 bases 9-12, base26 L6; some sets sampled 1/10-1/20); all gibberish/overfit; 0 candidates","rejected","2.3e10 + 2e8 vimark","experiments/session1/gm2.c,hc2.c"),
("gromark","gromark parity","GF(2) parity analysis of two-term lag families",{},"All max-lag<=7 families eliminated for AZ cipher alphabet; vacuous for free alphabets","completed",None,"experiments/session1/gm_parity.py"),
]
n=0
for a,f,h,p,res,st,sp,sc in E:
    if R.seen(c,f,h,p): continue
    R.record(c,a,f,h,p,res,st,space_size=sp,script=sc); n+=1
print("added",n,"total",c.execute("select count(*) from experiment").fetchone()[0])
