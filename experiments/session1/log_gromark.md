# log_gromark.md  (GROMARK / generated-key agent)
Files: gm.c (brute, control), gm2.c (DFS pruner, used for sweeps), gm_sweep.sh, gm_parity.py, vim.c + vim_words.txt, hc.c/hc2.c (alphabet solver), quad.bin (score.py quadgram table), sweep_*.txt, hc2_*.out, surv_*.txt.
Model tested: cipher letter x_n, plain letter p_n, key digit k_n in 0..b-1 (b in 3..12, 26), c(x_n) - a(p_n) = k_n (mod 26) with a,c = FREE permutations (covers Vig/Beau/Var under any unknown keyed
alphabets: Beaufort/Variant just negate a or c, so the three modes are ONE family when alphabets are free). Key = lagged Fibonacci k[n]=k[n-i] + k[n-j] | k[n-i]-k[n-j] | k[n-j]-k[n-i] (mod b), primer length L=2..8.
Crib test is exact (24 equations over a weighted bipartite graph letters<->letters, cycle consistency mod 26 + injectivity inside components); necessary pairwise tests (same key digit <=> same letter pair) prune the DFS.
Trick: only rules with j=L are enumerated (shorter lags are the smaller-L case because the recurrence is invertible), and the search state is the L key digits at ciphertext pos 21 (bijective with the primer at pos 0, any start offset is the same family).

1. CONTROL (Bean 2021). gm.c brute force, base 10, L=5, lag(4,5) '+' (ACA Gromark: k[n]=k[n-4]+k[n-5]), primer at pos 0: exactly 39 primers survive = Bean's 39, includes 26717, 84393, 98800 (list in step 1 of gm2 output, reproduced by gm2 too).
   base 10 L=4 lag(3,4): 3301, 6740, 9903 (= Bean). base 8 L=5: 00351, 00537 survive (plus 40311, 40577 not mentioned by Bean). Control OK.
   Other rules at base10 L5 (survivors/1e5): lag(1,3,-):100, (1,4):60/10/70, (1,5):20/15/23, (2,5):35/34/57, (3,5):47/54/60, (4,5):39/42/30 ... Bean searched only the rule incl. first digit and (4,5).
2. SWEEP A (both alphabets free) bases 3..12 (+26), L=2..8 (26: L<=6): sweep_m0.txt, sweep_m0_b26L6.txt. Space = sum over b,L of b^L * 3(L-1) rules; largest: b=12 L=8 9.0e9 trials, 26 L6 4.6e9. Exact survivor counts (crib-consistent, free alphabets):
   b=10: L2-3 0, L4 ~ few, L5 456(all 12 rules j=5)... L6 4611, L7 71290, L8 801843; b=11: L8 1,862,285; b=12: L7 292,912 L8 3,874,354; b=26: L5 57,756, L6 1,679,364. (full table in sweep_m0.txt)
   => crib-consistency alone stops pruning at L>=6 (24 equations vs ~L digits + free alphabets). Survivors need the alphabet/English stage.
3. SWEEP B (one alphabet fixed, other free; mode 1: C=AZ or C=KRYPTOS-keyed, P free; mode 2: P fixed, C free): sweep_m1_a0/a1, sweep_m2_a0/a1 : ALL ZERO survivors for every b in {3..12,26}, L 2..8.
   I.e. no lagged-Fibonacci Gromark/Vimark family with a standard A-Z or KRYPTOS alphabet on either side exists (exhaustive, exact, 24/24 cribs).
4. PARITY INVARIANT (c_i + i mod 2 constant per plaintext letter, std AZ cipher index; holds on cribs, 13/13, 11 independent equalities).
   - It only constrains families whose cipher alphabet is standard A-Z (then k_i + i mod 2 must agree for equal plaintext letters). Free-alphabet families are not constrained (vacuous).
   - gm_parity.py (GF(2) solve, valid for even base and base 26, any of + - rev-): all two-term lag families with max lag b<=7 are eliminated outright (every a<b); b=8: 4/7 eliminated, b=9: 6/8, b=10: 3/9, b=11: 6/10, b=12: 3/11, b>=13: almost none (11 equations cannot bind >=13 free bits).
   - Applied to sweep A survivors (parity-ok column): only 0.1-1% of free-alphabet survivors satisfy the parity rule (e.g. b=10 L7 0 of 71290, b=12 L8 39626 of 3.87e6, b=8 L8 1130 of 98989). So IF the cipher alphabet is AZ, parity removes >99% of generator families, but sweep B already removes 100%.
   - Conclusion: parity eliminates the simple "AZ-indexed lagged-Fibonacci key" families for short primers; for free alphabets it is not usable as a prune.
5. ALPHABET STAGE (free alphabets). hc2.c = simulated annealing over (a,c) with cribs kept exactly consistent (moves: swap free plain/cipher letters, shift a crib component). Power test: synthetic Gromark ciphertext (b=10 primer 31415 rule lag(4,5), random mixed alphabets, English plaintext w/ cribs): true state recovered at score -4.19 in 4 starts; wrong survivors of the real ciphertext give max about -4.93, bulk -5.5. (The earlier hill-climb hc.c is weak: it found "-4.97" gibberish like IKEETOBLECBUSETFRECELEASTNORTHEAST... i.e. score>-5.2 is NOT a safe gate for free alphabets; verify.py passes such overfits.) Threshold used: -4.8.
   Results below (see end).
6. VIMARK / keyword-primed Fibonacci (vim.c, 9168 keywords = theme list + words.txt len 2..10; primer letters A=0 or A=1; start at primer or first generated; all lag pairs 1<=i<j<=len W incl. rev-diff; plus ciphertext-fed variant k[n]=k[n-i] +- Cipher[n-j'] j'<=12; P,C alphabets in {AZ,KRYPTOS,keyword-keyed}^2 x vig/beau/var): 2.0e8 alphabet/keystream trials, best 9/24 cribs, 0 full. Checker validated on synthetic PALIMPSEST lags(3,7) variant -> found 24/24.

## Exact survivor table, free alphabets (crib-consistent; rows base, cols L=2..8; total trials 2.33e10)
b=3: 0 0 0 0 0 0 1 | 4: 0 0 0 0 0 11 37 | 5: 0 0 1 5 11 106 635 | 6: 0 0 3 20 103 747 5168 | 7: 0 0 5 30 364 3265 25906 | 8: 0 0 6 83 798 11695 98989
9: 0 0 20 285 2297 29998 308216 | 10: 0 1 27 456 4611 71290 801843 | 11: 0 3 63 848 11214 151075 1862285 | 12: 0 2 75 1062 14793 292912 3874354 | 26 (L<=6): 0 36 1152 57756 1679364
## SA alphabet stage results (hc2.c, threshold -4.8, 3-4 annealing starts each, power-tested: synthetic true Gromark recovered at -4.19)
 L<=5, b 3..12: all 2995 survivors: best -4.927 | L=6 b3..12: all 34191: best -4.807 | L=7 b3..12: 1/20 sample (28054 of 561099): best -4.801 | L=8 b3..8: 1/10 sample (13073 of ~130k): best -4.926 | b=26 L3..5: 1/20 sample 2947: best -4.904.
 No survivor reached -4.8 (true-key behaviour would be ~ -4.2). Samples for L7/L8/b26 are NOT exhaustive: L8 b>=9 (>=6.9e6 survivors) and b26 L6 (1.68e6) were not annealed.
## Candidates: NONE. (Overfit free-alphabet 'hits' of earlier weak hill-climb, e.g. -4.968 'IKEETOBLECBUSETFRECELEASTNORTHEAST...', pass verify.py mechanically but are gibberish: score gate -5.2 is useless with free alphabets.)
