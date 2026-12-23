"""Maakt modellen/bestanden/testpakket.unitypackage van vrije modellen (CC0) en onze eigen kleding.

Nodig: pip install bpy xxhash pillow, en eerst: node modellen/haal.mjs && node modellen/maak.mjs
Blender schrijft de FBX-bestanden, zoals een kledingmaker dat doet. De Unity-bestanden zijn nagemaakt
naar het voorbeeld van echte prefabs. De nummers komen uit een andere bibliotheek dan die van het programma.
"""
import hashlib, io, os, re, shutil, sys, tarfile, tempfile

import bpy
import xxhash
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = os.path.join(HERE, "bestanden")
LILTOON, LILTOON_CUTOUT_OUTLINE = "df12117ecd77c31469c224178886498e", "3b4aa19949601f046a20ca8bdaee929f"


def guid(path):
    return hashlib.md5(path.encode()).hexdigest()


def number(text):
    value = xxhash.xxh64_intdigest(text.encode())
    return value - (1 << 64) if value >= 1 << 63 else value


def ids(name):
    at = f"//RootNode/root/{name}"
    return number(f"Type:GameObject->{at}0"), number(f"Type:SkinnedMeshRenderer->{at}/SkinnedMeshRenderer0"), number(f"Type:Mesh->{name}0")


def to_fbx(source, renames, target):
    """Geeft per vorm de namen van zijn stoffen, en van elke stof de kleur en het plaatje."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    copy = os.path.join(tempfile.mkdtemp(), "model.glb")
    shutil.copy(source, copy)
    bpy.ops.import_scene.gltf(filepath=copy)
    looks, shapes = {}, {}
    for thing in list(bpy.data.objects):
        if thing.type != "MESH":
            continue
        # Alles wat geen kleding is, gaat eruit.
        keep = [i for i, slot in enumerate(thing.material_slots) if re.search("CLOTH|Jacket|Skirt|Trousers", slot.material.name)]
        if not keep or not thing.find_armature():
            bpy.data.objects.remove(thing)
            continue
        thing.shape_key_clear() if thing.data.shape_keys else None
        bpy.ops.object.select_all(action="DESELECT")
        thing.select_set(True)
        bpy.context.view_layer.objects.active = thing
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.separate(type="MATERIAL")
        bpy.ops.object.mode_set(mode="OBJECT")
    count = {}
    for thing in list(bpy.data.objects):
        if thing.type != "MESH":
            continue
        used = {p.material_index for p in thing.data.polygons}
        material = thing.material_slots[min(used)].material if used else None
        if not material or not re.search("CLOTH|Jacket|Skirt|Trousers", material.name):
            bpy.data.objects.remove(thing)
            continue
        label = next((new for old, new in renames.items() if old in material.name), material.name)
        count[label] = count.get(label, 0) + 1
        name = label if count[label] == 1 else f"{label}_{count[label]}"
        thing.name = thing.data.name = name
        thing.data.materials.clear()
        thing.data.materials.append(material)
        image = next((n.image for n in material.node_tree.nodes if n.type == "TEX_IMAGE" and n.image), None)
        color = next((tuple(n.inputs["Base Color"].default_value) for n in material.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), (1, 1, 1, 1))
        picture = None
        if image:
            image.filepath_raw = os.path.join(tempfile.mkdtemp(), "p.png")
            image.file_format = "PNG"
            image.save()
            picture = Image.open(image.filepath_raw).convert("RGBA")
        shapes[name] = material.name
        looks[material.name] = (color, picture)
    for thing in bpy.data.objects:
        if thing.type == "ARMATURE":
            thing.name = "Armature"
    bpy.ops.export_scene.fbx(filepath=target, object_types={"ARMATURE", "MESH"}, add_leaf_bones=False, bake_anim=False)
    return shapes, looks


class Package:
    def __init__(self):
        self.files = {}

    def add(self, path, data, meta=""):
        self.files[path] = (data if isinstance(data, bytes) else data.encode(), f"fileFormatVersion: 2\nguid: {guid(path)}\n{meta}")
        return guid(path)

    def write(self, target):
        with tarfile.open(target, "w:gz") as tar:
            for path, (data, meta) in self.files.items():
                for part, content in (("asset", data), ("asset.meta", meta.encode()), ("pathname", f"{path}\n00".encode())):
                    info = tarfile.TarInfo(f"{guid(path)}/{part}")
                    info.size = len(content)
                    tar.addfile(info, io.BytesIO(content))


HEAD = "%YAML 1.1\n%TAG !u! tag:unity3d.com,2011:\n"


def material(name, shader, picture, floats, colors, tag):
    texture = f"{{fileID: 2800000, guid: {picture}, type: 3}}" if picture else "{fileID: 0}"
    return HEAD + f"""--- !u!21 &2100000
Material:
  serializedVersion: 8
  m_ObjectHideFlags: 0
  m_Name: {name}
  m_Shader: {{fileID: 4800000, guid: {shader}, type: 3}}
  m_CustomRenderQueue: -1
  stringTagMap: {tag}
  m_SavedProperties:
    serializedVersion: 3
    m_TexEnvs:
    - _MainTex:
        m_Texture: {texture}
        m_Scale: {{x: 1, y: 1}}
        m_Offset: {{x: 0, y: 0}}
    m_Ints: []
    m_Floats:
""" + "".join(f"    - {k}: {v}\n" for k, v in floats.items()) + "    m_Colors:\n" + "".join(
        f"    - {k}: {{r: {c[0]}, g: {c[1]}, b: {c[2]}, a: {c[3]}}}\n" for k, c in colors.items())


def variant(instance, source, changes):
    """Een prefab die een ander bestand gebruikt en daar iets aan verandert, zoals Unity hem schrijft."""
    out = HEAD + f"""--- !u!1001 &{instance}
PrefabInstance:
  m_ObjectHideFlags: 0
  serializedVersion: 2
  m_Modification:
    serializedVersion: 3
    m_TransformParent: {{fileID: 0}}
    m_Modifications:
"""
    for target, where, path, value, other in changes:
        link = f"{{fileID: 2100000, guid: {other}, type: 2}}" if other else "{fileID: 0}"
        out += f"    - target: {{fileID: {target}, guid: {where},\n        type: 3}}\n      propertyPath: {path}\n      value: {value}\n      objectReference: {link}\n"
    return out + f"    m_RemovedComponents: []\n    m_RemovedGameObjects: []\n    m_AddedGameObjects: []\n    m_AddedComponents: []\n  m_SourcePrefab: {{fileID: 100100000, guid: {source}, type: 3}}\n"


def loose(shapes, model, materials):
    """Een uitgepakte prefab: alle objecten staan er zelf in."""
    out = HEAD + "--- !u!1 &100\nGameObject:\n  m_Component:\n  - component: {fileID: 101}\n  m_Name: Hoodie Set\n  m_IsActive: 1\n"
    out += "--- !u!4 &101\nTransform:\n  m_GameObject: {fileID: 100}\n  m_Father: {fileID: 0}\n"
    for i, (name, look) in enumerate(shapes.items()):
        n = 1000 + i * 10
        out += f"--- !u!1 &{n}\nGameObject:\n  m_Component:\n  - component: {{fileID: {n + 1}}}\n  - component: {{fileID: {n + 2}}}\n  m_Name: {name}\n  m_IsActive: 1\n"
        out += f"--- !u!4 &{n + 1}\nTransform:\n  m_GameObject: {{fileID: {n}}}\n  m_Father: {{fileID: 101}}\n"
        out += f"--- !u!137 &{n + 2}\nSkinnedMeshRenderer:\n  m_GameObject: {{fileID: {n}}}\n  m_Enabled: 1\n  m_Materials:\n  - {{fileID: 2100000, guid: {materials[look]}, type: 2}}\n  m_Mesh: {{fileID: {ids(name)[2]}, guid: {model}, type: 3}}\n"
    return out


def model_meta(remap):
    lines = "ModelImporter:\n  serializedVersion: 22200\n  internalIDToNameTable: []\n"
    lines += "  externalObjects:" + ("\n" if remap else " {}\n")
    for name, other in remap.items():
        lines += f"  - first:\n      type: UnityEngine:Material\n      assembly: UnityEngine.CoreModule\n      name: {name}\n    second: {{fileID: 2100000, guid: {other}, type: 2}}\n"
    return lines + "  meshes:\n    fileIdsGeneration: 2\n    preserveHierarchy: 0\n"


def png(picture, kind="PNG"):
    out = io.BytesIO()
    picture.save(out, kind)
    return out.getvalue()


package = Package()
work = tempfile.mkdtemp()
base = "Assets/TestShop"

# 1. Jurk: prefab op de FBX, lilToon, plaatjes als PNG en TGA. En een zwarte versie daarbovenop, met de schoenen uit.
shapes, looks = to_fbx(f"{FILES}/Victoria_Rubin.vrm", {"Onepiece": "Dress", "Shoes": "Shoes", "Tops": "Top", "Bottoms": "Skirt", "Accessory": "Accessory"}, f"{work}/dress.fbx")
print("jurk", shapes)
materials = {}
for i, (name, (color, picture)) in enumerate(looks.items()):
    kind = ("TGA", "tga") if i == 0 else ("PNG", "png")
    image = package.add(f"{base}/Dress/Textures/dress_{i}.{kind[1]}", png(picture, kind[0])) if picture else None
    materials[name] = package.add(f"{base}/Dress/Materials/M_Dress_{i}.mat", material(f"M_Dress_{i}", LILTOON_CUTOUT_OUTLINE, image, {
        "_UseShadow": 1, "_ShadowBorder": 0.5, "_ShadowBlur": 0.1, "_Cull": 0, "_OutlineWidth": 0.05}, {"_Color": (1, 1, 1, 1), "_OutlineColor": (0.4, 0.2, 0.3, 1)}, "{}"))
black = package.add(f"{base}/Dress/Materials/M_Black.mat", material("M_Black", LILTOON, None, {"_UseShadow": 0, "_Cull": 0}, {"_Color": (0.05, 0.05, 0.05, 1)}, "{}"))
dress = package.add(f"{base}/Dress/FBX/Dress_BodyA.fbx", open(f"{work}/dress.fbx", "rb").read(), model_meta({}))
changes = [(ids(n)[1], dress, "m_Materials.Array.data[0]", "", materials[look]) for n, look in shapes.items()]
first = package.add(f"{base}/Dress/Dress_BodyA.prefab", variant(5550001, dress, changes))
shoes = next(n for n in shapes if n.startswith("Shoes"))
main = next(n for n in shapes if not n.startswith("Shoes"))
inside = lambda value: (5550001 ^ value) & 0x7FFFFFFFFFFFFFFF
package.add(f"{base}/Dress/Dress_BodyA_Black.prefab", variant(5550002, first, [
    (inside(ids(main)[1]), first, "m_Materials.Array.data[0]", "", black), (inside(ids(shoes)[0]), first, "m_IsActive", 0, None)]))

# 2. Trui: uitgepakte prefab met een stof van Poiyomi.
shapes, looks = to_fbx(f"{FILES}/HairSample_Male.vrm", {"Tops": "Hoodie", "Bottoms": "Pants", "Shoes": "Sneakers"}, f"{work}/hoodie.fbx")
print("trui", shapes)
materials = {}
for i, (name, (color, picture)) in enumerate(looks.items()):
    image = package.add(f"{base}/Hoodie/Tex/hoodie_{i}.png", png(picture)) if picture else None
    materials[name] = package.add(f"{base}/Hoodie/Mat/Hoodie_{i}.mat", material(f"Hoodie_{i}", "0" * 31 + "1", image, {
        "_ShadingEnabled": 1, "_LightingMode": 1, "_ShadowStrength": 0.8, "_EnableOutlines": 1, "_LineWidth": 0.1, "_Mode": 1, "_Cull": 2},
        {"_Color": (1, 1, 1, 1)}, "\n    RenderType: TransparentCutout"))
hoodie = package.add(f"{base}/Hoodie/Hoodie_BodyB.fbx", open(f"{work}/hoodie.fbx", "rb").read(), model_meta({}))
package.add(f"{base}/Hoodie/Hoodie_BodyB.prefab", loose(shapes, hoodie, materials))

# 3. Jas zonder prefab: de stoffen zijn bij de FBX zelf ingesteld.
shapes, looks = to_fbx(f"{HERE}/eigen/jacket.glb", {"Jacket_Buttons": "Buttons", "Jacket": "Jacket"}, f"{work}/jacket.fbx")
print("jas", shapes)
remap = {n: package.add(f"{base}/Jacket/{n}_red.mat", material(f"{n}_red", LILTOON, None, {"_UseShadow": 1}, {"_Color": (0.8, 0.1, 0.1, 1)}, "{}")) for n in looks}
package.add(f"{base}/Jacket/Jacket.fbx", open(f"{work}/jacket.fbx", "rb").read(), model_meta(remap))
package.add(f"{base}/README.txt", "Test package. Free models, see modellen.json.")
package.write(f"{FILES}/testpakket.unitypackage")
print("klaar", os.path.getsize(f"{FILES}/testpakket.unitypackage"), "bytes")
