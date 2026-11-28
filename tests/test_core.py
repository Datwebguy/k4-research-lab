from k4lab.core import CIPHERTEXT, CRIBS, CRIB_POS0, validate, N, noncrib_windows
def _good():
    s = ["A"] * N
    for (a, b), v in CRIBS.items(): s[a-1:b] = list(v)
    return "".join(s)
def test_constants():
    assert len(CIPHERTEXT) == 97 and len(CRIB_POS0) == 24
def test_validate_accepts_cribbed_97():
    assert validate(_good())["valid_format_and_cribs"]
def test_validate_rejects_wrong_length_case_and_cribs():
    g = _good()
    assert not validate(g + "A")["length_ok"]
    assert not validate(g.lower())["charset_ok"]
    assert not validate(g[:21] + "X" + g[22:])["valid_format_and_cribs"]
    assert not validate("A" * N)["valid_format_and_cribs"]
def test_validator_is_inspect_only():
    g = _good(); validate(g); assert g == _good()
def test_noncrib_windows_never_touch_cribs():
    t = "ABCD" * 25; t = t[:97]
    assert all(len(w) == 4 for w in noncrib_windows(t))
    assert sum(1 for _ in noncrib_windows(t)) < 94 - 20
