"""Usage: python scripts/query_registry.py [family-substring]  -- list recorded experiments."""
import sys; sys.path.insert(0, "src")
from k4lab import registry as R
c = R.connect(); q = sys.argv[1] if len(sys.argv) > 1 else ""
for r in c.execute("select id,agent,family,status,hypothesis,result from experiment where family like ? order by id", (f"%{q}%",)):
    print(f"#{r[0]} [{r[3]}] {r[2]} | {r[4]}\n     -> {r[5]}")
