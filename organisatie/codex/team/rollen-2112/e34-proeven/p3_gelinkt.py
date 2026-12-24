"""E34 proef 3: het figuur en de rig zijn gelinkt uit een ander .blend (File > Link). Bind, sla op, open opnieuw.
OK: de knop weigert, OF de gewichten staan er na het heropenen nog.
FOUT: de knop meldt dat het gelukt is, maar na heropenen is alles weg. Schrijft alleen in een tijdelijke map."""
import os
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basis as b  # noqa: E402
import bpy  # noqa: E402


def proef():
    tijdelijk = tempfile.mkdtemp(prefix="e34_")
    try:
        bron, werk = os.path.join(tijdelijk, "figuur.blend"), os.path.join(tijdelijk, "scene.blend")
        b.leeg()
        o, arm = b.mesh("Lijf", b.LIJF), b.rig("Rig", b.MENS)
        bpy.data.libraries.write(bron, {o, arm})
        b.leeg()
        for me in list(bpy.data.meshes):
            bpy.data.meshes.remove(me)
        with bpy.data.libraries.load(bron, link=True) as (src, dst):
            dst.objects = ["Lijf", "Rig"]
        o, arm = dst.objects
        for x in (o, arm):
            bpy.context.scene.collection.objects.link(x)
        if o.library is None or o.data.library is None:
            raise RuntimeError("het figuur is niet gelinkt binnengekomen")
        b.kies(arm, o)
        gelukt, tekst = b.knop()
        if not gelukt:
            return True, f"geweigerd: {tekst[:300]} (lees na: snapt de gebruiker dit?)"
        nu = len(o.vertex_groups)
        bpy.ops.wm.save_as_mainfile(filepath=werk)
        bpy.ops.wm.open_mainfile(filepath=werk)
        o = bpy.data.objects["Lijf"]
        straks = sum(bool(b.groep(o, g.name)) for g in o.vertex_groups)
        return straks > 0, f"knop meldt: {tekst[:120]}; groepen na binden {nu}, met gewicht na heropenen {straks}"
    finally:
        shutil.rmtree(tijdelijk, ignore_errors=True)


b.draai("p3 gelinkt figuur", proef)
