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

15 dec (Pro 1.2.30, onderzoek/2026-12-15-nek-vroid.md): de toets liep alleen op Body precies 300,0 mm, en juist daar
lukte de nek toevallig. Een koper die de hele figuur (met het haar) op 300 mm zet heeft Body 296,6 mm, en dan sloeg
Pro 1.2.29 de nek over ("only a tiny ball fits here", kogel 3 mm in een nek van 20 mm). Nu drie maten na elkaar in
één Blender, elke maat met een verse import: Body 300 mm, hele figuur 300 mm (Body 296,6 mm) en Body 280 mm. Eisen
(a) en (b) gelden voor elke maat.

Gebruik: blender -b --factory-startup --python e2e/toetsen_reis_vroid.py -- <betaalde zip> <AvatarSample_D.vrm> [uit.blend]
Uitslag: regels [cj-reis], laatste regel "KLAAR n FOUT". uit.blend bewaart de laatste maat.
"""
import os
import shutil
import sys
import tempfile
import time

import bpy

FOUT = []
# (naam, wat op maat gaat, hoogte in m): "Body" schaalt het lijf, "alles" alle meshes samen (met het haar).
MATEN = (("Body 300 mm", "Body", 0.300), ("hele figuur 300 mm", "alles", 0.300), ("Body 280 mm", "Body", 0.280))
# 28 dec (Pro 1.2.33): ook met Bone Dir op de standaard van Blender (elk bot recht omhoog); gaf 4 van de 9 gewrichten.
STANDAARD = ("Body 300 mm, Bone Dir standaard", "Body", 0.300)
LANG = ("Body 300 mm, lange armbotten", "Body", 0.300)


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


def leeg():
    """Alles van een vorige maat weg, ook de data, zodat de nieuwe import weer "Body" heet."""
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)


def hoogte(objs):
    zs = [(o.matrix_world @ v.co).z for o in objs if o.type == "MESH" for v in o.data.vertices]
    return max(zs) - min(zs)


def armen_lang(arm):
    """De bovenarmbotten tot aan de elleboog, zoals de VRM Add-on ze neerzet (glTF maakt ze half zo lang)."""
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    n = 0
    for b in arm.data.edit_bones:
        onder = next((k for k in b.children if k.name.endswith("_LowerArm")), None)  # J_Sec_L_UpperArm heeft er geen
        if b.name.endswith("_UpperArm") and onder is not None:
            b.tail = onder.head
            n += 1
    bpy.ops.object.mode_set(mode="OBJECT")
    check(n == 2, f"twee bovenarmbotten verlengd ({n})")


def een_maat(glb, label, wat, doel, richting="TEMPERANCE", lang=False):
    leeg()
    bpy.ops.import_scene.gltf(filepath=glb, bone_heuristic=richting)
    sc = bpy.context.scene
    arm = next(o for o in sc.objects if o.type == "ARMATURE")
    body = bpy.data.objects["Body"]
    for o in sc.objects:
        o.select_set(False)
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.context.view_layer.update()
    if lang:
        armen_lang(arm)
    f = doel / (body.dimensions.z if wat == "Body" else hoogte(sc.objects))
    bpy.ops.transform.resize(value=(f, f, f))  # S, typ het getal, Enter
    bpy.context.view_layer.update()
    for o in sc.objects:
        o.select_set(False)
    body.select_set(True)
    bpy.context.view_layer.objects.active = body
    log(f"== maat {label}: Body {body.dimensions.z * 1000:.1f} mm, eenheid {sc.unit_settings.scale_length}")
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
    log(f"Figure from rig ({label}): {uit}, {len(alle)} gewrichten, {len(delen)} delen, overgeslagen {over}, {duur:.0f} s")
    for x in alle:
        log(f"  {fig.regel(x)}")
    nek = next((x for x in alle if x.get("naam") == "Neck"), None)
    check("FINISHED" in uit, f"(a) {label}: Figure from rig is klaar")
    # Streng vanaf Blender 4.5 (Manifold). In 4.2.23 (alleen Exact) geeft deze avatar met haar ook met 1.2.23 maar 2
    # gewrichten, "the cut gave no watertight parts ... use a newer Blender" (GEZIEN 11 dec): daar alleen in het log.
    streng = bpy.app.version >= (4, 5, 0)
    zacht = check if streng else (lambda ok, t: log(("OK   " if ok else "NIET ") + t + " (alleen log, Blender < 4.5)"))
    if lang:  # 28 dec (Pro 1.2.33): schouders vielen weg, de kogel schoof tot tegen de elleboog
        namen = {x.get("naam") for x in alle}
        zacht({"Left shoulder", "Right shoulder"} <= namen, f"{label}: beide schouders geplaatst ({sorted(namen)})")
        return
    zacht(nek is not None and not over, f"(a) {label}: de nek is geplaatst en niets is overgeslagen")
    zacht(len(alle) >= 9, f"(a) {label}: minstens 9 gewrichten ({len(alle)})")


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, vrm = argv[0], argv[1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    # Gids stap 2: hernoem .vrm naar .glb (het importvenster toont alleen .glb en .gltf).
    glb = os.path.join(tempfile.mkdtemp(), "avatar.glb")
    shutil.copyfile(vrm, glb)
    for label, wat, doel in MATEN:
        een_maat(glb, label, wat, doel)
    een_maat(glb, *STANDAARD, richting="BLENDER")
    een_maat(glb, *LANG, lang=True)
    if len(argv) > 2:
        bpy.ops.wm.save_as_mainfile(filepath=argv[2])
    log(f"KLAAR {len(FOUT)} FOUT")


main()
