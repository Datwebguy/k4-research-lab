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

## Upper plates, west to east (zone labels are our inference from geography)
| Zone | 1980-89 plate |
|---|---|
| -1 | (…)GRÖNLAND?, AZOREN |
| 0? | REYKJAVIK, MADEIRA |
| 0/+1? | DUBLIN, LISSABON, ALGIER |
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

**Still missing:** the western hemisphere faces, the rest of the +2 plate, and most lower plates. Higher-resolution Fortepan 60040 (1970) and 73787 (1978) were not obtainable (HTTP rate limit); retry later.

## Tested (registry, family `world clock`)
`experiments/session4/worldclock_runkey.py`: the city-name sequences (east and west segments, forward and reversed, per-city
reversed, umlaut variants, initials) used as running keys. Setup: {AZ,KA}^3 alphabets x vig/beau/var x all offsets, 36,672
configs. **0 full fits, none >= 8/24.** The planted control passes.
