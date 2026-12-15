"""Proef vroid-glad (15 dec): alleen de remesh-stap van Make watertight (Pro) op AvatarSample_D, 300 mm.

    BLENDER_USER_RESOURCES=<bl_user met Pro> VAR=A|B blender -b figuur.blend --factory-startup --python proef_glad.py -- <uit.png>
A: zoals nu (één voxel remesh van alles, voxel naar MAX_VOXELS). B: kleine eilanden (haar, gezicht, strik) apart met
een fijnere voxel, de rest zoals A, daarna alles samen met een Manifold-union. Meet tijd, piek-RAM, eilanden, foute randen.
"""
import ctypes
import ctypes.wintypes as wt
import os
import sys
import time

import addon_utils
import bmesh
import bpy
import numpy as np
from mathutils import Vector

UIT = sys.argv[sys.argv.index("--") + 1:][0]
VAR = os.environ.get("VAR", "A")
FIJN = float(os.environ.get("FIJN", "2.5"))  # B: voxel van kleine eilanden = voxel / FIJN
KLEIN = float(os.environ.get("KLEIN", "0.25"))  # B: eiland is klein als zijn langste maat < KLEIN * langste zijde


class PMC(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("PageFaultCount", wt.DWORD), ("PeakWorkingSetSize", ctypes.c_size_t),
                ("WorkingSetSize", ctypes.c_size_t)] + [(n, ctypes.c_size_t) for n in
                ("QPPPU", "QPPU", "QPNPPU", "QNPPU", "PagefileUsage", "PeakPagefileUsage")]


def piek_gb():
    p = PMC(); p.cb = ctypes.sizeof(p)
    k = ctypes.WinDLL("kernel32")
    k.GetCurrentProcess.restype = wt.HANDLE
    k.K32GetProcessMemoryInfo.argtypes = [wt.HANDLE, ctypes.POINTER(PMC), wt.DWORD]
    k.K32GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(p), p.cb)
    return p.PeakWorkingSetSize / 1e9


def log(t):
    print(f"[glad] {t}", flush=True)


for m in addon_utils.modules():
    if m.__name__.endswith("click_joints"):
        addon_utils.enable(m.__name__, default_set=True)
import importlib
pak = next(m.__name__ for m in addon_utils.modules() if m.__name__.endswith("click_joints"))
g = importlib.import_module(pak + ".gesloten")
log(f"Pro {pak}, dicht_gaten {g.dicht_gaten.__module__}")

C = bpy.context
sc = C.scene
body = bpy.data.objects["Body"]
for o in sc.objects:
    o.hide_render = True
naar = g.echte_matrix(body)
dg = C.evaluated_depsgraph_get()
basis = bpy.data.meshes.new_from_object(body.evaluated_get(dg))
log(f"piek na laden {piek_gb():.2f} GB")
t0 = time.time()
g.dicht_mesh(basis)
voxel = g.veilige_voxel(basis, 0.5 * (1.0 / (sc.unit_settings.scale_length * 1000) if sc.unit_settings.scale_length else 1))
log(f"voxel {voxel:.3f}, dicht {time.time() - t0:.1f} s")


def eilanden_tel(me):
    bm = bmesh.new(); bm.from_mesh(me)
    n = len(bmesh.ops.split_edges(bm, edges=[]) and []) if False else 0
    bm.verts.ensure_lookup_table()
    gezien = np.zeros(len(bm.verts), bool)
    maten = []
    for v in bm.verts:
        if gezien[v.index]:
            continue
        n += 1
        st = [v]; gezien[v.index] = True
        maten.append(0)
        while st:
            x = st.pop()
            maten[-1] += 1
            for e in x.link_edges:
                y = e.other_vert(x)
                if not gezien[y.index]:
                    gezien[y.index] = True; st.append(y)
    tot = len(bm.verts)
    bm.free()
    groot = sorted((m for m in maten if m >= 0.002 * tot), reverse=True)
    return f"{n} (na snipperfilter {len(groot)}: {groot[:8]})"


def kern_mesh(me, diep, voxel):
    """Nieuwe mesh: me (gesloten) diep naar binnen, via een SDF-grid (geometry nodes, Blender 5)."""
    ng = bpy.data.node_groups.new("cj_kern", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    gi, go = ng.nodes.new("NodeGroupInput"), ng.nodes.new("NodeGroupOutput")
    sdf = ng.nodes.new("GeometryNodeMeshToSDFGrid"); sdf.inputs["Voxel Size"].default_value = voxel
    sdf.inputs["Band Width"].default_value = int(diep / voxel) + 3
    off = ng.nodes.new("GeometryNodeSDFGridOffset"); off.inputs["Distance"].default_value = -diep
    gm = ng.nodes.new("GeometryNodeGridToMesh")
    ng.links.new(gi.outputs[0], sdf.inputs["Mesh"]); ng.links.new(sdf.outputs[0], off.inputs["Grid"])
    ng.links.new(off.outputs[0], gm.inputs["Grid"]); ng.links.new(gm.outputs[0], go.inputs[0])
    o = bpy.data.objects.new("cj_kern", me); bpy.context.scene.collection.objects.link(o)
    o.modifiers.new("k", "NODES").node_group = ng
    uit = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(o); bpy.data.node_groups.remove(ng)
    log(f"kern {diep:.2f} naar binnen: {len(uit.polygons)} vlakken, volume {g.volume(uit):.0f}, foute randen {g.foute_randen(uit)}")
    return uit


def splits(me):
    """[(mesh, langste maat)] per eiland."""
    bm = bmesh.new(); bm.from_mesh(me)
    bm.verts.ensure_lookup_table()
    lab = np.full(len(bm.verts), -1)
    n = 0
    for v in bm.verts:
        if lab[v.index] >= 0:
            continue
        lab[v.index] = n; st = [v]
        while st:
            x = st.pop()
            for e in x.link_edges:
                y = e.other_vert(x)
                if lab[y.index] < 0:
                    lab[y.index] = n; st.append(y)
        n += 1
    co = np.array([v.co for v in bm.verts])
    bm.free()
    return lab, co, n


t1 = time.time()
if VAR == "A":
    voxel = float(os.environ.get("VOXEL", voxel))
    me = g._remesh(C, basis, naar, "Body", voxel)
else:
    lab, co, n = splits(basis)
    lang = float((co.max(0) - co.min(0)).max())
    groot = np.array([float((co[lab == i].max(0) - co[lab == i].min(0)).max()) for i in range(n)])
    klein = {i for i in range(n) if groot[i] < KLEIN * lang}
    log(f"{n} eilanden, {len(klein)} klein")
    bm = bmesh.new(); bm.from_mesh(basis)
    bm.verts.ensure_lookup_table()
    bk = bm.copy()
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if lab[v.index] in klein], context="VERTS")
    bk.verts.ensure_lookup_table()
    bmesh.ops.delete(bk, geom=[v for v in bk.verts if lab[v.index] not in klein], context="VERTS")
    mg, mk = bpy.data.meshes.new("g"), bpy.data.meshes.new("k")
    bm.to_mesh(mg); bk.to_mesh(mk); bm.free(); bk.free()
    rg = g._remesh(C, mg, naar, "Body", voxel)
    log(f"groot {len(rg.polygons)} vlakken, {time.time() - t1:.1f} s, piek {piek_gb():.2f}")
    # kleine delen: elk eiland apart, fijner, met hooguit MAX_VOXELS voxels op zijn eigen langste maat
    bk = bmesh.new()
    mk.calc_loop_triangles()
    bron = bmesh.new(); bron.from_mesh(mk); bron.verts.ensure_lookup_table()
    lab2 = np.full(len(bron.verts), -1); m = 0
    for v in bron.verts:
        if lab2[v.index] >= 0:
            continue
        lab2[v.index] = m; st = [v]
        while st:
            x = st.pop()
            for e in x.link_edges:
                y = e.other_vert(x)
                if lab2[y.index] < 0:
                    lab2[y.index] = m; st.append(y)
        m += 1
    bron.free()
    vs = []
    stukken = []
    for i in range(m):
        b1 = bmesh.new(); b1.from_mesh(mk); b1.verts.ensure_lookup_table()
        bmesh.ops.delete(b1, geom=[v for v in b1.verts if lab2[v.index] != i], context="VERTS")
        m1 = bpy.data.meshes.new("k1"); b1.to_mesh(m1); b1.free()
        v1 = g.veilige_voxel(m1, voxel / FIJN); vs.append(v1)
        r1 = g._remesh(C, m1, naar, "Body", v1)
        bk.from_mesh(r1)
        stukken.append(r1)
        bpy.data.meshes.remove(m1)
    rk = bpy.data.meshes.new("rk"); bk.to_mesh(rk); bk.free()
    DECI = float(os.environ.get("DECI", "1"))
    if DECI < 1:  # fijne voxel geeft veel kleine vlakjes op vlakke stukken: terug naar een deel ervan
        o1 = bpy.data.objects.new("d", rk); sc.collection.objects.link(o1)
        d = o1.modifiers.new("d", "DECIMATE"); d.ratio = DECI
        rk2 = bpy.data.meshes.new_from_object(o1.evaluated_get(C.evaluated_depsgraph_get()))
        bpy.data.objects.remove(o1); bpy.data.meshes.remove(rk); rk = rk2
        log(f"decimate {DECI}: {len(rk.polygons)} vlakken, {time.time() - t1:.1f} s, piek {piek_gb():.2f}")
    log(f"klein {m} apart, voxel {min(vs):.3f} tot {max(vs):.3f}, {len(rk.polygons)} vlakken, {time.time() - t1:.1f} s, piek {piek_gb():.2f}")
    KERN = float(os.environ.get("KERN", "0"))
    if KERN:  # lijm: alles samen op de gewone voxel (zoals A), KERN voxels naar binnen; houdt haar en gezicht aan elkaar
        ra = g._remesh(C, basis, naar, "Body", voxel)
        rk_s = kern_mesh(ra, KERN * voxel, voxel)
        bpy.data.meshes.remove(ra)
        stukken.append(rk_s)
        log(f"kern {KERN} voxel naar binnen erbij: {time.time() - t1:.1f} s, piek {piek_gb():.2f}")
    a = bpy.data.objects.new("A", rg); sc.collection.objects.link(a)
    col = bpy.data.collections.new("cj_stukken"); sc.collection.children.link(col)
    for me1 in stukken:
        col.objects.link(bpy.data.objects.new("st", me1))
    col.hide_render = True
    mod = a.modifiers.new("u", "BOOLEAN")
    mod.operation = "UNION"; mod.operand_type = "COLLECTION"; mod.collection = col
    mod.solver = "MANIFOLD" if "MANIFOLD" in [i.identifier for i in mod.bl_rna.properties["solver"].enum_items] else "EXACT"
    dg = C.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(a.evaluated_get(dg))
    log(f"union {mod.solver}: {time.time() - t1:.1f} s")
    bpy.data.objects.remove(a)
    for o in list(col.objects):
        bpy.data.objects.remove(o)
    bpy.data.collections.remove(col)
tijd = time.time() - t1
ob = bpy.data.objects.new("uit", me)
sc.collection.objects.link(ob)
ob.matrix_world = naar
ob.hide_render = False
fout = g.foute_randen(me)
log(f"UITSLAG var={VAR} vlakken={len(me.polygons)} eilanden={eilanden_tel(me)} foute_randen={fout} "
    f"volume={g.volume(me):.0f} tijd_remesh={tijd:.1f}s piek={piek_gb():.2f}GB")

# ---------- render hoofd, vaste camera ----------
rig = next(o for o in sc.objects if o.type == "ARMATURE")
kop = next(b for b in rig.pose.bones if b.name.endswith("Head"))
h = rig.matrix_world @ kop.head
hoog = 300 / 1.0 * (1.0 if sc.unit_settings.scale_length == 0.001 else 1)
doel = h + Vector((0, 0, 0.045 * 300 * (0.001 / sc.unit_settings.scale_length)))
S = 0.001 / sc.unit_settings.scale_length  # mm per eenheid omgekeerd
cd = bpy.data.cameras.new("cam"); cd.lens = 85; cd.clip_start = 1 * S; cd.clip_end = 5000 * S
cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
hoek = np.radians(float(os.environ.get("KANT", "20")))
afst = float(os.environ.get("AFST", "190")) * S
cam.location = doel + Vector((np.sin(hoek) * afst, np.cos(hoek) * afst, 0.0))
cam.rotation_euler = (doel - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"
sc.display.shading.color_type = "SINGLE"
sc.display.shading.single_color = (0.75, 0.75, 0.75)
sc.display.shading.show_cavity = False
sc.render.resolution_x = sc.render.resolution_y = 900
sc.render.filepath = UIT
bpy.ops.render.render(write_still=True)
log(f"render {UIT}")
