"""Session 4, lead L8 with REAL pre-1997 data: Weltzeituhr upper-plate city names read from Bundesarchiv photos
183-W0715-0026 (1980), 183-1984-1419-014 (1984), 183-L0328-0016 (1972), 183-1989-0830-028 (1989) on Wikimedia Commons
and Fortepan 73787 (1978) (see reports/WORLD_CLOCK_PRE1997.md). Plates west->east; the +2 plate is only partly legible (first 4 names).
Tests each city-name sequence (forward/reverse, umlaut variants, plate initials) as a running key over K4, reusing the
exact crib test of tableau_runkey.py ({AZ,KA}^3 alphabets x vig/beau/var x every offset covering the cribs).
Note: only the cribs are tested, so a full fit requires 24/24."""
import sys, random, json
import tableau_runkey as T
PLATES_W = [["NEWORLEANS", "MEXICOCITY"], ["MONTREAL", "WASHINGTON", "NEWYORK", "HAVANNA"], ["THULE", "HALIFAX"],
            ["WESTGRONLAND"], ["OSTGRONLAND", "AZOREN"], ["REYKJAVIK", "MADEIRA"], ["DUBLIN", "LISSABON", "ALGIER"],
            ["AMSTERDAM", "BERLIN", "BRUSSEL", "BUDAPEST", "MADRID", "PARIS", "PRAG", "STOCKHOLM", "WARSCHAU"],
            ["BUKAREST", "HELSINKI", "SOFIA", "ATHEN"]]
PLATES_E = [["MURMANSK", "LENINGRAD", "MOSKAU", "KIEW"], ["GORKI", "WOLGOGRAD", "BAKU", "TBILISSI", "JEREWAN"],
            ["SWERDLOWSK", "ASCHCHABAD"], ["OMSK", "ALMAATA", "TASCHKENT"], ["KRASNOJARSK", "NOWOSIBIRSK"],
            ["IRKUTSK", "ULANBATOR"], ["JAKUTSK"], ["CHABAROWSK", "WLADIWOSTOK"], ["MAGADAN", "SACHALIN"], ["KAMTSCHATKA"]]
LOWER = [["GUATEMALA", "GALAPAGOS"], ["BOGOTA", "LIMA", "QUITO", "PANAMA"], ["ASUNCION", "CARACAS", "LAPAZ", "SANTIAGODECHILE"],
         ["RIODEJANEIRO", "SAOPAULO", "MONTEVIDEO", "BUENOSAIRES"], ["CASABLANCA", "CONAKRY", "DAKAR", "BAMAKO", "ACCRA"],
         ["KOPENHAGEN", "LONDON", "WIEN", "ROM", "BELGRAD", "TUNIS"]]   # from Fortepan 73787 (1978); +1 plate tail illegible
def texts():
    R = {}
    for tag, P in (("west", PLATES_W), ("east", PLATES_E), ("lower", LOWER)):
        for uml, f in (("", lambda s: s), ("ue", lambda s: s.replace("BRUSSEL", "BRUESSEL"))):
            s = f("".join("".join(p) for p in P)); R[f"{tag}{uml}"] = s; R[f"{tag}{uml}_rev"] = s[::-1]
            pr = f("".join(c[::-1] for p in P for c in p)); R[f"{tag}{uml}_cityrev"] = pr
        R[f"{tag}_initials"] = "".join(c[0] for p in P for c in p)
        R[f"{tag}_plateorder_rev"] = "".join("".join(p) for p in P[::-1])
    R["westOE"] = R["west"].replace("GRONLAND", "GROENLAND"); R["westOE_rev"] = R["westOE"][::-1]
    return {k: v for k, v in R.items()}
T.readings = texts   # reuse T.search with these key texts
if __name__ == "__main__":
    R = texts(); print({k: len(v) for k, v in R.items()})
    tot, h = T.search(T.K4, 8)
    print("configs", tot, "full fits:", sum(1 for x in h if x[0] == 24), "top:", h[:5])
    # control: plant using one of these texts
    rng = random.Random(1); name = "east"; Tx = R[name]; off = 30
    Pt = [rng.choice(T.AZ) for _ in range(97)]
    for pos, ch in T.CR: Pt[pos] = ch
    C = "".join(T.enc("vig", T.KA, T.AZ, Pt[i], T.KA.index(Tx[off + i])) for i in range(97) if off + i < len(Tx))
    if len(C) == 97:
        _, hc = T.search(C, 24); print("control PASS" if any(x[1] == name and x[6] == off for x in hc) else "control FAIL")
    else: print("control text too short")
