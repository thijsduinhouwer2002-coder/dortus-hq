"""Botten van een rig met de herkenning van Pro (kern.botten): blender -b --factory-startup --python botten_lijst.py -- <a.blend> [b.blend]. Uit: dortus-lokaal/sjabloon/botten.json."""
import bpy, sys, json
sys.path.insert(0, "C:/Users/thijs/Projects/dortus-hq/producten/blender-gewrichten")
from kern import botten as K
a = sys.argv[sys.argv.index("--") + 1:]
uit = {}
for pad in a:
    with bpy.data.libraries.load(pad) as (s, d):
        d.objects = list(s.objects)
    for o in d.objects:
        if o and o.type == "ARMATURE":
            namen = [b.name for b in o.data.bones]
            knie = K.knie_kanten(namen)
            rij = []
            for b in o.data.bones:
                h = K.herken(b.name, knie)
                if h or any(w in b.name.lower() for w in ("arm", "shoulder", "neck", "leg", "thigh", "shin", "knee", "hip", "spine", "head")):
                    w = o.matrix_world
                    rij.append([b.name, h[1] if h else None, b.use_deform, [round(x, 3) for x in w @ b.head_local], round((w @ b.tail_local - w @ b.head_local).length, 3)])
            uit[pad.split("/")[-1] + ":" + o.name] = {"gekozen": K.gewrichten(namen), "botten": rij}
    for o in d.objects:
        if o: bpy.data.objects.remove(o)
json.dump(uit, open("C:/Users/thijs/dortus-lokaal/sjabloon/botten.json", "w"), indent=0, ensure_ascii=False)
print("BOTTEN KLAAR")
