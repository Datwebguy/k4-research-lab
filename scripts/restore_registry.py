"""Rebuild the (untracked) SQLite registry from experiments/registry_export.jsonl after a fresh clone.
Inserts only ids that are missing, so it is idempotent and never modifies existing rows. Run from repo root."""
import sys, json; sys.path.insert(0, "src")
from k4lab import registry as R
c = R.connect(); have = {r[0] for r in c.execute("select id from experiment")}; n = 0
for line in open("experiments/registry_export.jsonl"):
    r = json.loads(line)
    if r["id"] in have: continue
    cols = list(r); c.execute(f"insert into experiment({','.join(cols)}) values({','.join('?'*len(cols))})", [r[k] for k in cols]); n += 1
c.commit(); print("restored", n, "total", c.execute("select count(*) from experiment").fetchone()[0])
