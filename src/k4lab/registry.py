"""Append-only SQLite experiment registry. Rows are never updated or deleted; a new row supersedes an old one."""
import sqlite3, json, datetime, subprocess
STATUSES = ("not_tested","running","completed","rejected","inconclusive","promising","independently_reproduced","verified")
SCHEMA = """CREATE TABLE IF NOT EXISTS experiment(
 id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT NOT NULL, agent TEXT NOT NULL, family TEXT NOT NULL,
 hypothesis TEXT NOT NULL, params TEXT NOT NULL, space_size TEXT, result TEXT NOT NULL, status TEXT NOT NULL,
 script TEXT, code_version TEXT, notes TEXT,
 UNIQUE(agent, family, hypothesis, params));
CREATE TRIGGER IF NOT EXISTS no_update BEFORE UPDATE ON experiment BEGIN SELECT RAISE(ABORT,'append-only'); END;
CREATE TRIGGER IF NOT EXISTS no_delete BEFORE DELETE ON experiment BEGIN SELECT RAISE(ABORT,'append-only'); END;"""

def connect(path="experiments/registry.db"):
    c = sqlite3.connect(path); c.executescript(SCHEMA); return c

def _git():
    try: return subprocess.check_output(["git","rev-parse","--short","HEAD"],stderr=subprocess.DEVNULL,text=True).strip()
    except Exception: return None

def seen(c, family, hypothesis, params) -> bool:
    """Duplicate-work check: has this exact (family, hypothesis, params) been recorded (any agent)?"""
    return c.execute("SELECT 1 FROM experiment WHERE family=? AND hypothesis=? AND params=?",
                     (family, hypothesis, json.dumps(params, sort_keys=True))).fetchone() is not None

def record(c, agent, family, hypothesis, params, result, status, space_size=None, script=None, notes=None):
    if status not in STATUSES: raise ValueError(status)
    c.execute("INSERT INTO experiment(ts,agent,family,hypothesis,params,space_size,result,status,script,code_version,notes) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
              (datetime.datetime.now(datetime.timezone.utc).isoformat(), agent, family, hypothesis,
               json.dumps(params, sort_keys=True), space_size, result, status, script, _git(), notes))
    c.commit()
