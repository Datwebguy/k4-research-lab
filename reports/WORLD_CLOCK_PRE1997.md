# World Clock (Urania-Weltzeituhr) city plates before the 1997 renaming: read from photographs

Read on 2026-11-28 from Bundesarchiv photos on Wikimedia Commons (CC BY-SA 3.0 DE). These are 800-px versions, because the
full-size Fortepan originals were rate-limited. Grade: **PF-low** (photograph read by eye at low resolution). Names are
spelled as carved (German). Uncertain readings are marked `?`.

| Photo (Commons file) | Date | What it shows |
|---|---|---|
| Bundesarchiv Bild 183-W0715-0026 | 15 Jul 1980 | Upper plates, Azores to Central Asia, seen from above |
| Bundesarchiv Bild 183-1984-1419-014 | Apr 1984 | Upper plates +5..+11, lower plates +7..+9 |
| Bundesarchiv Bild 183-L0328-0016 | 28 Mar 1972 | Upper plates +8..+12, lower plates +8..+12 |
| Bundesarchiv Bild 183-1989-0830-028 | 30 Aug 1989 | Upper plates +10..+12 (the state when the Wall fell) |
| Fortepan 73787 (1920-px thumbnail) | 1978 | Western hemisphere: upper plates -6..+1, lower plates -6..+1, hour ring 4-13 |

## Upper plates, west to east (zones fixed by counting faces from WASHINGTON = -5 to AMSTERDAM/BERLIN = +1 in the 1978 photo; the Reykjavik/Madeira face is -1 on the drum)
| Zone | 1980-89 plate |
|---|---|
| -7.. | (cut off) |
| -6 | NEW ORLEANS, MEXICO CITY |
| -5 | MONTREAL, WASHINGTON, NEW YORK, HAVANNA |
| -4 | THULE, HALIFAX |
| -3 | WESTGRÖNLAND |
| -2 | OSTGRÖNLAND, AZOREN |
| -1 | REYKJAVIK, MADEIRA |
| 0 | DUBLIN, LISSABON, ALGIER |
| +1 | AMSTERDAM, BERLIN, BRÜSSEL, BUDAPEST, MADRID, PARIS, PRAG, STOCKHOLM, WARSCHAU |
| +2 | BUKAREST, HELSINKI, SOFIA, ATHEN, (cut off) |
| +3 | MURMANSK, LENINGRAD, MOSKAU, KIEW |
| +4 | GORKI, WOLGOGRAD, BAKU, TBILISSI, JEREWAN |
| +5 | SWERDLOWSK?, ASCHCHABAD |
| +6 | OMSK, ALMA-ATA, TASCHKENT |
| +7 | KRASNOJARSK, NOWOSIBIRSK |
| +8 | IRKUTSK, ULAN BATOR |
| +9 | JAKUTSK |
| +10 | CHABAROWSK, WLADIWOSTOK (1972: WLADIWOSTOK legible) |
| +11 | MAGADAN, SACHALIN |
| +12 | KAMTSCHATKA |

**Lower plates seen** (partial):
- -6 GUATEMALA, GALAPAGOS; -5 BOGOTA, LIMA, QUITO, PANAMA; -4 ASUNCIÓN, CARACAS, LA PAZ, SANTIAGO DE CHILE;
  -3 RIO DE JANEIRO, SÃO PAULO, MONTEVIDEO, BUENOS AIRES; -2 and -1 blank; 0 CASABLANCA, CONAKRY, DAKAR, BAMAKO, ACCRA;
  +1 KOPENHAGEN, LONDON, WIEN, ROM, BELGRAD, TUNIS, (illegible), BRAZZAVILLE (all 1978).
- +7..+8: BANGKOK (1984); PEKING, SHANGHAI (1984); PEKING, HANOI, MANILA (1972).
- +9: PHOENGJANG (1984); PHOENGJANG, TOKIO (1972).
- +10: MELBOURNE, SYDNEY (1972).
- +12: WELLINGTON? (1972).

**Differences from the 2017 list in SOURCE_REGISTER section 4:**
- Several names changed in 1997: LENINGRAD (later ST. PETERSBURG), GORKI (later NISCHNIJ NOWGOROD), ALMA-ATA, SWERDLOWSK (later
  JEKATERINBURG), TBILISSI (later TIFLIS), JEREWAN (later ERIWAN).
- NOWOSIBIRSK sat on the +7 plate.
- KIEW sat on the Moscow (+3) plate.
- BUKAREST was listed first on the +2 plate.

**Still missing:** the faces from -7 to -12, the rest of the +2 plate, and the lower plates from +2 to +6. Higher-resolution Fortepan 60040 (1970) and 73787 (1978) were not obtainable (HTTP rate limit); retry later.

## Tested (registry, family `world clock`)
`experiments/session4/worldclock_runkey.py`: the city-name sequences (east and west segments, forward and reversed, per-city
reversed, umlaut variants, initials) used as running keys. Setup: {AZ,KA}^3 alphabets x vig/beau/var x all offsets, 81,312
configs, upper plates -6..+12 and lower plates -6..+1. **0 full fits; best 8/24**, which is null level (shuffled-ciphertext max 7-8). The planted control passes.
