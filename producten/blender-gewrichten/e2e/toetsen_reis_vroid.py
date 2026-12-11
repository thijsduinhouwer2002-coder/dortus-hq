"""Toets (11 dec, Pro 1.2.24, kopersreis): de reis van een nieuwe koper zonder Blender-ervaring, precies zoals de gids
(dortus.com/click-joints/docs/#first-figure) het zegt, op de VRoid-voorbeeldavatar AvatarSample_D (CC0, opengameart).

Gids: .vrm als glTF importeren met Bone Dir "Temperance"; de armature selecteren en met S schalen tot ±0,3 m (de
scène blijft in meters, niets toepassen); het lijf (Body) kiezen; Check mesh, Make watertight; Figure from rig.
Zo liep de kapitein het op 11 dec na met 1.2.22 in 5.3.0 (GEZIEN): 8 gewrichten, de nek overgeslagen ("no clean spot
for a neck ball"), want op de dichte kopie hangt het haar tegen de rug: de snede door de nek raakt ook het haar, en dan
weigert `een_lid` ("joined to another part of the mesh on both sides"). Een figuur die het hoofd niet kan draaien.

Eisen:
- (a) R2: de nek wordt geplaatst (9 gewrichten, niets overgeslagen);
- (b) R1: geen tussenmeldingen in de statusbalk tijdens Figure from rig. Dit script schrijft "[cj-reis] RIG BEGIN" en
  "[cj-reis] RIG EIND"; de CI-stap eist dat daartussen geen regel "Warning: Too close to another joint" of
  "Warning: This limb is joined" staat (de reports van Blender gaan naar de console, niet naar Python). Lokaal:
  `sed -n '/RIG BEGIN/,/RIG EIND/p' log`: daarin geen regel die begint met "Warning: Too close" of "Warning: This limb".

Gebruik: blender -b --factory-startup --python e2e/toetsen_reis_vroid.py -- <betaalde zip> <AvatarSample_D.vrm> [uit.blend]
Uitslag: regels [cj-reis], laatste regel "KLAAR n FOUT".
"""
import os
import shutil
import sys
import tempfile
import time

import bpy

FOUT = []


def log(t):
    print(f"[cj-reis] {t}", flush=True)


def spoel():
    """Blender schrijft zijn meldingen via C naar de console, met een eigen buffer: eerst leegmaken, anders komen
    meldingen van vóór de markering erna te staan (GEZIEN: "Body is not watertight" na RIG BEGIN)."""
    import ctypes
    try:
        (ctypes.CDLL("ucrtbase") if sys.platform == "win32" else ctypes.CDLL(None)).fflush(None)
    except (OSError, AttributeError):
        pass


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, vrm = argv[0], argv[1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    # Gids stap 2: hernoem .vrm naar .glb (het importvenster toont alleen .glb en .gltf).
    glb = os.path.join(tempfile.mkdtemp(), "avatar.glb")
    shutil.copyfile(vrm, glb)
    bpy.ops.import_scene.gltf(filepath=glb, bone_heuristic="TEMPERANCE")
    sc = bpy.context.scene
    arm = next(o for o in sc.objects if o.type == "ARMATURE")
    body = bpy.data.objects["Body"]
    for o in sc.objects:
        o.select_set(False)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    f = 0.3 / body.dimensions.z
    bpy.ops.transform.resize(value=(f, f, f))  # S, typ het getal, Enter
    bpy.context.view_layer.update()
    for o in sc.objects:
        o.select_set(False)
    body.select_set(True)
    bpy.context.view_layer.objects.active = body
    log(f"avatar: Body {body.dimensions.z:.3f} m, eenheid {sc.unit_settings.scale_length}")
    if bpy.ops.click_joints.zet_om_mm.poll():
        bpy.ops.click_joints.zet_om_mm()
    bpy.ops.click_joints.controleer()
    if bpy.ops.click_joints.maak_gesloten.poll():
        bpy.ops.click_joints.maak_gesloten()
    spoel()
    log("RIG BEGIN")
    t = time.time()
    try:
        uit = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        uit = {f"fout {e}"}
    spoel()
    log("RIG EIND")
    duur = time.time() - t
    fig = sys.modules["bl_ext.user_default.click_joints.betaald.figuur"]
    delen = [o for o in sc.objects if o.type == "MESH" and o.visible_get() and o.get("cj_deel")]
    naam = fig.figuur_naam(delen[0]) if delen else None
    alle = fig.figuur_gewrichten(sc.objects, naam) if naam else []
    over = next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_rig_overgeslagen")), None)
    log(f"Figure from rig: {uit}, {len(alle)} gewrichten, {len(delen)} delen, overgeslagen {over}, {duur:.0f} s")
    for x in alle:
        log(f"  {fig.regel(x)}")
    nek = next((x for x in alle if x.get("naam") == "Neck"), None)
    check("FINISHED" in uit, "(a) Figure from rig is klaar")
    # Streng vanaf Blender 4.5 (Manifold). In 4.2.23 (alleen Exact) geeft deze avatar met haar ook met 1.2.23 maar 2
    # gewrichten, "the cut gave no watertight parts ... use a newer Blender" (GEZIEN 11 dec): daar alleen in het log.
    streng = bpy.app.version >= (4, 5, 0)
    zacht = check if streng else (lambda ok, t: log(("OK   " if ok else "NIET ") + t + " (alleen log, Blender < 4.5)"))
    zacht(nek is not None and not over, "(a) de nek is geplaatst en niets is overgeslagen")
    zacht(len(alle) >= 9, f"(a) minstens 9 gewrichten ({len(alle)})")
    if len(argv) > 2:
        bpy.ops.wm.save_as_mainfile(filepath=argv[2])
    log(f"KLAAR {len(FOUT)} FOUT")


main()
