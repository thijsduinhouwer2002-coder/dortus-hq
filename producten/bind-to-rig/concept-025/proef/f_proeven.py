"""F1: eigen proeven bij 0.2.5, naast p1 tot en met p4 van E34. Gestart door draai_025.py. Een proef per Blender-start:
  <blender> -b --factory-startup --python-exit-code 1 -P f_proeven.py -- <map met click_bind> <proef>
f1 tot en met f5 moeten op 0.2.4 FOUT geven en op 0.2.5 OK. g1 en g2 moeten op allebei OK geven: dat mag niet stukgaan."""
import os
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HIER, *[".."] * 4, "organisatie", "codex", "team", "rollen-2112", "e34-proeven")))
import basis as b  # noqa: E402
import bpy  # noqa: E402

SOCKET = ("weapon_socket.R", "Hand.R", (-.95, 0, 1.5), (-.95, -.2, 1.5))
IK = ("IK_voet.L", None, (.12, -.3, .05), (.12, -.5, .05))
ZWAARD = ((-1.0, 0, 1.5), (-1.0, -.8, 1.5), .03)


def leeg():
    b.leeg()
    for soort in (bpy.data.meshes, bpy.data.armatures):
        for x in list(soort):
            soort.remove(x)


def alles(o):
    return {g.name: b.groep(o, g.name) for g in o.vertex_groups if b.groep(o, g.name)}


def figuur(oud):
    """Figuur met zwaard. oud: met geschilderd werk op een arm, op een stuurbot en op de socket."""
    leeg()
    o, arm = b.mesh("Lijf", b.LIJF + [ZWAARD]), b.rig("Rig", b.MENS + [SOCKET, IK])
    n = len(o.data.vertices)
    zwaard = list(range(n - 134, n))
    if oud:
        for naam, p, w in (("Onderarm.L", range(140, 180), .77), ("IK_voet.L", range(402, 440), .5), ("weapon_socket.R", zwaard, 1.0)):
            o.vertex_groups.new(name=naam).add(list(p), w, "REPLACE")
    b.kies(arm, o)
    return o, arm, zwaard


def f1():
    """Kopie: volledig, met naam in de melding, terug te zetten, en hij stapelt niet."""
    o, arm, _ = figuur(True)
    oud = alles(o)
    ok, tekst = b.knop()
    kop = [m for m in bpy.data.meshes if m != o.data]
    if not ok or len(kop) != 1 or not kop[0].use_fake_user or kop[0].name not in tekst:
        return False, f"knop {ok}, andere meshes {[m.name for m in kop]}; {tekst[:300]}"
    na = alles(o)
    b.knop()
    stapel = len(bpy.data.meshes) - 2
    zelfde = alles(o) == na
    gebonden, o.data = o.data, kop[0]
    terug = alles(o) == oud
    o.data = gebonden
    o.vertex_groups["Heup"].add([3], .33, "REPLACE")  # daarna zelf geschilderd: dat werk mag ook niet weg
    b.knop()
    nieuw = len(bpy.data.meshes) - 2
    return stapel == 0 and zelfde and terug and nieuw == 1, f"extra kopie na tweede keer {stapel}, zelfde gewichten {zelfde}, oud werk terug te zetten {terug}, kopie na eigen schilderwerk {nieuw}; {tekst[:300]}"


def f2():
    """Het zwaard blijft aan de socket, het stuurbot trekt niet meer en het lijf krijgt dezelfde gewichten als zonder oud werk."""
    o, arm, zwaard = figuur(False)
    b.knop()
    lijf = {n: {i: w for i, w in g.items() if i < zwaard[0]} for n, g in alles(o).items()}
    o, arm, zwaard = figuur(True)
    ok, tekst = b.knop()
    na = alles(o)
    zelfde = {n: g for n, g in lijf.items() if g} == {n: g for n, g in ((n, {i: w for i, w in g.items() if i < zwaard[0]}) for n, g in na.items()) if g}
    vast = na.get("weapon_socket.R") == dict.fromkeys(zwaard, 1.0) and not any(i in g for n, g in na.items() if n != "weapon_socket.R" for i in zwaard)
    ik = "IK_voet.L" not in na and "IK_voet.L" in o.vertex_groups
    return ok and zelfde and vast and ik, f"zwaard aan socket {vast}, stuurbot los en groep er nog {ik}, lijf gelijk {zelfde}; {tekst[:300]}"


def f3():
    """Het figuur volgt al een andere rig met dezelfde botnamen: weigeren met de naam, niets veranderd."""
    o, arm, _ = figuur(False)
    oude = b.rig("OudeRig", b.MENS)
    mod = o.modifiers.new("Oud", "ARMATURE")
    mod.object = oude
    b.kies(arm, o)
    ok, tekst = b.knop()
    return not ok and "OudeRig" in tekst and mod.object == oude and len(o.modifiers) == 1 and not o.vertex_groups, tekst[:300]


def f4():
    """Alleen het figuur is geselecteerd, een rig is nog actief: weigeren met de naam."""
    o, arm, _ = figuur(False)
    arm.select_set(False)
    if bpy.context.active_object != arm:
        raise RuntimeError("opzet klopt niet")
    ok, tekst = b.knop()
    return not ok and "'Rig'" in tekst and not o.vertex_groups and not o.modifiers, tekst[:300]


def _link(tijdelijk, namen):
    bron = os.path.join(tijdelijk, "bron.blend")
    o, arm, _ = figuur(False)
    bpy.data.libraries.write(bron, {o, arm})
    leeg()
    with bpy.data.libraries.load(bron, link=True) as (_s, dst):
        dst.objects = list(namen)
    for x in dst.objects:
        bpy.context.scene.collection.objects.link(x)
    return dst.objects


def f5():
    """Alleen de mesh is nog gelinkt, het object niet: ook weigeren, met wat je moet doen. Na dat advies lukt het en blijft het bewaard."""
    t = tempfile.mkdtemp(prefix="f1_")
    try:
        _link(t, ["Lijf"])
        o = bpy.data.objects["Lijf"].make_local()
        arm = b.rig("Rig", b.MENS)
        if o.library is not None or o.data.library is None:
            raise RuntimeError("opzet klopt niet: mesh is niet gelinkt")
        b.kies(arm, o)
        ok, tekst = b.knop()
        if ok or "Make Local" not in tekst or o.vertex_groups:
            return False, f"niet goed geweigerd: {tekst[:300]}"
        bpy.ops.object.make_local(type="SELECT_OBDATA")
        o, arm = bpy.data.objects["Lijf"], bpy.data.objects["Rig"]
        b.kies(arm, o)
        ok, na = b.knop()
        werk = os.path.join(t, "werk.blend")
        bpy.ops.wm.save_as_mainfile(filepath=werk)
        bpy.ops.wm.open_mainfile(filepath=werk)
        n = len(alles(bpy.data.objects["Lijf"]))
        return ok and n > 5, f"{tekst[:200]}; na Make Local: knop {ok}, {n} groepen met gewicht na heropenen; {na[:100]}"
    finally:
        shutil.rmtree(t, ignore_errors=True)


def g1():
    """Ctrl+Z: eerst binden, dan een stap terug. Het oude werk staat er weer en er is geen kopie over."""
    o, arm, _ = figuur(True)
    oud = alles(o)
    bpy.ops.ed.undo_push(message="voor")
    ok, _t = b.knop()
    bpy.ops.ed.undo_push(message="gebonden")
    bpy.ops.ed.undo()
    o = bpy.data.objects["Lijf"]
    return ok and alles(o) == oud and len(bpy.data.meshes) == 1 and not o.modifiers and o.parent is None, f"meshes {[m.name for m in bpy.data.meshes]}, modifiers {len(o.modifiers)}"


def g2():
    """Een gelinkte rig met een eigen mesh mocht al en moet blijven werken."""
    t = tempfile.mkdtemp(prefix="f1_")
    try:
        arm = _link(t, ["Rig"])[0]
        o = b.mesh("Eigen", b.LIJF)
        b.kies(arm, o)
        ok, tekst = b.knop()
        return ok and len(alles(o)) > 5, f"{len(alles(o))} groepen met gewicht; {tekst[:200]}"
    finally:
        shutil.rmtree(t, ignore_errors=True)


if __name__ == "__main__":
    b.draai(b.REST[1], globals()[b.REST[1]])
