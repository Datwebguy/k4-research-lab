# Open-source tool audit (Milestone 1)

Status date: 2026-11-28. **Evidence level matters here.** For the three Kryptos/cryptanalysis repositories I read the
public GitHub page and README (via web scrape). I did **not** clone them, read their source, run their tests or run their
code. So every capability below is "claimed by the README", not "verified". Library entries marked *installed* were
installed into `.venv` and import-tested. Anything not investigated is listed as such, not guessed.

## 1. Environment (inspected)
4 CPU cores, 15 GB RAM, no GPU observed. Python 3.13, gcc 13.3, Rust/cargo present, Node 22. No Sage, no CrypTool.
Git branch `ccr-3727cd77-e9awav`. Outbound network via proxy; public corpora (Gutenberg, one raw GitHub file) returned 404/503.
Hard constraint from the user: **no paid API spend** (so no LLM-in-the-loop search, no NEAR/OpenAI key use).
Session GitHub scope is limited to `datwebguy/myportfolio`, so I have **not** attempted to clone the third-party repos.

## 2. Dedicated Kryptos / cryptanalysis projects
| Tool | Repo | Licence | Activity (page) | Claimed capability | Fit for us | Decision |
|---|---|---|---|---|---|---|
| Decipher | matthewdgreen/decipher | GPLv3 | 46 stars, 2 contributors, commits to Sep 2026, "1753 tests passed" (commit msg) | Classical-cipher solver: mono/homophonic, periodic polyalphabetic, **blind Quagmire III keyword recovery (K1/K2 class)**, transposition incl. K3-class, substitution+transposition pipelines; Rust-accelerated simulated annealing; statistical diagnosis; ships an MCP server; works without an API key for local solving | Strong *engine* for solving once the cipher family is right; K4 is outside its "known" families, so mostly useful as an independent cross-check (K1-K3 replay, IC diagnosis, SA kernel) | **Test further** (clone in isolation, run `decipher diagnose` on K4, run its K1/K2/K3 benchmarks as controls). GPLv3: use as a tool, do not copy code into our lab |
| nitsuah/kryptos | nitsuah/kryptos | MIT | 2 stars, 11 contributors, commits to Oct 2026 | Cipher library (Vigenere, Quagmire I-IV, Beaufort, Autokey, **Gromark, Vimark**, RunningKey, Columnar, Hill, Playfair, Bifid, Trifid, ADFGVX, ...), **hypothesis ledger with eliminated/statistical/open tags, each elimination with a positive control**, 26 ledger entries, `K4_NEGATIVE_SPACE.md` | Closest match to our goal: it is the public record of what is dead. Its elimination list overlaps heavily with what our 7 agents just re-derived, which is independent confirmation | **Adopt as reference / test further** (read its ledger + negative-space doc; reuse as independent implementation for cross-checks) |
| k4_cipher | mruckman1/k4_cipher | no licence seen | 0 stars, 2 commits (Jun 2026) | Library + experiments; documented runs used paid LLM calls ($25 + $45-49 batches; ShinkaEvolve LLM mutation search); reports zero positive hits | Its approach (LLM plaintext/cipher guessing) costs money and found nothing; its structural analysis ideas may be useful | **Reject** for adoption (cost, no licence, low maturity); read its paper for ideas only |

### What these READMEs say about K4 (claims, not verified by me)
* nitsuah/kryptos: K4 index of coincidence 0.0361 (random 0.0385, English ~0.066), so at least one layer flattens frequencies.
  Eliminated over stated ranges (each with positive controls): periodic keys to period 26 (Vig/Beau/Var/KRYPTOS-Q3), sum of two periodic keys p1+p2<=24, autokey, linear/progressive/digit/recurrence/dial keys,
  Quagmire I-IV over a 231,933-word dictionary, periodic key over any mixed alphabet, K3-style grids/routes, columnar widths 2-14 with periodic keys, Hill 2x2-4x4, nulls between cribs.
  **Still open:** irregular transpositions (disrupted columnar, keyed routes, grilles), masking that inserts/drops letters, two non-periodic layers, unnamed key rules, Hill >=6x6, per-letter lookups from the Berlin Weltzeituhr city ring (needs photographs).
* mruckman1/k4_cipher: the 24 crib letters force a conflict-graph chromatic number of 3, i.e. **at least 3 distinct alphabet permutations**, and 88 Sanborn-context keyed alphabets fail to cover 7 of 24 cribs, so some alphabets must be hand-crafted. (A single claim from a README; we should re-derive it before relying on it.)
* Both state the plaintext is held privately (a Nov 2025 auction is cited), so no repo contains the answer; no one has a public solution.

## 3. Multi-agent orchestration
| Tool | Status | Decision |
|---|---|---|
| Claude Code native subagents | **Used in this session:** 7 agents ran in parallel with shared files and logs and returned structured reports | **Adopt** (already works, no extra dependency or cost) |
| LangGraph, CrewAI, AutoGen, PydanticAI | **Not investigated yet.** I have no evidence of a measurable advantage | **Defer.** Not adopted; revisit only if native subagents hit a concrete limit (e.g. durable multi-day scheduling) |

## 4. Classical cryptanalysis libraries
CrypTool, PyCipher and similar: **not investigated yet.** Our own scripts plus nitsuah/kryptos and Decipher already cover the standard families; independent re-implementation inside the lab is preferred for verification anyway.

## 5. Maths / constraint solving (installed and import-tested in `.venv`)
| Library | Version | Use | Decision |
|---|---|---|---|
| NumPy / SciPy / SymPy | 2.5.5 / 1.18.1 / 1.14.0 | arrays, optimisation, modular algebra | **Adopt** |
| z3-solver | 5.4.1 | encode crib constraints, test model feasibility (SAT/SMT) | **Adopt**; first target: re-derive the "chromatic number 3" claim |
| OR-Tools | 9.15 | CP-SAT permutation / assignment search | **Adopt** (test on transposition feasibility) |
| Numba | 0.68.1 | JIT speed for scoring loops | **Adopt** (benchmark before replacing C) |
| SageMath, fpylll | not installed | lattice / heavy algebra | **Defer** (no concrete use yet) |

## 6. Language scoring
| Tool | Status | Decision |
|---|---|---|
| wordfreq 3.1.1 | installed | **Adopt** to build better n-gram/word scoring than our home-made quadgram table |
| NLTK / spaCy / LLM scoring | not installed / not evaluated | LLM scoring costs money -> **reject for now**; scorer output is a *ranking aid, never proof* |
| Our `score.py` | home-made from a 10k-word list; weak | **Replace** with a better table (needs corpus; Practical-Cryptography quadgrams are shipped inside nitsuah/kryptos per its README, licence to check) |

## 7. Search and optimisation
Simulated annealing / hill climbing exist in Decipher (Rust) and nitsuah/kryptos; our own C kernels already do exhaustive crib-filtered searches (hundreds of millions of configs). No GPU available -> GPU libraries **rejected** for now. Multiprocessing on 4 cores is the practical ceiling.

## 8. Experiment management
SQLite (stdlib) is enough for the experiment registry; DuckDB 2.0.1 installed for analytical queries over results; Git for versioning. MLflow / DVC: **rejected** (overhead not justified for a few hundred experiments).

## 9. Selected stack (evidence-based)
Python 3.13 + NumPy/SciPy/Numba, C for hot loops, Z3 + OR-Tools for constraint feasibility, SQLite (+DuckDB) for the registry,
Claude Code subagents for orchestration, Decipher and nitsuah/kryptos as *independent external references*, wordfreq for lexical scoring.

## 10. Open issues / next
1. Decide whether to attempt cloning the two external repos (needs a green light because session GitHub scope is limited to this repo); otherwise work from READMEs and the pages they link.
2. Re-derive, with Z3, the crib-conflict claims (chromatic number >= 3 alphabets, parity invariant) so they become our own verified constraints.
3. Port our existing scripts (`scratchpad/k4/`) into `src/` with tests; build the experiment registry (Milestone 3).
4. Result of the Gromark/generated-key agent is pending.
