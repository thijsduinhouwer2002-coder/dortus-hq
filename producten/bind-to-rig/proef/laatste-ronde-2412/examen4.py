"""M27: een figuur, een Blender-start. Vergelijkt de gewichten van de maker met Automatic Weights, losse delen splitsen
en opnieuw binden, en Click Bind (uit de zip). Wordt gestart door draai.py:
  blender -b --factory-startup --python-exit-code 1 -P meting.py -- <id> <uit.json> <map met click_bind> [heur=BLENDER] [shd=<map>]
Verandert geen bronbestand. Schrijft na elke manier de json bij, dus een afgebroken run houdt wat er al was.
"""
import contextlib
import ctypes
import io
import json
import os
import subprocess
import sys
import time
import resource

import bpy
import numpy as np
from mathutils import kdtree

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import maat  # noqa: E402

bpy.ops.wm.read_factory_settings(use_empty=True)
ARGS = sys.argv[sys.argv.index("--") + 1:]
ID, UIT, CBMAP = ARGS[:3]
OPT = dict(a.split("=", 1) for a in ARGS[3:])
HEUR = OPT.get("heur", "TEMPERANCE")
PROJECTEN = os.environ.get("M27_PROJECTEN", "C:/Users/thijs/Projects")
MERK, STUK = "m27_id", "m27_stuk"
UITSLAG = {}


def piek_ram_mb():
    return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, 1)


def bewaar():
    UITSLAG["piek_ram_mb"] = piek_ram_mb()
    with open(UIT, "w", encoding="utf-8") as f:
        json.dump(UITSLAG, f, indent=1, ensure_ascii=False)


# ------------------------------------------------------------------ laden
def leeg():
    for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.armatures, bpy.data.actions):
        for x in list(coll):
            coll.remove(x)


def laden(fig):
    leeg()
    pad = os.path.join(PROJECTEN, fig["pad"])
    if pad.lower().endswith(".blend"):
        with bpy.data.libraries.load(pad, link=False) as (src, dst):
            mist = [n for n in fig["objecten"] if n not in src.objects]
            if mist:
                raise ValueError(f"objecten niet in bestand: {mist}")
            dst.objects = list(fig["objecten"])
        objs = [o for o in dst.objects if o is not None]
        rigs = {m.object for o in objs for m in o.modifiers if m.type == "ARMATURE" and m.object}
        if len(rigs) != 1:
            raise ValueError(f"{len(rigs)} skeletten gevonden, 1 verwacht")
        arm, meshes = rigs.pop(), objs
        for o in [arm] + meshes:
            if o.name not in bpy.context.scene.collection.objects:
                bpy.context.scene.collection.objects.link(o)
    else:
        bpy.ops.import_scene.gltf(filepath=pad, bone_heuristic=HEUR)
        arm = max((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
        meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"
                  and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
        for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in meshes]:
            bpy.data.objects.remove(o)
    if arm.animation_data:
        arm.animation_data_clear()
    arm.data.pose_position = "REST"
    arm.hide_viewport = False
    arm.hide_set(False)
    bpy.context.view_layer.update()
    for o in meshes:
        if any(m.type == "MIRROR" for m in o.modifiers):
            raise ValueError(f"{o.name} heeft een Mirror-modifier")
    if not meshes:
        raise ValueError("geen mesh met dit skelet")
    return arm, meshes


def kopieen(meshes):
    """Verse kopieen zonder ouder, gewichten, modifiers en shape keys. Elk punt draagt zijn eigen nummer."""
    uit, n0 = [], 0
    for nr, o in enumerate(meshes):
        n = o.copy()
        n.data = o.data.copy()
        bpy.context.scene.collection.objects.link(n)
        mw = o.matrix_world.copy()
        n.animation_data_clear()
        n.constraints.clear()
        n.parent = None
        n.matrix_world = mw
        n.modifiers.clear()
        if n.data.shape_keys:
            n.shape_key_clear()
        n.vertex_groups.clear()
        n.hide_viewport = n.hide_select = False
        n.hide_set(False)
        at = n.data.attributes.new(MERK, "INT", "POINT")
        at.data.foreach_set("value", np.arange(n0, n0 + len(n.data.vertices), dtype=np.int32))
        st = n.data.attributes.new(STUK, "INT", "POINT")
        st.data.foreach_set("value", np.full(len(n.data.vertices), nr, dtype=np.int32))
        n0 += len(n.data.vertices)
        uit.append(n)
    bpy.context.view_layer.update()
    return uit


def opruimen(objs):
    for o in objs:
        me = o.data
        bpy.data.objects.remove(o)
        if me.users == 0:
            bpy.data.meshes.remove(me)


def wereld(o):
    co = np.zeros(len(o.data.vertices) * 3)
    o.data.vertices.foreach_get("co", co)
    m = np.array(o.matrix_world)
    return co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]


def randen(meshes):
    uit, n0 = [], 0
    for o in meshes:
        e = np.zeros(len(o.data.edges) * 2, dtype=np.int64)
        o.data.edges.foreach_get("vertices", e)
        uit.append(e.reshape(-1, 2) + n0)
        n0 += len(o.data.vertices)
    return np.concatenate(uit)


def gewichten(objs, kolom, n, merk=True):
    """Gewichten per punt x bot. Met merk op het eigen nummer van het punt, anders op volgorde. Geeft (W, gezien)."""
    W, gezien, n0 = np.zeros((n, len(kolom)), dtype=np.float32), np.zeros(n, dtype=bool), 0
    for o in objs:
        me = o.data
        nr = np.arange(n0, n0 + len(me.vertices), dtype=np.int32)
        if merk:
            me.attributes[MERK].data.foreach_get("value", nr)
        n0 += len(me.vertices)
        gezien[nr] = True
        g2k = {g.index: kolom[g.name] for g in o.vertex_groups if g.name in kolom}
        for i, v in zip(nr.tolist(), me.vertices):
            for g in v.groups:
                k = g2k.get(g.group)
                if k is not None:
                    W[i, k] = g.weight
    return W, gezien


# ------------------------------------------------------------------ de manieren
def kies(actief, rest):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in rest:
        o.select_set(True)
    actief.select_set(True)
    bpy.context.view_layer.objects.active = actief


def ctrl_p(arm, objs):
    """Ctrl+P, With Automatic Weights. Geeft het aantal keer dat Blender de Bone Heat-fout meldt."""
    kies(arm, objs)
    vang, extra = io.StringIO(), ""
    with contextlib.redirect_stdout(vang):
        try:
            bpy.ops.object.parent_set(type="ARMATURE_AUTO")
        except RuntimeError as e:
            extra = str(e)
    if extra and "Bone Heat" not in extra:
        raise RuntimeError(extra)
    return (vang.getvalue() + extra).count("Bone Heat Weighting")


def automatisch(arm, objs, kolom, n, P):
    t = time.perf_counter()
    fouten = ctrl_p(arm, objs)
    sec = time.perf_counter() - t
    return gewichten(objs, kolom, n)[0], sec, {"foutmeldingen": fouten}


def _splits(arm, objs, kolom, n, P, lassen):
    """P > By Loose Parts, dan Ctrl+P met alles gekozen. Met lassen eerst M > By Distance (0,0001 m), zoals de gids zegt."""
    t = time.perf_counter()
    voor = {o.as_pointer() for o in bpy.data.objects} - {o.as_pointer() for o in objs}
    if lassen:
        kies(objs[0], objs)
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.remove_doubles(threshold=0.0001)
        bpy.ops.object.mode_set(mode="OBJECT")
    kies(objs[0], objs)
    bpy.ops.mesh.separate(type="LOOSE")
    delen = [o for o in bpy.data.objects if o.as_pointer() not in voor and o.type == "MESH"]
    fouten = ctrl_p(arm, delen)
    sec = time.perf_counter() - t
    objs[:] = delen  # zodat alles straks wordt opgeruimd
    if not lassen:
        W, gezien = gewichten(delen, kolom, n)
        if not gezien.all():
            raise RuntimeError(f"{int((~gezien).sum())} punten kwijt na splitsen")
    else:  # lassen telt nummers door elkaar: elk punt pakt het dichtstbijzijnde gelaste punt van zijn eigen object
        m = sum(len(o.data.vertices) for o in delen)
        Wg = gewichten(delen, kolom, m, merk=False)[0]
        Pg = np.concatenate([wereld(o) for o in delen])
        stuk = []
        for o in delen:
            x = np.zeros(len(o.data.vertices), dtype=np.int32)
            o.data.attributes[STUK].data.foreach_get("value", x)
            stuk.append(x)
        stuk, W, n0 = np.concatenate(stuk), np.zeros((n, len(kolom)), dtype=np.float32), 0
        for nr, o in enumerate(BRON):
            bron = np.flatnonzero(stuk == nr)
            kd = kdtree.KDTree(len(bron))
            for i in bron.tolist():
                kd.insert(Pg[i], i)
            kd.balance()
            for i in range(n0, n0 + len(o.data.vertices)):
                j = kd.find(P[i])[1]
                if j is not None:
                    W[i] = Wg[j]
            n0 += len(o.data.vertices)
    return W, sec, {"foutmeldingen": fouten, "delen": len(delen), "eerst_gelast": lassen}


def splitsen(arm, objs, kolom, n, P):
    """De gratis route: splitsen en opnieuw binden. Helpt dat niet genoeg, dan zoals de gids: eerst dubbele punten weg."""
    W, sec, info = _splits(arm, objs, kolom, n, P, False)
    leeg1 = int((W.sum(axis=1) <= 1e-6).sum())
    info["leeg_zonder_lassen"] = leeg1
    if leeg1 > maat.LEEG_MISLUKT * n:
        opruimen(objs)
        objs[:] = kopieen(BRON)
        W2, sec2, info2 = _splits(arm, objs, kolom, n, P, True)
        sec += sec2
        if int((W2.sum(axis=1) <= 1e-6).sum()) < leeg1:
            W, info = W2, dict(info2, leeg_zonder_lassen=leeg1)
    return W, sec, info


def click_bind_024(arm, objs, kolom, n, P):
    for m in [m for m in sys.modules if m.split('.')[0] == 'click_bind']:
        del sys.modules[m]
    sys.path.insert(0, '/tmp/w/run/cb')
    from click_bind import kern  # uit de zip, met dezelfde standaardkeuzes als de knop
    t = time.perf_counter()
    r = kern.bind(objs, arm)
    sec = time.perf_counter() - t
    return gewichten(objs, kolom, n)[0], sec, {
        k: r.get(k) for k in ("delen", "delen_fout", "hulpbotten", "handen", "pose_waarschuwingen", "oppervlak_fout", "huid_pogingen", "huid_lege_punten")}


def click_bind_025(arm, objs, kolom, n, P):
    for m in [m for m in sys.modules if m.split('.')[0] == 'click_bind']:
        del sys.modules[m]
    sys.path.insert(0, '/tmp/w/v025')
    from click_bind import kern  # uit de zip, met dezelfde standaardkeuzes als de knop
    t = time.perf_counter()
    r = kern.bind(objs, arm)
    sec = time.perf_counter() - t
    return gewichten(objs, kolom, n)[0], sec, {
        k: r.get(k) for k in ("delen", "delen_fout", "hulpbotten", "handen", "pose_waarschuwingen", "oppervlak_fout", "huid_pogingen", "huid_lege_punten")}


def click_bind(arm, objs, kolom, n, P):
    for m in [m for m in sys.modules if m.split('.')[0] == 'click_bind']:
        del sys.modules[m]
    sys.path.insert(0, '/tmp/w/cb026')
    from click_bind import kern  # uit de zip, met dezelfde standaardkeuzes als de knop
    t = time.perf_counter()
    r = kern.bind(objs, arm)
    sec = time.perf_counter() - t
    return gewichten(objs, kolom, n)[0], sec, {
        k: r.get(k) for k in ("delen", "delen_fout", "hulpbotten", "handen", "pose_waarschuwingen", "oppervlak_fout", "huid_pogingen", "huid_lege_punten", "stijve_stukken", "stijf_fout", "delen_info")}


def surface_heat_zonder_hulpbotten(arm, objs, kolom, n, P):
    """Zelfde, maar iemand zette eerst met de hand Deform uit bij de hulpbotten die Click Bind zelf overslaat."""
    sys.path.insert(0, CBMAP)
    from click_bind import hulp
    weg = set(hulp.standaard(arm))
    return surface_heat(arm, objs, kolom, n, P, weg)


def surface_heat(arm, objs, kolom, n, P, weg_botten=()):
    """Alleen met shd=<map addon/latest/surface_heat_diffuse_skinning>. Roept het programma aan zoals de add-on dat doet
    (standaard: 128, 5, 64, 8, 0.2, Sharp, geen Solidify); de add-on zelf werkt niet zonder venster."""
    data = os.path.join(OPT["shd"], "data-" + ID)
    exe = os.path.join(OPT["shd"], "shd")
    os.makedirs(data, exist_ok=True)
    os.makedirs(data, exist_ok=True)
    t = time.perf_counter()
    with open(os.path.join(data, "untitled-mesh.txt"), "w", encoding="utf-8") as f:
        f.write("# surface heat diffuse mesh export.\n")
        f.writelines(f"v,{x},{y},{z}\n" for x, y, z in P.tolist())
        n0 = 0
        for o in objs:
            f.writelines("f," + ",".join(str(i + n0) for i in p.vertices) + "\n" for p in o.data.polygons)
            n0 += len(o.data.vertices)
    with open(os.path.join(data, "untitled-bone.txt"), "w", encoding="utf-8") as f:
        f.write("# surface heat diffuse bone export.\n")
        for naam in [x for x in kolom if x not in weg_botten]:
            b = arm.data.bones[naam]
            k, s = arm.matrix_world @ b.head_local, arm.matrix_world @ b.tail_local
            f.write(",".join([naam.replace(",", "\\;")] + [str(x) for x in (*k, *s)]).join(("b,", "\n")))
    weg = os.path.join(data, "untitled-weight.txt")
    if os.path.exists(weg):
        os.remove(weg)
    subprocess.run([exe, "untitled-mesh.txt", "untitled-bone.txt", "untitled-weight.txt", "128", "5", "64", "8", "0.2", "3", "n"],
                   cwd=data, check=True, stdout=subprocess.DEVNULL, timeout=600)
    W, namen = np.zeros((n, len(kolom)), dtype=np.float32), []
    with open(weg, encoding="utf-8") as f:
        for regel in f:
            d = regel.strip("\r\n").split(",")
            if d[0] == "b":
                namen.append(d[1].replace("\\;", ","))
            elif d[0] == "w":
                W[int(d[1]), kolom[namen[int(d[2])]]] = float(d[3])
    return W, time.perf_counter() - t, {}


def voxelkopie(arm, objs, kolom, n, P):
    """Het handwerk uit onze gids: alles kopieren en samenvoegen, Voxel Remesh, Automatic Weights op de kopie,
    gewichten terug met Data Transfer (Nearest Face Interpolated). Voxel vooraf vast: hoogte / 150."""
    t = time.perf_counter()
    kop = []
    for o in objs:
        k = o.copy()
        k.data = o.data.copy()
        bpy.context.scene.collection.objects.link(k)
        kop.append(k)
    kies(kop[0], kop)
    if len(kop) > 1:
        bpy.ops.object.join()
    k = bpy.context.view_layer.objects.active
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    k.data.remesh_voxel_size = float(np.ptp(P[:, 2])) / 150
    bpy.ops.object.voxel_remesh()
    fouten = ctrl_p(arm, [k])
    leeg_k = sum(1 for v in k.data.vertices if sum(g.weight for g in v.groups) <= 1e-6)
    for o in objs:
        for naam in kolom:
            o.vertex_groups.new(name=naam)
        m = o.modifiers.new("dt", "DATA_TRANSFER")
        m.object = k
        m.use_vert_data = True
        m.data_types_verts = {"VGROUP_WEIGHTS"}
        m.vert_mapping = "POLYINTERP_NEAREST"
        m.layers_vgroup_select_src = "ALL"
        m.layers_vgroup_select_dst = "NAME"
        kies(o, [o])
        bpy.ops.object.modifier_apply(modifier="dt")
    sec = time.perf_counter() - t
    return gewichten(objs, kolom, n)[0], sec, {"foutmeldingen": fouten, "leeg_kopie": leeg_k}


# ------------------------------------------------------------------ hoofdgang
def main():
    global BRON
    with open('/tmp/w/agent-fig4/figuren4.json', encoding="utf-8") as f:
        fig = next(x for x in json.load(f) if x["id"] == ID)
    UITSLAG.update(id=ID, groep=fig["groep"], reserve=fig["reserve"], licentie=fig["licentie"], heur=HEUR,
                   blender=bpy.app.version_string, status="BEZIG", routes={})
    bewaar()
    arm, BRON = laden(fig)
    mw = arm.matrix_world
    kop = {b.name: np.array(mw @ b.head_local) for b in arm.data.bones}
    staart = {b.name: np.array(mw @ b.tail_local) for b in arm.data.bones}
    ouder = {b.name: b.parent.name if b.parent else None for b in arm.data.bones}
    kolom = {b.name: i for i, b in enumerate(b for b in arm.data.bones if b.use_deform)}
    P = np.concatenate([wereld(o) for o in BRON])
    n, hoogte = len(P), float(np.ptp(P[:, 2]))
    W0 = gewichten(BRON, kolom, n, merk=False)[0]
    leeg0 = float((W0.sum(axis=1) <= 1e-6).mean())
    pose = maat.houding(kop, staart, ouder, fig)
    M = np.stack([pose[b] for b in kolom])
    e = randen(BRON)
    nd = maat.naden(P, hoogte)
    e = np.concatenate([e, nd])
    UITSLAG.update(punten=n, meshes=len(BRON), botten=len(kolom), hoogte=round(hoogte, 4), naden=len(nd),
                   maker=dict(maat.meet(P, e, W0, W0, M, hoogte), leeg_deel_maker=round(leeg0, 4)))
    np.savez_compressed(UIT[:-5] + "-basis.npz", P=P.astype(np.float32), W0=W0.astype(np.float16), M=M, e=e, botten=np.array(list(kolom)))
    beweegt = float((np.linalg.norm(maat.beweeg(P, W0, M) - P, axis=1) > maat.VERPLAATST * hoogte).mean())
    UITSLAG["beweegt_deel"] = round(beweegt, 4)
    if leeg0 > maat.MAKER_LEEG or beweegt < 0.02:
        raise ValueError(f"maatstaf deugt niet: maker {leeg0:.1%} lege punten, {beweegt:.1%} van de punten beweegt")
    bewaar()
    for o in BRON + [arm]:
        o.select_set(False)
    routes = [("automatisch", automatisch), ("splitsen", splitsen)]
    if "shd" in OPT:
        routes.append(("surface_heat", surface_heat))
        routes.append(("surface_heat_zonder_hulpbotten", surface_heat_zonder_hulpbotten))
    # Click Bind als laatste: loopt hij vast, dan zijn de gratis manieren er al en telt het vastlopen tegen ons
    routes.append(("voxelkopie", voxelkopie))
    routes.append(("click_bind_024", click_bind_024))
    routes.append(("click_bind_025", click_bind_025))
    routes.append(("click_bind", click_bind))
    for naam, doe in routes:
        objs = kopieen(BRON)
        try:
            W, sec, info = doe(arm, objs, kolom, n, P)
            r = dict(maat.meet(P, e, W0, W, M, hoogte), tijd_s=round(sec, 2), **info)
            np.savez_compressed(UIT[:-5] + "-" + naam + ".npz", W=W.astype(np.float16))
        except Exception as x:  # noqa: BLE001  een weigering is ook een uitslag
            r = {"geweigerd": f"{type(x).__name__}: {x}"[:400]}
            if bpy.context.mode != "OBJECT":
                bpy.ops.object.mode_set(mode="OBJECT")
        bron = {o.as_pointer() for o in BRON} | {arm.as_pointer()}
        opruimen([o for o in bpy.data.objects if o.type == "MESH" and o.as_pointer() not in bron])
        UITSLAG["routes"][naam] = r
        bewaar()
        print("M27", ID, naam, json.dumps(r, ensure_ascii=False), flush=True)
    UITSLAG["status"] = "KLAAR"
    bewaar()


try:
    main()
except Exception as fout:  # noqa: BLE001
    UITSLAG.update(status="ONGELDIG", reden=f"{type(fout).__name__}: {fout}"[:400])
    bewaar()
    raise
