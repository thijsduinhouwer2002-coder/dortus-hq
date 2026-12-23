"""M35, 23 dec 2026: speelt de gratis stappen van de hulppagina "Make Manifold deletes my object" na.

Draaien:
  blender -b --factory-startup --python-exit-code 1 -P m35-manifold-test.py -- <toolbox.zip> <D.glb> [E.glb ...] [bewaar=map]
<toolbox.zip> is 3D Print Toolbox 1.5.0 van extensions.blender.org. Alleen operators/cleanup.py wordt eruit gelezen.
Schrijft niets, behalve met bewaar=map: dan een .blend en een .stl per figuur in die (bestaande) map.

Proef A: kubus met losgesneden vlakken: Make Manifold meteen, en na Merge by Distance.
Proef B1: figuur, Make Manifold meteen.          B2: eerst Merge by Distance, dan Make Manifold.
Proef C1: hele route van de pagina (stap 1 tot en met 6). C2: dezelfde route zonder dikte.
"bewaard" = deel van het oppervlak van het origineel waar het resultaat nog binnen de marge ligt, per materiaal.
Huid onder kleding verdwijnt bij C terecht: kijk vooral naar HAIR en CLOTH.
"""
import os
import sys
import tempfile
import time
import zipfile

import bmesh
import bpy
from mathutils import Matrix
from mathutils.bvhtree import BVHTree

if not bpy.app.background:
    raise SystemExit("Alleen met -b draaien: het script maakt de scene leeg.")
ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
BEWAAR = next((a[7:] for a in ARGS if a.startswith("bewaar=")), None)
ARGS = [a for a in ARGS if not a.startswith("bewaar=")]
if len(ARGS) < 2:
    raise SystemExit("Geef <toolbox.zip> <figuur.glb> na --")

LAS = 0.0001      # m, stap 1
HOOG = 300.0      # mm, stap 4
DIKTE = 1.5       # mm, stap 4
VOXEL = 0.4       # mm, stap 5
WEG = ("EyeExtra", "EyeHighlight", "FaceBrow", "FaceEyelash", "FaceEyeline", "FaceMouth")
# geteld zonder Blender (m35-telling.py): (open randen ruw, na lassen)
TELLING = {"D.glb": (15091, 587), "E.glb": (10108, 2816), "F.glb": (10404, 628)}


def laad_toolbox(pad):
    with zipfile.ZipFile(pad) as z:
        naam = next(n for n in z.namelist() if n.endswith("operators/cleanup.py"))
        ruimte = {"__name__": "toolbox_cleanup"}
        exec(compile(z.read(naam).decode("utf8"), naam, "exec"), ruimte)
    bpy.utils.register_class(ruimte["MESH_OT_clean_non_manifold"])


def object_mode():
    if bpy.context.object and bpy.context.object.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")


def kies(o, *rest):
    object_mode()
    bpy.ops.object.select_all(action="DESELECT")
    for x in (o, *rest):
        x.select_set(True)
    bpy.context.view_layer.objects.active = o


def leeg():
    object_mode()
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for soort in (bpy.data.meshes, bpy.data.armatures, bpy.data.materials):
        for d in list(soort):
            soort.remove(d)


def nieuw(naam, me):
    o = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def kopie(o, naam):
    return nieuw(naam, o.data.copy())


def tel(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    r = {"punten": len(bm.verts), "vlakken": len(bm.faces),
         "open": sum(e.is_boundary for e in bm.edges),
         "3+": sum(len(e.link_faces) > 2 for e in bm.edges),
         "draad": sum(e.is_wire for e in bm.edges),
         "los_vlak": sum(all(len(e.link_faces) < 2 for e in f.edges) for f in bm.faces),
         "stukken": len(eilanden(bm))}
    bm.free()
    return r


def eilanden(bm):
    gezien, uit = set(), []
    for v in bm.verts:
        if v in gezien:
            continue
        stapel, deel = [v], []
        gezien.add(v)
        while stapel:
            p = stapel.pop()
            deel.append(p)
            for e in p.link_edges:
                q = e.other_vert(p)
                if q not in gezien:
                    gezien.add(q)
                    stapel.append(q)
        uit.append(deel)
    return uit


def bewerk(o, functie):
    kies(o)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_mode(type="VERT")
    bpy.ops.mesh.select_all(action="SELECT")
    functie()
    bpy.ops.object.mode_set(mode="OBJECT")


def lassen(o, afstand):
    bewerk(o, lambda: bpy.ops.mesh.remove_doubles(threshold=afstand))


def make_manifold(o):
    kies(o)
    t = time.time()
    bpy.ops.mesh.print3d_clean_non_manifold()
    object_mode()
    return time.time() - t


def meetpunten(o):
    """(materiaal, plek, oppervlak) per vlak van het origineel."""
    namen = [m.name if m else "-" for m in o.data.materials] or ["-"]
    return [(namen[min(p.material_index, len(namen) - 1)], p.center.copy(), p.area) for p in o.data.polygons]


def bewaard(punten, o, marge):
    if not o.data.polygons:
        return {"ALLES": 0.0}
    bm = bmesh.new()
    bm.from_mesh(o.data)
    boom = BVHTree.FromBMesh(bm)
    bm.free()
    som, goed = {}, {}
    for mat, plek, opp in punten:
        raak = boom.find_nearest(plek, marge)[0] is not None
        for k in (mat, "ALLES"):
            som[k] = som.get(k, 0) + opp
            goed[k] = goed.get(k, 0) + opp * raak
    return {k: round(100 * goed[k] / som[k], 1) for k in som if som[k] > 0}


def toon(titel, o, punten=None, marge=None):
    r = tel(o)
    print(f"  {titel}: " + " ".join(f"{k}={v}" for k, v in r.items()))
    if punten:
        b = bewaard(punten, o, marge)
        print("     bewaard %: " + ", ".join(f"{k}={v}" for k, v in sorted(b.items())))
    return r


def laad_figuur(pad):
    """glTF inladen zoals een gebruiker, houding vastzetten, alles tot een object samenvoegen."""
    leeg()
    bpy.ops.import_scene.gltf(filepath=pad)
    dg = bpy.context.evaluated_depsgraph_get()
    bron = [o for o in bpy.context.scene.objects if o.type == "MESH" and o.data.materials]
    delen = []
    for o in bron:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        me.transform(o.matrix_world)
        delen.append(me)
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    objs = [nieuw(f"deel{i}", me) for i, me in enumerate(delen)]
    kies(objs[0], *objs[1:])
    if len(objs) > 1:
        bpy.ops.object.join()
    objs[0].name = "bron"
    return objs[0]


def splits(o):
    """Verdeel in: weg (plaatjes op het gezicht), huid met gaten, open vellen, al dicht."""
    namen = [m.name for m in o.data.materials]
    bm = bmesh.new()
    bm.from_mesh(o.data)
    weg = [f for f in bm.faces if any(w in namen[f.material_index] for w in WEG)]
    print(f"     gewist op het gezicht: {len(weg)} vlakken")
    bmesh.ops.delete(bm, geom=weg, context="FACES")
    groep = {"huid": [], "vel": [], "dicht": []}
    for deel in eilanden(bm):
        vl = {f for v in deel for f in v.link_faces}
        if not vl:
            continue
        open_ = any(len(e.link_faces) != 2 for f in vl for e in f.edges)
        huid = sum("SKIN" in namen[f.material_index] for f in vl) > len(vl) / 2
        groep["huid" if open_ and huid else "vel" if open_ else "dicht"].append({v.index for v in deel})
    bm.free()
    uit = {}
    for soort, lijst in groep.items():
        houd = set().union(*lijst) if lijst else set()
        if not houd:
            continue
        k = kopie(o, soort)
        b2 = bmesh.new()
        b2.from_mesh(k.data)
        # zelfde wissing als hierboven, dan is de puntnummering gelijk
        bmesh.ops.delete(b2, geom=[f for f in b2.faces if any(w in namen[f.material_index] for w in WEG)], context="FACES")
        b2.verts.index_update()
        bmesh.ops.delete(b2, geom=[v for v in b2.verts if v.index not in houd], context="VERTS")
        b2.to_mesh(k.data)
        b2.free()
        uit[soort] = k
        print(f"     {soort}: {len(lijst)} stukken")
    return uit


def route(bron, met_dikte, naam):
    """Stap 1 tot en met 6 van de pagina."""
    o = kopie(bron, naam)
    lassen(o, LAS)                                                   # stap 1
    hoogte = max(v.co.z for v in o.data.vertices) - min(v.co.z for v in o.data.vertices)
    schaal = HOOG / hoogte
    o.data.transform(Matrix.Scale(schaal, 4))                        # stap 4: 1 eenheid is 1 mm
    delen = splits(o)
    bpy.data.objects.remove(o, do_unlink=True)
    if "huid" in delen:                                              # stap 3: gaten in de huid dicht
        bewerk(delen["huid"], lambda: (bpy.ops.mesh.fill_holes(sides=0), bpy.ops.mesh.normals_make_consistent()))
        toon("huid na Fill Holes", delen["huid"])
    if "vel" in delen and met_dikte:                                 # stap 4: dikte, Complex
        kies(delen["vel"])
        m = delen["vel"].modifiers.new("dikte", "SOLIDIFY")
        m.solidify_mode = "NON_MANIFOLD"
        m.thickness = DIKTE
        bpy.ops.object.modifier_apply(modifier=m.name)
        toon("vellen na Solidify Complex", delen["vel"])
    lijst = list(delen.values())
    kies(lijst[0], *lijst[1:])
    if len(lijst) > 1:
        bpy.ops.object.join()
    o = lijst[0]
    o.name = naam
    o.data.remesh_voxel_size = VOXEL                                 # stap 5
    o.data.remesh_voxel_adaptivity = 0
    t = time.time()
    bpy.ops.object.voxel_remesh()
    print(f"     voxel remesh {VOXEL} mm: {time.time() - t:.1f} s")
    return o, schaal


def stl(o, map_, naam):
    """Stap 6: STL eruit en terug, hoogte in mm."""
    pad = os.path.join(map_, naam)
    kies(o)
    bpy.ops.wm.stl_export(filepath=pad, export_selected_objects=True)
    bpy.ops.wm.stl_import(filepath=pad)
    terug = bpy.context.object
    r = tel(terug)
    print(f"  STL {os.path.getsize(pad) / 1e6:.1f} MB, hoogte terug {terug.dimensions.z:.2f}, "
          f"open={r['open']} 3+={r['3+']}")
    bpy.data.objects.remove(terug, do_unlink=True)


def proef_kubus():
    leeg()
    bpy.ops.mesh.primitive_cube_add()
    o = bpy.context.object
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.split_edges(bm, edges=bm.edges[:])
    bm.to_mesh(o.data)
    bm.free()
    print("\n== A. kubus met zes losgesneden vlakken")
    toon("begin", o)
    a = kopie(o, "meteen")
    make_manifold(a)
    ra = toon("Make Manifold meteen", a)
    b = kopie(o, "eerst_lassen")
    lassen(b, LAS)
    make_manifold(b)
    rb = toon("eerst Merge by Distance, dan Make Manifold", b)
    goed = ra["vlakken"] == 0 and rb["vlakken"] == 6 and rb["open"] == 0
    print("  UITSLAG A:", "KLOPT met de pagina (alles weg, daarna 6 vlakken dicht)" if goed else "KLOPT NIET met de pagina")
    return goed


def proef_figuur(pad):
    naam = os.path.basename(pad)
    print(f"\n== {naam}")
    bron = laad_figuur(pad)
    punten = meetpunten(bron)
    r0 = toon("ruw", bron)
    w = kopie(bron, "gelast")
    lassen(w, LAS)
    r1 = toon("na Merge by Distance 0.0001", w)
    if naam in TELLING:
        print("     telling zonder Blender was", TELLING[naam], "Blender geeft", (r0["open"], r1["open"]))

    m1 = kopie(bron, "mm_meteen")
    print(f"  Make Manifold duurde {make_manifold(m1):.1f} s")
    toon("B1 Make Manifold meteen", m1, punten, 0.0005)
    print(f"  Make Manifold duurde {make_manifold(w):.1f} s")
    toon("B2 eerst lassen, dan Make Manifold", w, punten, 0.0005)

    print("  -- C1 hele route")
    c1, s = route(bron, True, "route")
    groot = [(m, p * s, a) for m, p, a in punten]
    r = toon("C1 eindresultaat", c1, groot, DIKTE + VOXEL)
    print("  UITSLAG C1:", "DICHT" if r["open"] == r["3+"] == r["draad"] == 0 else "NIET DICHT")
    print("  -- C2 zelfde route zonder dikte")
    c2, _ = route(bron, False, "zonder_dikte")
    toon("C2 eindresultaat", c2, groot, DIKTE + VOXEL)

    if BEWAAR:
        stl(c1, BEWAAR, naam[:-4] + "-route.stl")
        for i, o in enumerate((m1, w, c1, c2)):    # naast elkaar, alles op 300 mm
            if o in (m1, w):
                o.data.transform(Matrix.Scale(s, 4))
            o.location.x = i * 350
        bpy.data.objects.remove(bron, do_unlink=True)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.path.abspath(BEWAAR), naam[:-4] + "-m35.blend"))
    else:
        with tempfile.TemporaryDirectory() as t:
            stl(c1, t, "proef.stl")


print("Blender", bpy.app.version_string)
laad_toolbox(ARGS[0])
ok = proef_kubus()
for p in ARGS[1:]:
    proef_figuur(p)
print("\nKLAAR. Lees de cijfers en pas de pagina aan volgens m35-printgids-2312.md.")
if not ok:
    raise SystemExit(1)
