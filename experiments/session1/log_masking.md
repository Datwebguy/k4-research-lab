# log_masking (masking/multi-stage agent)
1. kdata.py: K1-K3 cipher/plain strings (K3C multiset verified == K3P; K1C len63). K2C '?' replaced by true letters (KDQ..,UVHDW.. etc.).
2. mask_a.py / mask_a2.py: independent crib shifts -6..+6 (169 combos) x 19 alphabets (AZ + 18 keyed words) x Vig/Beau/Var x periods 1..20, key index by ciphertext pos (a) or by pos-shift (a2, nulls inserted after encryption). 192,660 configs each. Conflict-free with period<=13: 0.
3. mask_b.py: key = a[i%p]+b[i%q], p<q<=19, p+q<=24, 19 alphabets x 3 modes = 5,928 systems (shift 0). Consistent: only (11,13) KA-SHADOW alphabet, 24 unknowns vs 24 eqs (chance, 1/26 expected); decrypt gibberish. mask_b2.py.
4. mask_d.py: running key = K1/K2/K3 cipher or plain text (+concat, +reversed; 18 texts), alphabet triple (plain,cipher,key) in {AZ,KRYPTOS-KA}^3, 3 modes, 2nd-crib shift -6..6, all offsets: 3,440,736 configs; best <9 of 24 keystream matches.
5. (c) printed crib keystreams per word: no per-word constant/periodic structure. No candidate.
