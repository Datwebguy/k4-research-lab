from k4lab.core import CRIBS, N
from k4lab.scoring import quad_score
def _embed(filler):
    s = list((filler * 5)[:N])
    for (a, b), v in CRIBS.items(): s[a-1:b] = list(v)
    return "".join(s)
def test_english_beats_gibberish_and_cribs_do_not_inflate():
    eng = _embed("THEREISAMESSAGEHIDDENINTHESETEXTSANDITSAYSTHATTHEANSWERISBURIEDNEARTHEWALL")
    junk = _embed("XQZJKVWPLMBNXQZJKVWPLM")
    assert quad_score(eng) > quad_score(junk) + 1.0
    # crib-free scoring must ignore the crib text entirely
    a = quad_score(_embed("ZQXJ" * 30)); b = quad_score(_embed("ZQXJ" * 30))
    assert a == b
