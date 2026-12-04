"""Galerijbeeld Click Cuts "Ready for your slicer" (Beeldmaker, 4 dec 2026, issue #830).

blender -b --factory-startup --python bed.py -- <hoofdbeeld.py> <click_cuts.zip> <modelmap> <uit.png> <json> [samples] [schaal%]

Het paard (Horse Statue 01, Poly Haven, CC0, https://polyhaven.com/a/horse_statue_01) gaat door de echte knop
Split to fit van Click Cuts (Bambu Lab A1), daarna door de echte knop Export met 3MF en "One file, laid out on beds"
en "Lay parts flat" aan (1.1.15, #729). Dit script leest dat 3MF-bestand terug en zet elk deel precies zo neer als
het in het bestand staat: plat en ingepakt op de bedden van de printer, met de volgende plaat ernaast zoals in de
slicer. Kleuren per stuk zijn die van de add-on, de pennenplaat is goud. Links klein het hele paard, voor context.
Het aantal bedden, stukken en pennenplaten komt uit de add-on en gaat naar <json>. Het beeld is een render, geen foto
van een print. Geen AI-beeld.
Omgeving: BD_X0 (linkerrand van de bedden in het beeld), BD_DRAAI, BD_KANTEL (camerarichting), BD_PAARD (1: paard links).
"""
import json
import os
import re
import sys
import tempfile
import zipfile

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

a = sys.argv[sys.argv.index("--") + 1:]
HB = a[0]
UIT_PNG, META_JSON = a[3], a[4]
SAMPLES = int(a[5]) if len(a) > 5 else 64
SCHAAL = int(a[6]) if len(a) > 6 else 100
sys.argv = [sys.argv[0], "--"] + a[1:]
bron = open(HB).read().rsplit("\nmain()", 1)[0]
_bewaar = (UIT_PNG, META_JSON, SAMPLES, SCHAAL)
exec(compile(bron, HB, "exec"))  # noqa: S102  laad(), splits(), studio(), camera(), plastic(), goud() ...
UIT_PNG, META_JSON, SAMPLES, SCHAAL = _bewaar


def lees_3mf(pad):
    """[(naam, punten, driehoeken)] uit het 3MF van de add-on (één object per deel, alles in mm)."""
    with zipfile.ZipFile(pad) as z:
        xml = z.read("3D/3dmodel.model").decode()
    uit = []
    for m in re.finditer(r'<object id="\d+" type="model" name="([^"]*)"><mesh><vertices>(.*?)</vertices>'
                         r'<triangles>(.*?)</triangles>', xml, re.S):
        pts = [tuple(float(v) for v in t) for t in re.findall(r'x="([-\d.e]+)" y="([-\d.e]+)" z="([-\d.e]+)"', m[2])]
        tri = [tuple(int(v) for v in t) for t in re.findall(r'v1="(\d+)" v2="(\d+)" v3="(\d+)"', m[3])]
        uit.append((m[1], pts, tri))
    return uit


def bedplaat(x0, maat, marge, mat_plaat, mat_lijn):
    """Printplaat van maat x maat mm met zijn hoek op (x0, 0), net onder z = 0, en een gouden rand om het
    bruikbare deel (de marge van de add-on eraf)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x0 + maat / 2, maat / 2, -2.0))
    p = bpy.context.active_object
    p.scale = (maat, maat, 4.0)
    bv = p.modifiers.new("rand", "BEVEL")
    bv.width, bv.segments = 2.0, 3
    p.data.materials.append(mat_plaat)
    p["bd_bed"] = 1
    b = maat - 2 * marge
    dik = 1.8
    lijnen = []
    for cx, cy, sx, sy in ((0, b / 2, b + dik, dik), (0, -b / 2, b + dik, dik),
                           (b / 2, 0, dik, b + dik), (-b / 2, 0, dik, b + dik)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x0 + maat / 2 + cx, maat / 2 + cy, 0.3))
        r = bpy.context.active_object
        r.scale = (sx, sy, 0.6)
        r.data.materials.append(mat_lijn)
        lijnen.append(r)
    for r in lijnen[1:]:
        r.select_set(True)
    bpy.context.view_layer.objects.active = lijnen[0]
    lijnen[0].select_set(True)
    bpy.ops.object.join()
    lijn = bpy.context.active_object
    lijn["bd_bed"] = 1
    return [p, lijn]


def main():
    ob, dims = laad()
    h = dims.z
    voor, stukken, bak = splits(ob)
    s = bpy.context.scene
    inst = s.split_joints
    kleur = {f"piece_{int(o['sj_stuk']):02d}": tuple(o.color) for o in stukken}
    map_ = tempfile.mkdtemp(prefix="bd_")
    inst.formaat = "3MF"
    inst.een_bestand = True
    inst.plat = True
    inst.exportmap = map_ + "/"
    r = bpy.ops.split_joints.exporteer()
    n_bedden = int(s.get("sj_export_bedden", 0))
    pad = [os.path.join(map_, f) for f in os.listdir(map_) if f.endswith(".3mf")][0]
    log("export", r, pad, n_bedden, "bedden")
    delen = lees_3mf(pad)
    # het paard en zijn stukken uit de scène; alleen het teruggelezen 3MF blijft over
    for o in stukken + bak:
        bpy.data.objects.remove(o)
    marge = inst.marge_mm
    maat = 256.0  # Bambu Lab A1, 256 x 256 mm
    stap = (maat - 2 * marge + 2 * marge) * 1.2  # bedden.stap_x
    mat_plaat = plastic("plaat", srgb(os.environ.get("BD_PLAAT", "302838")), rough=0.45, coat=0.1)
    mat_lijn = gloed("lijn", "FFD25C", 6.0)
    # De add-on zet de bedden in het 3MF naast elkaar in X (bedden.stap_x). Voor het beeld staan ze in rijen van
    # BD_KOLOM; elk bed houdt precies zijn eigen delen op hun eigen plek.
    nb = max(n_bedden, 1)
    kol = int(os.environ.get("BD_KOLOM", "4"))
    rijen = (nb + kol - 1) // kol
    stap_y = maat * float(os.environ.get("BD_RIJ", "1.2"))

    def plek(b):
        return Vector(((b % kol) * stap - b * stap, (rijen - 1 - b // kol) * stap_y, 0))
    binnen = []  # ligt elk deel binnen het bruikbare deel van zijn bed? (uit het 3MF zelf)
    for naam, pts, _tri in delen:
        xs, ys = [v[0] for v in pts], [v[1] for v in pts]
        b = min(int((min(xs) + 1e-6) // stap), nb - 1)
        binnen.append(min(xs) >= b * stap + marge - 0.01 and max(xs) <= b * stap + maat - marge + 0.01
                      and min(ys) >= marge - 0.01 and max(ys) <= maat - marge + 0.01)
    log("binnen bed", binnen)
    bedden = []
    for b in range(nb):
        bedden += bedplaat(b * stap, maat, marge, mat_plaat, mat_lijn)
        for o in bedden[-2:]:
            o.location += plek(b)
    mat_goud = goud()
    objs = []
    for naam, pts, tri in delen:
        me = bpy.data.meshes.new(naam)
        me.from_pydata(pts, [], tri)
        me.validate()
        for p in me.polygons:
            p.use_smooth = False
        o = bpy.data.objects.new(naam, me)
        s.collection.objects.link(o)
        o.data.materials.append(plastic(f"m_{naam}", kleur[naam]) if naam in kleur else mat_goud)
        x = min(v[0] for v in pts)
        o.location = plek(min(int((x + 1e-6) // stap), nb - 1))
        objs.append(o)
    # klein het hele paard links ervan, staand, voor context
    voor.data.materials.clear()
    voor.data.materials.append(plastic("voor", srgb("C9C2CF"), rough=0.5, coat=0.05))
    paard = os.environ.get("BD_PAARD", "1") == "1"
    if paard:
        vs = float(os.environ.get("BD_PAARD_SCHAAL", "0.55"))
        voor.scale = (vs, vs, vs)
        voor.rotation_euler = (0, 0, float(os.environ.get("BD_PAARD_DRAAI", "-0.5")))
        voor.location = (-float(os.environ.get("BD_PAARD_X", "330")), (rijen * stap_y) / 2, 0)
    else:
        bpy.data.objects.remove(voor)
    totaal_x = (min(nb, kol) - 1) * stap + maat
    groot = max(totaal_x, rijen * stap_y) * float(os.environ.get("BD_STUDIO", "0.7"))
    studio(groot)
    for o in s.objects:  # studio staat rond x = 0; schuif alles naar het midden van de bedden
        if o.type in ("LIGHT",) or o.name == "wand":
            o.location.x += totaal_x / 2 - float(os.environ.get("BD_PAARD_X", "330")) / 2
            o.location.y += rijen * stap_y / 2 - groot * 0.45
            if o.name == "wand":  # vloer net onder de printplaten (die zijn 4 mm dik, bovenkant op z = 0)
                o.location.z -= 4.5
                # de bocht naar de achterwand pas achter de achterste rij bedden (anders valt hun achterrand weg)
                o.location.y = rijen * stap_y + 150 - 0.9 * groot
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = SAMPLES
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 6
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = BX, BY, SCHAAL
    s.view_settings.view_transform = "AgX"
    try:
        s.view_settings.look = "AgX - Punchy"
    except Exception:  # noqa: BLE001
        pass
    bpy.context.view_layer.update()
    in_beeld = objs + bedden + ([voor] if paard else [])
    for o in s.objects:  # het origineel en de dichte kopie van de add-on niet in beeld
        if o.type == "MESH":
            o.hide_render = o not in in_beeld and o.name != "wand"
    licht = float(os.environ.get("BD_LICHT", "1.0"))
    for o in s.objects:
        if o.type == "LIGHT":
            o.data.energy *= licht
    xb = (float(os.environ.get("BD_X0", "0.40")), 0.975)
    camera(in_beeld, Vector((float(os.environ.get("BD_DRAAI", "0.15")), -1.0, float(os.environ.get("BD_KANTEL", "0.9")))),
           xb, (float(os.environ.get("BD_Y0", "0.10")), 0.80), lens=70)
    cam = s.camera

    def vak(lijst):
        uv = [world_to_camera_view(s, cam, p) for p in punten(lijst)]
        return [min(q.x for q in uv), max(q.x for q in uv), 1 - max(q.y for q in uv), 1 - min(q.y for q in uv)]
    namen = [d[0] for d in delen]
    meta = {"model": "Horse Statue 01, Poly Haven, CC0", "hoogte_mm": round(h, 1), "printer": PRINTER,
            "bed_mm": maat, "marge_mm": marge, "export": list(r), "bestand": os.path.basename(pad),
            "bedden": n_bedden, "melding": s.get("sj_export_melding", ""),
            "stukken": sum(1 for n in namen if n.startswith("piece_")),
            "pennenplaten": [n for n in namen if not n.startswith("piece_")],
            "alle_binnen_bed": all(binnen),
            "vak_bedden": vak(bedden), "vak_paard": vak([voor]) if paard else None,
            "vak_bed": [vak(bedden[2 * b:2 * b + 1]) for b in range(max(n_bedden, 1))]}
    with open(META_JSON, "w") as f:
        json.dump(meta, f, indent=1)
    log("meta", json.dumps(meta))
    s.render.filepath = UIT_PNG
    bpy.ops.render.render(write_still=True)
    log("klaar", UIT_PNG)


main()
