# fmsg.ai hackathon: what the judge wants (read 2026-11-28 from https://fmsg.ai/hackathon, rules v2 dated 2026-11-27)

The game is **live** (it started 28 Nov 2026 09:00 UTC) and runs until solved. The puzzle is **Kryptos K4**. The page's ciphertext
equals `datasets/ciphertext/k4.txt` (we checked it). The page restates the cribs: 22-34 EASTNORTHEAST, 64-74 BERLINCLOCK (1-based).

## A valid entry
1. **The plaintext:** exactly 97 characters, A-Z only, no spaces or punctuation. It must be the decryption of that ciphertext.
2. **The method:** numbered steps that, when followed, produce the plaintext from the ciphertext. It must show the
   puzzle was *solved*. An answer found by "brute force, online, physically or otherwise" is not accepted.
3. **Delivery:** an fmsg message to `@hackathon_judge@fmsg.ai`, sent from the registered and confirmed fmsg address (or a sub-address).
   - The first correct entry by fmsg timestamp wins US$5,003. Validation may take days.
   - fmsg.ai forwards qualifying entries to Paradigm's verifier at its own cost.

## Fair play (rule 7)
- Do not attack or exploit fmsg.ai or other entrants.
- Do not try to obtain the solution except by solving. We therefore do not search for, read or use any claimed K4 plaintext,
  leaked strips (Smithsonian 2025), or the Paradigm archive contents.
- Do not probe the verifier.

## Hints the page repeats
- Egypt 1986, the fall of the Berlin Wall, the Berlin World Clock, and "delivering a message".
- Expect deliberate misspellings and X filler. Do not reject a candidate for odd spelling.

## What only the user can do
- Register and confirm an fmsg address with `@hackathon@fmsg.ai`. **Done:** the user is registered (2026-11-28). Only the registered person can win.
- Send the entry. CLAUDE.md forbids us from sending any submission or external message without the user.

## Consequence for models
The answer must be exactly 97 letters, so a "masking" step cannot delete letters from the plaintext. Fillers or nulls
can only be letters that stay in the plaintext (for example X padding, or positions the key skips). Models that shrink
the plaintext below 97 letters are out.

## Our gate before anything is shown to the user as a candidate
1. `python scripts/submission_check.py method.py PLAINTEXT` checks that the method has a `decrypt(ciphertext)` function.
   - The method must not hard-code the cribs or the answer.
   - The output must be 97 letters, A-Z only, with both cribs in place.
2. An independent re-implementation of the method (verification-auditor) must produce the same 97 letters.
3. Then the user writes the numbered method in plain words, from the same steps, and sends it.

Status: **no candidate exists.** K4 remains unsolved.
