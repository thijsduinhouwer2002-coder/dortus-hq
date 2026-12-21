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

# Vervolg B: plaatsing per figuur, sleutel en kant, op de ruwe records (cj_gewrichten), vóór elke afronding.
# figuur.figuur_gewrichten rondt punt af op 3 decimalen en houdt per afgerond punt alleen het eerste record: bij x 0,1231
# en 0,1234 valt er één weg, en welke hangt af van de volgorde. Daarom hier niet die functie maar elk record zelf.
GEPLAATST = "GEPLAATST"   # record met dezelfde sleutel en dezelfde zekere kant (of een sleutel zonder kant)
ONZEKER = "ONZEKER"       # record met dezelfde sleutel, maar de kant staat niet vast (handmatige "Shoulder")
OPEN = "OPEN"             # geen record met deze sleutel aan deze kant: nog met de hand te plaatsen
NVT = "n.v.t."            # geen gewricht (los stuk) of onbekende naam: niets te vergelijken

# Letterlijk uit Pro: betaald/presets (figuur.PRESETS), rig.py regel 719 en heup_lijm.py regel 14.
SLEUTELS = {"shoulder": "SHOULDER", "elbow": "ELBOW", "hip": "HIP", "knee": "KNEE", "ankle": "ANKLE", "neck": "NECK"}
ZONDER_KANT = {"NECK"}
LOS_TEKST = "a loose piece with no joint stayed inside this part; check it before you print"
LIJM_TEKST = "glued seam: no room for a moving joint here, glue this joint"
VASTE_REDENEN = (LOS_TEKST, LIJM_TEKST)


def sleutel_kant(naam):
    """'Left shoulder' -> ('SHOULDER', 'Left'); 'Neck' -> ('NECK', None); 'Shoulder' -> ('SHOULDER', None).

    De kant komt alleen uit het eerste woord. Nooit uit een punt of een plek: dat zou gokken zijn."""
    woorden = (naam or "").strip().split()
    kant = None
    if len(woorden) == 2 and woorden[0] in ("Left", "Right"):
        kant, woorden = woorden[0], woorden[1:]
    if len(woorden) != 1:
        return None, None
    return SLEUTELS.get(woorden[0].lower()), kant


def ruwe_records(objecten, fig):
    """Elk record uit cj_gewrichten van de figuur, letterlijk, één keer per inhoud (niet per afgerond punt).

    Dubbele dragers (deel A en B erven dezelfde lijst, Shift+D) tellen één keer; `dragers` zegt op hoeveel objecten."""
    import json
    uit, kapot = {}, []
    for o in objecten:
        if o.get("cj_figuur") != fig or "cj_gewrichten" not in o:
            continue
        try:
            lijst = json.loads(o["cj_gewrichten"])
            if not isinstance(lijst, list):
                raise ValueError
        except (TypeError, ValueError):
            kapot.append(o["name"])
            continue
        for rec in lijst:
            if not isinstance(rec, dict):
                continue
            k = json.dumps(rec, sort_keys=True)
            if k not in uit:
                preset = rec.get("preset")
                s_naam, kant = sleutel_kant(rec.get("naam"))
                sleutel = preset if preset in SLEUTELS.values() else s_naam
                uit[k] = {"rec": rec, "sleutel": sleutel, "kant": kant, "dragers": []}
            uit[k]["dragers"].append(o["name"])
    return list(uit.values()), kapot


def plaatsing(sleutel, kant, records):
    """Toets één overgeslagen gewricht tegen de ruwe records. Geeft (uitkomst, records die het bewijzen)."""
    if sleutel is None:
        return NVT, []
    zelfde = [r for r in records if r["sleutel"] == sleutel]
    if sleutel in ZONDER_KANT:
        return (GEPLAATST if zelfde else OPEN), zelfde
    if kant is not None:
        zeker = [r for r in zelfde if r["kant"] == kant]
        if zeker:
            return GEPLAATST, zeker
    vaag = [r for r in zelfde if r["kant"] is None]
    if vaag or (kant is None and zelfde):
        return ONZEKER, (vaag or zelfde)
    return OPEN, []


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
    for vast in VASTE_REDENEN:  # keuring A6: een objectnaam met " (" mag de naam niet afknippen
        if regel.endswith(f" ({vast})"):
            return regel[:-len(vast) - 3].strip(), vast
    if regel.endswith(")") and " (" in regel:
        naam, rest = regel.split(" (", 1)
        return naam.strip(), rest[:-1]
    return regel.strip(), ""  # geen reden meegegeven: niets verzinnen


def export_selectie(objecten):
    """Spiegel van exporteer.py regel 32: o.get("cj_deel") and o.visible_get(), in de view layer.

    Hier is `visible` het veld voor visible_get(). Ontbreekt het, dan is niet bewezen dat het object meegaat: niet in de selectie."""
    return [o for o in objecten if o is not None and o.get("cj_deel") and o.get("visible", False)]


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
        uit["niet_in_export"] = []
        uit["nog_open"] = []  # zonder rapport weten we niet wat overgeslagen is: niets als open melden
        uit["ruwe_records"] = len(ruwe_records(objecten, fig)[0])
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

    # Vervolg B: per overgeslagen item de gestructureerde reden en de actuele plaatsing uit de ruwe records.
    records, kapot = ruwe_records(objecten, fig)
    uit["ruwe_records"] = len(records)
    selectie = export_selectie(objecten)
    export_records, _ = ruwe_records(selectie, fig)
    export_namen = {o["name"] for o in selectie}
    uit["niet_in_export"] = []
    if kapot:
        uit["waarschuwingen"].append(f"{len(kapot)} object of objecten met onleesbare cj_gewrichten: plaatsing onvolledig")
    for g in gewrichten.values():
        los = bool(g["redenen"]) and all(r == LOS_TEKST for r in g["redenen"])
        sleutel, kant = (None, None) if los else sleutel_kant(g["naam"])
        g["soort"] = "los stuk" if los else ("gewricht" if sleutel else "onbekend")
        g["sleutel"], g["kant"] = sleutel, kant
        g["plaatsing"], bewijs = plaatsing(sleutel, kant, records)
        g["bewijs"] = [{"naam": r["rec"].get("naam"), "kant": r["kant"], "punt": r["rec"].get("punt"),
                        "nr": r["rec"].get("nr"), "dragers": len(r["dragers"])} for r in bewijs]
        # Vervolg C: alleen records op de exportselectie tellen voor GEPLAATST. Verschil met alle records: ONZEKER.
        g["plaatsing_records"] = g["plaatsing"]
        g["plaatsing_export"], _ = plaatsing(sleutel, kant, export_records)
        if g["plaatsing_export"] != g["plaatsing_records"]:
            g["plaatsing"] = ONZEKER
            buiten = sorted({d for r in bewijs for d in r["dragers"]} - export_namen)
            uit["niet_in_export"].append(g["naam"])
            uit["waarschuwingen"].append(
                f"{g['naam']}: record alleen buiten de export (verborgen of geen deel: {', '.join(buiten)}); "
                f"in de export {g['plaatsing_export']}, reden blijft: {' | '.join(r or '(geen reden opgeslagen)' for r in g['redenen'])}")
            continue
        if g["plaatsing"] == ONZEKER:
            uit["waarschuwingen"].append(
                f"{g['naam']}: er staat een {sleutel.lower()}-record zonder zekere kant "
                f"({', '.join(sorted({str(b['naam']) for b in g['bewijs']}))}); niet als geplaatst geteld, kant niet gegokt")
    uit["nog_open"] = [g["naam"] for g in gewrichten.values() if g["plaatsing"] == OPEN]
    uit["gewrichten"] = list(gewrichten.values())
    uit["status"] = MELDINGEN if gewrichten else NUL
    return uit


def tekst(uit):
    """Leesbare uitslag, zoals een lijst in het paneel hem zou tonen."""
    r = [f"Figuur {uit['figuur']}: {uit['status']} ({uit['delen_van_figuur']} objecten, "
         f"{uit['aantal_rapporten']} verschillend rapport)"]
    for g in uit["gewrichten"]:
        extra = " [NU GEPLAATST]" if g["nu_geplaatst"] else ""
        if "plaatsing" in g:
            kant = g["kant"] or ("geen" if g["sleutel"] in ZONDER_KANT else "onbekend")
            extra += f" [{g['plaatsing']}: {g['soort']}, sleutel {g['sleutel']}, kant {kant}]"
            if g.get("plaatsing_export", g["plaatsing"]) != g.get("plaatsing_records", g["plaatsing"]):
                extra += f" [alle records {g['plaatsing_records']}, export {g['plaatsing_export']}]"
        for reden in g["redenen"]:
            r.append(f"  {g['naam']}: {reden or '(geen reden opgeslagen)'}{extra}")
    for w in uit["waarschuwingen"]:
        r.append(f"  LET OP: {w}")
    if uit["andere_figuren_met_rapport"]:
        r.append(f"  niet meegeteld, andere figuur: {', '.join(uit['andere_figuren_met_rapport'])}")
    return "\n".join(r)
