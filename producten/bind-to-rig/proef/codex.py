"""Proeven uit de keuring van Codex (organisatie/codex/click-bind/keuring.md), letterlijk de blokproef en handproef.

Draaien:  blender -b --factory-startup -P codex.py -- [map met click_bind]
Zonder map: de click_bind naast deze proef. Met een map (bijvoorbeeld een oude versie uit git) kun je zien
dat de proeven daar falen. Elke proef print CB_PROEF <naam> GOED of FOUT; aan het eind CB_CODEX x van y.

Blokproef: twee vervormende botten zonder ouder, Side.L op X = +1 en Side.R op X = -1, Z van -0,8 tot +0,8.
Blokken met 8 hoekpunten, midden op dezelfde X, afmetingen 0,7 x 0,64 x 2 in meshdata. Rig actief.
Handproef: middenbot Z 0 tot 2, hand (0,6/0/1,5) naar (0,7/0/1,5), drie kinderen met elk één kind,
X 0,7 via 0,76 naar 0,8, Y -0,02, 0 of +0,02. Tweede versie: botpunten lokaal -90 graden en het object +90 graden om X.
"""
import importlib
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
sys.path.insert(0, ARGS[0] if ARGS else os.path.dirname(HIER))
click_bind = importlib.import_module("click_bind")
click_bind.register()
botten_mod = importlib.import_module("click_bind.botten") if os.path.exists(
    os.path.join(os.path.dirname(click_bind.__file__), "botten.py")) else importlib.import_module("click_bind.kern")

uitslag = []


def proef(naam, goed, extra=""):
    uitslag.append(goed)
    print(f"CB_PROEF {naam} {'GOED' if goed else 'FOUT'} {extra}", flush=True)


def leeg():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    for m in list(bpy.data.meshes):
        bpy.data.meshes.remove(m)
    for a in list(bpy.data.armatures):
        bpy.data.armatures.remove(a)


def rig():
    ad = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", ad)
    bpy.context.scene.collection.objects.link(arm)
    kies(arm)
    bpy.ops.object.mode_set(mode="EDIT")
    for n, x in (("Side.L", 1.0), ("Side.R", -1.0)):
        b = ad.edit_bones.new(n)
        b.head, b.tail = (x, 0, -0.8), (x, 0, 0.8)
    bpy.ops.object.mode_set(mode="OBJECT")
    return arm


def blok(naam, x, me=None):
    if me is None:
        hx, hy, hz = 0.35, 0.32, 1.0
        vs = [(sx * hx, sy * hy, sz * hz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        fs = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        me = bpy.data.meshes.new(naam)
        me.from_pydata(vs, [], fs)
    o = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(o)
    o.location.x = x
    return o


def kies(actief, *ook):
    for o in bpy.context.view_layer.objects:
        if o is not None:
            o.select_set(False)
    for o in ook:
        o.select_set(True)
    actief.select_set(True)
    bpy.context.view_layer.objects.active = actief


def binden(arm, *ms):
    kies(arm, *ms)
    try:
        return bpy.ops.object.click_bind(), ""
    except RuntimeError as e:
        return {"CANCELLED"}, str(e).strip()


def gem(o, groep):
    g = o.vertex_groups.get(groep)
    if g is None:
        return 0.0
    s = 0.0
    for v in o.data.vertices:
        s += next((x.weight for x in v.groups if x.group == g.index), 0.0)
    return s / len(o.data.vertices)


def eigen_bot(pos, neg):
    return (gem(pos, "Side.L") > 0.99 and gem(pos, "Side.R") < 0.01
            and gem(neg, "Side.R") > 0.99 and gem(neg, "Side.L") < 0.01)


# A1: onverwant object met een hulpnaam mag niet verdwijnen
leeg()
arm = rig()
vreemd = blok("cb_hand_sculpt", 5)
leeg_obj = bpy.data.objects.new("leeg", bpy.data.meshes.new("leeg"))
bpy.context.scene.collection.objects.link(leeg_obj)
leeg_empty = bpy.data.objects.new("cb_huid", None)
bpy.context.scene.collection.objects.link(leeg_empty)
wees = bpy.data.meshes.new("cb_hand_bewaard")
uit, fout = binden(arm, leeg_obj)
proef("A1_vreemd_object_blijft", uit == {"CANCELLED"} and "cb_hand_sculpt" in bpy.data.objects
      and "cb_huid" in bpy.data.objects and "cb_hand_bewaard" in bpy.data.meshes, fout)

# A1b: fout halverwege (na de huid, tijdens heat): alleen wat deze aanroep maakte verdwijnt, op identiteit
leeg()
arm = rig()
pos = blok("pos", 1)
vreemd = blok("cb_hand_sculpt", 5)
vreemd_empty = bpy.data.objects.new("cb_huid", None)
bpy.context.scene.collection.objects.link(vreemd_empty)
wees = bpy.data.meshes.new("cb_huid_bron")
kern = importlib.import_module("click_bind.kern")
oud_heat = kern._heat


def kapot(*a, **k):
    raise RuntimeError("geforceerde fout")


kern._heat = kapot
n_obj, n_me = len(bpy.data.objects), len(bpy.data.meshes)
uit, fout = binden(arm, pos)
kern._heat = oud_heat
proef("A1b_fout_halverwege_alleen_eigen_hulp_weg", uit == {"CANCELLED"} and "cb_hand_sculpt" in bpy.data.objects
      and "cb_huid" in bpy.data.objects and "cb_huid_bron" in bpy.data.meshes
      and len(bpy.data.objects) == n_obj and len(bpy.data.meshes) == n_me and pos.parent is None
      and not pos.vertex_groups, f"{fout} objecten {n_obj}->{len(bpy.data.objects)} meshes {n_me}->{len(bpy.data.meshes)}")

# A2: gedeelde meshdata vooraf weigeren, niets veranderd
leeg()
arm = rig()
pos = blok("pos", 1)
neg = blok("neg", -1, pos.data)
neg.scale.z = 1.1
uit, fout = binden(arm, pos, neg)
proef("A2_gedeelde_data_geweigerd", uit == {"CANCELLED"} and not pos.vertex_groups and pos.parent is None
      and neg.parent is None, fout)
leeg()
arm = rig()
pos = blok("pos", 1)
neg = blok("neg", -1, pos.data)
uit, fout = binden(arm, pos)
proef("A2_alleen_een_gebruiker_gekozen", uit == {"CANCELLED"} and not neg.vertex_groups, fout)

# A2 tegenproef: aparte data, verschillende hoogtes: elk blok 100% eigen bot
leeg()
arm = rig()
pos = blok("pos", 1)
neg = blok("neg", -1)
neg.scale.z = 1.1
uit, fout = binden(arm, pos, neg)
proef("A2_aparte_data_eigen_bot", uit == {"FINISHED"} and eigen_bot(pos, neg),
      f"pos L={gem(pos, 'Side.L'):.2f} neg R={gem(neg, 'Side.R'):.2f}")

# A3: gelijke eilanden, beide volgordes
for volgorde in ("pos_eerst", "neg_eerst"):
    leeg()
    arm = rig()
    if volgorde == "pos_eerst":
        pos, neg = blok("pos", 1), blok("neg", -1)
    else:
        neg, pos = blok("neg", -1), blok("pos", 1)
    uit, fout = binden(arm, pos, neg)
    proef(f"A3_gelijke_eilanden_{volgorde}", uit == {"FINISHED"} and eigen_bot(pos, neg),
          f"pos L={gem(pos, 'Side.L'):.2f} R={gem(pos, 'Side.R'):.2f} neg R={gem(neg, 'Side.R'):.2f} L={gem(neg, 'Side.L'):.2f}")

# A4: vergrendelde botgroep blijft onaangeroerd (weigeren)
leeg()
arm = rig()
pos = blok("pos", 1)
neg = blok("neg", -1)
neg.scale.z = 1.1
g = pos.vertex_groups.new(name="Side.L")
g.add(list(range(8)), 1.0, "REPLACE")
g.lock_weight = True
uit, fout = binden(arm, pos, neg)
g = pos.vertex_groups.get("Side.L")
proef("A4_slot_blijft", uit == {"CANCELLED"} and g is not None and g.lock_weight and gem(pos, "Side.L") > 0.99, fout)

# A5: Mirror-modifier: weigeren, Mirror niet toegepast
leeg()
arm = rig()
pos = blok("pos", 1)
m = pos.modifiers.new("Mirror", "MIRROR")
m.mirror_object = arm
m.use_mirror_vertex_groups = True
uit, fout = binden(arm, pos)
proef("A5_mirror_geweigerd", uit == {"CANCELLED"} and any(x.type == "MIRROR" for x in pos.modifiers)
      and len(pos.data.vertices) == 8 and not pos.vertex_groups, fout)

# A7: geen enkel vervormend bot: stoppen voor parent of modifier
leeg()
arm = rig()
for b in arm.data.bones:
    b.use_deform = False
pos = blok("pos", 1)
neg = blok("neg", -1)
uit, fout = binden(arm, pos, neg)
proef("A7_geen_vervormend_bot", uit == {"CANCELLED"} and pos.parent is None and not pos.modifiers
      and neg.parent is None, fout)


# A6: handproef, twee lokale stelsels
def handrig(gedraaid):
    ad = bpy.data.armatures.new("hand")
    arm = bpy.data.objects.new("hand", ad)
    bpy.context.scene.collection.objects.link(arm)
    kies(arm)
    r = Matrix.Rotation(math.radians(-90), 3, "X") if gedraaid else Matrix.Identity(3)
    bpy.ops.object.mode_set(mode="EDIT")
    mid = ad.edit_bones.new("mid")
    mid.head, mid.tail = r @ Vector((0, 0, 0)), r @ Vector((0, 0, 2))
    hand = ad.edit_bones.new("hand")
    hand.head, hand.tail = r @ Vector((0.6, 0, 1.5)), r @ Vector((0.7, 0, 1.5))
    hand.parent = mid
    for i, y in enumerate((-0.02, 0, 0.02)):
        a = ad.edit_bones.new(f"v{i}a")
        a.head, a.tail = r @ Vector((0.7, y, 1.5)), r @ Vector((0.76, y, 1.5))
        a.parent = hand
        b = ad.edit_bones.new(f"v{i}b")
        b.head, b.tail = r @ Vector((0.76, y, 1.5)), r @ Vector((0.8, y, 1.5))
        b.parent = a
    bpy.ops.object.mode_set(mode="OBJECT")
    if gedraaid:
        arm.rotation_euler.x = math.radians(90)
    bpy.context.view_layer.update()
    return arm


leeg()
gevonden = []
for gedraaid in (False, True):
    gevonden.append(len(botten_mod.handen(handrig(gedraaid))))
proef("A6_hand_in_beide_stelsels", gevonden == [1, 1], f"gevonden={gevonden}")

# A6b: hand herkend maar geen model eromheen: melding per hand ("hand coarse"), geen stille overslag
leeg()
arm = handrig(False)
lijf = blok("lijf", 0)
lijf.location.z = 1.0
uit, fout = binden(arm, lijf)
tekst = bpy.context.window_manager.get("click_bind_last", "")
proef("A6b_melding_per_hand", uit == {"FINISHED"} and "Hands: hand coarse" in tekst, tekst)
melding = click_bind.melding
basis = {"botten_zonder_gewicht_echt": [], "botten_zonder_gewicht": [], "botten_eind": 0, "tijd_totaal_s": 1,
         "lege_punten": 0, "punten": 8, "botten_met_gewicht": 2, "botten_vervormend": 2}
r1, w1 = melding(dict(basis, handen=[{"bot": "L", "status": "refined"}, {"bot": "R", "status": "refined"}]), 1)
r2, w2 = melding(dict(basis, handen=[{"bot": "L", "status": "refined"}, {"bot": "R", "status": "coarse"}]), 1)
r3, w3 = melding(dict(basis, handen=[]), 1)
proef("A6c_meldingstekst", r1[-1] == "Hands: L refined, R refined" and not w1
      and r2[-1] == "Hands: L refined, R coarse" and w2
      and r3[-1] == "Hands: not found, fingers use the coarse skin" and w3, f"{r1[-1]} | {r2[-1]} | {r3[-1]}")

print(f"CB_CODEX {sum(uitslag)} van {len(uitslag)} goed", flush=True)
