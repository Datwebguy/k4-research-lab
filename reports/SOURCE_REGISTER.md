# K4 Source Register: structural evidence, graded by reliability

Compiled 2026-11-28 by the source-evidence researcher. **K4 is unsolved.** This register holds only
structural evidence (layout, construction, method statements). It records no claimed K4 plaintext.
It extends `experiments/session1/log_researcher.md` and does not repeat it: Bean 2021 statistics,
the clue chronology and KryptosBot/Paradigm/fmsg facts are already logged there.

## Reliability grades

| Code | Meaning |
|---|---|
| **S-P** | Sanborn primary: his own signed letter, or a direct quote in a named interview |
| **S-R** | Sanborn reported: notes taken by people present (dinner or lunch notes, blog comments) |
| **E-P / E-R** | Scheidt: primary quote / reported |
| **OC** | Official clue (crib released by Sanborn) |
| **PF** | Documented physical fact: transcription consensus, photographs, rubbings |
| **M** | Our own computation from the PF transcription; reproducible with the snippet in section 2 |
| **HF** | Historical fact (about the World Clock) from encyclopedic or official sources |
| **RI** | Researcher interpretation |
| **SP** | Speculation |

---

## 1. Register table

| # | Claim | Exact quote or measurement | URL | Date | Grade |
|---|---|---|---|---|---|
| 1 | The cipher side has 28 carved lines, 869 characters: 865 letters plus 4 `?` | Elonka transcript (28 lines); Wikipedia: "869 characters in total: 865 letters and 4 question marks" | https://www.elonka.com/kryptos/transcript.html ; https://en.wikipedia.org/wiki/Kryptos | page 2003-2024; wiki rev. 2026 | PF |
| 2 | The transcript is accurate. The CIA's text has errors elsewhere, but its K4 rows match the transcript | FAQ: "Accurate transcripts on the web ... Elonka's transcript and John Wilson's transcript". The CIA page's K4 lines are identical to Elonka's (checked by eye) | https://www.elonka.com/kryptos/faq.html ; https://www.cia.gov/legacy/headquarters/kryptos-sculpture/ | FAQ 2020-07-13 | PF |
| 3 | No K4 letter is disputed. K4 is identical on Kryptos and on both passes of the Antipodes sculpture | KryptosBot: "K4 ciphertext — identical on BOTH sculptures ... four-source match"; Elonka, Wilson, CIA and Wikipedia agree | https://github.com/jcolinpatrick/kryptos/blob/main/docs/two_ground_truths.md | 2026 | PF (Kryptos); RI (Antipodes check by a third party) |
| 4 | K4 line breaks: line 25 ends `?OBKR`; lines 26-28 hold 31 letters each | L25 `ECDMRIPFEIMEHNLSSTTRTVDOHW?OBKR`; L26 `UOXOGHULBSOLIFBBWFLRVQQPRNGKSSO`; L27 `TWTQSJQSSEKZZWATJKLUDIAWINFBNYP`; L28 `VTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR`. 4+31+31+31 = 97 | transcript (row 1) | — | PF + M |
| 5 | K4 index-to-row map (1-based) | 1-4 → L25 cols 28-31; 5-35 → L26 cols 1-31; 36-66 → L27; 67-97 → L28 | — | — | M |
| 6 | EASTNORTHEAST (22-34) sits entirely inside line 26. BERLINCLOCK (64-74) straddles the L27/L28 break | 22-34 = L26 cols 18-30. BER (64-66) = L27 cols 29-31; LINCLOCK (67-74) = L28 cols 1-8 | — | — | M |
| 7 | Carved line lengths vary from 29 to 33 characters. The panel is justified, so letter index does not line up with physical column | Line lengths, L1..L28: 32,31,31,30,31,32,31,31,32,31,30,31,31,31,32,30,31,30,32,30,32,31,33,29,31,31,31,31 | transcript | — | M |
| 8 | The top-left plate (L1-14, K1+K2) holds 435 characters; the bottom-left plate (L15-28, K3+K4) holds 434 | 435 / 434 (my count; matches Wilson's "435 chars top left / 434 chars bottom left") | https://web.archive.org/web/20161203071903/http://www.austininc.com/SciRealm/KryptosDetails.html | 2016 snapshot | PF + M |
| 9 | Without the K3/K4 `?`, the cipher side is exactly 28 x 31 | 869 - 1 = 868 = 28 x 31 | — | — | M (could be coincidence) |
| 10 | `?` positions on the cipher side (1-based over all 869) | 101, 227, 289 (in K2) and 772, which is the K3/K4 boundary at L25 col 27 | — | — | M |
| 11 | The `?` before OBKR is not part of K4 | Sanborn "would only commit to the fact that K4 is exactly 97 characters long, and that BERLIN is plaintext that starts at exactly the 64th character" | https://scienceblogs.de/klausis-krypto-kolumne/2019/03/15/cnn-documentary-about-kryptos-a-making-of-report-with-many-photographs/ | lunch 2019-03; posted 2019-03-15 | S-R (Elonka's notes) |
| 12 | "YAR" in line 15 is raised. Line 15 is the first line of the K3+K4 plate | Elonka: in "ENDYAHROHN..." the "Y", "A", and "R" are "a couple centimeters out of alignment" (rubbings 2002). Wikipedia: "the only characters on the sculpture in superscript". Wilson: "DYAHR are partially indented". Positions L15 cols 4, 5, 7 | https://www.elonka.com/kryptos/ (rubbings ahr.jpg, ndy.jpg) | 2002-10-18 | PF |
| 13 | No physically anomalous letters are reported inside K4 | Elonka: "All the other rows on the sculpture seemed to be properly aligned" | https://www.elonka.com/kryptos/ | 2002 | PF (absence of report, not proof) |
| 14 | Tableau construction: header and footer ` ABCDEFGHIJKLMNOPQRSTUVWXYZABCD` (30 letters). Lines 2-27 are labelled A-Z in standard order; each body is 30 letters of `KRYPTOSABCDEFGHIJLMNQUVWXZ` cyclically shifted, with shift k for label number k (A=0) | Verified for all 26 rows by script; total 867 letters | transcript; Wikipedia ("867 letters") | — | PF + M |
| 15 | The tableau's only anomaly is an extra `L` at the end of row N (tableau line 15) | Row N = `NGHIJLMNQUVWXZKRYPTOSABCDEFGHIJL` (32 characters; expected 31). The last column then reads H, I, L, L down lines 13-16 ("HILL") | transcript; Wikipedia; Bauer-Link-Molle, Cryptologia 40(6) 2016 | — | PF + M |
| 16 | The extra L and the raised YAR are on the same physical line (15) of the screen | Cipher L15 `ENDYAHROHN...`; tableau L15 = row N. Elonka: "the same line, by the way, that has the out of alignment letters" | https://www.elonka.com/kryptos/sanborn/antipodes.html | 2005 update | PF + M |
| 17 | Status of the extra L: Sanborn's own words are not on record | Sanborn left it off the small models he sold (Wikipedia). Bean finds no Sanborn source for "accidental" and attributes it to a mis-cited 2014 Wired article. 2005 dinner notes (Gwyn, Hanson, Siegal) call it a probable production error | https://kryptos.richardbean.id.au/kryptos-2018.htm | 2018 | RI / S-R |
| 18 | The tableau is cut to read correctly only from the back | CIA: "this chart has been intentionally flipped so it can only be read from the back of the sculpture" | https://www.cia.gov/legacy/headquarters/kryptos-sculpture/ | current page | PF (official description) |
| 19 | K4's lines sit beside tableau lines 25-28: rows X, Y, Z and the footer | Cipher L25-28 beside tableau `XWXZK...`, `YXZK...`, `ZZKR...`, ` ABCD...ABCD` | — | — | M |
| 20 | The text was written to fill the panel exactly, so plaintext lengths were tuned | "when I wrote the plaintext sections K1-K4 I had to be sure that the words and the coded letters would fit on the curved copper panel, justified margin to margin top to bottom, so I made multiple versions of the text, with different lengths and coding. Only a couple survive today, and both are in the auction." | https://www.documentcloud.org/documents/26229389-adobe-scan-nov-12-2025/ | 2025-11-12 | S-P (signed letter; quoted from an OCR'd scan, spacing restored) |
| 21 | K5 shares K4's coding family and places BERLINCLOCK at the same positions | "[K5 is 97] characters long, has a similar coding system to K4, has the words BERLINCLOCK in the same position as in K4" | same letter | 2025-11-12 | S-P |
| 22 | K5 is not on the CIA screen | "since the K5 code is not physically on the serpentine screen at CIA a copy of it will however be accessible to the public and be located in a public space" | same letter | 2025-11-12 | S-P |
| 23 | The "key" is a method, and the method is more than a keyword | "The scrambled plaintext was found, but without the coding method or key, this is a very important distinction. The method of decryption also known as the Key is in this auction and is still very much a secret." | same letter | 2025-11-12 | S-P |
| 24 | The BERLINCLOCK is the World Clock, named as a place in the 1989 story | "The Berlin Clock in K4 is the World Clock in Berlin that was the gathering place for the crowds that brought down the Berlin wall." | same letter | 2025-11-12 | S-P |
| 25 | Two events shaped the plaintext | "Two events had a significant role to play while I was writing the plaintext of Kryptos in 1988. The first was my second trip to Egypt in late 1986, and the second was the fall of the Berlin Wall." (The Wall fell in Nov 1989, so the writing ran past 1988 or the date is loose.) | same letter | 2025-11-12 | S-P |
| 26 | Theme of the whole installation | "The Codes of Kryptos from the morse code at the beginning through K5 are about delivering a message." | same letter | 2025-11-12 | S-P |
| 27 | Sanborn deflects the idea of a mathematical method | "Who says it is even a math solution?" and "I was fortunate not to understand mathematics, probably in my ability to make the code." | https://www.scientificamerican.com/article/cia-kryptos-puzzle-creator-releases-final-clues/ | 2025-11-12 | S-P (via reporter's quote) |
| 28 | K4 plaintext is an instruction, and may involve other parts of the installation | WIRED (Levy): "Sanborn has indicated that the text of K4 is actually an instruction for how to solve it, and it may well involve other parts of the installation besides the S-shaped metal sculpture"; "attaining that complete solution does not require physical access to CIA grounds" | https://www.wired.com/story/jim-sanborn-auctions-kryptos-key/ | 2025-08-14 | S-R (reporter's paraphrase) |
| 29 | K5 is the continuation | "I have said before, even when K4 has been solved, its riddle will persist as K5." | https://www.elonka.com/kryptos/OpenLetterAug2025.html | 2025-08-14 | S-P |
| 30 | Sanborn calls the Smithsonian find "discovered, not solved" | "What they found was scrambled text, and not by solving the cryptogram. They did not solve K4 and they certainly did not find the key." The strips were "taped together out of order" in 1990 for CIA content review | https://content.rrauction.com/kryptos-k4-discovered-not-solved-heres-what-actually-happened/ | 2025-10-23 | S-P (quoted by the auction house, which has an interest in the sale) |
| 31 | Cribs are tied to absolute ciphertext positions | 2020: "plaintext in positions 26 through 34 was NORTHEAST"; the 2010 verifier asks "What do you have in letter-position 27?"; 2019: "BERLIN is plaintext that starts at exactly the 64th character" | https://www.wired.com/story/plaintext-kryptos-code-artificial-intelligence/ ; https://kryptools.com.about.ag/hints.htm (NYT 2010-11-21) | 2010, 2019, 2025-03 | OC / S-P |
| 32 | Per-letter correspondence: two differing accounts | Bogart (2019 lunch): "BERLINCLOCK in plain matches directly with NYPVTTMZFPK. It is a one-to-one match ... plain B ... out pops a cipher N". Elonka (same lunch): when pressed on K1-style versus K3-style mapping, Sanborn "backed off" | scienceblogs.de post above (comment 4 and Elonka's notes) | 2019-03 | S-R (two attendees disagree) |
| 33 | Sanborn did not understand the term "masking" | "Jim was confused when we mentioned masking technique, evidently it's something that Ed said that Jim didn't understand" | scienceblogs.de post above | 2019-03 | S-R |
| 34 | K1-K3 solutions are not needed for K4; no special book is needed | "When asked whether it was necessary to know the solutions to K1-K3 in order to solve K4, Jim said no." "It's not necessary to have a particular book to solve K4, just 'to be able to read'." | scienceblogs.de post above | 2019-03 | S-R |
| 35 | A near-miss submission was right in only a few positions | "it only had a few of the characters in the correct position, I think it was luck, not craft" | scienceblogs.de post above (comment 27) | 2019 | S-R (anonymous commenter; weak) |
| 36 | Earlier text holds instructions for later text; mistakes are deliberate | "most of my things are rife with mistakes on purpose"; "I have left instructions in the earlier text that refer to later text"; "five or six" techniques; "I did use some matrix codes Ed gave me, and I have also designed visual systems for encoding" | Wired 2005-01-20 via https://kryptools.com.about.ag/hints.htm | 2005-01-20 | S-P |
| 37 | Scheidt: the fourth process masks English | "the last process, I masked the English language so it's more of a challenge"; "you need to solve the technique first and then go for the puzzle"; "The masking technique may not be known"; "since he's the one who had the chisel in his hands, there could be some changes" | Wired 2005-01-21 via kryptools page; https://web.archive.org/web/20130417011958/http://www.wired.com/culture/lifestyle/news/2005/01/66359 | 2005-01-21 | E-P |
| 38 | Scheidt (via reporter) on masking the frequency advantage | NPR: "Scheidt says in part four he deliberately masked that advantage [E vs Z frequencies]" | NPR 2005-06-09 via kryptools page | 2005-06-09 | E-R |
| 39 | Scheidt: more than one stage; not mathematical; simple | 2015: "[he] would consider [K4 encryption] [to be] more than one stage" (Schmeh 2015). 2011 Zola dinner: "not mathematical ..., it is simple, can be remembered, and executed years later when used with the correct key word/s" (Hannon 2011). "K4 cryptography is similar to what would be provided agents or pilots in case of capture" | Bean HistoCrypt 2021, https://richardbean.id.au/papers/histocrypt2021-may.pdf | 2011, 2015 | E-R (dinner and workshop notes) |
| 40 | Scheidt 2020 on "language base" and "mask" | "if you can change the language base then it becomes in my favor and not your favor of trying to break it. It becomes more of a challenge now, when it was used as the mask it was current, 2020 secret." (Jacobs 2020 transcript) | Bean 2021 (as row 39); original on kryptos.groups.io (members only) | 2020 | E-R |
| 41 | Scheidt said "98 characters left" | Bean: "Ed Scheidt in Wired did say once there were 98 characters left". This presumably counts the `?` | https://kryptos.richardbean.id.au/kryptos-2018.htm | 2005 (cited 2018) | E-R |
| 42 | CIA official description of the method | "The artist used this 'chart' system, in combination with matrix coding systems, to encipher the first three encoded texts"; K4 "utilizes a more difficult cryptographic code"; "exactly 1,735 alphabetic letters" (this conflicts with 865 + 867 = 1,732) | https://www.cia.gov/legacy/headquarters/kryptos-sculpture/ | current | PF (official, but the FAQ warns of known errors) |
| 43 | World Clock geometry: a 24-sided drum, one side per main time zone, a rotating hour ring, and an orrery on top | "dreigeteilter Zylinder ..., dessen Grundfläche 24 Ecken und Seiten aufweist. Jede der 24 Seiten entspricht einer der 24 Haupt-Zeitzonen ... In diesem Zylinder dreht sich ein Stundenring"; the planets turn "einmal pro Minute"; a compass-rose mosaic sits underneath | https://de.wikipedia.org/wiki/Weltzeituhr_(Alexanderplatz) | rev. 271658558 (2026) | HF |
| 44 | City names were changed in 1997, so Sanborn's 1988-90 clock is the pre-1997 state | 1997 restoration: "Städtenamen wie Leningrad in Sankt Petersburg und Alma Ata in Almaty aktualisiert ... Bratislava ... in Pressburg geändert ... 20 neue Städte wurden hinzugefügt und die Zuordnung von Städten zu Zeitzonen geändert (Beispiel Kiew)" | de.wikipedia (as row 43) | 2026 | HF |
| 45 | Original city count is disputed: 80 or 97 | Official site: "ihren ursprünglich 80 Städtenamen aus allen 24 Zeitzonen". A 2019 B.Z. interview with designer Erich John reportedly says "97 originally mentioned cities" (relayed by a researcher; I did not read the B.Z. page itself). Today: 146 names plus the Datumsgrenze (date line) | http://www.weltzeituhr-berlin.de/die-urania-weltzeituhr ; https://github.com/nitsuah/kryptos/blob/main/docs/analysis/K4_WORLD_CLOCK_HISTORICAL_SOURCES.md | 2019 / 2026 | HF (80) / RI (97, unchecked) |
| 46 | 2017-state face list (upper and lower plates per UTC zone, -8 to +12) | Full table in section 4; -12..-9 unreadable | https://github.com/zeyeteam-debug/kryptos-k4-eliminations (README section 11) | 2026 | RI (photo transcription, partly uncertain) |
| 47 | Provisional reading of plates in a 1970 photo | Includes LENINGRAD, MOSKAU; KOPENHAGEN, LONDON, WIEN, ROM, BELGRAD, TUNIS on one lower plate, so London sat in the +1 group in 1970, matching British Standard Time 1968-71 | nitsuah historical-sources doc (row 45); Fortepan 60040 on Commons | 2026-10-22 | RI (preview-resolution reading) |
| 48 | Earlier remark on the clock | 2014: "You'd better delve into that particular clock" and "There are several really interesting clocks in Berlin" | NYT 2014-11-20 via Wikipedia and Bean | 2014-11-20 | S-P |
| 49 | Misspelling mechanics in K1-K3 (for analogy) | IQLUSION comes from keyword PALIMPCEST (coding chart line 7, col 26). UNDERGRUUND: the chart has E, the copper has R (a cutting error). K2's dropped S, marked "could take out" on the chart, yields IDBYROWS | Wikipedia (citing the NYT 2010 coding charts); KryptosBot anomaly registry | 2010 / 2026 | PF (charts) / RI |
| 50 | Antipodes differs from Kryptos in sequence and marks | Antipodes order: K3, K4, space, K1-K4, K1, K2 (truncated). Two dots at the WW location. YAR and the extra L do not appear there | https://www.elonka.com/kryptos/sanborn/antipodes.html | 2005-06-20 | PF |

---

## 2. Carved panel holding K4 (lines 15-28 of the cipher side)

I verified this transcript against two independent transcriptions (Elonka and Wilson) and the CIA's text version.
The line numbers are physical carved lines. The K3/K4 plate starts at line 15.

```
L15 ENDYAHROHNLSRHEOCPTEOIBIDYSHNAIA   (32)  <- Y,A,R (cols 4,5,7) raised; tableau L15 = row N with the extra L
L16 CHTNREYULDSLLSLLNOHSNOSMRWXMNE     (30)
L17 TPRNGATIHNRARPESLNNELEBLPIIACAE    (31)
L18 WMTWNDITEENRAHCTENEUDRETNHAEOE     (30)
L19 TFOLSEDTIWENHAEIOYTEYQHEENCTAYCR   (32)
L20 EIFTBRSPAMHHEWENATAMATEGYEERLB     (30)
L21 TEEFOASFIOTUETUAEOTOARMAEERTNRTI   (32)
L22 BSEDDNIAAHTTMSTEWPIEROAGRIEWFEB    (31)
L23 AECTDDHILCEIHSITEGOEAOSDDRYDLORIT  (33)
L24 RKLMLEHAGTDHARDPNEOHMGFMFEUHE      (29)
L25 ECDMRIPFEIMEHNLSSTTRTVDOHW?OBKR    (31)  K4 #1-4 = cols 28-31; '?' at col 27 (K3 ends col 26)
L26 UOXOGHULBSOLIFBBWFLRVQQPRNGKSSO    (31)  K4 #5-35; EASTNORTHEAST = cols 18-30 (#22-34)
L27 TWTQSJQSSEKZZWATJKLUDIAWINFBNYP    (31)  K4 #36-66; BER = cols 29-31 (#64-66)
L28 VTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR    (31)  K4 #67-97; LINCLOCK = cols 1-8 (#67-74)
```

Physical caveats. Lines are justified to the panel width, so a 29-letter line and a 33-letter line span the
same width, and vertical alignment between lines is not given by letter index. The screen is curved into an S.
Whether letters in lines 26-28 stack in physical columns is not documented in anything I could read; it would need
photographs (Elonka's 2019 set of more than 1,000 photos is not public). The W positions in K4 (1-based) are
21, 37, 49, 59 and 75.

Reproduce with (`left.txt` = the 28 lines above, from transcript L1):

```python
rows=open('left.txt').read().split(); k4=''.join(rows[24:]); k4=k4[k4.index('OBKR'):]; assert len(k4)==97
```

## 3. Tableau (right half)

- **Line 1 and line 28:** a leading space, then `ABCDEFGHIJKLMNOPQRSTUVWXYZABCD` (30 letters).
- **Lines 2-27:** label letter L (A..Z in standard order), then 30 letters `KA[(k+j) mod 26]` for j = 0..29,
  where `KA = KRYPTOSABCDEFGHIJLMNQUVWXZ` and k = index of L in A-Z.
- **Anomaly:** row N (line 15) has a 31st body letter `L`, for 867 letters in total. No other row deviates; I checked all 26.
- **"HILL":** the last column, lines 13-16, reads H, I, L, L.
- **Orientation:** the tableau is cut to read correctly from the back (CIA description).
- **Doug Gwyn's 1999 transcript:** it lacks the extra L. That is the "one error on the tableau side" noted by Elonka.

## 4. World Clock (Urania-Weltzeituhr, Alexanderplatz)

**Verified structure (HF).**
- 24 sides, one per main time zone. Each side has an upper and a lower plate of city names, separated by the
  rotating hour ring.
- An orrery on top turns once per minute. A compass-rose mosaic is set into the ground below.
- Inaugurated in 1969. Sources give 30 Sep or 7 Oct; the date is disputed.
- Designer: Erich John. Restored Oct-Dec 1997.
- Today the plates carry 146 places plus the date line. The original count is "80" according to the official site;
  a 2019 interview reportedly gives "97".

**2017-state transcription** (zeyeteam README section 11; RI). Upper plate / lower plate, read top to bottom:

| UTC | Upper plate | Lower plate |
|---|---|---|
| -12..-9 | unreadable (NOME, FAIRBANKS, ANCHORAGE, HONOLULU per other sources) | unreadable |
| -8 | VANCOUVER, DAWSON, SAN FRANCISCO, LOS ANGELES | blank |
| -7 | EDMONTON, DENVER | blank |
| -6 | NEW ORLEANS, MEXIKO-STADT | GUATEMALA-STADT, MANAGUA, GALÁPAGOS I. |
| -5 | MONTREAL, WASHINGTON, NEW YORK, HAVANNA | PANAMA, SANTAFÉ DE BOGOTÁ, QUITO, LIMA |
| -4 | HALIFAX | CARACAS, LA PAZ, ASUNCIÓN, SANTIAGO DE CHILE |
| -3 | WESTGRÖNLAND | BRASILIA, RIO DE JANEIRO, SÃO PAULO, MONTEVIDEO, BUENOS AIRES |
| -2 | OSTGRÖNLAND | unreadable |
| -1 | AZOREN | KAP VERDE |
| 0 | REYKJAVIK, DUBLIN, LONDON, LISSABON, MADEIRA, BISSAU | CASABLANCA, CONAKRY, DAKAR, BAMAKO, ACCRA |
| +1 | AMSTERDAM, BERLIN, BRÜSSEL, BUDAPEST, MADRID, PARIS, PRAG, STOCKHOLM, WARSCHAU | OSLO, KOPENHAGEN, WIEN, BERN, PRESSBURG, BELGRAD, ROM, TUNIS, KINSHASA |
| +2 | HELSINKI, RIGA, TALLINN, WILNA, MINSK, KIEW, BUKAREST, SOFIA, NIKOSIA | ANKARA, ISTANBUL, ATHEN, TEL AVIV, JERUSALEM, BEIRUT, DAMASKUS, KAIRO, KAPSTADT |
| +3 | MURMANSK, ST. PETERSBURG, MOSKAU | TEHERAN (+30'), BAGDAD, ADEN, SANAA, ADDIS ABEBA, MOGADISCHU, DARESSALAM, ANTANANARIVO, KUWAIT |
| +4 | NISCHNIJ NOWGOROD, WOLGOGRAD, BAKU, TIFLIS, ERIWAN | KABUL (+30'), MAURITIUS |
| +5 | JEKATERINBURG, ASCHGABAT, BISCHKEK, DUSCHANBE | NEW DELHI (+30'), KARACHI, COLOMBO (+30') |
| +6 | OMSK, ALMATY, TASCHKENT, NOWOSIBIRSK | RANGUN (+30'), DHAKA |
| +7 | KRASNOJARSK | HANOI, BANGKOK, PHNOM PENH, JAKARTA |
| +8 | IRKUTSK, ULAN-BATOR | PEKING, SHANGHAI, MANILA, PERTH, HONGKONG, KUALA LUMPUR, SINGAPUR |
| +9 | JAKUTSK | PJÖNGJANG, TOKYO, SEOUL |
| +10 | CHABAROWSK, WLADIWOSTOK | SYDNEY, CANBERRA, MELBOURNE |
| +11 | MAGADAN, SACHALIN | blank |
| +12 | KAMTSCHATKA | DATUMSGRENZE, WELLINGTON |

**Pre-1997 (the 1988-90 state Sanborn would have known) is not obtainable.** What is known about it:
- Names then included LENINGRAD, ALMA ATA, BRATISLAVA and probably GORKI.
- TEL AVIV, JERUSALEM, KAPSTADT, ISTANBUL and OSLO were added in 1997. ATHEN was added or re-engraved in 1985.
- Kiew sat in the Moscow-time zone.
- London was on a +1 plate in 1970.

**Sources tried:**
- de.wikipedia (no per-face list).
- Official site: both the history page and the places map, which is a modern alphabetic Google My Maps list with no zone order.
- notouristinfo.com (counts only).
- Wikimedia Commons file names: Fortepan 60040 (1970, 4955x5000 px), Blobelt 1970, and Bundesarchiv images from 1970, 1980, 1984 and 1990.
  All are cited by nitsuah; I did not inspect the images myself.
- KryptosBot `e_s_134_weltzeituhr_ddr_era.py`, which holds an inferred DDR list from Hungarian Wikipedia. I downloaded it to scratch but did not audit it.

**What would close the gap:**
- A full-resolution read of Fortepan 60040 plus the AKG Pansegrau photo (ca. 1986/90, licensed).
- Kunsch Metallbau's 1969 construction documents and lettering samples (B.Z. 2024-11-23).
- Klünner and Ullmann, *Straßenmöbel in Berlin* (1983), pp. 38-45.
- Contacting any of these is an external message, which needs the user's approval.

**Link to K4 beyond "BERLINCLOCK":** only rows 24 and 48 above. Sanborn's 2025 wording names the clock as the
*place* where the 1989 crowds gathered. No source says its faces, cities or mechanism form a key.

## 5. Statements not found or not obtainable

- **A Sanborn statement that K4 contains (or does not contain) mistakes or extra characters.** Not found. The
  closest are "rife with mistakes on purpose" (2005, general) and "K4 is exactly 97 characters" (2019, reported).
  KryptosBot's "no known errors" is a statement about the absence of corrections, not a Sanborn quote.
- **An exact Sanborn quote for "more than one system" or "two systems".** Not found in any primary source. Scheidt's
  "more than one stage" (2015) and "four different processes" (2005) are the documented forms.
- **The full NYT 2014, NYT 2020 and Washington Post 2025 texts.** Paywalled, so I relied on quotations of them.
- **The Jacobs 2020 Scheidt transcript and the 2005 dinner notes (Gwyn, Hanson).** These sit on kryptos.groups.io
  or thekryptosproject.com and are members-only or offline.
- **John Wilson's live site.** The domain is parked. The 2016 Wayback snapshot was used.

---

## 6. Testable structural leads

Each lead is a hypothesis with a concrete test. Check `python scripts/query_registry.py` first, and record every
run, including negatives, in the registry.

**L1. A 4 + 3x31 layout block.** K4 is OBKR plus three full 31-letter carved lines (rows 4, 7, 9 and 20).
- *Spec:* write #5-97 as a 3x31 grid G[r][c] = K4[5 + 31r + c].
- Test reading orders over G: by columns top-down and bottom-up, column order from a keyword of length 31 or from
  the KA alphabet, boustrophedon, and rotations as in K3.
- Combine each order with (a) periodic or keyed Vigenère/Beaufort over the KA and AZ tableau, period ≤ 26, and
  (b) the K3 double-rotation recipe with grid sizes dividing 93 (3x31, 31x3).
- Treat OBKR as a 4-letter null or indicator. Also test it prepended or appended.
- Cribs move with the transposition. Accept only a 24/24 crib match plus quadgram scoring, using a planted-text
  positive control and a shuffled null.

**L2. Indicator group.** Sanborn's own counts make OBKR the only K4 letters on the K3 line (L25).
- *Spec:* use OBKR (or O, B, K, R as AZ indices 14,1,10,17 or KA indices 5,8,0,1) as a message key or primer.
  Use it as (a) a 4-letter periodic key over #5-97, (b) a Gromark or Vimark primer, or (c) a starting offset into
  the tableau rows O, B, K, R.
- Score on the 24 cribs, with indices shifted by 4 if OBKR is excluded.

**L3. The line-15 coincidence.** YAR is raised at L15 cols 4, 5 and 7; tableau L15 is row N, which has the extra L.
- *Spec:* derive key material from those features: tableau row N, the "HILL" column, and Y, A, R as KA or AZ
  numbers (KA: Y=2, A=7, R=1).
- Test row N's 31-letter string as a running key, and the key "YAR", against K4 (vig/beau/var, both alphabets).
- Test a mask whose top-left corner is L15 col 4, laid over the K3+K4 plate with width set by the physical line,
  that selects K4 letters. This needs photo geometry, otherwise index geometry. zeyeteam tested some masks and got
  0 hits, so reproduce their result before extending it.

**L4. Absolute-position keying, inferred from K5.**
- *Basis:* Sanborn says K5 uses "a similar coding system" and puts BERLINCLOCK "in the same position as in K4".
  That is most natural if encipherment depends on absolute position and not on preceding plaintext, i.e. not
  autokey or a running dependence.
- *Spec:* treat this as a prior. Prefer families with key = f(i), possibly with a fixed alphabet, over
  plaintext-feedback families.
- Concrete test: in every surviving model, check whether k(64..74) is computable without knowing p(1..63).
  Use this as a tie-breaker, not an elimination.

**L5. Justified-layout tuning.**
- *Basis:* the plaintext was rewritten in "multiple versions ... with different lengths and coding" so the panel
  would be justified top to bottom.
- *Prediction:* 97 = 434 - 336 (K3) - 1 (`?`) is forced by the plate's capacity, so the method must accept any
  length, which argues against a fixed block size. It also allows filler or nulls at the end of K4 to pad the line
  (for example "X" padding, as in K1-K3's X separators).
- *Spec:* in candidate models, allow 0-4 trailing nulls (#94-97) and test whether the cribs and frequency fit
  improve.

**L6. Instruction-type plaintext and "delivering a message".**
- Score candidates with a language model weighted toward imperative and tradecraft vocabulary
  (bearings, meeting point, time), and with German place names allowed.
- Never insert words into the plaintext: use this for scoring only, not as cribs.
- This is a scoring prior, not a crib.

**L7. Scheidt's "language base" and "mask".**
- *Basis:* "if you can change the language base then it becomes in my favor"; "the last process, I masked the
  English language".
- *Spec:* treat the masking as a stage before encryption that flattens English statistics. Candidates are
  (a) a homophonic or numeric recoding in base 5, 10, 12 or 24 followed by digit-to-letter enciphering,
  (b) a respelling or transliteration step, which predicts a low IoC even after the first-layer key is removed, and
  (c) a different language (German).
- Test (c) by scoring decryption candidates with German n-grams alongside English, given the Berlin setting.
  The cribs are English words, so the plaintext is mainly English; mixing in German words is allowed.

**L8. World Clock, pre-1997 state (blocked).** Only possible once a verified 1988-90 face list exists.
- *Spec:* for each face, take the initial letters of its names in plate order, and the names themselves. Traverse
  east or west from the BERLIN face, upper then lower plate. Use the result as a running key, and also as
  per-zone shifts (UTC offset + 1).
- If Erich John's "97 original cities" is confirmed, test one city per K4 letter, with key = initial or name length.
- Until then, run it only with the 2017 list, labelled as a stand-in.

**L9. Hour-ring state.** The ring shows hour (T + z) for zone z, so 24 faces give a 24-cycle.
- This reduces to period-24 or affine-in-zone keys, which the registry already rules out for periodic models.
- Only test non-periodic traversals, for example a face order taken from city initials in alphabetical order, or
  the order in which K4 letters name zones.
- Skip anything that reduces to a period-24 key.

**L10. Dropped and replaced letters as error model** (from row 49).
- *Basis:* Sanborn's documented edits are a dropped cipher letter (K2) and a single changed letter (UNDERGRUUND).
- *Spec:* for every strong model that reaches 22-23/24 cribs, test single deletions or insertions in K4 near the
  failing positions before discarding it.
- KryptosBot reports single-error variants as closed for some families, so restrict this to new families.
