# log_digraph (digraph/fractionation agent)
1. dg1.py: Playfair test. C[32]=S=P[32] and C[73]=K=P[73] (letter maps to itself) -> impossible for Playfair at any parity (any square size). Parity0 also needs cipher double 'SS' (ST->SS); parity1 has 2 digraph conflicts. Playfair DEAD. CT contains all 26 letters, so 5x5 Playfair/Two-square/Four-square/Bifid (25-symbol cipher alphabet) are impossible unless post-processed; 6x6 would show digits.
2. dg_hill.py: Hill n=2,3,4 (+affine n=2,3), enc and dec direction, all offsets, alphabets AZ/KRYPTOS/reversed AZ: rows solved exactly by brute force 26^n per row vs crib blocks. n=2,3: 0 solutions everywhere. n=4: 22 consistent combos total, singular or best score -7.5 (gibberish). DEAD.
3. dg_bif.c: SA over squares maximizing crib matches (24 max), Bifid 5x5 (J=I), Bifid 6x6 (36 symbols), Trifid 3x3x3 (27), periods 2..97, 60 restarts x 20000 iters. Best 18/24, 18/24, 20/24; none reached 24. Weak (heuristic) negative.
4. dg_seq.py: crib keystream (vig/beau/var x AZ,KRYPTOS,reversals) vs quadratic poly in position (26^3 x 2 offsets), a*g(i+o)+c for g in primes, fib, lucas, squares, cubes, triangular, 2^n, n!, pi/e/sqrt2/sqrt3 digits, o<300: max matches <13/24 (none above chance).
5. dg_lag.py: k[i]=+-C[i-L]+c, +-P[i-L]+c, L=1..96; order-2/3 linear recurrences mod 26 across both cribs: nothing (best 5/11 chance level).
6. dg_prog.py: progressive key kw[i%p]+a*(i//p)+b*i, p 2..48: no consistent for p<=13 (only meaningless p>=27).
7. dg_run.py: keystream vs windows of K1-3 plaintext, alphabets, Vigenere tableau, ciphertext (shift-invariant), full-length and per-block: no hits.
No candidate.
