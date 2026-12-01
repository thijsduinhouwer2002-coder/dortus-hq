"""Voorbereiding #699: Quaternius Male Ranger (CC0) plus het hoofd van Universal Base Characters Superhero_Male (CC0)
op één skelet, als .blend voor figuur_laden.laad (die maakt er één gesloten mesh van en zet de rig vast).

    blender -b --factory-startup --python maak_figuur.py -- <Male_Ranger.gltf> <Superhero_Male_FullBody.gltf> <uit.blend>

Hoofd: alleen de vlakken van SuperHero_Male waarvan elk punt vooral aan Head of neck_01 hangt (de Readme van de
outfits: "only the head of the model is required"), plus ogen en wenkbrauwen. Beide modellen hebben hetzelfde skelet
(GEZIEN: 65 botten met dezelfde namen), dus het hoofd gaat op het skelet van de Ranger. De losse Icospheres gaan weg.
"""
import sys

import bmesh
import bpy

a = sys.argv[sys.argv.index("--") + 1:]
RANGER, HELD, UIT = a[0], a[1], a[2]
bpy.ops.wm.read_factory_settings(use_empty=True)


def importeer(pad):
    voor = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=pad)
    return [o for o in bpy.data.objects if o not in voor]


r_obs = importeer(RANGER)
r_arm = next(o for o in r_obs if o.type == "ARMATURE")
h_obs = importeer(HELD)
h_arm = next(o for o in h_obs if o.type == "ARMATURE")
h_obs = [o for o in h_obs if not o.name.startswith("Icosphere")]
# zelfde ruststand? (kop van Head in de wereld)
d = (r_arm.matrix_world @ r_arm.data.bones["Head"].head_local) - (h_arm.matrix_world @ h_arm.data.bones["Head"].head_local)
print("[prep] verschil Head-bot ranger en held", round(d.length, 5))

for o in list(bpy.data.objects):
    if o.type == "MESH" and o.name.startswith("Icosphere"):
        bpy.data.objects.remove(o)

for o in [o for o in h_obs if o.type == "MESH"]:
    if o.name.startswith("SuperHero"):
        groepen = {g.index: g.name for g in o.vertex_groups}
        houd = set()
        for v in o.data.vertices:
            if not v.groups:
                continue
            g = max(v.groups, key=lambda x: x.weight)
            if groepen.get(g.group) in ("Head", "neck_01"):
                houd.add(v.index)
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bm.verts.ensure_lookup_table()
        # Romp en ledematen blijven ook (r1: de kleding is een holle schil, dus knie, heup en nek lagen "outside the
        # mesh"), maar PREP_KRIMP (m, model is 1,8 m) naar binnen langs de normaal, zodat het lijf onder de kleding
        # blijft en alleen het hoofd te zien is. Na Make watertight is het één vol figuur.
        krimp = float(__import__("os").environ.get("PREP_KRIMP", "0.008"))
        for v in bm.verts:
            if v.index not in houd:
                v.co -= v.normal * krimp
        # Het lijf (Superhero) is breder dan de Ranger en steekt op plekken door de kleding (proef 5: buikspieren en
        # donker pak in beeld, GEZIEN). Daarom krijgen de vlakken van het lijf een eigen materiaal: render_personage.py
        # neemt kleur en UV dan alleen van kleding en hoofd, het lijf zit er alleen voor het volume.
        lijf_mat = None
        if o.data.materials:
            lijf_mat = o.data.materials[0].copy()
            lijf_mat.name = "PG_LIJF"
            o.data.materials.append(lijf_mat)
            li = len(o.data.materials) - 1
            for f in bm.faces:
                if not all(v.index in houd for v in f.verts):
                    f.material_index = li
        bm.to_mesh(o.data)
        bm.free()
        print("[prep] hoofd vlakken", len(o.data.polygons))
    mw = o.matrix_world.copy()
    o.parent = r_arm
    o.matrix_world = mw
    for m in o.modifiers:
        if m.type == "ARMATURE":
            m.object = r_arm
for o in [o for o in h_obs if o.type != "MESH"]:
    bpy.data.objects.remove(o)
print("[prep] meshes", sorted((o.name, len(o.data.polygons)) for o in bpy.data.objects if o.type == "MESH"))
bpy.ops.wm.save_as_mainfile(filepath=UIT)
print("[prep] klaar", UIT)
