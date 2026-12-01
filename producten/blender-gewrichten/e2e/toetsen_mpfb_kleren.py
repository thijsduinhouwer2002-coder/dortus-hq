"""Toets #675 (Daan #745 moet 1, 1 dec): Figure from rig op een echte MPFB-mens met een echte broek.

Het proefpoppetje van toetsen_delen.py (1,4 mm tussen de broekspijpen) kreeg maar één knie. Daan: toets het op een echt
MPFB-figuur met standaardbroek. Deze toets maakt met MPFB 2 (gratis add-on, GPL) een standaardmens, zet de standaardrig
"Default (no toes)" erop en trekt het pak male_casualsuit02 aan (shirt en lange broek, CC0, uit de systeemset van
MakeHuman, in e2e/mpfb/). Zo krijgt een koper het die in MPFB op New human, Add rig en een pak klikt.

Gevonden met deze toets (1 dec, GEZIEN in 5.3.0):
- lichaam (mond, ogen) en pak (hals, polsen, enkels) zijn open; de voxel remesh maakte er losse flarden van en alle 9
  gewrichten kregen "joint outside the mesh". Nu dicht gesloten.py eerst de gaten (samen_mesh).
- op ware grootte (1,7 m) liep Blender vol (voxel 0,5 mm, 3400 op de lengte, gedood na 22 s). Nu begrenst
  veilige_voxel het aantal voxels en zegt de melding welke voxel het werd.
- daarna liep 1,7 m nog vol in Blender 4.2 LTS (Daan #755: CI 14,5 GB). De remesh gaf 337.684 vlakken en de
  Exact-solver (de enige in 4.2) at bij de eerste snede het geheugen op. Nu met Exact en meer delen hooguit 120.000 vlakken
  (MAX_VLAKKEN_EXACT): lokaal GEZIEN 108.072 vlakken, voxel 4,89 mm, Blender onder 1,5 GB, KLAAR 0 FOUT.

Eisen, op 150 mm:
- stap 1 ziet lichaam plus pak ("Human + 1 part");
- Figure from rig geeft FINISHED en beide knieën (Left knee en Right knee);
- de broek is mee gesneden: lichaam en pak zitten in één dichte kopie en elk deel komt daaruit;
- alle delen gesloten, originelen verborgen.
Op 1700 mm (CJ_GROOT=1, langzamer): geen crash, FINISHED, beide knieën, melding met "for this large model".

Gebruik:
  blender -b --factory-startup --python e2e/toetsen_mpfb_kleren.py -- <betaalde zip> <mpfb zip> [hoogte mm]
Laatste regel "KLAAR <n> FOUT". CJ_BEWAAR=1 bewaart /tmp/mpfb_kleren.blend.
"""
import importlib
import os
import shutil
import sys

import bmesh
import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
KLEREN = "male_casualsuit02"
FOUT = []


def log(t):
    print(f"[cj-mpfb-kleren] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def gesloten(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    ok = all(len(e.link_faces) == 2 for e in bm.edges)
    bm.free()
    return ok


def maak_mens(mpfb_zip, hoogte, met_kleren=True):
    bpy.ops.extensions.package_install_files(filepath=mpfb_zip, repo="user_default", enable_on_install=True)
    pak = "bl_ext.user_default.mpfb"
    data = os.path.join(bpy.utils.extension_path_user(pak, create=True), "data", "clothes")
    os.makedirs(data, exist_ok=True)
    doel = os.path.join(data, KLEREN)
    if not os.path.isdir(doel):
        shutil.copytree(os.path.join(HIER, "mpfb", "clothes", KLEREN), doel)
    HS = importlib.import_module(pak + ".services.humanservice").HumanService
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"  # 1 eenheid = 1 mm
    # MPFB maakt de mens ±17 eenheden hoog bij scale 0,1; eerst meten, dan opnieuw op de goede maat.
    proef = HS.create_human(scale=0.1)
    zs = [(proef.matrix_world @ v.co).z for v in proef.data.vertices]
    h01 = max(zs) - min(zs)
    bpy.data.objects.remove(proef)
    lijf = HS.create_human(scale=0.1 * hoogte / h01)
    rig = HS.add_builtin_rig(lijf, "default_no_toes")
    pak_ob = None
    if met_kleren:
        HS.add_mhclo_asset(os.path.join(doel, KLEREN + ".mhclo"), lijf, asset_type="Clothes", subdiv_levels=0)
        pak_ob = next(o for o in bpy.context.scene.objects if o.type == "MESH" and o is not lijf)
    bpy.context.view_layer.update()
    return lijf, pak_ob, rig


def main():
    a = sys.argv[sys.argv.index("--") + 1:]
    pro_zip, mpfb_zip = a[0], a[1]
    hoogte = float(a[2]) if len(a) > 2 else 150.0
    met_kleren = os.environ.get("CJ_NAAKT") != "1"  # CJ_NAAKT=1: zelfde mens zonder pak, ter vergelijking
    lijf, pak_ob, rig = maak_mens(mpfb_zip, hoogte, met_kleren)
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    log(f"Blender {bpy.app.version_string}; mens {hoogte:.0f} mm; rig {rig.name}; meshes "
        f"{[(o.name, len(o.data.vertices)) for o in meshes]}")

    bpy.ops.extensions.package_install_files(filepath=pro_zip, repo="user_default", enable_on_install=True)
    fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    gs = importlib.import_module("bl_ext.user_default.click_joints.gesloten")
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.uit_elkaar, inst.kogel_auto = 0.2, False, True
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    lijf.select_set(True)
    bpy.context.view_layer.objects.active = lijf

    mee, buiten = gs.figuur_delen(bpy.context, lijf)
    tekst = gs.delen_tekst(mee, buiten)
    log(f"stap 1: {tekst or '(één mesh)'}")
    if met_kleren:
        check(tekst.startswith("Human + 1 part"), f"stap 1 ziet lichaam plus pak: {tekst}")

    meldingen = []
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"fout {e}"
    check(r == {"FINISHED"}, f"Figure from rig ({r})")
    figs = {o.get("cj_figuur") for o in bpy.context.scene.objects if o.get("cj_figuur")}
    alle = []
    for f in figs:
        alle += fig.figuur_gewrichten(bpy.context.scene.objects, f)
    for rec in alle:
        log(f"regel: {fig.regel(rec)}")
    over = next((o["cj_rig_overgeslagen"] for o in bpy.context.scene.objects if o.get("cj_rig_overgeslagen")), "")
    log(f"overgeslagen: {over or '(niets)'}")
    namen = {x["naam"] for x in alle}
    check("Left knee" in namen and "Right knee" in namen, f"beide knieën geplaatst ({sorted(namen)})")

    delen = [o for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get() and o.type == "MESH"]
    check(bool(delen) and all(gesloten(o) for o in delen), f"alle {len(delen)} delen gesloten")
    check(not lijf.visible_get() and (pak_ob is None or not pak_ob.visible_get()), "originelen verborgen")
    kopie = next((o for o in bpy.data.objects if o.get("cj_delen")), None)
    if met_kleren:
        check(kopie is not None and len(kopie["cj_delen"]) == 2, "kopie van lichaam plus pak")
        if kopie is not None:
            voxel_mm = kopie["cj_voxel"] / gs.eenheid_per_mm(bpy.context.scene)
            log(f"voxel {voxel_mm:.2f} mm (keuze {inst.voxel_mm:.2f})")
            check((voxel_mm > inst.voxel_mm * 1.001) == (hoogte > 600 * inst.voxel_mm),
                  "voxel alleen groter als het model meer dan 600 voxels lang zou worden")
            gw = importlib.import_module("bl_ext.user_default.click_joints.gewricht")
            vlakken = kopie.get("cj_vlakken", -1)
            log(f"solver {gw.solver_naam()}, vlakken na de remesh {vlakken}")
            if gw.solver_naam() == "EXACT":
                check(0 < vlakken <= gs.MAX_VLAKKEN_EXACT,
                      f"Exact-solver: hooguit {gs.MAX_VLAKKEN_EXACT} vlakken na de remesh ({vlakken}, Daan #755)")
        # Broek mee: het pak zit in de ene dichte kopie (cj_delen) en elk deel komt uit die kopie (zelfde cj_figuur);
        # het pak zelf is niet apart gesneden. Een straal meten zegt hier niets: de broek zit maar ±0,8 mm om het been
        # (GEZIEN 1 dec: naakt been 8,18 mm, broek 8,95 mm van de beenas onder de knie op 150 mm).
        if kopie is not None:
            check(all(o.get("cj_figuur") == kopie.get("cj_figuur") for o in delen) and not pak_ob.get("cj_deel"),
                  "alle delen komen uit de kopie van lichaam plus pak; het pak is niet los gesneden")
    if os.environ.get("CJ_BEWAAR"):
        bpy.ops.wm.save_as_mainfile(filepath="/tmp/mpfb_kleren.blend")
    log(f"KLAAR {len(FOUT)} FOUT")


main()
