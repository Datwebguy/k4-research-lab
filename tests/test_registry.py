import sqlite3, pytest
from k4lab import registry as R
def test_append_only_and_duplicate_check(tmp_path):
    c = R.connect(str(tmp_path / "r.db"))
    p = {"L": 5}
    assert not R.seen(c, "vig", "periodic", p)
    R.record(c, "t", "vig", "periodic", p, "0 hits", "rejected", space_size="1e6")
    assert R.seen(c, "vig", "periodic", p)
    with pytest.raises(sqlite3.IntegrityError):
        R.record(c, "t", "vig", "periodic", p, "again", "rejected")
    with pytest.raises(sqlite3.DatabaseError): c.execute("UPDATE experiment SET status='verified'")
    with pytest.raises(sqlite3.DatabaseError): c.execute("DELETE FROM experiment")
    with pytest.raises(ValueError): R.record(c, "t", "x", "y", {}, "r", "bogus")
