# K4 research lab

Research record for Kryptos K4 (fmsg.ai hackathon). **K4 is not solved**; nothing here is a candidate solution.

- `datasets/ciphertext/k4.txt` : the 97-letter ciphertext
- `reports/OPEN_SOURCE_TOOL_AUDIT.md` : tool/repo audit (README-level evidence, labelled as unverified by execution)
- `scripts/crib_conflict.py` : OR-Tools proof that the 24 known letters need >= 3 substitution alphabets
- `experiments/session1/` : snapshot of the first multi-agent session: shared `BRIEF.md`, per-agent logs (`log_*.md`),
  search scripts (Python/C) and small result files. Compiled binaries and caches are not tracked; rebuild with gcc.
  `verify.py` / `score.py` there are a weak format+crib+quadgram check: **a high score is not proof** (free-alphabet
  overfits pass it). Treat any candidate as unverified until its full method is reproduced independently.

Setup: `python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.lock.txt`
