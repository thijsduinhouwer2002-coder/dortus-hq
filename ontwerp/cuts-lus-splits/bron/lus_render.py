"""Lus Click Cuts: het paard valt uit in stukken die passen (#853, Beeldmaker, 4 dec 2026).

blender -b --factory-startup --python lus_render.py -- <click_cuts.zip> <modelmap horse_statue_01> <uitmap> <samples> [schaal%]

Gebruikt de functies van ontwerp/cuts-hoofdbeeld/bron/hoofdbeeld.py (zelfde paard, zelfde studio, zelfde echte knop
Split to fit van Click Cuts). Eén vaste camera voor alle beeldjes: hij wordt berekend op de stand met de stukken het
verst uit elkaar, en dat is in elke run gelijk, dus elke job in Actions krijgt precies dezelfde camera.

LUS_T: komma-lijst met standen. "h" = het hele paard in één grijze kleur. Een getal t van 0 tot 1 = de stukken met de
kleuren van de add-on, t keer de grootste afstand uit elkaar (LUS_UIT, standaard 0.42, zoals het hoofdbeeld), met een
gouden pen op elk gatenpaar halverwege de twee stukken.
Per stand: <uitmap>/sNNN.png (NNN = t x 100, of h) en sNNN.json (wat de add-on meldde en waar alles in beeld staat).

Model: Horse Statue 01 van Poly Haven (https://polyhaven.com/a/horse_statue_01), licentie CC0
(https://polyhaven.com/license). Geen AI-beeld. Renders, geen foto van een print.
"""
import json
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

HIER = os.path.dirname(os.path.abspath(__file__))
HB = os.path.join(HIER, "..", "..", "cuts-hoofdbeeld", "bron", "hoofdbeeld.py")

a = sys.argv[sys.argv.index("--") + 1:]
ZIP, MODEL, UITMAP = a[0], a[1], a[2]
SAMPLES = a[3] if len(a) > 3 else "48"
SCHAAL = a[4] if len(a) > 4 else "100"
os.makedirs(UITMAP, exist_ok=True)

# hoofdbeeld.py inlezen zonder zijn main() te draaien; zijn argumenten krijgen dezelfde zip, model en samples
bron = open(HB, encoding="utf-8").read()
assert bron.rstrip().endswith("main()"), "hoofdbeeld.py eindigt niet op main()"
sys.argv = [sys.argv[0], "--", ZIP, MODEL, os.path.join(UITMAP, "_niet.png"), os.path.join(UITMAP, "_niet.json"),
            SAMPLES, SCHAAL]
ns = {"__name__": "hoofdbeeld", "__file__": HB}
exec(compile(bron.rstrip()[: -len("main()")], HB, "exec"), ns)
ns["BX"], ns["BY"] = 1920, 1080
UIT_MAX = float(os.environ.get("LUS_UIT", "0.42"))
STANDEN = [x.strip() for x in os.environ.get("LUS_T", "h,0,0.5,1").split(",") if x.strip()]


def log(*t):
    print("[lus]", *t, flush=True)


def zet_uit(stukken, rechts, t, goud):
    s = bpy.context.scene
    for o in list(s.objects):
        if o.get("hb_pen"):
            bpy.data.objects.remove(o)
    for o in stukken:
        o.location = (0, 0, 0)
    bpy.context.view_layer.update()
    ns["UITF"] = UIT_MAX * t
    d = ns["uit_elkaar"](stukken, rechts)
    n = ns["pennen"](stukken, d, rechts, goud) if t > 0 else 0
    bpy.context.view_layer.update()
    return n


def main():
    ob, dims = ns["laad"]()
    h = dims.z
    voor, stukken, bak = ns["splits"](ob)
    for b in bak:
        bpy.data.objects.remove(b)
    ns["kleur_stukken"](stukken)
    afstand = float(os.environ.get("HB_AFSTAND", "320"))
    links, rechts = Vector((-afstand, 0, 0)), Vector((afstand * 0.55, 0, 0))
    goud = ns["goud"]()
    voor.data.materials.clear()
    voor.data.materials.append(ns["plastic"]("voor", ns["srgb"]("C9C2CF"), rough=0.5, coat=0.05))
    vol = ns["bouwvolume"](links)
    ns["studio"](h)
    s = bpy.context.scene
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

    # het hele paard staat op de plek van de stukken, met zijn voet op de vloer
    bpy.context.view_layer.update()
    voor.location = (0, 0, 0)
    bpy.context.view_layer.update()
    laag = min((voor.matrix_world @ v.co).z for v in voor.data.vertices)
    voor.location = rechts + Vector((0, 0, -laag))

    # vaste camera op de verste stand (plus het hele paard en het bouwvolume)
    zet_uit(stukken, rechts, 1.0, goud)
    xb = (float(os.environ.get("HB_X0", "0.44")), 0.975)
    ns["camera"]([voor] + stukken + vol,
                 Vector((float(os.environ.get("HB_DRAAI", "0.35")), -1.0, float(os.environ.get("HB_KANTEL", "0.18")))),
                 xb, (float(os.environ.get("HB_Y0", "0.17")), 0.93), lens=70)
    cam = s.camera

    def vak(lijst):
        uv = [world_to_camera_view(s, cam, p) for p in ns["punten"](lijst)]
        return [min(q.x for q in uv), max(q.x for q in uv), 1 - max(q.y for q in uv), 1 - min(q.y for q in uv)]

    maten = [sorted(round(v, 1) for v in o.dimensions) for o in stukken]
    for st in STANDEN:
        heel = st == "h"
        t = 0.0 if heel else float(st)
        n_pen = zet_uit(stukken, rechts, t, goud)
        # alleen in beeld: het hele paard of de stukken met pennen, plus bouwvolume, plaat en wand
        vast = set(vol) | {o for o in s.objects if o.name == "wand"}
        for o in s.objects:
            if o.type != "MESH":
                continue
            if o is voor:
                o.hide_render = not heel
            elif o in stukken or o.get("hb_pen"):
                o.hide_render = heel
            else:
                o.hide_render = o not in vast
        bpy.context.view_layer.update()
        naam = "sh" if heel else "s%03d" % round(t * 100)
        meta = {"stand": st, "t": t, "uit": UIT_MAX * t, "heel": heel,
                "model": "Horse Statue 01, Poly Haven, CC0", "hoogte_mm": round(h, 1),
                "breedte_mm": round(dims.x, 1), "diepte_mm": round(dims.y, 1),
                "printer": ns["PRINTER"], "bed_mm": ns["BED"], "stukken": len(stukken), "pennen": n_pen,
                "status": [o.get("sj_status") for o in stukken], "grootste_stuk_mm": max(maten, key=lambda m: m[2]),
                "alle_passen": all(m[2] <= ns["BED"] for m in maten),
                "vak_voor": vak([voor]), "vak_bed": vak(vol[:1]), "vak_na": vak(stukken)}
        json.dump(meta, open(os.path.join(UITMAP, naam + ".json"), "w"), indent=1)
        s.render.filepath = os.path.join(UITMAP, naam + ".png")
        bpy.ops.render.render(write_still=True)
        log("klaar", naam, "pennen", n_pen, "stukken", len(stukken))


main()
