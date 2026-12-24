"""E34 proef 2: het figuur heeft al twee Armature-modifiers, eerst een gezichtsrig, dan de lichaamsrig. Bind aan de lichaamsrig.
OK: de knop weigert, OF de gezichtsrig houdt zijn modifier en het lijf schuift 0,5 mee als de heup 0,5 schuift.
FOUT: de modifier van de gezichtsrig is overgenomen; het lijf krijgt de beweging dan dubbel."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basis as b  # noqa: E402
import bpy  # noqa: E402
import numpy as np  # noqa: E402


def stand(o):
    bpy.context.view_layer.update()
    ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return np.array([(ev.matrix_world @ v.co)[:] for v in ev.data.vertices])


def proef():
    b.leeg()
    o = b.mesh("Lijf", b.LIJF)
    gezicht = b.rig("Gezichtsrig", [("Kaak", None, (0, 0, 1.75), (0, -.1, 1.75))])
    arm = b.rig("Lichaamsrig", b.MENS)
    o.vertex_groups.new(name="Kaak").add(list(range(120, 132)), 1.0, "REPLACE")
    for naam, r in (("Gezicht", gezicht), ("Lichaam", arm)):
        o.modifiers.new(naam, "ARMATURE").object = r
    b.kies(arm, o)
    gelukt, tekst = b.knop()
    mods = {m.name: m.object.name if m.object else None for m in o.modifiers if m.type == "ARMATURE"}
    if not gelukt:
        return mods == {"Gezicht": "Gezichtsrig", "Lichaam": "Lichaamsrig"}, f"geweigerd: {tekst[:200]}; modifiers {mods}"
    rust = stand(o)
    arm.pose.bones["Heup"].location = (0.5, 0, 0)
    weg = float(np.median(np.linalg.norm(stand(o) - rust, axis=1)))
    goed = mods.get("Gezicht") == "Gezichtsrig" and list(mods.values()).count("Lichaamsrig") == 1 and abs(weg - 0.5) < 0.05
    return goed, f"modifiers {mods}; heup schuift 0.5, het lijf {weg:.2f}"


b.draai("p2 tweede rig", proef)
