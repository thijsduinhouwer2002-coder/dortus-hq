"""README.txt next to the exported parts (#1114): which file is which part, glue order, pins or magnets,
clearance and printer, and where the parts were split. Always English: the file travels with the parts to
people who never opened Blender. tekst() has no bpy, so test_logica.py checks it directly."""
import json
import os

NAAM = "README.txt"
NAAM_ANDERS = "README_Click_Cuts.txt"
LINK = "https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=readme&utm_medium=export"
LINK_SUPERHIVE = "https://superhivemarket.com/products/click-cuts?utm_source=readme&utm_medium=export"


def _mm(v):
    return f"{v:.0f}" if v >= 10 else f"{v:.1f}"


def tekst(g):
    """g: dict with model, printer, bed (x, y, z), materiaal, speling, delen [(nr, file, (x, y, z), [neighbors])],
    pennen [(count, d, length, D-shape, file)], magneten {size: count}, labels (bool), samen (file name or "")."""
    r = [f"Parts of {g['model'] or 'your model'}, split to fit your printer", ""]
    x, y, z = g["bed"]
    r.append(f"Split for: {g['printer']} ({x:g} x {y:g} x {z:g} mm)")
    lijn = f"Clearance: {g['speling']:.2f} mm " + ("on every side of each pin" if g["pennen"] or not g["magneten"]
                                                  else "on the diameter of each magnet hole")
    if g.get("materiaal"):
        lijn += f", set for {g['materiaal']}"
    r.append(lijn)
    if g.get("samen"):
        r.append(f"All parts are in one file: {g['samen']}, laid out on the bed.")
    r.append("")
    delen = g["delen"]
    breed = max([len(d[1]) for d in delen] + [4])
    for nr, bestand, maat, buren in delen:
        kolom = f"{bestand:<{breed}}  " if bestand else ""
        regel = f"  Part {nr:<3} {kolom}{' x '.join(_mm(v) for v in maat)} mm"
        if buren:
            regel += "  joins " + ", ".join(str(b) for b in buren)
        r.append(regel)
    if g.get("labels") and len(delen) > 1:
        r += ["", "Each cut face has two numbers engraved, like 3-5 on part 3 where it meets part 5."]
    if g.get("stappen"):
        r += ["", "Put the parts together in these steps. In each step the two halves slide straight onto each other.",
              "Going by part number does not always work: a part can have pins in two directions."]
        for i, (a, b) in enumerate(g["stappen"], 1):
            r.append(f"  {i}. " + " + ".join(f"part{'s' * (len(h) > 1)} {', '.join(map(str, h))}" for h in (a, b)))
    if g["pennen"]:
        r.append("")
        for n, d, lengte, dvorm, bestand in g["pennen"]:
            soort = f"D-pin{'s' * (n != 1)} (one flat side, {'they fit' if n != 1 else 'it fits'} one way)" if dvorm else f"pin{'s' * (n != 1)}"
            r.append(f"  {n} {soort} of {d:g} mm, {lengte:g} mm long: {bestand}")
    for maat, n in sorted(g["magneten"].items()):
        r += ["", f"  {n} hole{'s' * (n != 1)} for disc magnets of {maat} mm (magnets not included)"]
    for maat, n in sorted(g.get("staven", {}).items()):
        d, lengte = maat.split("x")
        r += ["", f"  {n} rod{'s' * (n != 1)} of {d} mm across, {lengte} mm long (metal rod or wooden dowel, not included)"]
    r += ["", "Test-fit the parts before you glue them.", "",
          f"Split with Click Cuts for Blender: {g.get('link') or LINK}", ""]
    return "\n".join(r)


def gegevens(context, lijst, samen=""):
    """Collects g for tekst() from the scene after Export (lijst: onderdelen() of exporteer.py)."""
    from . import beoordeel, passing, printers, volgorde
    from .eigenschappen import eenheid_per_mm, magneten, staven
    from .exporteer import bestandsnaam  # the name of the pin plate inside the one 3MF
    scene = context.scene
    inst = scene.split_joints
    u = eenheid_per_mm(scene)
    try:
        paren = json.loads(scene.get("sj_buren", "[]"))
    except ValueError:
        paren = []
    buren = {}
    for a, b in paren:
        buren.setdefault(int(a), set()).add(int(b))
        buren.setdefault(int(b), set()).add(int(a))
    namen = {k: n for k, n, _v in printers.PRINTERS}
    delen, pennen = [], []
    for ob in lijst:
        bestand = os.path.basename(ob.get("sj_bestand", "")) if not samen else ""
        if ob.get("sj_stuk"):
            nr = int(ob["sj_stuk"])
            maat = ob.get("sj_maat_mm") or [v / u for v in ob.dimensions]
            delen.append((nr, bestand or f"Part {nr}", tuple(float(v) for v in maat), sorted(buren.get(nr, ()))))
        else:
            pennen.append((int(ob["sj_pennen"]), float(ob["sj_pen_d"]), float(ob.get("sj_pen_lengte", inst.pen_lengte_mm)),
                           ob.get("sj_pen_vorm") == "D", bestand or bestandsnaam(ob)))
    if any(nr not in buren for nr, *_r in delen):  # a free cut made a new part: the pairs of the split are old
        delen = [(nr, bes, maat, []) for nr, bes, maat, _b in delen]
    if samen:  # one 3MF: the part names are the names inside the file
        delen = [(nr, "", maat, b) for nr, _bes, maat, b in delen]
    model = inst.bron[:-len("_watertight")] if inst.bron.endswith("_watertight") else inst.bron
    return {"model": model, "printer": namen.get(inst.printer, "Custom size"), "bed": tuple(printers.maat(inst.printer, (inst.eigen_x, inst.eigen_y, inst.eigen_z))),
            "materiaal": "" if inst.materiaal == "OTHER" else dict((k, n) for k, n, _o in passing.MATERIALEN).get(inst.materiaal, ""), "speling": float(scene.get("sj_speling_bij_split", inst.speling_mm)),
            "delen": sorted(delen), "pennen": pennen, "magneten": magneten(scene), "staven": staven(scene), "labels": inst.labels,
            "stappen": volgorde.lees(scene), "samen": samen, "link": LINK_SUPERHIVE if beoordeel._soort() == "superhive" else LINK}


def _van_ons(pad):
    """True when there is no README.txt yet or it is one we wrote before (then we may replace it)."""
    try:
        with open(pad, encoding="utf-8", errors="replace") as f:
            return "split to fit your printer" in f.readline()
    except FileNotFoundError:
        return True


def schrijf(context, map_, lijst, samen=""):
    pad = os.path.join(map_, NAAM)
    if not _van_ons(pad):  # the customer's own README.txt in that folder stays as it is
        pad = os.path.join(map_, NAAM_ANDERS)
    with open(pad, "w", encoding="utf-8", newline="\n") as f:
        f.write(tekst(gegevens(context, lijst, samen)))
    return pad
