"""Winkelbeeld Click Cuts 1.1.21 "echte helm, dunne wand", stap 1: helm hol maken en splitsen met de add-on.

blender -b --factory-startup --python helm.py -- <click_cuts.zip> <model-map> <uitmap>

1. Installeert de add-on uit de zip en zet hem aan (zoals e2e/toetsen_naven.py).
2. Lege scene met 1 eenheid = 1 mm (zoals e2e/modellen.mm_scene).
3. Importeert SciFiHelmet.gltf uit <model-map> (KhronosGroup glTF-Sample-Assets, CC0 1.0, Michael Pavlovic,
   glTF: Norbert Nopper) en schaalt hem naar HELM_HOOGTE mm hoog (standaard 240), midden op x/y, op z = 0.
4. Eerlijk hol, wand HELM_WAND mm (standaard 3), in vier stappen:
   a. Voxel remesh (HELM_VOXEL1, standaard 1.5 mm): het glTF-model is een losse huid met naden (niet dicht);
      dit geeft één dichte vorm. Fijne details kleiner dan de voxel gaan weg.
   b. Onderkant eraf (alles onder HELM_OPEN keer de hoogte, standaard 0.12): de nekplaat weg, de helm is
      open aan de onderkant zoals een echte helm. Over blijft een open huid (alleen de buitenkant).
   c. Solidify HELM_WAND mm naar binnen (offset -1, even thickness): precies wat toetsen_naven.py met de
      halve bol doet. De buitenkant blijft gelijk, de wand ligt aan de binnenkant.
   d. Nog een voxel remesh (HELM_VOXEL2, standaard 0.75 mm) en Decimate naar HELM_VLAKKEN (standaard 120000)
      driehoeken: Solidify kan zichzelf snijden in holle bochten van een sci-fi helm; de remesh maakt er een
      schone dichte schaal van. De wand wordt daarna GEMETEN (stralen vanaf de buitenkant naar binnen) en
      staat in uitslag.json (mediaan en 5e percentiel), zodat niemand "3 mm" hoeft te geloven.
5. Printer Bambu Lab A1 mini, speling 0,2 mm, Thin walls: add inner bosses aan (standaard), en dan de echte
   operator Split to fit (bpy.ops.split_joints.split_to_fit), zoals een koper op de knop drukt.
6. Schrijft <uitmap>/uitslag.json en <uitmap>/helm.blend. Faalt iets: melding "HELM FOUT ..." en exit 1.
"""
import importlib
import json
import math
import os
import random
import sys
import time
import traceback

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

HOOGTE = float(os.environ.get("HELM_HOOGTE", "240"))
WAND = float(os.environ.get("HELM_WAND", "3.0"))
VOXEL1 = float(os.environ.get("HELM_VOXEL1", "1.5"))
VOXEL2 = float(os.environ.get("HELM_VOXEL2", "0.75"))
OPEN = float(os.environ.get("HELM_OPEN", "0.12"))
VLAKKEN = int(os.environ.get("HELM_VLAKKEN", "120000"))
PRINTER = os.environ.get("HELM_PRINTER", "A1MINI")
SPELING = 0.2


def log(t):
    print(f"[helm] {t}", flush=True)


class Fout(Exception):
    pass


def mm_scene():
    s = bpy.context.scene
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    s.unit_settings.system = "METRIC"
    s.unit_settings.scale_length = 0.001
    s.unit_settings.length_unit = "MILLIMETERS"
    return s


def actief(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def pas_toe(ob, mod):
    actief(ob)
    bpy.ops.object.modifier_apply(modifier=mod.name)


def importeer(map_):
    pad = os.path.join(map_, "SciFiHelmet.gltf")
    if not os.path.exists(pad):
        raise Fout(f"geen {pad}")
    voor = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=pad)
    nieuw = [o for o in bpy.data.objects if o not in voor]
    meshes = [o for o in nieuw if o.type == "MESH"]
    if not meshes:
        raise Fout("geen mesh in de glTF")
    for o in meshes:  # vaste wereldplek, geen ouder
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
    for o in nieuw:
        if o not in meshes:
            bpy.data.objects.remove(o)
    if len(meshes) > 1:
        actief(meshes[0])
        for o in meshes[1:]:
            o.select_set(True)
        bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active if len(meshes) > 1 else meshes[0]
    ob.name = "Sci-Fi Helmet"
    me = ob.data
    me.transform(ob.matrix_world)
    ob.matrix_world = Matrix.Identity(4)
    me.materials.clear()
    xs = [v.co for v in me.vertices]
    lo = Vector([min(p[i] for p in xs) for i in range(3)])
    hi = Vector([max(p[i] for p in xs) for i in range(3)])
    f = HOOGTE / (hi.z - lo.z)
    mid = (lo + hi) / 2
    me.transform(Matrix.Translation((0, 0, -lo.z * f)) @ Matrix.Scale(f, 4) @ Matrix.Translation((-mid.x, -mid.y, 0)))
    me.update()
    log(f"geimporteerd: {len(me.vertices)} punten, maat {[round(v * f, 1) for v in (hi - lo)]} mm")
    return ob


def remesh(ob, voxel):
    m = ob.modifiers.new("remesh", "REMESH")
    m.mode = "VOXEL"
    m.voxel_size = voxel
    m.adaptivity = 0.0
    pas_toe(ob, m)
    log(f"voxel remesh {voxel} mm: {len(ob.data.polygons)} vlakken")


def maak_hol(ob):
    remesh(ob, VOXEL1)
    z_open = OPEN * HOOGTE
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(0, 0, z_open), plane_no=(0, 0, 1), clear_inner=True)
    # losse stukjes onder of naast de helm (stukjes nekplaat) weg: alleen het grootste deel blijft
    bm.verts.ensure_lookup_table()
    gezien, delen = set(), []
    for v in bm.verts:
        if v.index in gezien:
            continue
        stapel, deel = [v], []
        gezien.add(v.index)
        while stapel:
            w = stapel.pop()
            deel.append(w)
            for e in w.link_edges:
                u = e.other_vert(w)
                if u.index not in gezien:
                    gezien.add(u.index)
                    stapel.append(u)
        delen.append(deel)
    delen.sort(key=len, reverse=True)
    weg = [v for d in delen[1:] for v in d]
    if weg:
        bmesh.ops.delete(bm, geom=weg, context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()
    log(f"onderkant eraf onder z = {z_open:.1f} mm, {len(delen) - 1} losse delen weg")
    m = ob.modifiers.new("wand", "SOLIDIFY")
    m.thickness = WAND
    m.offset = -1.0
    m.use_even_offset = True
    m.use_quality_normals = True
    pas_toe(ob, m)
    remesh(ob, VOXEL2)
    n = len(ob.data.polygons) * 2  # quads na remesh
    if n > VLAKKEN:
        d = ob.modifiers.new("minder", "DECIMATE")
        d.ratio = VLAKKEN / n
        pas_toe(ob, d)
        log(f"decimate naar {len(ob.data.polygons)} vlakken")
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    slecht = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    vol = bm.calc_volume(signed=True)
    bm.free()
    log(f"holle schaal: slechte randen {slecht}, volume {vol:.0f} mm3")
    return slecht, vol


def meet_wand(ob, n=1500):
    """Wand gemeten: vanaf punten op de buitenkant een straal naar binnen (tegen de normaal in); de afstand tot
    de eerste wand erachter. Alleen punten waarvan de straal echt de binnenkant raakt binnen 30 mm."""
    me = ob.data
    bvh = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    random.seed(1)
    polys = list(me.polygons)
    uit = []
    for p in random.sample(polys, min(n, len(polys))):
        c, nr = p.center, p.normal
        # buitenkant: in de richting van de normaal ligt geen model meer
        if bvh.ray_cast(c + nr * 0.05, nr, 500.0)[0] is not None:
            continue
        hit = bvh.ray_cast(c - nr * 0.05, -nr, 30.0)
        if hit[0] is not None:
            uit.append(hit[3] + 0.05)
    uit.sort()
    if not uit:
        return None
    return {"metingen": len(uit), "mediaan_mm": round(uit[len(uit) // 2], 2),
            "p5_mm": round(uit[int(len(uit) * 0.05)], 2), "p95_mm": round(uit[int(len(uit) * 0.95)], 2)}


def dicht(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    slecht = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    vol = bm.calc_volume(signed=True)
    bm.free()
    return slecht == 0 and vol > 0


def splits(ob):
    s = bpy.context.scene
    inst = s.split_joints
    inst.printer = PRINTER
    inst.speling_mm = SPELING
    if hasattr(inst, "naven"):
        inst.naven = True
    else:
        raise Fout("deze add-on heeft geen Thin walls (naven): is de zip 1.1.21 of later?")
    actief(ob)
    t0 = time.time()
    try:
        r = bpy.ops.split_joints.split_to_fit()
    except RuntimeError as e:
        raise Fout(f"Split to fit gaf een fout: {e}; uitslag {inst.uitslag!r}")
    duur = time.time() - t0
    log(f"Split to fit {r} in {duur:.0f} s, uitslag {inst.uitslag!r}")
    if "FINISHED" not in r:
        raise Fout(f"Split to fit {r}: {inst.uitslag!r}")
    return duur


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    if len(args) < 3:
        raise Fout("gebruik: blender -b --factory-startup --python helm.py -- <click_cuts.zip> <model-map> <uitmap>")
    zip_pad, model_map, uitmap = (os.path.abspath(a) for a in args[:3])
    os.makedirs(uitmap, exist_ok=True)
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    if not hasattr(bpy.context.scene, "split_joints"):
        raise Fout(f"add-on niet aan na installeren van {zip_pad}")
    klik = importlib.import_module("bl_ext.user_default.click_cuts.in_een_klik")
    versie = None
    try:
        import re
        import zipfile
        with zipfile.ZipFile(zip_pad) as z:
            naam = next(n for n in z.namelist() if n.endswith("blender_manifest.toml"))
            versie = re.search(r'^version\s*=\s*"([^"]+)"', z.read(naam).decode(), re.M).group(1)
    except Exception:  # noqa: BLE001
        pass
    log(f"Click Cuts {versie} uit {zip_pad}")
    s = mm_scene()
    ob = importeer(model_map)
    slecht, vol = maak_hol(ob)
    if vol <= 0:
        raise Fout(f"holle schaal heeft geen volume ({vol:.0f})")
    wand = meet_wand(ob)
    log(f"wand gemeten: {wand}")
    duur = splits(ob)
    stukken = sorted((o for o in s.objects if o.get("sj_stuk")), key=lambda o: o["sj_stuk"])
    if not stukken:
        raise Fout("geen stukken na Split to fit")
    regel = klik.uitslag_tekst(s)
    pennen = sum(int(o["sj_pennen"]) for o in s.objects if o.get("sj_pennen"))
    gaten = [g for o in stukken for g in json.loads(o.get("sj_gaten", "[]"))]
    uitslag = {
        "model": "Sci-Fi Helmet, KhronosGroup glTF-Sample-Assets, CC0 1.0 (Michael Pavlovic; glTF Norbert Nopper)",
        "blender": bpy.app.version_string,
        "click_cuts": versie,
        "printer": PRINTER,
        "hoogte_mm": HOOGTE,
        "wand_doel_mm": WAND,
        "wand_gemeten": wand,
        "voxel_mm": [VOXEL1, VOXEL2],
        "open_onder_mm": round(OPEN * HOOGTE, 1),
        "schaal_slechte_randen_voor_split": slecht,
        "stukken": len(stukken),
        "pennen": pennen,
        "pennen_in_blokjes": int(s.get("sj_naven", 0)),
        "gaten": len(gaten),
        "gaten_met_blokje": sum(1 for g in gaten if g.get("naaf")),
        "uitslagregel": [regel[0], regel[1]] if regel else None,
        "uitslagregel_tekst": f"{regel[0]}, {regel[1]}" if regel else None,
        "paneel_uitslag": s.split_joints.uitslag,
        "alles_waterdicht": all(dicht(o) for o in stukken),
        "alles_groen": all(o.get("sj_status") == "groen" for o in stukken),
        "status_per_stuk": {str(o["sj_stuk"]): o.get("sj_status") for o in stukken},
        "maat_per_stuk_mm": {str(o["sj_stuk"]): [round(v, 1) for v in o.get("sj_maat_mm", [])] for o in stukken},
        "meldingen": s.split_joints.meldingen,
        "stappen": s.get("sj_klik_stappen"),
        "duur_split_s": round(duur, 1),
    }
    with open(os.path.join(uitmap, "uitslag.json"), "w", encoding="utf-8") as f:
        json.dump(uitslag, f, indent=1, ensure_ascii=False)
    log(f"UITSLAG {uitslag['uitslagregel_tekst']} | waterdicht {uitslag['alles_waterdicht']} | "
        f"blokjes {uitslag['pennen_in_blokjes']}")
    if uitslag["pennen_in_blokjes"] == 0:
        log("LET OP: geen pennen in blokjes; het beeld laat dan geen blokje zien (wand te dik? HELM_WAND lager)")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(uitmap, "helm.blend"))
    log(f"HELM OK {uitmap}")


if __name__ == "__main__":
    try:
        main()
    except Fout as e:
        log(f"HELM FOUT {e}")
        sys.exit(1)
    except Exception:  # noqa: BLE001
        traceback.print_exc()
        log("HELM FOUT onverwacht, zie de traceback hierboven")
        sys.exit(1)
    sys.exit(0)
