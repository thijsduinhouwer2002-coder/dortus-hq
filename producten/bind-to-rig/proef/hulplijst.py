"""Proef hulpbotten (v0.2.2, inklappen v0.2.3): de lijst in het paneel en het overslaan bij het binden.
Draaien: blender -b --factory-startup --python-exit-code 1 -P hulplijst.py -- <click_bind-x.y.z.zip> <Knight.glb>
Regels CB_HULP <naam> GOED of FOUT, aan het eind CB_HULP_OK of een fout."""
import sys

import bpy

ZIP, MODEL = sys.argv[sys.argv.index("--") + 1:][:2]
fouten = []


def check(naam, goed, extra=""):
    print("CB_HULP", naam, "GOED" if goed else "FOUT", extra, flush=True)
    if not goed:
        fouten.append(naam)


bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
bpy.ops.import_scene.gltf(filepath=MODEL, bone_heuristic="TEMPERANCE")
arm = max((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and any(m.type == "ARMATURE" for m in o.modifiers)]
for o in meshes:
    o.vertex_groups.clear()
deform_voor = {b.name: b.use_deform for b in arm.data.bones}

bpy.ops.object.select_all(action="DESELECT")
for o in meshes:
    o.select_set(True)
arm.select_set(True)
bpy.context.view_layer.objects.active = arm

# 1. lijst vullen
r = bpy.ops.object.click_bind_helpers()
lijst = arm.data.click_bind_hulp
namen = [i.name for i in lijst]
check("lijst_gevuld", r == {"FINISHED"} and len(lijst) > 0, f"{len(lijst)}: {namen[:6]}")
check("handIK_in_lijst", "handIK.l" in namen and "handslot.l" in namen)
check("lange_lijst_dicht", arm.data.click_bind_hulp_open is False, "meer dan 5: dicht, aantal in de kop")
check("geen_echt_bot_in_lijst", not any(n in namen for n in ("hips", "spine", "chest", "upperarm.l", "lowerleg.r", "head")))

# 2. eentje weer aanvinken (meebinden), de rest overslaan
for i in lijst:
    if i.name == "handslot.l":
        i.skip = False
r = bpy.ops.object.click_bind()
check("binden", r == {"FINISHED"}, bpy.context.window_manager.get("click_bind_last", ""))
groepen = {g.name for o in meshes for g in o.vertex_groups}
check("overgeslagen_zonder_groep", "handIK.l" not in groepen and "handslot.r" not in groepen)
check("aangevinkt_wel_groep", "handslot.l" in groepen)
check("deform_terug", all(arm.data.bones[n].use_deform == v for n, v in deform_voor.items()))
check("melding_noemt_hulpbotten", "Helper bones skipped" in bpy.context.window_manager.get("click_bind_last", ""))

# 3. via de kern: lege lijst = standaardregels, overslaan=[] = niets overslaan
hulp = next(m for k, m in sys.modules.items() if k.endswith("click_bind.hulp"))  # de geïnstalleerde extensie
lijst.clear()
check("standaard_zonder_lijst", hulp.overslaan(arm) == set(hulp.standaard(arm)))

print("CB_HULP_OK" if not fouten else f"CB_HULP_FOUT {fouten}", bpy.app.version_string, flush=True)
if fouten:
    sys.exit(1)
