"""M20, 23 dec 2026: werkt stap 6 van de hulppagina (weights on a voxel copy) op een echt figuur met vingers?

Speelt de zeven punten van stap 6 na op VRoid AvatarSample_D (CC0), met de overdracht in Object Mode:
kopie actief, alle originele meshes tegelijk gekozen. Schrijft niets naar schijf.

Draaien:  blender -b --factory-startup --python-exit-code 1 -P m20-stap6-test.py -- <D.glb> [0.01] [0.005] [standaard]
Elke maat is een eigen proef op een vers ingeladen figuur (zonder maat: 0.01).
"standaard" laadt met de gewone Bone Dir van de glTF-import, anders Temperance.
"""
import contextlib
import io
import json
import math
import sys
import time

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

if not bpy.app.background:
    raise SystemExit("Alleen met -b draaien: het script maakt de scene leeg.")

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if not ARGS:
    raise SystemExit("Geef het pad naar D.glb na --")
GLB = ARGS[0]
STANDAARD = "standaard" in ARGS[1:]
MATEN = [float(a) for a in ARGS[1:] if a != "standaard"] or [0.01]
VINGERS = ("Thumb", "Index", "Middle", "Ring", "Little")
EPS = 1e-6


# ---------- gereedschap ----------
def object_mode():
    if bpy.context.object and bpy.context.object.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")


def kies(actief, *rest):
    object_mode()
    bpy.ops.object.select_all(action="DESELECT")
    for o in rest:
        o.select_set(True)
    actief.select_set(True)
    bpy.context.view_layer.objects.active = actief


def leeg():
    object_mode()
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for soort in (bpy.data.meshes, bpy.data.armatures):
        for d in list(soort):
            soort.remove(d)


def gewichten(o, namen):
    """Per punt {bot: aandeel}, opgeteld 1. Leeg als geen enkel bot het punt vasthoudt."""
    naam = {g.index: g.name for g in o.vertex_groups if g.name in namen}
    rij = []
    for v in o.data.vertices:
        d = {naam[g.group]: g.weight for g in v.groups if g.group in naam and g.weight > EPS}
        s = sum(d.values())
        rij.append({k: w / s for k, w in d.items()} if s > EPS else {})
    return rij


def bind(arm, meshes, soort):
    """Ctrl+P. Geeft het aantal keer dat Blender de Bone Heat-fout meldt."""
    kies(arm, *meshes)
    vang, extra = io.StringIO(), ""
    with contextlib.redirect_stdout(vang):
        try:
            bpy.ops.object.parent_set(type=soort)
        except RuntimeError as e:
            extra = str(e)
    tekst = vang.getvalue() + extra
    if extra and "Bone Heat" not in extra:
        raise RuntimeError(extra)
    return tekst.count("Bone Heat Weighting")


def vinger(bot):
    """'J_Bip_L_Index2' -> ('L', 'Index'), anders None."""
    for kant in ("L", "R"):
        for v in VINGERS:
            if bot.startswith(f"J_Bip_{kant}_{v}"):
                return kant, v
    return None


# ---------- laden ----------
def laden():
    """Figuur inladen, eigen gewichten eerst bewaren als maatstaf en dan weghalen."""
    leeg()
    bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="BLENDER" if STANDAARD else "TEMPERANCE")
    arm = max((o for o in bpy.data.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    meshes = [o for o in bpy.data.objects if o.type == "MESH"
              and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    for o in [o for o in bpy.data.objects if o.type == "MESH" and o not in meshes]:
        bpy.data.objects.remove(o, do_unlink=True)
    namen = {b.name for b in arm.data.bones if b.use_deform}
    echt = {o.name: gewichten(o, namen) for o in meshes}
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()
    bpy.context.view_layer.update()
    return arm, meshes, namen, echt


# ---------- punt 3: opruimen ----------
def eilanden(bm):
    bm.verts.ensure_lookup_table()
    gezien, uit = set(), []
    for start in bm.verts:
        if start.index in gezien:
            continue
        gezien.add(start.index)
        stapel, stuk = [start], []
        while stapel:
            v = stapel.pop()
            stuk.append(v.index)
            for e in v.link_edges:
                w = e.other_vert(v)
                if w.index not in gezien:
                    gezien.add(w.index)
                    stapel.append(w)
        uit.append(stuk)
    return sorted(uit, key=len, reverse=True)


def boom_van(bm, stuk):
    nieuw = {i: k for k, i in enumerate(stuk)}
    vlak = {f.index: [nieuw[v.index] for v in f.verts] for i in stuk for f in bm.verts[i].link_faces}
    return BVHTree.FromPolygons([bm.verts[i].co.copy() for i in stuk], list(vlak.values()))


def binnen(boom, punt):
    """Ligt punt in het dichte stuk? Drie stralen tellen, meerderheid beslist."""
    stem = 0
    for r in (Vector((.137, .291, .947)), Vector((-.713, .211, .669)), Vector((.317, -.881, -.351))):
        r = r.normalized()
        p, n = punt.copy(), 0
        while n < 200:
            raak = boom.ray_cast(p, r)
            if raak[0] is None:
                break
            n += 1
            p = raak[0] + r * 1e-5
        stem += n % 2
    return stem >= 2


def opruimen(proxy, arm):
    """Punt 3 van de pagina: weg wat in het lijf zit en wat geen bot bevat; een stuk ernaast met een bot blijft."""
    naar = proxy.matrix_world.inverted() @ arm.matrix_world
    botpunten = [naar @ b.head_local.lerp(b.tail_local, f)
                 for b in arm.data.bones if b.use_deform for f in (.1, .5, .9)]
    bm = bmesh.new()
    bm.from_mesh(proxy.data)
    bm.faces.index_update()
    stukken = eilanden(bm)
    lijf = boom_van(bm, stukken[0])
    weg, tel = [], {"stukken": len(stukken), "binnen_weg": 0, "zonder_bot_weg": 0, "met_bot_gehouden": 0}
    tel["grootste_stuk"] = len(stukken[0])
    for stuk in stukken[1:]:
        if binnen(lijf, bm.verts[stuk[0]].co):
            tel["binnen_weg"] += 1
            weg += stuk
        elif any(binnen(boom_van(bm, stuk), p) for p in botpunten):
            tel["met_bot_gehouden"] += 1
        else:
            tel["zonder_bot_weg"] += 1
            weg += stuk
    tel["punten_weg"] = len(weg)
    bmesh.ops.delete(bm, geom=[bm.verts[i] for i in weg], context="VERTS")
    bm.to_mesh(proxy.data)
    bm.free()
    proxy.data.update()
    return tel


# ---------- meten ----------
def vingers_meten(meshes, namen, echt):
    """Punten die bij VRoid zelf voor meer dan de helft bij een vinger horen: waar hangen ze nu aan?"""
    som = {}
    for o in meshes:
        for oud, nu in zip(echt[o.name], gewichten(o, namen)):
            per = {}
            for bot, w in oud.items():
                if vinger(bot):
                    per[vinger(bot)] = per.get(vinger(bot), 0) + w
            if not per or max(per.values()) <= .5:
                continue
            v = max(per, key=per.get)
            s = som.setdefault(v, {"punten": 0, "met_gewicht": 0, "eigen": 0.0, "andere_vinger": 0.0})
            s["punten"] += 1
            s["met_gewicht"] += bool(nu)
            for bot, w in nu.items():
                if vinger(bot) == v:
                    s["eigen"] += w
                elif vinger(bot):
                    s["andere_vinger"] += w
    for s in som.values():
        s["eigen_pct"] = round(100 * s.pop("eigen") / s["punten"], 1)
        s["andere_vinger_pct"] = round(100 * s.pop("andere_vinger") / s["punten"], 1)
    return som


def wereldpunten(meshes):
    dg = bpy.context.evaluated_depsgraph_get()
    uit = {}
    for o in meshes:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        uit[o.name] = [ev.matrix_world @ v.co for v in me.vertices]
        ev.to_mesh_clear()
    return uit


def wijsvinger_buigen(arm, meshes, echt, kant):
    """Alleen de wijsvinger 60 graden buigen. Hoe ver gaan de punten van elke vinger mee (in mm)?"""
    pb = arm.pose.bones.get(f"J_Bip_{kant}_Index1")
    if pb is None:
        return None
    voor = wereldpunten(meshes)
    kop = pb.head.copy()
    as_ = (arm.matrix_world.to_3x3().inverted() @ Vector((0, 1, 0))).normalized()
    pb.matrix = Matrix.Translation(kop) @ Matrix.Rotation(math.radians(60), 4, as_) @ Matrix.Translation(-kop) @ pb.matrix
    bpy.context.view_layer.update()
    na = wereldpunten(meshes)
    pb.matrix_basis = Matrix()
    bpy.context.view_layer.update()
    ver = {}
    for o in meshes:
        for oud, a, b in zip(echt[o.name], voor[o.name], na[o.name]):
            if not oud:
                continue
            v = vinger(max(oud, key=oud.get))
            if v and v[0] == kant:
                ver.setdefault(v[1], []).append((a - b).length * 1000)
    return {v: round(sum(x) / len(x), 1) for v, x in ver.items()}


# ---------- stap 6 ----------
def proef(maat):
    t0 = time.perf_counter()
    arm, meshes, namen, echt = laden()
    print(f"\n== Blender {bpy.app.version_string}, voxel {maat} m, "
          f"Bone Dir {'standaard' if STANDAARD else 'Temperance'}, {len(namen)} vervormende botten", flush=True)

    # Ter vergelijking: Automatic Weights rechtstreeks, op kopieen die daarna weg gaan.
    los = []
    for o in meshes:
        k = o.copy()
        k.data = o.data.copy()
        bpy.context.collection.objects.link(k)
        los.append(k)
    fout0 = bind(arm, los, "ARMATURE_AUTO")
    leeg0 = sum(1 for k in los for w in gewichten(k, namen) if not w)
    print(f"  zonder kopie: {fout0} keer de Bone Heat-fout, {leeg0} punten zonder gewicht", flush=True)
    for k in los:
        bpy.data.objects.remove(k, do_unlink=True)

    # 1. Make the copy: rig en meshes samen Ctrl+A > Scale, dan alleen de meshes Shift+D, Enter, Ctrl+J.
    kies(arm, *meshes)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    schaal = max(abs(s - 1) for o in (arm, *meshes) for s in o.matrix_world.to_scale())
    kies(meshes[0], *meshes[1:])
    bpy.ops.object.duplicate(linked=False)
    kopieen = list(bpy.context.selected_objects)
    kies(kopieen[0], *kopieen[1:])
    if len(kopieen) > 1:
        bpy.ops.object.join()
    proxy = bpy.context.view_layer.objects.active
    proxy.name = "proxy"

    # 2. Remesh it.
    proxy.data.remesh_mode = "VOXEL"
    proxy.data.remesh_voxel_size = maat
    voor = len(proxy.data.vertices)
    bpy.ops.object.voxel_remesh()
    if len(proxy.data.vertices) == voor:
        raise RuntimeError("Voxel Remesh veranderde niets")
    kopie_punten = len(proxy.data.vertices)

    # 3. Remove what is left inside.
    tel = opruimen(proxy, arm)
    print(f"  kopie: {kopie_punten} punten, schaal wijkt {schaal:.4f} af van 1, opruimen {tel}", flush=True)

    # 4. Weight the proxy.
    t = time.perf_counter()
    fout = bind(arm, [proxy], "ARMATURE_AUTO")
    leeg_kopie = sum(1 for w in gewichten(proxy, namen) if not w)
    print(f"  kopie binden: {fout} keer de Bone Heat-fout, {leeg_kopie} van {len(proxy.data.vertices)} punten "
          f"zonder gewicht, {time.perf_counter() - t:.1f} s", flush=True)

    # 5. Prepare the original: With Empty Groups.
    bind(arm, meshes, "ARMATURE_NAME")

    # 6. Transfer, in Object Mode: originelen gekozen, kopie als laatste (actief).
    kies(proxy, *meshes)
    if bpy.context.mode != "OBJECT":
        raise RuntimeError("Niet in Object Mode")
    uit = bpy.ops.object.data_transfer(data_type="VGROUP_WEIGHTS", vert_mapping="POLYINTERP_NEAREST",
                                       layers_select_src="ALL", layers_select_dst="NAME")
    if "FINISHED" not in uit:
        raise RuntimeError(f"Transfer Mesh Data gaf {uit}")
    na_overdracht = sum(1 for o in meshes for w in gewichten(o, namen) if not w)

    # 7. Tidy up: per mesh in Weight Paint Limit Total 4 en Normalize All, met de gewone instellingen.
    proxy.hide_set(True)
    for o in meshes:
        kies(o)
        bpy.ops.object.mode_set(mode="WEIGHT_PAINT")
        bpy.ops.object.vertex_group_limit_total(limit=4)
        bpy.ops.object.vertex_group_normalize_all()
        bpy.ops.object.mode_set(mode="OBJECT")

    # Uitslag
    per_mesh = {}
    for o in meshes:
        W = gewichten(o, namen)
        per_mesh[o.name] = {"punten": len(W), "met_gewicht": sum(1 for w in W if w),
                            "meeste_botten_per_punt": max((len(w) for w in W), default=0)}
        print(f"  mesh {o.name:<12} {per_mesh[o.name]['met_gewicht']}/{len(W)} punten met gewicht, "
              f"hooguit {per_mesh[o.name]['meeste_botten_per_punt']} botten per punt", flush=True)
    vingers = vingers_meten(meshes, namen, echt)
    for (kant, v), s in sorted(vingers.items()):
        print(f"  vinger {kant} {v:<7} {s['met_gewicht']}/{s['punten']} punten met gewicht, "
              f"{s['eigen_pct']}% aan de eigen vinger, {s['andere_vinger_pct']}% aan een andere vinger", flush=True)
    buigen = {k: wijsvinger_buigen(arm, meshes, echt, k) for k in ("L", "R")}
    for k, d in buigen.items():
        print(f"  wijsvinger {k} 60 graden gebogen, gemiddeld meebewogen in mm: {d}", flush=True)

    leeg_eind = sum(m["punten"] - m["met_gewicht"] for m in per_mesh.values())
    r = {"blender": bpy.app.version_string, "voxel_m": maat, "bone_dir": "standaard" if STANDAARD else "Temperance",
         "direct": {"fouten": fout0, "lege_punten": leeg0}, "kopie_punten": kopie_punten, "opruimen": tel,
         "kopie_fouten": fout, "kopie_lege_punten": leeg_kopie, "leeg_na_overdracht": na_overdracht,
         "leeg_aan_het_eind": leeg_eind, "per_mesh": per_mesh,
         "vingers": {f"{k}_{v}": s for (k, v), s in vingers.items()}, "wijsvinger_mm": buigen,
         "s": round(time.perf_counter() - t0, 1)}
    print(f"  UITSLAG voxel {maat} m: {'GOED' if not fout and not leeg_eind else 'NIET GOED'}, "
          f"{fout} fouten, {leeg_eind} punten zonder gewicht, {r['s']} s", flush=True)
    return r


UIT = [proef(m) for m in MATEN]
print("M20_RESULTAAT " + json.dumps(UIT), flush=True)
