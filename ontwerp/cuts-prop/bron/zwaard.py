"""Hoofdbeeld Click Cuts voor cosplayprops (Beeldmaker, 7 dec 2026, issue #1013): een zwaard op ware grootte.

blender -b --factory-startup --python zwaard.py -- <hoofdbeeld.py> <click_cuts.zip> <uit.png> <json> [samples] [schaal%]

Het zwaard is zelf gemaakt in dit script (geen gedownload model, geen AI): kling met ruitdoorsnede, gebogen
pareerstang, gegroefd gevest en knop, 1030 mm lang. Links staat het hele zwaard naast het gouden bouwvolume van
de printer (256 mm, Bambu A1). Rechts: hetzelfde zwaard gesneden door de echte knop Split to fit van Click Cuts
(zip van main), met de kleuren per stuk van de add-on en gouden pennen op de plek van de gaten. Aantal stukken,
pennen en maten komen uit de add-on en gaan naar <json>. Het beeld is een render, geen foto van een print.
Studio, materialen, pennen en camera komen uit ../../cuts-hoofdbeeld/bron/hoofdbeeld.py (zelfde stijl).
Omgeving: ZW_AFSTAND, ZW_X0, ZW_DRAAI, ZW_KANTEL, HB_UIT, HB_UIT_Z.
"""
import json
import math
import os
import sys

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

a = sys.argv[sys.argv.index("--") + 1:]
HB = a[0]
sys.argv = [sys.argv[0], "--", a[1], "-", a[2], a[3]] + a[4:]
bron = open(HB).read().rsplit("\nmain()", 1)[0]
exec(compile(bron, HB, "exec"))  # noqa: S102  plastic(), goud(), studio(), camera(), pennen(), uit_elkaar() ...


# ------------------------------------------------------------------ het zwaard (zelf gemaakt)
def ring_mesh(naam, ringen, dicht_onder=True, dicht_boven=True):
    """ringen: lijst van lijsten met punten (x, y, z), allemaal even lang. Gesloten buis met doppen."""
    bm = bmesh.new()
    rv = [[bm.verts.new(p) for p in r] for r in ringen]
    n = len(ringen[0])
    for i in range(len(rv) - 1):
        for j in range(n):
            bm.faces.new((rv[i][j], rv[i][(j + 1) % n], rv[i + 1][(j + 1) % n], rv[i + 1][j]))
    if dicht_onder:
        bm.faces.new(list(reversed(rv[0])))
    if dicht_boven:
        bm.faces.new(rv[-1])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.01)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def draai(naam, profiel, seg=64):
    """Draaiprofiel [(r, z)] om de Z-as."""
    ringen = []
    for r, z in profiel:
        ringen.append([(max(r, 0.05) * math.cos(2 * math.pi * k / seg), max(r, 0.05) * math.sin(2 * math.pi * k / seg), z)
                       for k in range(seg)])
    return ring_mesh(naam, ringen)


def kling(z0, z1):
    """Ruitdoorsnede met smalle snede; breedte 54 naar 44 mm, dikte 12 mm, punt in de laatste 150 mm."""
    ringen = []
    stappen = 60
    lengte = z1 - z0
    for i in range(stappen + 1):
        t = i / stappen
        z = z0 + t * lengte
        w = 27 - 5 * t
        d = 6.0
        rest = z1 - z
        if rest < 150:
            f = rest / 150
            w *= math.sqrt(max(f, 0.0)) if f > 0 else 0
            d = 1.2 + (d - 1.2) * f
        w = max(w, 0.6)
        snede = min(1.0, d)
        pts = [(-w, -snede * 0.5), (-w, snede * 0.5), (-0.30 * w, d), (0.30 * w, d),
               (w, snede * 0.5), (w, -snede * 0.5), (0.30 * w, -d), (-0.30 * w, -d)]
        ringen.append([(x, y, z) for x, y in pts])
    return ring_mesh("kling", ringen)


def pareerstang(zm):
    """Gebogen stang van 230 mm met omhoog gebogen uiteinden, doorsnede afgerond, smaller naar de punten."""
    ringen = []
    stappen = 48
    for i in range(stappen + 1):
        x = -115 + 230 * i / stappen
        u = abs(x) / 115
        zc = zm + 26 * u ** 2.2
        h = 13 - 5 * u
        dp = 17 - 6 * u
        hoek = math.atan(2.2 * 26 * u ** 1.2 / 115) * (1 if x > 0 else -1)
        pts = []
        for k in range(16):
            a_ = 2 * math.pi * k / 16
            cy, cz = dp * math.cos(a_), h * math.sin(a_)
            # superellips: wat hoekiger
            cy = math.copysign(abs(math.cos(a_)) ** 0.6, math.cos(a_)) * dp
            cz = math.copysign(abs(math.sin(a_)) ** 0.6, math.sin(a_)) * h
            pts.append((x - math.sin(hoek) * cz, cy, zc + math.cos(hoek) * cz))
        ringen.append(pts)
    return ring_mesh("stang", ringen)


def bouw_zwaard():
    s = bpy.context.scene
    delen = []
    # knop
    knop = [(0.0, 0.0), (14, 0.5), (24, 3), (30, 9), (32, 16), (30, 24), (24, 31), (16, 36), (11, 40), (11, 46)]
    delen.append(draai("knop", knop))
    # gevest met groeven (omwikkeling)
    gp = [(11, 42)]
    for i in range(0, 201, 2):
        z = 44 + i
        r = 15.5 + 1.6 * abs(math.sin(math.pi * i / 14)) ** 0.5 + 1.5 * math.sin(math.pi * i / 200)
        gp.append((r, z))
    gp.append((12, 247))
    delen.append(draai("gevest", gp))
    # middenblok van de stang
    mb = [(0, 236), (20, 236), (24, 240), (26, 250), (24, 262), (18, 268), (0, 268)]
    m = draai("blok", mb, seg=8)
    m.scale = (1.0, 0.8, 1.0)
    delen.append(m)
    delen.append(pareerstang(252))
    delen.append(kling(262, 1030))
    # alles in één waterdicht model (union)
    hoofd = delen[0]
    for o in delen[1:]:
        md = hoofd.modifiers.new("u", "BOOLEAN")
        md.operation, md.solver, md.object = "UNION", "EXACT", o
        bpy.context.view_layer.objects.active = hoofd
        for x in s.objects:
            x.select_set(x is hoofd)
        bpy.ops.object.modifier_apply(modifier=md.name)
        bpy.data.objects.remove(o)
    hoofd.name = "Sword"
    for p in hoofd.data.polygons:
        p.use_smooth = False
    ps = [v.co for v in hoofd.data.vertices]
    mn = Vector([min(p[i] for p in ps) for i in range(3)])
    mx = Vector([max(p[i] for p in ps) for i in range(3)])
    log("zwaard mm", [round(v, 1) for v in (mx - mn)], "verts", len(ps))
    return hoofd, mx - mn


def laad():
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    s = bpy.context.scene
    for o in list(s.objects):
        bpy.data.objects.remove(o)
    s.unit_settings.system = "METRIC"
    s.unit_settings.scale_length = 0.001
    s.unit_settings.length_unit = "MILLIMETERS"
    return bouw_zwaard()


def main():
    global BX, BY
    ob, dims = laad()
    h = dims.z
    voor, stukken, bak = splits(ob)
    for b in bak:
        bpy.data.objects.remove(b)
    kleur_stukken(stukken)
    for o in stukken:
        for p in o.data.polygons:
            p.use_smooth = False
    afstand = float(os.environ.get("ZW_AFSTAND", "175"))
    links, rechts = Vector((-afstand, 0, 0)), Vector((afstand, 0, 0))
    voor.location = links
    voor.data.materials.clear()
    voor.data.materials.append(plastic("voor", srgb("C9C2CF"), rough=0.45, coat=0.1))
    for p in voor.data.polygons:
        p.use_smooth = False
    d = uit_elkaar(stukken, rechts)
    n_pen = pennen(stukken, d, rechts, goud())
    vol = bouwvolume(links)
    s = bpy.context.scene
    bpy.data.objects.remove(vol[1])  # printplaat niet: het zwaard ligt, het bouwvolume blijft een kader
    vol = vol[:1]
    # liggend: punt naar rechts, heel zwaard boven, stukken eronder
    bpy.context.view_layer.update()
    R = Matrix.Rotation(math.pi / 2, 4, "Y")
    groep = [voor] + stukken + vol + [o for o in s.objects if o.get("hb_pen")]
    for o in groep:
        o.matrix_world = R @ o.matrix_world
    bpy.context.view_layer.update()
    pts = punten(groep)
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    T = Matrix.Translation(Vector((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, 40 - lo.z)))
    for o in groep:
        o.matrix_world = T @ o.matrix_world
    bpy.context.view_layer.update()
    studio((hi.z - lo.z) * 1.1)
    for o in s.objects:
        if o.type == "LIGHT":
            o.location.z += 0.0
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
    objs = [voor] + stukken + vol
    zichtbaar = set(objs) | {o for o in s.objects if o.get("hb_pen") or o.name == "wand"}
    for o in s.objects:
        if o.type == "MESH":
            o.hide_render = o not in zichtbaar
    if os.environ.get("ZW_VIERKANT"):
        BX = BY = 1600
        s.render.resolution_x, s.render.resolution_y = BX, BY
    xb = (float(os.environ.get("ZW_X0", "0.05")), float(os.environ.get("ZW_X1", "0.95")))
    camera(objs, Vector((float(os.environ.get("ZW_DRAAI", "0.2")), -1.0, float(os.environ.get("ZW_KANTEL", "0.22")))),
           xb, (float(os.environ.get("ZW_Y0", "0.10")), float(os.environ.get("ZW_Y1", "0.60"))), lens=70)
    cam = s.camera

    def vak(lijst):
        uv = [world_to_camera_view(s, cam, p) for p in punten(lijst)]
        return [min(q.x for q in uv), max(q.x for q in uv), 1 - max(q.y for q in uv), 1 - min(q.y for q in uv)]

    maten = [sorted(round(v, 1) for v in o.dimensions) for o in stukken]
    stuk_info = []
    for o in stukken:
        mw = o.matrix_world
        ps = [mw @ v.co for v in o.data.vertices]
        c = sum(ps, Vector()) / len(ps)
        uv = world_to_camera_view(s, cam, c)
        stuk_info.append({"nr": int(o["sj_stuk"]), "maat_mm": sorted(round(v, 1) for v in o.dimensions),
                          "status": o.get("sj_status"), "xy": [uv.x, 1 - uv.y], "vak": vak([o])})
    pen_info = []
    for o in s.objects:
        if o.get("hb_pen"):
            pen_info.append(o.get("sj_pen_vorm", ""))
    meta = {"model": "Zwaard, zelf gemaakt in bron/zwaard.py (Dortus)", "lengte_mm": round(h, 1),
            "breedte_mm": round(dims.x, 1), "dikte_mm": round(dims.y, 1),
            "printer": PRINTER, "bed_mm": BED, "stukken": len(stukken), "pennen": n_pen,
            "status": [o.get("sj_status") for o in stukken], "grootste_stuk_mm": max(maten, key=lambda m: m[2]),
            "alle_passen": all(m[2] <= BED for m in maten), "stuk": stuk_info,
            "gaten": [g for o in stukken for g in json.loads(o.get("sj_gaten", "[]"))][:4],
            "vak_voor": vak([voor]), "vak_bed": vak(vol[:1]), "vak_na": vak(stukken)}
    with open(META, "w") as f:
        json.dump(meta, f, indent=1)
    log("meta", json.dumps({k: v for k, v in meta.items() if k not in ("stuk", "gaten")}))
    s.render.filepath = UIT
    bpy.ops.render.render(write_still=True)
    log("klaar", UIT)


main()
