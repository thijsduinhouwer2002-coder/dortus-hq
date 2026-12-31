"""Galerijbeeld Click Cuts "Not just figures" (31 dec 2026): dier, borstbeeld en gewoon voorwerp, heel en in delen.

blender -b --factory-startup --python breed.py -- <hoofdbeeld.py> <click_cuts.zip> <map met modellen> <uit.png> <json> [samples] [schaal%]

Drie modellen van Poly Haven (CC0): achteraan op een trede het hele model in één kleur, ervoor hetzelfde model na de
echte knop Split to fit, uit elkaar, met de kleuren van de add-on en een gouden pen op elk gatenpaar.
Maten en aantallen komen uit de add-on en gaan naar <json>. Een render, geen foto van een print.
Omgeving: BR_MODELLEN "id:langste maat in mm:draai in graden,..." en HB_PRINTER.
"""
import json
import os
import sys

import bpy
from mathutils import Matrix, Vector

a = sys.argv[sys.argv.index("--") + 1:]
HB, ZIPPAD, MAP, UIT_PNG, META_JSON = a[:5]
SAMPLES = int(a[5]) if len(a) > 5 else 64
SCHAAL = int(a[6]) if len(a) > 6 else 100
_b = (UIT_PNG, META_JSON, SAMPLES, SCHAAL)
sys.argv = [sys.argv[0], "--", ZIPPAD, MAP, UIT_PNG, META_JSON]
exec(compile(open(HB).read().rsplit("\nmain()", 1)[0], HB, "exec"))  # noqa: S102
UIT_PNG, META_JSON, SAMPLES, SCHAAL = _b
LIJST = [r.split(":") for r in os.environ.get(
    "BR_MODELLEN", "carved_wooden_elephant:350:0,marble_bust_01:350:0,jug_01:350:0").split(",")]
BEDDEN = {"A1": 256.0, "A1MINI": 180.0}


def laad_een(naam, maat, draai):
    s = bpy.context.scene
    oud = set(s.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(MAP, naam, f"{naam}_1k.gltf"))
    nieuw = [o for o in s.objects if o not in oud]
    delen = [o for o in nieuw if o.type == "MESH"]
    for o in s.objects:
        o.select_set(o in delen)
    ob = delen[0]
    bpy.context.view_layer.objects.active = ob
    if len(delen) > 1:
        bpy.ops.object.join()
    ob.data.transform(Matrix.Rotation(math.radians(draai), 4, "Z") @ ob.matrix_world)
    ob.parent = None
    ob.matrix_world = Matrix.Identity(4)
    for o in nieuw:
        try:
            if o is not ob:
                bpy.data.objects.remove(o)
        except ReferenceError:
            pass

    def vak():
        ps = [v.co for v in ob.data.vertices]
        return [Vector([f(p[i] for p in ps) for i in range(3)]) for f in (min, max)]
    mn, mx = vak()
    ob.data.transform(Matrix.Scale(maat / max(mx - mn), 4))
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.05)
    bm.to_mesh(ob.data)
    bm.free()
    mn, mx = vak()
    ob.data.transform(Matrix.Translation(Vector((-(mn.x + mx.x) / 2, -(mn.y + mx.y) / 2, -mn.z))))
    for p in ob.data.polygons:
        p.use_smooth = True
    ob.name = naam
    return ob, mx - mn


def main():
    s = bpy.context.scene
    bpy.ops.extensions.package_install_files(filepath=ZIPPAD, repo="user_default", enable_on_install=True)
    for o in list(s.objects):
        bpy.data.objects.remove(o)
    s.unit_settings.system = "METRIC"
    s.unit_settings.scale_length = 0.001
    s.unit_settings.length_unit = "MILLIMETERS"
    kwijt_model = sys.modules["bl_ext.user_default.click_cuts.in_een_klik"].kwijt_model
    heelkleur, pen = plastic("heel", srgb("EADFCB"), rough=0.5), goud()
    voor_, achter, meta = [], [], []
    x = 0.0
    diep, trede = 330.0, float(os.environ.get("BR_TREDE", "330"))
    for naam, maat, draai in LIJST:
        ob, dims = laad_een(naam, float(maat), float(draai))
        heel, stukken, bak = splits(ob)
        for b in bak:
            bpy.data.objects.remove(b)
        kleur_stukken(stukken)
        d = uit_elkaar(stukken, Vector((0, 0, 0)))
        bpy.context.view_layer.update()
        ps = punten(stukken)
        breed = max(p.x for p in ps) - min(p.x for p in ps)
        plek = Vector((x + breed / 2 - (max(p.x for p in ps) + min(p.x for p in ps)) / 2, 0, 0))
        d = uit_elkaar(stukken, plek)
        n = pennen(stukken, d, plek, pen)
        heel.location = (plek.x, diep, trede)
        heel.data.materials.clear()
        heel.data.materials.append(heelkleur)
        for p in heel.data.polygons:
            p.material_index = 0
        bpy.context.view_layer.update()
        bed = BEDDEN[PRINTER]
        maten = [sorted(round(v, 1) for v in o.dimensions) for o in stukken]
        meta.append({"model": naam, "maat_mm": [round(v, 1) for v in dims], "stukken": len(stukken), "pennen": n,
                     "status": [o.get("sj_status") for o in stukken], "deel_kwijt": kwijt_model(s) is not None,
                     "alle_passen": all(m[2] <= bed for m in maten), "stukmaten": maten})
        # losse kopieën: de volgende Split to fit ruimt de stukken van deze op
        vast = []
        for o in stukken + [heel]:
            k = bpy.data.objects.new("vast", o.data.copy())
            k.data.transform(o.matrix_world)
            k["hb_deel"] = 1
            s.collection.objects.link(k)
            vast.append(k)
        bpy.data.objects.remove(heel)
        voor_.append(vast[:-1])
        achter.append(vast[-1])
        x += breed + float(os.environ.get("BR_TUSSEN", "55"))
    alles = [o for l in voor_ for o in l] + achter
    # alles rond x = 0
    ps = punten(alles)
    mid = (max(p.x for p in ps) + min(p.x for p in ps)) / 2
    for o in s.objects:
        if o.get("hb_deel") or o.get("hb_pen") or o in achter:
            o.matrix_world = Matrix.Translation(Vector((-mid, 0, 0))) @ o.matrix_world
    h = float(os.environ.get("BR_LICHT", "620"))
    studio(h)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, diep + 200, trede / 2))
    t = bpy.context.active_object
    t.name = "trede"
    t.scale = (12000, 700, trede)
    t.data.materials.append(plastic("trede", srgb("3A254B"), rough=0.9, coat=0.0))
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = SAMPLES
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 6
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = BX, BY, SCHAAL
    s.view_settings.view_transform = "AgX"
    s.view_settings.exposure = float(os.environ.get("BR_LICHTER", "0.9"))
    try:
        s.view_settings.look = "AgX - Punchy"
    except Exception:  # noqa: BLE001
        pass
    bpy.context.view_layer.update()
    ok = set(alles) | {o for o in s.objects if o.get("hb_pen") or o.name in ("wand", "trede")}
    for o in s.objects:
        if o.type == "MESH":
            o.hide_render = o not in ok
            if o in ok:
                o.hide_set(False)
    cam = camera(alles, Vector((0.0, -1.0, float(os.environ.get("HB_KANTEL", "0.2")))),
                 (float(os.environ.get("BR_X0", "0.33")), 0.97), (0.09, 0.90), lens=90)

    def vak(lijst):
        uv = [world_to_camera_view(s, cam, p) for p in punten(lijst)]
        return [min(q.x for q in uv), max(q.x for q in uv), 1 - max(q.y for q in uv), 1 - min(q.y for q in uv)]
    for m, st, he in zip(meta, voor_, achter):
        m["vak_delen"], m["vak_heel"] = vak(st), vak([he])
    with open(META_JSON, "w") as f:
        json.dump({"printer": PRINTER, "bed_mm": BEDDEN[PRINTER], "modellen": meta}, f, indent=1)
    log("meta", json.dumps(meta))
    s.render.filepath = UIT_PNG
    bpy.ops.render.render(write_still=True)
    log("klaar", UIT_PNG)


main()
