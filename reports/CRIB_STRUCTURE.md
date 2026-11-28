# What the 24 crib pairs imply (session 3, structure)

K4 is still unsolved. This report only covers facts about the 24 known (plaintext, ciphertext) pairs.
Scripts and logs are in `experiments/session3/structure/` (`s1_invariants.py`, `s1b_quagmire3_beaufort.py`, `s2_parity.py`,
`s3_keystream.py`, `s4_blocks.py`, `*_results.json`, `log_*.txt`). Registry: family `structure`, agent `session3-structure`.
Positions are 1-based. "Null" means one of two things: (a) shuffles of K4's 97 ciphertext letters, or (b) i.i.d. letters drawn with K4's
letter frequencies. In both, the cribs stay at the same positions. Every search below has a planted positive control, and every control passed.

```
pos : 22 23 24 25 26 27 28 29 30 31 32 33 34   64 65 66 67 68 69 70 71 72 73 74
p   :  E  A  S  T  N  O  R  T  H  E  A  S  T    B  E  R  L  I  N  C  L  O  C  K
c   :  F  L  R  V  Q  Q  P  R  N  G  K  S  S    N  Y  P  V  T  T  M  Z  F  P  K
```

## 1. Invariants that hold for any alphabet

**Model class.** Each position i uses some substitution alphabet A_i, with c_i = A_i(p_i). "Tableau" means the A_i are rows of a
Latin square: any Vigenere, Beaufort or Variant tableau with any mixed alphabets, which covers Quagmire I-IV. The proofs below are just the
definitions applied to the table above.

- **Self-encipherment** at 33 (S->S) and 74 (K->K). This rules out any cipher that never maps a letter to itself, such as
  reciprocal Enigma-like or Porta-style ciphers, and Vigenere-type ciphers whose key never uses the identity row. Under a straight-alphabet
  Vigenere this means key = A at 33 and 74. Null: the expected count is 1.02 and P(>=2) = 0.27, so the count itself is chance.
- **Key equality.** Exactly one pair has equal p and equal c: (28,66), R->P, difference 38. In a Latin-square tableau each
  (p,c) fixes a unique row, so **k28 = k66 for every tableau and every alphabet** (this is Bean's equality). Null: mean 0.47,
  P(>=1) = 0.38.
- **Key inequalities.** There are 22 conflict pairs, which must lie in different alphabets / rows:
  - Same p, different c: (22,31) (22,65) (31,65) E; (23,32) A; (24,33) S; (25,29) (25,34) (29,34) T; (26,69) N; (27,72) O;
    (67,71) L; (70,73) C.
  - Same c, different p: (22,72) F; (24,29) R; (25,67) V; (26,27) Q; (28,73) (66,73) P; (30,64) N; (32,74) K; (33,34) S; (68,69) T.
  - Their position differences are {1,3,4,5,7,9,34,42,43,45,50}. The 22 conflicts are chance (null mean 22.0, P(<=22) = 0.60).
- **Periods (proof).** Take a period-P key with an arbitrary alphabet per residue class, or any Latin-square tableau. A conflict pair
  (a,b) with P | (b-a) would need one alphabet to break injectivity. So **P is impossible iff P divides a conflict difference:
  P in {1-7, 9, 10, 14, 15, 17, 21, 25, 34, 42, 43, 45, 50}**.
  - P = 8, 11, 12, 13, 16, 18-20, 22-24, 26, 30-33, 35-41, 44, 46-49, 51, 52 are constrained but still possible.
  - P = 27-29 and P >= 53 are vacuous, because no two crib positions are congruent mod P.
  - With a **known** tableau (vig/beau/var x {AZ/AZ, KA/KA, AZ/KA, KA/AZ}, 12 variants), every non-vacuous period 1-96 is impossible.
- **Minimum number of alphabets** (exact CP-SAT; smaller k proved UNSAT; planted-solution controls SAT 3/3 for each model).
  The existing claim of at least 3 alphabets is confirmed, and an independent backtracking check also gives 3.

  | model | min alphabets/rows |
  |---|---|
  | arbitrary alphabets | **3** (E at 22,31,65 -> F,G,Y is a triangle) |
  | rows of an arbitrary Latin square (k28 = k66 forced) | **3** (a Latin rectangle always completes to a Latin square, by Hall's theorem) |
  | Quagmire IV (two unknown alphabets, cyclic shifts) | **3** |
  | Quagmire III, Vigenere form (one unknown alphabet, both sides) | **4** |
  | Quagmire I / II (one side straight A-Z) | **5** / **5** (Beaufort forms are equivalent) |
  | Quagmire III, Beaufort form X(c)+X(p)=s | **5** |
  | known AZ tableau, rows = distinct key values | vig 14, beau 12, var 14 |
  | known KRYPTOS tableau (KA/KA; AZ-header/KA-rows) | vig 16 / 16, beau 14 / 14, var 16 / 16 (KA/AZ: 16 / 13 / 16) |

  So the answer does depend on the tableau. With the KRYPTOS alphabet fixed, a row-selected key needs 13-16 distinct rows over 24
  letters, which is close to "different every time".
  **Caveat (null):** 81% of shuffled ciphertexts also need exactly 3 arbitrary alphabets (dist {2: 0.3%, 3: 81%, 4: 17%, 5+: 2%}).
  "At least 3 alphabets" is a property of these crib words, not evidence about K4.

## 2. Parity pattern: (c_i + i) mod 2 constant per repeated plaintext letter

Nine plaintext letters repeat in the cribs: E, A, S, T, N, O, R, L, C. They give 13 pairs, but only **11 independent constraints**.
All 13 pairs hold with the A-Z index (verified).

- **Exact chance probability.** Under i.i.d. letters with K4 frequencies (46.4% odd-indexed) it is **4.76e-4**; with uniform letters it is
  2^-11 = 4.88e-4. Monte Carlo over 10^6 shuffles gives 4.77e-4, and 10^6 i.i.d. texts give 4.83e-4.
- **Look-elsewhere correction.** The family was {AZ, KA} x {mod 2, 3, 13} x all multipliers a (36 tests). P(any test 13/13) =
  **0.0020** (shuffle) and 0.0020 (i.i.d.). The pair (28,66) holds automatically, because its c is equal and its difference 38 is even.
  Conditioning on that leaves about 2^-10 per test, or about 0.004 family-wise.
- **The analogues are chance.** KA index mod 2 gives 6/13 (p = 0.70). Mod 3 is at most 5/13 and mod 13 at most 3/13 (all p >= 0.07).
- **Placement specificity.** Of 5550 non-overlapping placements of the two crib blocks, only 3 satisfy the pattern, and (0,0) is one.
  Block 1 alone holds at shifts {-1, 0} only. The passing pairs split as 6 within block 1, 2 within block 2, and 5 across the blocks.
- **Interpretation.** For AZ-indexed ciphertext, the pattern is equivalent to (k_i + i) mod 2 = g(p_i), where:
  - g(p) = 1 for {E,S,O,R,H,B,I} and g(p) = 0 for {A,T,N,L,C,K}.
  - The pattern is *not* produced by an AZ or KA Vigenere/Beaufort with a key whose parity alternates with position.
    (k_i + i) mod 2 over the 24 positions is 101111010101101011101100.
  - Under a Quagmire-I-type model (mixed plain alphabet, AZ cipher side, key parity = i + const), the plain alphabet must put
    those two groups on fixed parities. Only 0.029% of random alphabets do that, and none of 29 thematic keyword alphabets do
    (KRYPTOS, PALIMPSEST, ABSCISSA, BERLINCLOCK, ...).
  - The positive control (that model, planted) reproduced 13/13 in 5/5 runs.
- **Verdict.** This is the only crib statistic that departs from random pairing. The departure is modest, p ~ 0.002 after
  correction for the tests run here. It is weakened further by unknown selection: the invariant was found during earlier exploration.
  Treat it as a lead worth one targeted model (an AZ-indexed output with position-parity-linked key, and no final transposition unless it
  preserves parity). Do not treat it as a constraint.

## 3. Keystream fragments (12 variants)

The Vigenere AZ keystream is `BLZCDCYYGCKAZ` / `MUYKLGKORNA`; all 12 variants are in `s3_results.json`.
The null was 20,000 shuffled ciphertexts, using the maximum over all 12 variants. P-values:

| statistic | observed max (variant) | null mean | p |
|---|---|---|---|
| equal-key pairs among 276 | 22 (AZ Beaufort `JLJODEGKUKKKLOCGGBGOKTRU`) | 15.3 | 0.034 |
| adjacent doubles | 3 | 2.2 | 0.32 |
| longest arithmetic progression run | 3 | 3.2 | 0.997 |
| longest KRYPTOS-tableau line (row/col/diag = step 0, +-1, +-2 in KA or AZ index) | 4 (KA/KA vig) | 3.0 | 0.10 |
| longest EN/DE word >= 4 (fwd/rev, AZ/KA rendering) | 4 (KORN, LIEU, GROW, ...) | 4.4 | 0.9995 |
| offset-42 difference mode (11 aligned pairs 22-32 / 64-74) | 4 (KA/KA vig) | 2.9 | 0.11 |
| offset-42 sum mode | 5 (KA/AZ beau, `LBNLRHLLLPB`) | 2.9 | 0.006 |
| mirror (k_a = k_b with a+b const) | 2 | 2.4 | 0.999 |

With 8 statistics x 12 variants, nothing survives correction: Bonferroni gives 0.048 for the best one, and it is an unnatural mixed
Beaufort convention. Positive controls are detected strongly: a period-7 key gives 31 equal pairs, a progressive key an AP of 13, an
offset-42-linked key a mode of 11, and an English running key a 5-letter word. **The fragments show no internal structure.**

## 4. The two blocks and crib alignment

- **No relationship across the 42-letter offset.** The difference and sum tests at offset 42 are null (above). The one key equality
  is at offset 38, not 42.
- **The pairings themselves look random, except for parity.** These quantities are all at null levels: self-encipherment, number of key
  equalities, number of conflicts, chromatic number, distinct-key counts, and every keystream statistic.
  - If a transposition had been applied *after* substitution, the published cribs would be paired with the wrong ciphertext
    letters, and every test here would still pass at its current level. **The cribs alone cannot tell "aligned" from
    "transposed".**
  - The single exception is the parity pattern. It ties c_i to the index i and fails at almost every other placement
    (3 of 5550). If it is real, it argues for no final transposition, or one that keeps each letter's position parity.
- **Coverage.** Over a whole 97-letter text, (c_i + i) is even in 43/97 positions, which is uninformative.

## Not covered

- Non-Latin-square ciphers: homophonic, fractionating, or ciphers with nulls or variable-length output.
- Cipher-side alphabets other than AZ/KA in sections 2 and 3.
- Crib positions shifted by inserted nulls, beyond the whole-block shifts in s2.
- Parity analogues under other moduli or index maps beyond the 36 tests.
- Keyword-alphabet search for the parity classes, beyond 29 keywords.
- Pre-transposition alignment models.
- Sources: all numbers here were computed by these scripts. "Bean's equality" is the standard name for k28 = k66, attributed in the K4
  literature to Richard Bean (exact citation not re-checked here). The fact itself was re-derived here.
