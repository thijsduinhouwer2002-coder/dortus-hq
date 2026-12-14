"""Kopie van ../../cuts-galerij/bron/bed.py voor de droombeelden (14 dec 2026): bedmaat uit de printer (BED van
hb_helm.py, 180 mm voor de A1 mini) in plaats van vast 256 mm, en de naam van het model uit helmmodel.py.

Origineel: Galerijbeeld Click Cuts "Ready for your slicer" (Beeldmaker, 4 dec 2026, issue #830).

blender -b --factory-startup --python bed.py -- <hoofdbeeld.py> <click_cuts.zip> <modelmap> <uit.png> <json> [samples] [schaal%]

Het paard (Horse Statue 01, Poly Haven, CC0, https://polyhaven.com/a/horse_statue_01) gaat door de echte knop
Split to fit van Click Cuts (Bambu Lab A1), daarna door de echte knop Export met 3MF en "One file, laid out on beds"
en "Lay parts flat" aan (1.1.15, #729). Dit script leest dat 3MF-bestand terug en zet elk deel precies zo neer als
het in het bestand staat: plat en ingepakt op de bedden van de printer, met de volgende plaat ernaast zoals in de
slicer. Kleuren per stuk zijn die van de add-on, de pennenplaat is goud. Links klein het hele paard, voor context.
Het aantal bedden, stukken en pennenplaten komt uit de add-on en gaat naar <json>. Het beeld is een render, geen foto
van een print. Geen AI-beeld.
Ronde 2 (#830, Daan #833): BD_BOVEN=1 kijkt recht van boven met een orthografische camera, zodat elk deel binnen
zijn kader valt zoals in het 3MF; de plaat is één vierkant van 256 mm. BD_INZET=1 rendert het hele paard apart
(<uit>-paard.png, doorzichtig) voor in de lege vakken naast het laatste bed.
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
    # schaal eerst vastzetten: een bevel van 2 mm op een geschaalde kubus van 1 werd een achthoek (Daan #833)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bv = p.modifiers.new("rand", "BEVEL")
    bv.width, bv.segments = 1.5, 3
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
    maat = BED  # bed van de gekozen printer (hb_helm.py)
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
    elif os.environ.get("BD_INZET", "0") != "1":
        bpy.data.objects.remove(voor)
    else:
        voor.hide_render = True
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
    if not paard and voor.name in s.objects:
        voor.hide_render = True
    licht = float(os.environ.get("BD_LICHT", "1.0"))
    for o in s.objects:
        if o.type == "LIGHT":
            o.data.energy *= licht
    xb = (float(os.environ.get("BD_X0", "0.40")), 0.975)
    boven = os.environ.get("BD_BOVEN", "0") == "1"
    if boven:
        cam_boven(bedden, xb, (float(os.environ.get("BD_Y0", "0.10")), float(os.environ.get("BD_Y1", "0.95"))))
    else:
      camera(in_beeld, Vector((float(os.environ.get("BD_DRAAI", "0.15")), -1.0, float(os.environ.get("BD_KANTEL", "0.9")))),
             xb, (float(os.environ.get("BD_Y0", "0.10")), 0.80), lens=70)
    cam = s.camera

    def vak(lijst):
        uv = [world_to_camera_view(s, cam, p) for p in punten(lijst)]
        return [min(q.x for q in uv), max(q.x for q in uv), 1 - max(q.y for q in uv), 1 - min(q.y for q in uv)]
    def vak_pt(pts):
        uv = [world_to_camera_view(s, cam, Vector(p)) for p in pts]
        return [min(q.x for q in uv), max(q.x for q in uv), 1 - max(q.y for q in uv), 1 - min(q.y for q in uv)]
    leeg = list(range(nb, rijen * kol))
    vak_leeg = None
    if leeg:
        hoeken = []
        for b in leeg:
            o = plek(b) + Vector((b * stap, 0, 0))
            hoeken += [(o.x, o.y, 0), (o.x + maat, o.y + maat, 0)]
        vak_leeg = vak_pt(hoeken)
    namen = [d[0] for d in delen]
    meta = {"model": H_BRON, "hoogte_mm": round(h, 1), "printer": PRINTER,
            "bed_mm": maat, "marge_mm": marge, "export": list(r), "bestand": os.path.basename(pad),
            "bedden": n_bedden, "melding": s.get("sj_export_melding", ""),
            "stukken": sum(1 for n in namen if n.startswith("piece_")),
            "pennenplaten": [n for n in namen if not n.startswith("piece_")],
            "alle_binnen_bed": all(binnen),
            "vak_bedden": vak(bedden), "vak_paard": vak([voor]) if paard else None,
            "vak_bed": [vak(bedden[2 * b:2 * b + 1]) for b in range(max(n_bedden, 1))],
            "vak_leeg": vak_leeg, "camera": "recht van boven, orthografisch" if boven else "schuin"}
    with open(META_JSON, "w") as f:
        json.dump(meta, f, indent=1)
    log("meta", json.dumps(meta))
    s.render.filepath = UIT_PNG
    bpy.ops.render.render(write_still=True)
    log("klaar", UIT_PNG)
    if os.environ.get("BD_INZET", "0") == "1":
        inzet(voor, objs + bedden)


def cam_boven(objs, xb, yb):
    """Orthografische camera recht boven de bedden; het vak van de bedden valt in xb, yb (van onder gemeten)."""
    s = bpy.context.scene
    cd = bpy.data.cameras.new("cam")
    cd.type = "ORTHO"
    cd.clip_end = 1e6
    cam = bpy.data.objects.new("cam", cd)
    s.collection.objects.link(cam)
    s.camera = cam
    pts = punten(objs)
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    mid = (lo + hi) / 2
    cam.location = (mid.x, mid.y, 5000)
    cam.rotation_euler = (0, 0, 0)
    asp = BY / BX
    cd.ortho_scale = max((hi.x - lo.x) / (xb[1] - xb[0]), (hi.y - lo.y) / ((yb[1] - yb[0]) * asp))
    cd.shift_x = 0.5 - (xb[0] + xb[1]) / 2
    cd.shift_y = (0.5 - (yb[0] + yb[1]) / 2) * asp
    bpy.context.view_layer.update()
    log("camera boven", round(cd.ortho_scale), round(cd.shift_x, 3), round(cd.shift_y, 3))
    return cam


def inzet(voor, weg):
    """Het hele paard apart, schuin van voren, op een doorzichtige achtergrond (voor de lege vakken)."""
    s = bpy.context.scene
    for o in weg:
        o.hide_render = True
    for o in s.objects:
        if o.name == "wand":
            o.hide_render = True
    voor.hide_render = False
    voor.scale = (1, 1, 1)
    voor.rotation_euler = (0, 0, float(os.environ.get("BD_PAARD_DRAAI", "-0.5")))
    pts = punten(weg)
    voor.location = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts), 0)
    bpy.context.view_layer.update()
    s.render.film_transparent = True
    s.render.resolution_x = s.render.resolution_y = 900
    s.render.resolution_percentage = SCHAAL
    global BX, BY
    BX, BY = 900, 900
    camera([voor], Vector((0.35, -1.0, 0.35)), (0.06, 0.94), (0.04, 0.96), lens=70)
    s.render.filepath = UIT_PNG.replace(".png", "-paard.png")
    bpy.ops.render.render(write_still=True)
    log("klaar", s.render.filepath)


main()
