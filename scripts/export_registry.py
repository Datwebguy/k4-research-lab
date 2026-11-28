"""Export the (untracked) SQLite registry to experiments/registry_export.jsonl so it is versioned. Run from repo root."""
import sys, json; sys.path.insert(0, "src")
from k4lab import registry as R
c = R.connect(); c.row_factory = None
cols = [d[1] for d in c.execute("pragma table_info(experiment)")]
with open("experiments/registry_export.jsonl", "w") as f:
    for r in c.execute("select * from experiment order by id"):
        f.write(json.dumps(dict(zip(cols, r))) + "\n")
print("exported", c.execute("select count(*) from experiment").fetchone()[0])
