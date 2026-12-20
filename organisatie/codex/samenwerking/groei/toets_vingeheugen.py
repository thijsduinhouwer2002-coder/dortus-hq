"""Lokale Linux-proef met Blender. Geen productwijziging.

Gebruik op vertrouwde herstel.py uit fb24b2fb0, per variant een nieuw proces.
blender -b --factory-startup --python-exit-code 1 -P toets_vingeheugen.py -- herstel.py basis
Vervang basis door enkel of grenzen (afzonderlijke varianten). Optioneel derde argument is een nieuw pad voor
de tijdelijke variant voor toets_vinnen.py. Vergelijk piek en STL zonder kop.
"""
import gc
import hashlib
import sys
import tempfile
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix

bron, keuze, *uit = sys.argv[sys.argv.index("--") + 1:]
tekst = Path(bron).read_text(encoding="utf-8")
if hashlib.sha256(tekst.encode()).hexdigest() != "d8b0a37add2bc1b2d867f60c6ca74bdea6c8c544809712430c16158de731342b":
    raise ValueError("Verwacht herstel.py van fb24b2fb0")
if keuze == "enkel":
    tekst = tekst.replace("    co0 = {v: v.co.copy() for v in bm.verts}\n", "")
    tekst = tekst.replace("v.co - co0[v]", "v.co - co0_lijst[idx0[v]]")
elif keuze == "grenzen":
    # https://docs.python.org/3/library/functions.html#min (default bij lege invoer)
    begin = tekst.index("        rest = [v.co for v in bm.verts if v.link_faces]")
    eind = tekst.index("        uit = max(", begin)
    tekst = tekst[:begin] + """        tol = MAX_VORM_MM * u
        lo = [min((v.co[k] for v in bm.verts if v.link_faces), default=0) for k in range(3)]
        hi = [max((v.co[k] for v in bm.verts if v.link_faces), default=0) for k in range(3)]
""" + tekst[eind:]
elif keuze != "basis":
    raise ValueError(keuze)
if uit:
    with Path(uit[0]).open("x", encoding="utf-8") as bestand:
        bestand.write(tekst)
ns = {}
exec(compile(tekst, bron, "exec"), ns)


def geheugen():
    return {r.split(":")[0]: int(r.split()[1]) for r in
            Path("/proc/self/status").read_text().splitlines()
            if r.startswith(("VmRSS:", "VmHWM:"))}


# Dezelfde dubbele driehoek als toets_vinnen, plus een groot schoon deel.
mesh = bpy.data.meshes.new("proef")
mesh.from_pydata([(0,0,0), (1,0,0), (0,1,0), (0,0,1), (.5,-2e-7,-2e-7)], [],
                 [(1,4,0,2), (0,4,1,3), (1,2,3), (2,0,3)])
bm = bmesh.new()
bm.from_mesh(mesh)
bmesh.ops.create_icosphere(bm, subdivisions=8, radius=1, matrix=Matrix.Translation((4,0,0)))
bm.to_mesh(mesh)
bm.free()
ob = bpy.data.objects.new("proef", mesh)
bpy.context.collection.objects.link(ob)
bpy.ops.object.select_all(action="DESELECT")
ob.select_set(True)
bpy.context.view_layer.objects.active = ob
gc.collect()
voor = geheugen()
aantal = ns["vinnen_weg"](ob)
na = geheugen()
if aantal != 1 or len(mesh.polygons) != 327684:
    raise AssertionError((aantal, len(mesh.polygons)))
with tempfile.TemporaryDirectory() as tmp:
    pad = Path(tmp) / "proef.stl"
    bpy.ops.wm.stl_export(filepath=str(pad), export_selected_objects=True)
    print("METING", keuze, "KiB", voor, na, hashlib.sha256(pad.read_bytes()[80:]).hexdigest())
