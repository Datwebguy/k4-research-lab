# Session 4 log

K4 is still unsolved. Every result here is a negative or structural result. Registry rows 36-43 hold them (agent `session4-lead`).

## State at start
- The container was recycled. The four session-3 agents (controls retrofit, shift fix, sculpture/layout, masking) were gone.
  The sculpture and masking agents left nothing in the repo.
- The SQLite registry is gitignored, so it was gone too. `scripts/restore_registry.py` (new) rebuilt it from
  `experiments/registry_export.jsonl` (35 rows). The script is idempotent and inserts only missing ids.
- `controls/lib/quad.pkl` (gitignored) was regenerated with `experiments/session1/score.py`, which is deterministic with seed 1.

## Control retrofit: what the session-3 logs show, plus fixes
| search | control result | consequence |
|---|---|---|
| q.py, k4b.py, mask_a/a2/b/b2/d, t.c, t2.c | 41/41 PASS | registry rows 1-4, 15-17 now count as controlled negatives |
| ak.py PTAK + running key | 7/7 PASS | |
| ak.py CTAK | **FAIL for L = 22, 40, 59** | **Bug.** The test required `i-L >= 0` at every crib, and the first crib is at index 21, so L >= 22 was never tested. Fixed in `ctak_fixed.py` (L = 1-96, controls 5/5): **0 hits** |
| tr/col.c single (col_1) | FAIL -> PASS | **Checker bug.** col.c prints no permutation id, and 192 hits shared one tag. The checker read only the first hit; one of the 192 matches the planted text. Fixed in `ctl_tr.py` |
| tr/col.c double (col_4, col_5), routes*.c | col_4/col_5 still not run (243M-permutation searches); routes running | see below |

## New exact tests (all with planted positive controls)
1. **Layout L1** (`layout_grid.py`). OBKR + 3x31 body; 384 distinct grid-route permutations (3x31/31x3, 16 routes, inverses,
   pairwise compositions); OBKR fixed or dropped; key indexed by plain or cipher position.
   - Known-tableau periodic hits occur only at P = 23/25/26, with at most 1 crib equation. Their count matches the
     random-permutation null.
   - Arbitrary-alphabet pass counts also match the null.
   - **Rejected.**
2. **Indicator L2.** OBKR as a period-4 key, Gromark primer or autokey primer is already covered (period 4 is impossible for any
   alphabet; registry #20; the CTAK fix).
3. **Tableau as running key L3** (`tableau_runkey.py`). 18 readings x {AZ,KA}^3 x 3 modes x all offsets = 307,968 configs.
   0 full fits, none >= 8/24 (null max 7-8). **Rejected.**
4. **Progressive key over one arbitrary alphabet** (`progressive_quag.py`). X[c] = Y[p] +- (a i + b i^2), one side free. This is the
   family that would produce the crib parity pattern. 0/5408 consistent (null 0). **Rejected.**
5. **Periodic Quagmire I/II + drift, free alphabet** (`drift_quag.py`, exact union-find).
   - All survivors have L >= 12, at or below the shuffled-ciphertext null, so this family is **undecidable** from the cribs.
   - With a = 0 the result matches CP-SAT in `session3/shift/quag_exact.py` exactly: Q1-vig SAT at {13,16,19,23,24,26}.
     Two independent methods agree.
6. **The same family with keyword alphabets** (`keyword_drift_quag.py`). 9000 keyword alphabets x Q1/Q2/Q3 x a = 0-25 x L = 1-24
   (>= 5 equations). **0 hits** (null 0). This extends registry #4, which covered a = 0 and L <= 12.

## Open
- Finish the session-3 exact Quagmire run (Q2-Q4, z3 cross-check). The z3 timeouts are slow.
- Controls col_4/col_5 (double columnar). Until they pass, registry row #7 stays "probably negative".
- World Clock pre-1997 face list: blocked; needs the user's decision on contacting archives or authors.
- Masking lead L7: no new run. Single-letter masking (any recoding before the encipherment) composes into the families above.
  Position-changing masking breaks the stated crib positions unless Sanborn's positions refer to the ciphertext.
