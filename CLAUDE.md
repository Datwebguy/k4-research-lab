# K4 research lab: project instructions

Goal: decrypt Kryptos K4 for the fmsg.ai hackathon. **K4 is unsolved.** Never claim otherwise without full verification.
Ciphertext (97): see `datasets/ciphertext/k4.txt`. Known plaintext (1-based): 22-34 EASTNORTHEAST, 64-74 BERLINCLOCK.

## Hard rules
- No paid APIs or spend (no NEAR/OpenAI keys). No external messages, no fmsg submission, no pushes to other repos without the user.
- Commits/PRs: author is the user (`Datwebguy`); **no Claude/AI attribution lines or co-author trailers**.
- Never hardcode or force the known plaintext into a candidate. `k4lab.core.validate` only inspects.
- A candidate is NOT a solution because it matches the cribs or reads like English. It needs a deterministic, executable,
  independently re-implemented decryption of all 97 letters from the ciphertext (see verification-auditor).
- Check `python scripts/query_registry.py` before running an experiment; record every run, including negatives (`k4lab.registry`, append-only).
- Distinguish verified facts (we ran it) from README/web claims. Cite sources.

## Layout
`src/k4lab` (core, scoring, registry) - `tests/` (pytest) - `scripts/` - `experiments/session1/` (first session snapshot: logs `log_*.md`, C/Python searches) - `reports/`.
Setup: `python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.lock.txt && pip install -e . --no-deps`; test: `pytest -q`.

## Established so far (all in the registry)
Ciphertext IoC = 0.0361 (verified; 0/20000 English-like simulations that low) => no monoalphabetic substitution, with or without transposition. Pure transposition impossible (3 E's needed, 2 in ciphertext); >=3 alphabets needed; Playfair/Hill(2-4)/5x5-alphabet ciphers dead;
periodic and Gromark/Vimark families, columnar/route transpositions + periodic keys, stacked keys, clock/number-theme keys: all ruled out over stated ranges.
Open: non-periodic/unnamed key rules, irregular transposition/masking, two non-periodic layers, hand-made alphabets, World Clock city ring.
