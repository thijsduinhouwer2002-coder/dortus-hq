"""One 3MF with every part on beds (issue #729, lat: Print Prep Smart Pack), called from test_kern.py.

A test block 340 x 300 x 100 mm on an A1 mini: several pieces and pin plates, more than one bed. Read back from the
file itself, not from the add-on:
- one 3MF, one object and one <item> per piece and pin plate, names piece_01 ... and pins_...;
- every object lies inside one bed of the printer (the usable area, beds side by side in X), bottom on z = 0, below
  the build height; no two objects on the same bed overlap (bounding boxes, at least 1 mm apart);
- every object has the same triangles and the same size (turned or not) as the 3MF per piece;
- the report says "N parts and M pin plates on B beds" with B the beds counted in the file, B at least 2;
- with the box off, export writes one 3MF per piece again (the old way)."""
import importlib
import os
import re
import zipfile

import bpy

import modellen
from hulp import log, pen_objecten, stap, stukken


def objecten(pad):
    """{name: (points [(x, y, z)], triangles)} and the number of <item>s, read from the 3MF."""
    with zipfile.ZipFile(pad) as z:
        model = z.read("3D/3dmodel.model").decode()
    uit = {}
    for naam, body in re.findall(r'<object id="\d+" type="model" name="([^"]*)"><mesh>(.*?)</mesh></object>', model, re.S):
        xyz = [tuple(float(v) for v in m) for m in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', body)]
        uit[naam] = (xyz, body.count("<triangle "))
    return uit, model.count("<item "), 'unit="millimeter"' in model


def kader(xyz):
    return [min(p[i] for p in xyz) for i in range(3)], [max(p[i] for p in xyz) for i in range(3)]


def alles(uitmap):
    modellen.mm_scene()
    ob = modellen.doos(340.0, 300.0, 100.0, "Test block")
    scene = bpy.context.scene
    inst = scene.split_joints
    inst.printer = "A1MINI"
    inst.verbinder = "PIN"
    modellen.actief(ob)
    bpy.ops.split_joints.plan()
    bpy.ops.split_joints.split()
    lijst = stukken()
    platen = pen_objecten()
    stap("bedden: testblok in meerdere stukken met pennenplaten", len(lijst) >= 2 and len(platen) >= 1,
         f"{len(lijst)} stukken, {len(platen)} platen")
    standaard = type(inst).bl_rna.properties["een_bestand"].default  # test_kern switched it off in this scene
    stap("bedden: vinkje One file staat standaard aan", standaard is True, str(standaard))
    inst.formaat = "3MF"
    inst.plat = True
    # the old way first, to compare: one 3MF per piece
    inst.een_bestand = False
    inst.exportmap = os.path.join(uitmap, "bedden", "los") + os.sep
    r = bpy.ops.split_joints.exporteer()
    los = list(scene.get("sj_laatste_export", []))
    stap("bedden: vinkje uit geeft één 3MF per stuk", r == {"FINISHED"} and len(los) == len(lijst) + len(platen), f"{len(los)}")
    los_obj = {}
    for p in los:
        o, _n, _mm = objecten(p)
        los_obj[os.path.splitext(os.path.basename(p))[0]] = next(iter(o.values()))
    inst.een_bestand = True
    inst.exportmap = os.path.join(uitmap, "bedden", "samen") + os.sep
    r = bpy.ops.split_joints.exporteer()
    bestanden = list(scene.get("sj_laatste_export", []))
    if not stap("bedden: één 3MF", r == {"FINISHED"} and len(bestanden) == 1 and bestanden[0].endswith(".3mf"),
                f"{r} {bestanden}"):
        return
    obj, items, mm = objecten(bestanden[0])
    stap("bedden: een object en een item per stuk en plaat, in mm", mm and len(obj) == items == len(lijst) + len(platen)
         and set(obj) == set(los_obj), f"{len(obj)} objecten, {items} items, {sorted(set(obj) ^ set(los_obj))}")
    bed_mm = importlib.import_module("bl_ext.user_default.click_cuts.eigenschappen").bed(scene)
    stap_x = importlib.import_module("bl_ext.user_default.click_cuts.bedden").stap_x(bed_mm, inst.marge_mm)
    m = inst.marge_mm
    per_bed, buiten = {}, []
    for naam, (xyz, _t) in obj.items():
        mn, mx = kader(xyz)
        k = round((mn[0] - m) / stap_x)
        x0, y0 = m + k * stap_x, m
        binnen = (k >= 0 and mn[0] >= x0 - 1e-3 and mx[0] <= x0 + bed_mm[0] + 1e-3 and mn[1] >= y0 - 1e-3
                  and mx[1] <= y0 + bed_mm[1] + 1e-3 and abs(mn[2]) < 1e-3 and mx[2] <= bed_mm[2] + 1e-3)
        if not binnen:
            buiten.append((naam, k, [round(v, 2) for v in mn + mx]))
        per_bed.setdefault(k, []).append((naam, mn, mx))
    stap("bedden: elk stuk binnen zijn bed, onderkant op z = 0", not buiten, str(buiten[:3]))
    overlap = []
    for k, rij in per_bed.items():
        for i in range(len(rij)):
            for j in range(i):
                a, b = rij[i], rij[j]
                if not (a[2][0] + 1.0 <= b[1][0] or b[2][0] + 1.0 <= a[1][0] or a[2][1] + 1.0 <= b[1][1]
                        or b[2][1] + 1.0 <= a[1][1]):
                    overlap.append((k, a[0], b[0]))
    stap("bedden: geen twee stukken op een bed overlappen (minstens 1 mm ertussen)", not overlap, str(overlap[:3]))
    n_bed = len(per_bed)
    stap("bedden: minstens 2 bedden, zonder lege bedden ertussen", n_bed >= 2 and sorted(per_bed) == list(range(n_bed)),
         f"{sorted(per_bed)}")
    anders = []
    for naam, (xyz, t) in obj.items():
        if naam not in los_obj:
            continue
        lxyz, lt = los_obj[naam]
        a_mn, a_mx = kader(xyz)
        b_mn, b_mx = kader(lxyz)
        a = [a_mx[i] - a_mn[i] for i in range(3)]
        b = [b_mx[i] - b_mn[i] for i in range(3)]
        zelfde = (all(abs(a[i] - b[i]) < 0.01 for i in range(3))
                  or (abs(a[0] - b[1]) < 0.01 and abs(a[1] - b[0]) < 0.01 and abs(a[2] - b[2]) < 0.01))
        if t != lt or len(xyz) != len(lxyz) or not zelfde:
            anders.append((naam, t, lt, [round(v, 2) for v in a], [round(v, 2) for v in b]))
    stap("bedden: elk stuk dezelfde driehoeken en maat als de 3MF per stuk", not anders, str(anders[:3]))
    tekst = scene.get("sj_export_uitslag", "")
    verwacht = (f"{len(lijst)} parts and {len(platen)} pin plate{'s' if len(platen) != 1 else ''} "
                f"on {n_bed} beds")
    stap("bedden: uitslag noemt stukken, platen en het aantal bedden uit het bestand",
         tekst == verwacht and scene.get("sj_export_bedden") == n_bed, f"'{tekst}' / '{verwacht}'")
    log(f"bedden: {tekst}, {os.path.basename(bestanden[0])}")
    exporteer = importlib.import_module("bl_ext.user_default.click_cuts.exporteer")  # #750: not "on 1 bed"
    een = exporteer.bedden_tekst([({"sj_stuk": 1}, ), ({"sj_stuk": 2}, ), ({}, )], 1)
    stap("bedden: één bed zegt 'all on one bed' (Daan #750)", een == "2 parts and 1 pin plate, all on one bed", een)
