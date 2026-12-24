"""E11: veiligheden van Click Bind 0.3.0 in Blender, via de knop zelf. Gestart door draai_030.py, of los:
  blender -b --factory-startup --python-exit-code 1 -P rook_030.py -- <id> <map met click_bind>
Regels CB_ROOK <naam> GOED, FOUT of NIET GETEST; eindigt met code 1 bij een FOUT."""
import os
import sys

import bpy
import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
ID, CB = sys.argv[sys.argv.index("--") + 1:][:2]
sys.argv = [sys.argv[0], "--", ID, os.devnull, CB]
sys.path[:0] = [HIER, os.path.abspath(CB)]
import meet_030  # noqa: E402
import click_bind as cb  # noqa: E402
from click_bind import kern, snel  # noqa: E402

fout = []


def proef(naam, goed, extra=""):
    if not goed:
        fout.append(naam)
    print("CB_ROOK", bpy.app.version_string, ID, naam, "GOED" if goed else "FOUT", extra, flush=True)


ns = {"__name__": "rook", "__file__": os.path.join(meet_030.M27, "meting.py"), "FIGUREN": meet_030.FIGUREN}
exec(compile(meet_030.bron()[0], "meting.py", "exec"), ns)
with open(meet_030.FIGUREN, encoding="utf-8") as f:
    fig = next(x for x in ns["json"].load(f) if x["id"] == ID)
arm, BRON = ns["laden"](fig)
objs = ns["kopieen"](BRON)
for o in BRON:
    bpy.data.objects.remove(o)
cb.register()
o0 = objs[0]
namen = [b.name for b in arm.data.bones if b.use_deform]
kolom = {n: i for i, n in enumerate(namen)}
n = sum(len(o.data.vertices) for o in objs)
eigen = o0.vertex_groups.new(name="klantgroep")
eigen.add([0, 1, 2], 0.37, "REPLACE")
o0.shape_key_add(name="Basis")
o0.shape_key_add(name="Lach").data[0].co.x += 0.01


def lezen():
    return ns["gewichten"](objs, kolom, n)[0]


def staat():
    """Alles van het figuur wat niet mag veranderen."""
    uit = []
    for o in objs:
        me = o.data
        v = np.zeros(len(me.loops), dtype=np.int32)
        me.loops.foreach_get("vertex_index", v)
        uit.append((o.name, len(me.vertices), len(me.edges), len(me.polygons), ns["wereld"](o).round(5).tobytes(), v.tobytes(),
                    tuple(u.name for u in me.uv_layers), tuple(m.name for m in me.materials if m),
                    tuple(k.name for k in me.shape_keys.key_blocks) if me.shape_keys else ()))
    return uit


def klantgroep():
    g = objs[0].vertex_groups.get("klantgroep")
    return g is not None and abs(g.weight(1) - 0.37) < 1e-6


def knop(**k):
    bpy.context.view_layer.update()  # anders geeft de laag lege plekken na het importeren (gezien 24 dec)
    ns["kies"](arm, objs)
    try:
        return bpy.ops.object.click_bind(**k)
    except RuntimeError as e:  # een geweigerde knop komt in een script als fout terug
        return {"CANCELLED", str(e)}


voor, telling, vervorm = staat(), (len(bpy.data.objects), len(bpy.data.meshes)), list(namen)
# weigeren zonder iets te veranderen
g = o0.vertex_groups.new(name=namen[0])
g.add([0], 0.5, "REPLACE")
g.lock_weight = True
r = knop()
proef("vergrendelde groep: geweigerd, niets veranderd", "CANCELLED" in r and staat() == voor and abs(g.weight(0) - 0.5) < 1e-6, str(r)[:160])
g.lock_weight = False
m = o0.modifiers.new("Mirror", "MIRROR")
r = knop()
proef("Mirror-modifier: geweigerd", "CANCELLED" in r and staat() == voor, str(r)[:160])
o0.modifiers.remove(m)
# binden
r = knop()
W = lezen()
regels = bpy.context.window_manager.get("click_bind_last", "")
print("CB_MELDING", regels)
proef("snelle methode klaar, geen terugval", r == {"FINISHED"} and "Fast method skipped" not in regels)
proef("elk punt gewicht, som 1, hooguit 4 botten", abs(W.sum(axis=1) - 1).max() < 1e-3 and (W > 0).sum(axis=1).max() <= 4)
proef("figuur zelf niet veranderd", staat() == voor)
proef("eigen groep van de klant blijft", klantgroep())
proef("Deform van alle botten hersteld", [b.name for b in arm.data.bones if b.use_deform] == vervorm)
proef("geen losse objecten of meshes achtergelaten", (len(bpy.data.objects), len(bpy.data.meshes)) == telling)
proef("een Armature-modifier per mesh, naar deze rig", all([x.object for x in o.modifiers if x.type == "ARMATURE"] == [arm] and o.parent == arm for o in objs))
knop()
proef("nog een keer binden geeft hetzelfde", np.abs(lezen() - W).max() < 1e-5 and all(len([x for x in o.modifiers if x.type == "ARMATURE"]) == 1 for o in objs))
# terugval
echt = snel.gewichten


def kapot(*a, **k):
    raise snel.KanNiet("test")


snel.gewichten = kapot
r = knop()
regels = bpy.context.window_manager.get("click_bind_last", "")
snel.gewichten = echt
proef("terugval op de oude methode, met melding", r == {"FINISHED"} and "Fast method skipped, classic method used (test)" in regels and staat() == voor and klantgroep(), regels[:200])
r = knop(method="CLASSIC")
proef("Classic met de hand gekozen", r == {"FINISHED"} and "Fast method skipped" not in bpy.context.window_manager.get("click_bind_last", ""))
# ongedaan maken; zonder venster kan Blender dit niet altijd
on = [o.name for o in objs]
try:
    knop()
    W1 = lezen()
    bpy.ops.ed.undo_push(message="voor")
    objs[0].vertex_groups.clear()
    bpy.ops.ed.undo_push(message="leeg")
    knop()
    bpy.ops.ed.undo_push(message="gebonden")
    bpy.ops.ed.undo()
    a = len(bpy.data.objects[on[0]].vertex_groups)
    bpy.ops.ed.undo()
    objs = [bpy.data.objects[x] for x in on]
    proef("ongedaan maken: eerst zonder groepen, dan de oude gewichten terug", a == 0 and np.abs(lezen() - W1).max() < 1e-6)
except Exception as e:  # noqa: BLE001
    print("CB_ROOK", ID, "ongedaan maken NIET GETEST zonder venster:", type(e).__name__, str(e)[:200])
print("CB_ROOK_UITSLAG", ID, "FOUT: " + "; ".join(fout) if fout else "ALLES GOED", flush=True)
if fout:
    raise SystemExit(1)
