"""Pre-submission gate for the fmsg.ai hackathon (rules v2, https://fmsg.ai/hackathon, read 2026-11-28).

The judge wants: exactly 97 characters, uppercase A-Z only, the decryption of the exact ciphertext, AND numbered
steps that produce it from the ciphertext. This script checks all of that mechanically:

  python scripts/submission_check.py path/to/method.py [PLAINTEXT]

`method.py` must define `decrypt(ciphertext: str) -> str` and must NOT contain the known plaintext words or the
claimed plaintext (it has to derive them). The script:
  1. runs decrypt() in a fresh interpreter (-I) on the ciphertext from datasets/ciphertext/k4.txt,
  2. checks length 97, A-Z only, both cribs at the stated positions,
  3. if PLAINTEXT is given, checks the output equals it exactly,
  4. refuses if the method source hard-codes EASTNORTHEAST / BERLINCLOCK / the claimed plaintext,
  5. prints SHA-256 of the output (for the record; the Paradigm verifier hashes the plaintext server-side).
Passing this gate does NOT mean the answer is right: it only means it is well-formed and reproducible.
A candidate must also pass an independent re-implementation (verification-auditor) before anyone submits.
Nothing here sends anything anywhere."""
import sys, subprocess, hashlib, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
CT = (ROOT / "datasets/ciphertext/k4.txt").read_text().strip()
CRIBS = {22: "EASTNORTHEAST", 64: "BERLINCLOCK"}   # 1-based start positions (fmsg page and Sanborn)

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    method = pathlib.Path(sys.argv[1]).resolve(); claimed = sys.argv[2].strip().upper() if len(sys.argv) > 2 else None
    src = method.read_text().upper(); ok = True
    for w in list(CRIBS.values()) + ([claimed] if claimed else []):
        if w in re.sub(r"[^A-Z]", "", src):
            print(f"FAIL: method source contains '{w[:20]}...' (must derive, not hard-code)"); ok = False
    code = (f"import sys,importlib.util;s=importlib.util.spec_from_file_location('m',{str(method)!r});"
            f"m=importlib.util.module_from_spec(s);s.loader.exec_module(m);print(m.decrypt({CT!r}))")
    r = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, timeout=600)
    if r.returncode: print("FAIL: method crashed\n", r.stderr[-2000:]); sys.exit(1)
    out = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""
    print("output:", out)
    if len(out) != 97: print(f"FAIL: length {len(out)} != 97"); ok = False
    if not re.fullmatch(r"[A-Z]*", out): print("FAIL: characters outside A-Z"); ok = False
    for s, w in CRIBS.items():
        got = out[s - 1:s - 1 + len(w)]
        if got != w: print(f"FAIL: crib at {s}: got {got!r}, want {w}"); ok = False
    if claimed is not None and out != claimed: print("FAIL: output differs from claimed plaintext"); ok = False
    print("sha256:", hashlib.sha256(out.encode()).hexdigest())
    print("GATE PASS (well-formed + reproducible; NOT proof of correctness)" if ok else "GATE FAIL"); sys.exit(0 if ok else 1)

if __name__ == "__main__": main()
