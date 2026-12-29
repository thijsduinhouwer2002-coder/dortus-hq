"""Toets: een te zware snede stopt met een melding in plaats van met een vol geheugen (Pro 1.2.34, gratis 0.1.16, 29 dec).

Trein (497.886 vlakken) en robot (175.438) lieten Blender stoppen. Hier klein nagebouwd: twee benen aan een romp.
Gebruik: blender -b --factory-startup --python e2e/toetsen_zwaar.py -- <zip>   (gratis of betaald)"""
import importlib
import os
import sys

import bpy

fout = 0


def stap(naam, ok, extra=""):
    global fout
    fout += 0 if ok else 1
    print(f"[zwaar] {'OK' if ok else 'FOUT'} {naam} {extra}".rstrip(), flush=True)


def figuur():
    """Romp met twee benen, dicht gemaakt; cursor in het rechterbeen."""
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    sc = bpy.context.scene
    sc.unit_settings.scale_length = 0.001
    delen = []
    for plek, r, h in (((0, 0, 60), 45, 50), ((-22, 0, 0), 15, 100), ((22, 0, 0), 15, 100)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=r, depth=h, location=plek)
        delen.append(bpy.context.object)
    for o in delen:
        o.select_set(True)
    bpy.ops.object.join()
    sc.click_joints.voxel_mm, sc.click_joints.as_bron = 1.5, "CURSOR"
    bpy.ops.click_joints.maak_gesloten()
    sc.cursor.location, sc.cursor.rotation_euler = (22, 0, 0), (0, 0, 0)
    return bpy.context.object


def plaats(ob):
    try:
        bpy.ops.click_joints.plaats()
    except RuntimeError as e:
        ob["cj_weigering"] = str(e)
    return [o for o in bpy.data.objects if o.get("cj_deel")]


def main():
    bpy.ops.extensions.package_install_files(filepath=os.path.abspath(sys.argv[-1]), repo="user_default", enable_on_install=True)
    pak = next(a.module for a in bpy.context.preferences.addons if a.module.endswith("click_joints"))
    lid, gw, zwaar = (importlib.import_module(f"{pak}.{n}") for n in ("een_lid", "gewricht", "zwaar"))
    try:
        om = importlib.import_module(pak + ".betaald.omhulsel")
    except ImportError:
        om = None
    stap("geheugen van de computer gevonden", zwaar.geheugen() > 2 ** 30, f"{zwaar.geheugen() / 1e9:.1f} GB")

    ob = figuur()
    stap("gewoon figuur krijgt een gewricht", len(plaats(ob)) == 2, str(ob.get("cj_weigering")))

    # Een zwaar lid slaat de Exact-UNION over en krijgt de lichte voxelvorm.
    grens = [(m, m.MAX_UNION_EXACT) for m in (lid, om) if m]
    for m, _ in grens:
        m.MAX_UNION_EXACT = 10
    ob = figuur()
    n = len(plaats(ob))
    stap("zwaar lid: voxelvorm en een gewricht", n == 2 and lid.LAATSTE.get("h_soort") == "voxel" and "h_pogingen" not in lid.LAATSTE,
         f"{n} {lid.LAATSTE.get('h_soort')} {ob.get('cj_weigering')}")
    if om:
        # De geschatte controle zegt nee (trein 2,98 procent), de echte huid ligt helemaal in H: goedkeuren.
        oud = om._buiten_deel
        om._buiten_deel = lambda *_a: 0.03
        ob = figuur()
        n = len(plaats(ob))
        stap("hulpvorm goed als de echte huid erin ligt", n == 2 and lid.LAATSTE.get("h_echte_huid") is True, f"{n} {lid.LAATSTE}")
        echt = lid._lid_buiten
        lid._lid_buiten = lambda *_a: 5
        ob = figuur()
        plaats(ob)
        stap("hulpvorm fout als de echte huid eruit steekt", lid.LAATSTE.get("h_echte_huid") is False)
        om._buiten_deel, lid._lid_buiten = oud, echt
    for m, g in grens:
        m.MAX_UNION_EXACT = g

    # Past de snede niet in het geheugen: nette melding, model heel, geen restjes.
    oud, gw.FORCEER_SOLVER = zwaar._totaal[0], "EXACT"
    ob = figuur()
    zwaar._totaal[0] = 1e6
    voor = len(bpy.data.objects), len(bpy.data.collections)
    n = len(plaats(ob))
    tekst = str(ob.get("cj_weigering"))
    stap("te zwaar: niet gesneden, met melding", n == 0 and "GB of memory" in tekst and "Voxel size" in tekst, tekst)
    stap("te zwaar: model staat er nog en geen restjes", not ob.hide_get()
         and voor == (len(bpy.data.objects), len(bpy.data.collections)) and lid.STAND["h"] is None)
    if om:  # Place hinge: zelfde melding, zonder "The cut failed (...)" eromheen
        meshes = len(bpy.data.meshes)
        try:
            bpy.ops.click_joints.plaats_scharnier()
        except RuntimeError as e:
            ob["cj_weigering"] = str(e)
        tekst = str(ob.get("cj_weigering"))
        stap("te zwaar scharnier: zelfde melding, geen restjes", tekst.startswith("This cut would need") and not ob.hide_get()
             and voor == (len(bpy.data.objects), len(bpy.data.collections)) and meshes == len(bpy.data.meshes), tekst)
    zwaar._totaal[0], gw.FORCEER_SOLVER = oud, None
    stap("daarna werkt Place joint weer", len(plaats(ob)) == 2, str(ob.get("cj_weigering")))
    print(f"[zwaar] KLAAR {fout} FOUT", flush=True)
    os._exit(1 if fout else 0)


main()
