"""Galerijbeeld Click Cuts: één naad van dichtbij (Beeldmaker, 4 dec 2026).

blender -b --factory-startup --python naad_render.py -- <click_cuts.zip> <modelmap horse_statue_01> <uit.png> <samples> [schaal%]

Zelfde paard en zelfde echte knop Split to fit als het hoofdbeeld en de lus (functies uit
ontwerp/cuts-hoofdbeeld/bron/hoofdbeeld.py). In beeld alleen de twee stukken van één naad (NAAD_A onder, NAAD_B erboven,
standaard 2 en 5, de horizontale snede): stuk A met zijn snijvlak naar boven, de gouden pennen half in de gaten
(zo diep als de add-on het gat maakt: half de penlengte plus 0,3 mm), en stuk B een stukje opgetild langs de snede.
Het gegraveerde nummer op het snijvlak is echte geometrie van de add-on (Engrave numbers staat standaard aan).
Naast de png een json met wat de add-on meldde (gaten, pendiameter, speling, nummers) en waar alles in beeld staat.

Model: Horse Statue 01 van Poly Haven (https://polyhaven.com/a/horse_statue_01), licentie CC0
(https://polyhaven.com/license). Geen AI-beeld. Render, geen foto van een print.
"""
import json
import math
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
HB = os.path.join(HIER, "..", "..", "cuts-hoofdbeeld", "bron", "hoofdbeeld.py")

a = sys.argv[sys.argv.index("--") + 1:]
ZIP, MODEL, PNG = a[0], a[1], a[2]
SAMPLES = a[3] if len(a) > 3 else "64"
SCHAAL = a[4] if len(a) > 4 else "100"
os.makedirs(os.path.dirname(os.path.abspath(PNG)), exist_ok=True)

bron = open(HB, encoding="utf-8").read()
assert bron.rstrip().endswith("main()"), "hoofdbeeld.py eindigt niet op main()"
sys.argv = [sys.argv[0], "--", ZIP, MODEL, PNG + "_niet.png", PNG + "_niet.json", SAMPLES, SCHAAL]
ns = {"__name__": "hoofdbeeld", "__file__": HB}
exec(compile(bron.rstrip()[: -len("main()")], HB, "exec"), ns)
ns["BX"], ns["BY"] = 1920, 1080

A = int(os.environ.get("NAAD_A", "2"))
B = int(os.environ.get("NAAD_B", "5"))
OP = float(os.environ.get("NAAD_OP", "95"))  # hoe ver stuk B opgetild is (mm)
E = lambda k, d: float(os.environ.get(k, d))  # noqa: E731


def log(*t):
    print("[naad]", *t, flush=True)


def main():
    ob, dims = ns["laad"]()
    voor, stukken, bak = ns["splits"](ob)
    for b in bak:
        bpy.data.objects.remove(b)
    bpy.data.objects.remove(voor)
    ns["kleur_stukken"](stukken)
    s = bpy.context.scene
    sa = next(o for o in stukken if o["sj_stuk"] == A)
    sb = next(o for o in stukken if o["sj_stuk"] == B)
    for o in list(s.objects):
        if o.type == "MESH" and o not in (sa, sb):
            bpy.data.objects.remove(o)
    gaten = [g for g in json.loads(sa.get("sj_gaten", "[]")) if g.get("buur") == B]
    labels = [l for l in (json.loads(sa["sj_labels"]) if isinstance(sa.get("sj_labels"), str) else sa.get("sj_labels") or [])
              if l["tekst"].rstrip(".").split("-")[1] == str(B)]
    assert gaten, "geen gaten tussen deze stukken"
    as_ = gaten[0]["as"]
    teken = gaten[0]["teken"]
    uit = Vector((0, 0, 0))
    uit[as_] = teken  # van stuk A naar stuk B

    # Alleen voor het beeld: beide stukken samen gedraaid zodat het snijvlak van A naar boven wijst (zoals je een
    # stuk in je hand houdt), A op de vloer, B recht omhoog getild langs de snede. De vorm blijft die van de add-on.
    for o in (sa, sb):
        o.delta_location = (0, 0, 0)
        o.location = (0, 0, 0)
    bpy.context.view_layer.update()
    RECHTOP = os.environ.get("NAAD_RECHTOP", "1") == "1"  # 1 = stukken staan zoals in het paard
    R = Matrix.Identity(4) if RECHTOP else uit.rotation_difference(Vector((0, 0, 1))).to_matrix().to_4x4()
    R = Matrix.Rotation(math.radians(E("NAAD_ROT_Z", "0")), 4, "Z") @ R
    sa.matrix_world = R @ sa.matrix_world
    sb.matrix_world = R @ sb.matrix_world
    bpy.context.view_layer.update()
    laag = min((sa.matrix_world @ v.co).z for v in sa.data.vertices)
    T = Matrix.Translation((0, 0, -laag))
    sa.matrix_world = T @ sa.matrix_world
    sb.matrix_world = Matrix.Translation((R @ uit) * OP) @ T @ sb.matrix_world
    # gladde schaduw alleen op het oppervlak van het paard, snijvlakken plat (hoek 30 graden)
    for o in (sa, sb):
        for x in s.objects:
            x.select_set(False)
        bpy.context.view_layer.objects.active = o
        o.select_set(True)
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(E("NAAD_HOEK", "30")))
    M = T @ R  # van add-on-coordinaten naar de plek in beeld voor stuk A
    bpy.context.view_layer.update()

    # gouden pennen half in de gaten van stuk A: het gat is half de pen plus 0,3 mm diep, dus het midden van de pen
    # staat op het snijvlak en de helft steekt eruit
    goud = ns["goud"]()
    pen_l = float(sa.get("sj_pen_lengte", 12.0))
    pennen = []
    for g in gaten:
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=g["pen_d"] / 2, depth=pen_l)
        p = bpy.context.active_object
        bv = p.modifiers.new("afschuin", "BEVEL")
        bv.width, bv.segments = 0.5, 3
        p.data.materials.append(goud)
        for f in p.data.polygons:
            f.use_smooth = abs(f.normal.z) < 0.99
        p.matrix_world = Matrix.Translation(M @ Vector(g["p"]))
        pennen.append(p)

    h = 520.0
    ns["studio"](h)
    wand = next(o for o in s.objects if o.name == "wand")
    wand.location.y += E("NAAD_WAND_Y", "-120")

    # strijklicht laag over het snijvlak, zodat de 0,6 mm diepe nummers schaduw geven
    mid = sum((M @ Vector(g["p"]) for g in gaten), Vector()) / len(gaten)

    def lamp(naam, plek, maat, kracht, kleur):
        ld = bpy.data.lights.new(naam, "AREA")
        ld.shape, ld.size, ld.energy = "DISK", maat, kracht
        ld.color = ns["srgb"](kleur)[:3]
        o = bpy.data.objects.new(naam, ld)
        s.collection.objects.link(o)
        o.location = mid + Vector(plek)
        o.rotation_euler = (mid - o.location).to_track_quat("-Z", "Y").to_euler()
    lamp("strijk", (E("NAAD_SX", "420"), E("NAAD_SY", "-160"), E("NAAD_SZ", "70")), 60, E("NAAD_SK", "2.5e6"), "FFF1DC")

    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = int(SAMPLES)
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 6
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1920, 1080, int(SCHAAL)
    s.view_settings.view_transform = "AgX"
    try:
        s.view_settings.look = "AgX - Punchy"
    except Exception:  # noqa: BLE001
        pass

    richting = Vector((E("NAAD_DRAAI", "0.55"), E("NAAD_RY", "-1.0"), E("NAAD_KANTEL", "0.95")))
    xb = (E("NAAD_X0", "0.47"), E("NAAD_X1", "0.98"))
    yb = (E("NAAD_Y0", "0.04"), E("NAAD_Y1", "0.96"))
    # kader: de pennen en de nummers op het snijvlak, met wat ruimte, en stuk B dat erboven hangt valt deels buiten beeld
    hulp = []
    if os.environ.get("NAAD_KADER", "vlak") == "vlak":
        for l in labels:
            for dx in (-1, 1):
                bpy.ops.mesh.primitive_cube_add(size=1, location=M @ Vector(l["p"]))
                c = bpy.context.active_object
                c.scale = (l["breed"], l["breed"], l["h"])
                hulp.append(c)
        for p_ in pennen:
            c = p_.copy()
            c.scale = (E("NAAD_RUIM", "6"),) * 3
            s.collection.objects.link(c)
            hulp.append(c)
        kader = hulp
    else:
        kader = [sa] + pennen
    cam = ns["camera"](kader, richting, xb, yb, lens=E("NAAD_LENS", "85"))
    for c in hulp:
        bpy.data.objects.remove(c)
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (cam.location - mid).length
    cam.data.dof.aperture_fstop = E("NAAD_F", "5.6")

    def vak(punten):
        uv = [world_to_camera_view(s, cam, p) for p in punten]
        return [round(min(q.x for q in uv), 4), round(max(q.x for q in uv), 4),
                round(1 - max(q.y for q in uv), 4), round(1 - min(q.y for q in uv), 4)]

    meta = {"model": "Horse Statue 01, Poly Haven, CC0", "printer": ns["PRINTER"], "bed_mm": ns["BED"],
            "stuk_onder": A, "stuk_boven": B, "as": as_, "opgetild_mm": OP,
            "gaten": len(gaten), "pen_d_mm": sorted({g["pen_d"] for g in gaten}),
            "gat_d_mm": sorted({round(2 * g["r_gat"], 2) for g in gaten}),
            "speling_mm": sorted({round(g["r_gat"] - g["pen_d"] / 2, 2) for g in gaten}),
            "gat_diepte_mm": sorted({g["diepte"] for g in gaten}), "pen_lengte_mm": pen_l,
            "nummers": [{"tekst": l["tekst"], "hoogte_mm": l["h"], "breed_mm": l["breed"],
                         "vak": vak([M @ Vector(l["p"])])} for l in labels],
            "nummer_diepte_mm": sa.get("sj_label_diepte_mm"),
            "maat_a_mm": [round(v, 1) for v in sa.dimensions], "maat_b_mm": [round(v, 1) for v in sb.dimensions],
            "vak_a": vak(ns["punten"]([sa])), "vak_b": vak(ns["punten"]([sb])),
            "vak_pennen": vak([p.matrix_world.translation for p in pennen]),
            "pennen_xy": [vak([p.matrix_world.translation + Vector((0, 0, pen_l / 2))])[::2] for p in pennen]}
    json.dump(meta, open(os.path.splitext(PNG)[0] + ".json", "w"), indent=1)
    log(json.dumps(meta))
    s.render.filepath = PNG
    bpy.ops.render.render(write_still=True)
    log("klaar", PNG)


main()
