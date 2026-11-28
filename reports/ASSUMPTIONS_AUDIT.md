# Assumptions audit and hypothesis ledger

Written after sessions 1-2 (30 registry rows, every one negative or structural). Purpose: find the assumptions that
the failed approaches *share*, grade how much each negative result is actually worth, and set the next experiments
by what they would teach us, not by how many configurations they test.

**Correction to an earlier conclusion.** At the end of session 2, I said the answer "needs an idea nobody has named".
That overstated the evidence. What we showed is narrower: specific model families failed over specific parameter
ranges, some of them without a working positive control. That says nothing about what K4 *is*.

## 1. Assumptions shared by (almost) every failed approach

| # | Shared assumption | Where it is baked in | Tested? |
|---|---|---|---|
| S1 | **One linear stream.** The 97 letters are processed as a single sequence in carved reading order, starting at `O` and excluding the `?` before it. Keys and alphabets are indexed by position in that stream. | All key-indexing code; the grid/route tests used *abstract* rectangular widths | Untested against the **actual carved row breaks**, which are irregular and not a rectangle. Untested with `?` as a symbol (98 symbols) or with a different start point. |
| S2 | **Position-preserving cribs.** Plaintext position n decrypts from ciphertext position n, so the two crib blocks sit where the stated positions say. | Every direct test; transposition tests only relaxed it for regular transpositions | Partly: regular columnar/route transpositions and +/-6 crib shifts in periodic models only. |
| S3 | **1:1 letters.** Each ciphertext letter gives exactly one plaintext letter over 26 letters: no nulls at arbitrary positions, no homophones, no digraphs. | Every model except the null/shift tests | Only nulls that shift a whole crib block, inside periodic models. Nulls at free positions with non-periodic keys are untested. |
| S4 | **Position-driven key.** The key or alphabet is a function of position or of a generator, not of the text's content. | Periodic, Gromark, clock, position-class | Autokey and simple lag relations only. Content-dependent rules (word boundaries, letter counts, skips) are mostly untested. |
| S5 | **Additive tableau lookup.** `c = A2[A1(p) +/- k]` (Vigenère family). | Nearly all polyalphabetic tests | Non-additive alphabet selection was tried only in the position-class run, which was underpowered. |
| S6 | **Mathematical operations only**, composed of standard pieces. | All code | Sanborn: "several systems", "creative ways ... not tried", "Who says it is even a math solution?" Operations that use the *sculpture itself* (tableau anomalies, physical layout, overlays) are untested. |
| S7 | **Plaintext is ordinary English** that a quadgram model can score. | Every scoring stage | The hints allow misspellings and X fillers, and say the plaintext is "an instruction". Our scorer favours standard English and may penalise the real text. |
| S8 | **Scoring can decide free-parameter models.** | Gromark alphabet stage, position-class, shifted alphabet | **Shown false:** at 73 unknown letters, free alphabets overfit, and shuffled nulls score the same. Such models can only be decided exactly, or with fewer free parameters. |
| S9 | **The transcription is correct.** | Everything | Not yet checked against photographs. One wrong letter would make an exact crib filter reject the true model. |

**The strongest structural point.** Every exact filter is only as good as the transcription (S9), the crib alignment (S2)
and the indexing convention (S1). A single error in any of the three turns a true model into "0 hits". None of the
three has been independently verified yet.

## 2. How much each negative is worth (grading)

* **Proved, model-independent** (no search involved):
  * Pure transposition is impossible: the cribs need 3 E, and the ciphertext has 2.
  * A single substitution alphabet is impossible: E becomes F, G and Y, so at least 3 alphabets are needed (CP-SAT proof).
  * Playfair is impossible: a letter enciphers to itself at positions 33 (S) and 74 (K).
  * 25-letter-output ciphers are impossible: all 26 letters occur.
* **Strong but conditional:** "no monoalphabetic layer". The index of coincidence is 0.0361, and 0 of 20,000 English-like
  texts reach it. This **assumes natural-language plaintext**. If the plaintext is not ordinary language (an instruction
  made of coordinates or codes), the argument weakens.
* **Exhaustive, with a positive control:**
  * Gromark/lagged-Fibonacci keys with a standard alphabet on either side (Bean's 39 primers reproduced).
  * Vimark, clock and number-theme keystreams.
  * The two-key and linear-recurrence tests.
* **Exhaustive, NO positive control (being retrofitted, session 3):**
  * Periodic keys (my `k4b.py`, `q.py`), columnar + periodic (`t.c`, `t2.c`), autokey/running key (`ak.py`).
  * The transposition agent's columnar, double-columnar and route searches.
  * The masking agent's null-shift, two-key and running-key searches.
  * The digraph agent's Hill and keystream-formula tests.
  * Until the controls pass, these are "probably negative", not disproven.
* **Inconclusive** (heuristic, sampled, or the control failed):
  * Bifid/Trifid annealing (best 18-20 of 24).
  * The Gromark free-alphabet stage (sampled; some sets not annealed).
  * Position-class free alphabets (scoring cannot discriminate).
  * The shifted mixed alphabet (control 1/8; being fixed).

## 3. Hypothesis ledger

| Status | Hypotheses |
|---|---|
| **Disproven** | Pure transposition; one substitution alphabet; Playfair; 25-letter-output ciphers (5x5 Bifid/Two-square/Four-square, ADFGX/ADFGVX, Nihilist); Gromark/Vimark with a standard alphabet; clock and number-theme affine keystreams (within the stated generators) |
| **Disproven within range, pending a control** | Periodic Vig/Beau/Var up to period 20 (AZ + keyed); Quagmire I-IV keyword alphabets; columnar/double-columnar/route + periodic key; autokey; running key from K1-K3; Hill 2-4; null-shifted cribs in periodic models; two stacked periodic keys |
| **Inconclusive** | Bifid/Trifid; free-alphabet Gromark (long primers, large bases); position-class free alphabets; shifted (Quagmire-like) arbitrary alphabet |
| **Untested** | Layout-derived structure (real carved row breaks, `?` as a symbol, start offset); transcription errors; World Clock city-ring lookups; nulls at free positions with non-periodic keys; content-dependent keys; non-additive alphabet selection with few parameters; sculpture-derived operations (tableau anomalies, overlays); plaintext as a non-English instruction (codes/coordinates) |

## 4. Next experiments, ranked by what they would establish

1. **Verify the transcription and record the physical layout** (session 3 evidence agent). This decides whether S9 and S1 hold, and it is cheap.
2. **Add positive controls to every uncontrolled negative** (session 3 controls agent). This turns "probably" into "disproven", or exposes a bug.
3. **Alphabet-free structure of the crib pairs** (session 3 structure agent). These are facts that hold under any alphabet, plus a significance test of the parity pattern.
4. **Make the shifted-alphabet family decidable** (session 3 shift agent). Use exact SAT for Quagmire III/IV with arbitrary alphabets, and independently check the external claim that it is eliminated.
5. **Layout-driven models, once (1) is in:** segment by carved rows, read columns of the real panel, include `?`. Each with a planted control.
6. **World Clock lookups, once the city ring is sourced:** letters from city names by time-zone offset, as keystream or alphabet selector.
7. **Nulls at free positions under few-parameter keys.** Use exact methods, because scoring cannot carry free-parameter models (S8).

Every new method must come with a mathematical statement of the model, a reproducible script, a planted-text control
that it passes, and exact agreement with both crib blocks before any scoring is consulted.
