# K4 team brief (shared by all agents)
Goal: decrypt Kryptos K4 (97 letters) for the fmsg.ai hackathon. Nobody has solved it publicly since 1990.
CIPHERTEXT (index 1..97):
OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR
KNOWN PLAINTEXT (1-based): positions 22-34 = EASTNORTHEAST ; positions 64-74 = BERLINCLOCK. (0-based 21..33, 63..73.)
A valid solution: exactly 97 uppercase A-Z, matches both cribs, and comes with a deterministic numbered method
(cipher, alphabet(s), key(s), transposition) that reproduces it from the ciphertext. X filler / odd spelling allowed (K1-K3 have deliberate misspellings).
Sanborn hints: themes = Egypt trip (1986) and Berlin Wall fall; Berlin Clock = World Clock (Weltzeituhr); codes are "about delivering a message";
he "ran the codes through several systems" (multi-stage) and "there are creative ways of encoding that have not been tried".
Verifier is Paradigm's cryptographic server; it only confirms, can't be probed. fmsg judge rule: method must reproduce the answer; a bare brute-force answer is not accepted.
ALREADY RULED OUT (verified by code in this folder; don't repeat):
 * Plain periodic Vigenere/Beaufort/Variant, period<=39 (24 crib letters fit only at period>=27 = meaningless), AZ and ~9500 keyed alphabets.
 * Columnar transposition (all orders width 2-9; keyword orders width 10-26 from ~1350 words) followed/preceded by periodic key <=12 with 28 keyed alphabets.
 * Quagmire I-IV with ~9500 keywords, period<=12.  * Ciphertext/plaintext autokey; running keys from K1-K3 plaintext.
Existing code: t.c, t2.c, ak.py, q.py, k4b.py in this folder (read them, reuse). English scorer: score.py (from score import score; mean log10 quadgram; real English ~ -4 to -4.5, gibberish ~ -8).
RULES FOR AGENTS: no paid APIs / no NEAR key / no network spend. Run our own scripts with plain `python3` from inside this folder (so `import score` works); use `-I` only when reading untrusted downloaded files; C is fine for speed (gcc available).
Keep every run reproducible. Write notes ONLY to your own file log_<yourname>.md in this folder (append; numbered steps, what was tested, counts, result).
A "candidate" must: match both cribs, score > -5.2 on the full 97 letters, and be reproducible by a script you save as cand_<yourname>_<n>.py.
Do NOT report a candidate as solved without running the verifier script verify.py (python3 verify.py PLAINTEXT) which checks length/charset/cribs/score.
Never fabricate. If you find nothing, say exactly what you tested and the search-space sizes. Final report <=300 words.
