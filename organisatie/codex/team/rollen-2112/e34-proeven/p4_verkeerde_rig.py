"""E34 proef 4: twee figuren in de scene. Rig 1 is nog het actieve object, maar niet meer geselecteerd (zo laat een selectiekader hem achter).
Geselecteerd zijn figuur 2 en rig 2. Druk op de knop.
OK: figuur 2 hangt aan rig 2, OF de knop weigert. FOUT: figuur 2 hangt aan rig 1."""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basis as b  # noqa: E402
import bpy  # noqa: E402


def proef():
    b.leeg()
    b.mesh("Figuur1", b.LIJF)
    rig1 = b.rig("Rig1", b.MENS)
    o2, rig2 = b.mesh("Figuur2", b.LIJF, 3.0), b.rig("Rig2", b.MENS, 3.0)
    b.kies(rig2, o2)
    bpy.context.view_layer.objects.active = rig1
    rig1.select_set(False)
    keuze = sorted(o.name for o in bpy.context.selected_objects)
    if keuze != ["Figuur2", "Rig2"] or bpy.context.active_object != rig1:
        raise RuntimeError(f"opzet klopt niet: {keuze}, actief {bpy.context.active_object}")
    gelukt, tekst = b.knop()
    doel = [m.object.name for m in o2.modifiers if m.type == "ARMATURE" and m.object]
    return (doel == ["Rig2"] if gelukt else not doel), f"geselecteerd {keuze}, gebonden aan {doel}; {tekst[:200]}"


b.draai("p4 verkeerde rig", proef)
