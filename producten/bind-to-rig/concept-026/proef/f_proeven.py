"""F1: eigen proeven bij 0.2.5, naast p1 tot en met p4 van E34. Gestart door draai_025.py. Een proef per Blender-start:
  <blender> -b --factory-startup --python-exit-code 1 -P f_proeven.py -- <map met click_bind> <proef>
f1 tot en met f8 moeten op 0.2.4 FOUT geven en op 0.2.5 OK. g1 en g2 moeten op allebei OK geven: dat mag niet stukgaan."""
import os
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HIER, *[".."] * 4, "organisatie", "codex", "team", "rollen-2112", "e34-proeven")))
import basis as b  # noqa: E402
import bpy  # noqa: E402
import numpy as np  # noqa: E402
from mathutils import Matrix  # noqa: E402

SOCKET = ("weapon_socket.R", "Hand.R", (-.95, 0, 1.5), (-.95, -.2, 1.5))
IK = ("IK_voet.L", None, (.12, -.3, .05), (.12, -.5, .05))
ZWAARD = ((-1.0, 0, 1.5), (-1.0, -.8, 1.5), .03)
RIEM = ((-.9, .12, 1.5), (-.9, .6, 1.5), .03)  # tweede los stuk
BUIS = 134  # punten per buis; volgorde: romp, arm L, been L, arm R, been R, (zwaard, riem)


def leeg():
    b.leeg()
    for soort in (bpy.data.meshes, bpy.data.armatures):
        for x in list(soort):
            soort.remove(x)


def alles(o):
    return {g.name: b.groep(o, g.name) for g in o.vertex_groups if b.groep(o, g.name)}


def socketgewicht():
    """Oud werk rond de socket: {groep: {punt: gewicht}}. Alleen het zwaard hangt er als heel los stuk helemaal aan."""
    zwaard, riem = range(5 * BUIS, 6 * BUIS), range(6 * BUIS, 7 * BUIS)
    s = {**dict.fromkeys(zwaard, .995), **dict.fromkeys(riem, .6), **dict.fromkeys(range(440, 446), 1.0), **dict.fromkeys(range(446, 450), .6)}
    return s, {i: round(1 - x, 3) for i, x in s.items() if x < 1}


def figuur(oud):
    """Figuur met zwaard en riem. oud: met geschilderd werk op een arm, op een stuurbot en rond de socket."""
    leeg()
    o, arm = b.mesh("Lijf", b.LIJF + [ZWAARD, RIEM]), b.rig("Rig", b.MENS + [SOCKET, IK])
    if len(o.data.vertices) != 7 * BUIS:
        raise RuntimeError("opzet klopt niet: ander aantal punten")
    if oud:
        for naam, p, g in (("Onderarm.L", range(140, 180), .77), ("IK_voet.L", range(402, 440), .5)):
            o.vertex_groups.new(name=naam).add(list(p), g, "REPLACE")
        for naam, d in zip(("weapon_socket.R", "Hand.R"), socketgewicht()):
            g = o.vertex_groups.new(name=naam)
            for i, x in d.items():
                g.add([i], x, "REPLACE")
    b.kies(arm, o)
    return o, arm


def los(naam):
    """De gewichten in een mesh die misschien aan geen object hangt."""
    x = bpy.data.objects.new("lees", bpy.data.meshes[naam])
    try:
        return alles(x)
    finally:
        bpy.data.objects.remove(x)


def schuif(o, arm):
    """Hoe ver het lijf gaat (mediaan) als de heup van deze rig 0,5 schuift."""
    def stand():
        bpy.context.view_layer.update()
        ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
        return np.array([(ev.matrix_world @ v.co)[:] for v in ev.data.vertices])
    rust, bot = stand(), arm.pose.bones[next(x.name for x in arm.data.bones if x.name.endswith("Heup"))]
    bot.location = (.5, 0, 0)
    weg = float(np.median(np.linalg.norm(stand() - rust, axis=1)))
    bot.location = (0, 0, 0)
    bpy.context.view_layer.update()
    return round(weg, 2)


def heropen(t):
    pad = os.path.join(t, "werk.blend")
    bpy.ops.wm.save_as_mainfile(filepath=pad)
    bpy.ops.wm.open_mainfile(filepath=pad)
    return bpy.data.objects["Lijf"]


def f1():
    """Kopie: volledig, met naam in de melding, terug te zetten, en hij stapelt niet."""
    o, arm = figuur(True)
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
    t = tempfile.mkdtemp(prefix="f1_")
    try:  # opslaan, sluiten en heropenen: de kopie moet er nog zijn. Daarna terug naar de kopie: het nieuwe werk ook
        kopie, nu, mesh = "Lijf before Click Bind", alles(o), o.data.name
        o = heropen(t)
        bewaard = kopie in bpy.data.meshes and los(kopie) == oud
        if bewaard:
            o.data = bpy.data.meshes[kopie]
            o = heropen(t)
            bewaard = alles(o) == oud and mesh in bpy.data.meshes and los(mesh) == nu
    finally:
        shutil.rmtree(t, ignore_errors=True)
    return stapel == 0 and zelfde and terug and nieuw == 1 and bewaard, f"na heropenen kopie en nieuw werk er nog {bewaard}, extra kopie na tweede keer {stapel}, zelfde gewichten {zelfde}, oud werk terug te zetten {terug}, kopie na eigen schilderwerk {nieuw}; {tekst[:300]}"


def f2():
    """Aan beide kanten van de grens. Een heel los stuk met 0,995 op de socket (zwaard) blijft daar. Een heel los stuk met 0,6 (riem),
    en losse huidpunten met 1,0 of 0,6, krijgen dezelfde gewichten als op een figuur zonder oud werk. Net als de rest van het lijf."""
    o, arm = figuur(False)
    b.knop()
    zwaard = range(5 * BUIS, 6 * BUIS)
    rest = lambda g: {n: x for n, x in ((n, {i: y for i, y in d.items() if i not in zwaard}) for n, d in g.items()) if x}  # noqa: E731
    lijf = rest(alles(o))
    o, arm = figuur(True)
    ok, tekst = b.knop()
    na = alles(o)
    socket = na.get("weapon_socket.R", {})  # b.groep rondt af op 3 cijfers, dus 32-bits gewichten vergelijken eerlijk
    anders = {n: len(x) for n, x in ((n, [i for i in g if i in zwaard]) for n, g in na.items() if n != "weapon_socket.R") if x}
    vast = socket == dict.fromkeys(zwaard, .995) and not anders
    ik = "IK_voet.L" not in na and "IK_voet.L" in o.vertex_groups
    return ok and rest(na) == lijf and vast and ik, f"zwaard aan socket en alleen het zwaard {vast}, stuurbot los en groep er nog {ik}, rest gelijk {rest(na) == lijf}" + (
        "" if vast else f"; gevonden: {len([i for i in socket if i in zwaard])} van {BUIS} zwaardpunten op de socket met {sorted(set(socket.values()))[:6]}, "
        f"{len([i for i in socket if i not in zwaard])} andere punten op de socket, zwaardpunten in andere groepen {anders}") + f"; {tekst[:300]}"


def tweede(botten, naam="OudeRig", oud=False):
    """Figuur dat al aan een andere rig hangt, daarna de nieuwe rig gekozen."""
    o, arm = figuur(oud)
    ander = b.rig(naam, botten)
    o.modifiers.new("Oud", "ARMATURE").object = ander
    b.kies(arm, o)
    return o, arm, ander


def rigs(o):
    return [m.object.name for m in o.modifiers if m.type == "ARMATURE" and m.object]


def f3():
    """Vervangen (besluit hoofdchat 24 dec): de andere rig heeft dezelfde botnamen. Overnemen, melden welke rig, oud werk bewaren, en
    het lijf beweegt een keer mee met de nieuwe rig en niet meer met de oude. Eiste eerst weigeren."""
    o, arm, oude = tweede(b.MENS, oud=True)
    oud = alles(o)
    ok, tekst = b.knop()
    kopie = "Lijf before Click Bind"
    if not ok or rigs(o) != ["Rig"] or "Moved to rig 'Rig' from 'OudeRig'" not in tekst:
        return False, f"knop {ok}, rigs {rigs(o)}; {tekst[:300]}"
    bewaard = kopie in bpy.data.meshes and los(kopie) == oud
    nieuw, weg = schuif(o, arm), schuif(o, oude)
    return bewaard and abs(nieuw - .5) < .05 and weg == 0, f"kopie klopt {bewaard}, nieuwe rig schuift het lijf {nieuw}, oude {weg}; {tekst[:300]}"


def f6():
    """De grens (0,75 van de 15 botnamen) aan beide kanten, en een gezichtsrig die alleen het hoofd deelt."""
    o, arm, _ = tweede(b.MENS[:12])
    ok, boven = b.knop()
    if not ok or rigs(o) != ["Rig"] or "Moved to rig" not in boven:
        return False, f"12 van 15 niet overgenomen: {ok}, {rigs(o)}; {boven[:200]}"
    o, arm, _ = tweede(b.MENS[:11])
    ok, onder = b.knop()
    if ok or rigs(o) != ["OudeRig"] or o.vertex_groups or "'OudeRig'" not in onder:
        return False, f"11 van 15 niet geweigerd: {ok}, {rigs(o)}; {onder[:200]}"
    o, arm, gezicht = tweede([("Hoofd", None, (0, 0, 1.6), (0, 0, 1.9)), ("Kaak", "Hoofd", (0, 0, 1.75), (0, -.1, 1.75))], "Gezichtsrig")
    o.vertex_groups.new(name="Kaak").add(list(range(120, 132)), 1.0, "REPLACE")
    ok, tekst = b.knop()
    if ok or rigs(o) != ["Gezichtsrig"] or "turn off Deform on that bone in 'Gezichtsrig'" not in tekst:
        return False, f"gezichtsrig: {ok}, {rigs(o)}; {tekst[:300]}"
    gezicht.data.bones["Hoofd"].use_deform = False  # het advies opvolgen
    b.kies(arm, o)
    ok, na = b.knop()
    weg = schuif(o, arm)
    return ok and rigs(o) == ["Gezichtsrig", "Rig"] and len(b.groep(o, "Kaak") or {}) == 12 and abs(weg - .5) < .05, f"na het advies: {ok}, {rigs(o)}, lijf schuift {weg}; {tekst[:300]}"


def f7():
    """De oude lichaamsrig heeft andere botnamen: geen stille dubbele beweging. Binden met een waarschuwing die de rig noemt."""
    o, arm, oude = tweede([("Oud." + n, o_ and "Oud." + o_, k, s) for n, o_, k, s in b.MENS])
    o.vertex_groups.new(name="Oud.Heup").add(list(range(BUIS)), 1.0, "REPLACE")
    ok, tekst = b.knop()
    return ok and rigs(o) == ["OudeRig", "Rig"] and "Still follows rig 'OudeRig' too" in tekst and "remove its Armature modifier" in tekst, f"{ok}, {rigs(o)}; {tekst[:300]}"


def f8():
    """Een zwaard als los object met een bot als ouder, mee geselecteerd: een melding die het voorwerp en het bot noemt."""
    o, arm = figuur(False)
    z = b.mesh("LosZwaard", [((-1.1, 0, 1.5), (-1.1, -.8, 1.5), .03)])
    z.parent, z.parent_type, z.parent_bone = arm, "BONE", "Hand.R"
    bpy.context.view_layer.update()
    z.matrix_world = Matrix()
    b.kies(arm, o, z)
    ok, tekst = b.knop()
    return ok and "Taken off its bone: 'LosZwaard' (was on 'Hand.R')" in tekst, tekst[:400]


def f4():
    """Alleen het figuur is geselecteerd, een rig is nog actief: weigeren met de naam."""
    o, arm = figuur(False)
    arm.select_set(False)
    if bpy.context.active_object != arm:
        raise RuntimeError("opzet klopt niet")
    ok, tekst = b.knop()
    return not ok and "'Rig'" in tekst and not o.vertex_groups and not o.modifiers, tekst[:300]


def _link(tijdelijk, namen):
    bron = os.path.join(tijdelijk, "bron.blend")
    o, arm = figuur(False)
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
    o, arm = figuur(True)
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
