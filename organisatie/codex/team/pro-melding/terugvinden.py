"""PRO-MELDING-1812: intern prototype, zonder Blender en zonder productwijziging.

Figure from rig (Pro, betaald/rig.py rond regel 1394) schrijft op elk object met cj_figuur == fig dat een deel of
een mesh is dezelfde tekst in cj_rig_overgeslagen: "; ".join(overgeslagen), elk item "Naam (reden)". De statusbalk
toont dat maar kort. Dit prototype haalt de lijst terug uit de objecten zelf.

Een object is hier een dict met de velden die Blender zou geven: name, type, visible, cj_figuur, cj_deel en, alleen
als de sleutel bestaat, cj_rig_overgeslagen. Zo blijft "sleutel ontbreekt" anders dan "lege tekst".

Let op: redenen bevatten zelf "; " en haakjes (redenen.leesbaar: "...; place it by hand", en G gaf letterlijk
"(it would be blocked);)"). Splitsen mag dus alleen op "; " buiten haakjes.
"""

ONTBREEKT = "ontbreekt"   # geen enkel object van de figuur heeft de sleutel: geen rapport (oud Pro, of nooit gedraaid)
NUL = "nul meldingen"     # sleutel staat er, tekst is leeg: Figure from rig draaide en sloeg niets over
MELDINGEN = "meldingen"


def splits(tekst):
    """'A (x; y (z)); B (w)' -> ['A (x; y (z))', 'B (w)']: alleen splitsen op '; ' buiten haakjes."""
    delen, diepte, begin, i = [], 0, 0, 0
    while i < len(tekst):
        c = tekst[i]
        if c == "(":
            diepte += 1
        elif c == ")":
            diepte = max(0, diepte - 1)
        elif c == ";" and diepte == 0 and tekst[i + 1:i + 2] == " ":
            delen.append(tekst[begin:i])
            begin = i + 2
            i += 1
        i += 1
    delen.append(tekst[begin:])
    return [d.strip() for d in delen if d.strip()]


def item(regel):
    """'Left shoulder (no clean spot ... (arm ...))' -> ('Left shoulder', reden letterlijk tussen de buitenste haakjes)."""
    if regel.endswith(")") and " (" in regel:
        naam, rest = regel.split(" (", 1)
        return naam.strip(), rest[:-1]
    return regel.strip(), ""  # geen reden meegegeven: niets verzinnen


def _hoort_bij(o, fig):
    # Zelfde keuze als de schrijver in rig.py: cj_figuur == fig en (cj_deel of MESH).
    return o.get("cj_figuur") == fig and (o.get("cj_deel") or o.get("type") == "MESH")


def terugvinden(objecten, fig, geplaatst=()):
    """Overgeslagen gewrichten van figuur `fig` terug, ook als de statusmelding allang weg is.

    geplaatst: namen van gewrichten die nu in de scène staan (figuur_gewrichten), om verouderde meldingen te merken.
    """
    eigen = [o for o in objecten if _hoort_bij(o, fig)]
    met = [o for o in eigen if "cj_rig_overgeslagen" in o]
    zonder = [o["name"] for o in eigen if "cj_rig_overgeslagen" not in o]
    vreemd = sorted({o.get("cj_figuur") for o in objecten
                     if "cj_rig_overgeslagen" in o and o.get("cj_rig_overgeslagen")
                     and o.get("cj_figuur") != fig})

    # Elk verschillend rapport één keer: dezelfde tekst op tien delen is één rapport.
    rapporten = {}
    for o in met:
        rapporten.setdefault(o["cj_rig_overgeslagen"], []).append(o["name"])

    uit = {"figuur": fig, "delen_van_figuur": len(eigen), "zonder_rapport": zonder,
           "aantal_rapporten": len(rapporten), "andere_figuren_met_rapport": vreemd, "waarschuwingen": []}
    if not met:
        uit["status"] = ONTBREEKT
        uit["gewrichten"] = []
        return uit

    gewrichten = {}  # naam -> {reden, op_delen}
    for tekst, namen in rapporten.items():
        for regel in splits(tekst):
            naam, reden = item(regel)
            g = gewrichten.setdefault(naam, {"naam": naam, "redenen": [], "op_delen": 0})
            if reden not in g["redenen"]:
                g["redenen"].append(reden)
            g["op_delen"] += len(namen)
    geplaatst_kort = {p.split(" · ")[0] for p in geplaatst}
    for g in gewrichten.values():
        g["nu_geplaatst"] = g["naam"] in geplaatst_kort
        if g["nu_geplaatst"]:
            uit["waarschuwingen"].append(f"{g['naam']} staat als overgeslagen maar is nu geplaatst: melding verouderd")
        if len(g["redenen"]) > 1:
            uit["waarschuwingen"].append(f"{g['naam']} heeft {len(g['redenen'])} verschillende redenen")
    if len(rapporten) > 1:
        uit["waarschuwingen"].append(
            f"{len(rapporten)} verschillende rapporten op één figuur: delen uit verschillende runs, niet te zeggen welke nieuw is")
    if zonder:
        uit["waarschuwingen"].append(f"{len(zonder)} deel of delen zonder rapport (later gesneden of uit een andere bron)")

    uit["gewrichten"] = list(gewrichten.values())
    uit["status"] = MELDINGEN if gewrichten else NUL
    return uit


def tekst(uit):
    """Leesbare uitslag, zoals een lijst in het paneel hem zou tonen."""
    r = [f"Figuur {uit['figuur']}: {uit['status']} ({uit['delen_van_figuur']} objecten, "
         f"{uit['aantal_rapporten']} verschillend rapport)"]
    for g in uit["gewrichten"]:
        extra = " [NU GEPLAATST]" if g["nu_geplaatst"] else ""
        for reden in g["redenen"]:
            r.append(f"  {g['naam']}: {reden or '(geen reden opgeslagen)'}{extra}")
    for w in uit["waarschuwingen"]:
        r.append(f"  LET OP: {w}")
    if uit["andere_figuren_met_rapport"]:
        r.append(f"  niet meegeteld, andere figuur: {', '.join(uit['andere_figuren_met_rapport'])}")
    return "\n".join(r)
