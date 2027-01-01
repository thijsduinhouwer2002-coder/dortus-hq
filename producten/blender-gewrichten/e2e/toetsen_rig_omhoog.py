"""Toets 1.2.13 (#859, keuring b40a0d9 moet 2): "Figure from rig" op een rig waarvan elk bot recht omhoog wijst.

Zo laat het gewone glTF-importeren (Bone Dir "Blender") een VRoid-avatar (.vrm) achter: de armen liggen in T-houding
langs X, maar elk bot wijst naar +Z. Pro neemt dan de lijn naar het kindbot als lidas, en een elleboog zonder grens
uit de rig buigt naar de voorkant van de figuur (uit de voeten: enkel naar teen) en snijdt met omhulsel H.
Figuur: dezelfde als toetsen_rig_armen.py (benen r 8, romp 40 x 20 x 70, armen r 6), maar met botten van 8 mm omhoog,
een hand onder elke onderarm en een voet met teen onder elke knie. De tenen wijzen naar +Y: deze figuur kijkt naar +Y,
net als AvatarSample_D, dus de ellebogen moeten naar +Y buigen (zonder de reparatie bogen ze naar de rug, -Y).
Eist: lidas van onder- en bovenarm langs de arm, benen (bot precies tegengesteld aan het been) ongewijzigd, voorkant +Y,
beide ellebogen geplaatst als scharnier met lidas langs X en buigkant naar +Y, alle delen gesloten. Zonder tenen valt
de voorkant terug op -Y (de voorkant van Blender, zoals voorheen). In 4.2 (alleen Exact) mag een knie of heup
wegvallen, elk met reden, zoals in toetsen_rig_armen.py.
Gebruik: blender -b --factory-startup --python e2e/toetsen_rig_omhoog.py -- <betaalde zip>
"""
import importlib
import math
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

FOUT = []


def log(t):
    print(f"[cj-omhoog] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def mod(naam):
    return importlib.import_module(f"bl_ext.user_default.click_joints.{naam}")


def figuur(B=90.0, tenen=True, nek=False, lang=8.0, biped=False, arm_r=6.0):
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    for a in list(bpy.data.armatures):
        bpy.data.armatures.remove(a)
    us = bpy.context.scene.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    bm = bmesh.new()
    for x in (-10.0, 10.0):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=8, radius2=8, depth=B,
                              matrix=Matrix.Translation((x, 0, B / 2)))
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, 0, B + 30)) @ Matrix.Diagonal((40, 20, 70, 1)))
    for s in (-1, 1):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=arm_r, radius2=arm_r, depth=75,
                              matrix=Matrix.Translation((s * 55, 0, B + 55)) @ Matrix.Rotation(math.radians(90), 4, "Y"))
    if nek:  # #879: nek en hoofd, zodat er kogels bij nek en schouders zijn, zoals bij de VRoid-avatar
        bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=7, radius2=7, depth=16,
                              matrix=Matrix.Translation((0, 0, B + 70)))
        bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0, 0, B + 90)) @ Matrix.Diagonal((26, 24, 26, 1)))
    me = bpy.data.meshes.new("o")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("o", me)
    bpy.context.scene.collection.objects.link(ob)
    r = ob.modifiers.new("v", "REMESH")
    r.mode, r.voxel_size = "VOXEL", 0.6
    dg = bpy.context.evaluated_depsgraph_get()
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    mesh = bpy.data.objects.new("avatar", me2)
    bpy.context.scene.collection.objects.link(mesh)
    data = bpy.data.armatures.new("rig")
    arm = bpy.data.objects.new("rig", data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    kn, sch = B / 2, B + 55

    def bot(naam, kop, ouder=None):
        b = data.edit_bones.new(naam)
        b.head, b.tail = kop, (kop[0], kop[1], kop[2] + lang)  # elk bot 8 mm (lang) recht omhoog, zoals na glTF-import
        b.roll = 0.0
        if ouder is not None:
            b.parent = ouder
        return b

    romp = bot("chest", (0, 0, B + 40)) if nek else None
    if nek:
        hals = bot("neck", (0, 0, B + 64), romp)
        bot("head", (0, 0, B + 82), hals)
    for k, s in (("L", 1), ("R", -1)):
        th = bot(f"thigh.{k}", (s * 10, 0, B - 2))
        sh = bot(f"shin.{k}", (s * 10, 0, kn), th)
        vo = bot(f"foot.{k}", (s * 10, 0, 4), sh)
        if tenen:
            bot(f"toe.{k}", (s * 10, 12, 1), vo)
        sl = bot(f"clavicle.{k}", (s * 20, 0, sch), hals) if biped else romp  # 3ds Max: sleutelbeen aan de nek
        ua = bot(f"upper_arm.{k}", (s * 24, 0, sch), sl)
        fa = bot(f"forearm.{k}", (s * 55, 0, sch), ua)
        bot(f"hand.{k}", (s * 88, 0, sch), fa)
    bpy.ops.object.mode_set(mode="OBJECT")
    mesh.modifiers.new("Armature", "ARMATURE").object = arm
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = mesh
    return mesh, arm


def assen(arm):
    """Rekenregels zonder snijden: lidas, scheef of niet, voorkant."""
    rig = mod("betaald.rig")
    for k, s in (("L", 1), ("R", -1)):
        for b in (f"forearm.{k}", f"upper_arm.{k}"):
            pb = arm.pose.bones[b]
            lid = rig.cursor_matrix(arm, pb, 1).col[2].to_3d()
            check(rig.is_scheef(arm, pb), f"{b} staat scheef op de lijn naar zijn kind")
            check(lid.dot(Vector((s, 0, 0))) > 0.999, f"{b}: lidas langs de arm ({tuple(round(c, 3) for c in lid)})")
        for b in (f"shin.{k}", f"thigh.{k}"):
            pb = arm.pose.bones[b]
            oud = (arm.matrix_world @ pb.matrix).to_3x3() @ Vector((0, 1, 0))
            lid = rig.cursor_matrix(arm, pb, 1).col[2].to_3d()
            check(not rig.is_scheef(arm, pb), f"{b}: bot precies tegengesteld aan het been telt niet als scheef")
            check(lid.dot(oud.normalized()) > 0.999, f"{b}: lidas ongewijzigd ({tuple(round(c, 3) for c in lid)})")
    lijst = rig.gewrichten(arm)
    voor = rig.figuur_voor(arm, lijst)
    check(voor.dot(Vector((0, 1, 0))) > 0.99, f"voorkant uit de voeten +Y ({tuple(round(c, 3) for c in voor)})")
    m = rig.buig_naar(rig.cursor_matrix(arm, arm.pose.bones["forearm.L"], 1), voor)
    check(m.col[1].to_3d().dot(voor) > 0.99 and m.col[2].to_3d().dot(Vector((1, 0, 0))) > 0.999,
          "buig_naar: buigkant naar voren, lidas blijft")
    return lijst


def main():
    zip_pad = sys.argv[sys.argv.index("--") + 1]
    if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
        bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)

    rig = mod("betaald.rig")
    nieuw = all(hasattr(rig, f) for f in ("naar_kind", "is_scheef", "figuur_voor", "buig_naar"))
    check(nieuw, "rekenregels voor scheve botten aanwezig")
    if nieuw:
        _mesh, arm = figuur(tenen=False)
        voor = rig.figuur_voor(arm, rig.gewrichten(arm))
        check(voor.dot(Vector((0, -1, 0))) > 0.99, f"zonder tenen: voorkant -Y zoals voorheen ({tuple(voor)})")

    _mesh, arm = figuur()
    lijst = assen(arm) if nieuw else rig.gewrichten(arm)
    log(f"gewrichten in de rig: {[x[2] for x in lijst]}")
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = {f"fout {e}"}
    fig = mod("betaald.figuur")
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, "avatar")
    per = {x["naam"]: x for x in alle}
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == "avatar" and o.visible_get()
             and o.type == "MESH"]
    over = next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_deel")), "") or ""
    log(f"uitslag {r}; {[fig.regel(x) for x in alle]}; overgeslagen: {over}")
    oud = bpy.app.version < (4, 5, 0)
    for k, s in (("Left", 1), ("Right", -1)):
        n = f"{k} elbow"
        if oud and n not in per:
            # 4.2 (alleen Exact): de snede kan een stuk verliezen; dan eerlijk overslaan, nooit omhoog of naar de rug
            # buigen (run 47384769803: het vangnet "gedraaid" zette een naar-voren-elleboog op buigkant +Z).
            check(f"{n} (" in over, f"4.2: {n} overgeslagen met reden ({over})")
            continue
        check(n in per and per[n]["soort"] == "HINGE", f"{n} geplaatst als scharnier ({per.get(n)})")
        d = next((o for o in delen if o.get("cj_naam") == n and "cj_buigkant" in o), None)
        if d is None:
            check(False, f"{n}: deel met lidas en buigkant gevonden")
            continue
        lid, buig = Vector(d["cj_as"]).normalized(), Vector(d["cj_buigkant"]).normalized()
        check(abs(lid.x) > 0.95, f"{n}: lidas langs de arm ({tuple(round(c, 3) for c in lid)})")
        check(buig.y > 0.9, f"{n}: buigt naar de voorkant +Y ({tuple(round(c, 3) for c in buig)})")
    namen = [f"{k} {w}" for k in ("Left", "Right") for w in ("knee", "hip", "shoulder")]
    mis = [n for n in namen if n not in per]
    if oud:
        check(all(f"{n} (" in over for n in mis), f"4.2: elk overgeslagen gewricht met reden ({mis}; {over})")
    else:
        check(all(f"{w} knee" in per for w in ("Left", "Right")), f"beide knieën ({sorted(per)})")
        check(all(f"{n} (" in over for n in mis), f"elk overgeslagen gewricht met reden ({mis}; {over})")
    # 1.2.14 (#870/#872): een knie buigt naar de achterkant van de figuur (tenen +Y, dus buigkant -Y), nooit naar voren.
    for k in ("Left", "Right"):
        d = next((o for o in delen if o.get("cj_naam") == f"{k} knee" and "cj_buigkant" in o), None)
        if d is not None:
            buig = Vector(d["cj_buigkant"]).normalized()
            check(buig.y < -0.9, f"{k} knee: buigt naar de achterkant -Y ({tuple(round(c, 3) for c in buig)})")
    ges = mod("gesloten")
    check(bool(delen) and all(ges.is_gesloten(o)[0] for o in delen), f"alle {len(delen)} delen gesloten")
    log(f"aantal gewrichten {len(per)} van {len(lijst)}")
    namen_kogels()
    grens_een_kant()
    lange_botten()
    sleutelbeen_aan_nek()
    dunne_armen()
    log(f"KLAAR {len(FOUT)} FOUT")


def namen_kogels():
    """#879 (keuring Daan, moet 2): dezelfde figuur met nek en hoofd. Elk deel heet naar het bot dat erin zit, ook bij
    de kogels van nek en schouders. Op AvatarSample_D heette het hoofd "body", de romp "right upper arm" en de
    bovenarmen andersom. Het deel moet het midden van zijn bot bevatten; de romp heet "body" (figuur "avatar")."""
    rig = mod("betaald.rig")
    _mesh, arm = figuur(nek=True)
    log(f"nek-figuur, gewrichten in de rig: {[x[2] for x in rig.gewrichten(arm)]}")
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = {f"fout {e}"}
    fig = mod("betaald.figuur")
    per = {x["naam"]: x for x in fig.figuur_gewrichten(bpy.context.scene.objects, "avatar")}
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == "avatar" and o.visible_get()
             and o.type == "MESH" and o.get("cj_deel")]
    log(f"nek-figuur: {r}, gewrichten {sorted(per)}, delen {sorted(o.name for o in delen)}")
    B = 90.0
    # (naam van het gewricht, naam van het deel, punt midden in het bot dat in dat deel hoort)
    eisen = [("Neck", "avatar head", (0, 0, B + 90)), ("Left shoulder", "avatar left upper arm", (40, 0, B + 55)),
             ("Right shoulder", "avatar right upper arm", (-40, 0, B + 55)),
             ("Left elbow", "avatar left forearm", (72, 0, B + 55)),
             ("Right elbow", "avatar right forearm", (-72, 0, B + 55))]
    kogels = 0
    for gewricht, deel, punt in eisen:
        if gewricht not in per:
            log(f"nek-figuur: {gewricht} niet geplaatst, naam niet te toetsen")
            continue
        kogels += gewricht in ("Neck", "Left shoulder", "Right shoulder")
        raak = rig.deel_met(bpy.context, delen, Vector(punt))
        check(raak is not None and raak.name == deel, f"nek-figuur: {deel} bevat zijn bot ({getattr(raak, 'name', None)})")
    raak = rig.deel_met(bpy.context, delen, Vector((0, 0, B + 30)))
    check(raak is not None and raak.name == "avatar body", f"nek-figuur: romp heet 'avatar body' ({getattr(raak, 'name', None)})")
    check(kogels >= (2 if bpy.app.version < (4, 5, 0) else 3), f"nek-figuur: {kogels} kogels bij nek en schouders geplaatst")


def grens_een_kant():
    """28 dec (keuring Pro 1.2.33, M1): Limit Rotation op alleen het linker scheenbot. De rechterknie krijgt dezelfde
    grens gespiegeld en moet ook naar achteren buigen; hij boog opzij toen alleen het rechterbot werd rechtgezet."""
    _mesh, arm = figuur()
    c = arm.pose.bones["shin.L"].constraints.new("LIMIT_ROTATION")
    c.use_limit_x, c.min_x, c.max_x, c.owner_space = True, 0.0, math.radians(120), "LOCAL"
    bpy.context.view_layer.update()
    try:
        bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        log(f"grens links: fout {e}")
    gezien = 0
    for k in ("Left", "Right"):
        d = next((o for o in bpy.context.scene.objects if o.get("cj_naam") == f"{k} knee" and "cj_buigkant" in o
                  and o.visible_get()), None)
        if d is not None:
            gezien += 1
            buig = Vector(d["cj_buigkant"]).normalized()
            check(buig.y < -0.9, f"grens links: {k} knee buigt naar achteren ({tuple(round(x, 3) for x in buig)})")
    check(gezien == 2 or bpy.app.version < (4, 5, 0), f"grens links: beide knieën geplaatst ({gezien})")



def lange_botten():
    """1 jan (keuring Pro 1.2.37, Meebit): botten van 100 mm recht omhoog. Het midden van het scheenbot ligt dan in de
    romp, en de romp heette "right thigh". Ook draagt elk deel alleen de scharnieren die er echt aan zitten: de
    linkerknie stond op het rechterscheenbeen, zodat de linkerheup zijn eigen knie niet zag."""
    figuur(lang=100.0)
    rig, afstand = mod("betaald.rig"), mod("betaald.afstand")
    try:
        bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        log(f"lange botten: fout {e}")
    delen = {o.name: o for o in bpy.context.scene.objects if o.get("cj_figuur") == "avatar" and o.visible_get()
             and o.type == "MESH" and o.get("cj_deel")}
    lijsten = {n: [tuple(round(c) for c in p) for p, _r, _k in afstand.scharnieren(o)] for n, o in delen.items()}
    log(f"lange botten: {lijsten}")
    heupen = [k for k in ("left", "right") if f"avatar {k} thigh" in delen]
    check(len(heupen) == 2 or bpy.app.version < (4, 5, 0), f"lange botten: twee dijen los ({heupen})")
    teken = {"left": 1, "right": -1}
    for k in heupen:
        for lid, z in (("thigh", 62.0), ("shin", 20.0)):
            raak = rig.deel_met(bpy.context, list(delen.values()), Vector((teken[k] * 10, 0, z)))
            check(raak is not None and raak.name == f"avatar {k} {lid}",
                  f"lange botten: midden van {k} {lid} zit in dat deel ({getattr(raak, 'name', None)})")
    raak = rig.deel_met(bpy.context, list(delen.values()), Vector((0, 0, 120)))
    check(raak is not None and raak.name == "avatar body", f"lange botten: romp heet body ({getattr(raak, 'name', None)})")
    for k in heupen:
        for lid in ("thigh", "shin"):
            lijst = lijsten.get(f"avatar {k} {lid}", [])
            check((teken[k] * 10, 0, 45) in lijst and all(p[0] * teken[k] > 0 and p[2] < 90 for p in lijst),
                  f"lange botten: {k} {lid} draagt zijn eigen knie en niets van een ander lid ({lijst})")



def door_romp(arm):
    """1.2.38: een schouder- of neksnede waarbij wervels in beide delen vallen is fout, een gewone snede niet."""
    def blok(lo, hi):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1)
        for v in bm.verts:
            v.co = [lo[i] if v.co[i] < 0 else hi[i] for i in range(3)]
        me = bpy.data.meshes.new("blok")
        bm.to_mesh(me)
        bm.free()
        ob = bpy.data.objects.new("blok", me)
        bpy.context.scene.collection.objects.link(ob)
        return ob
    rig, B = mod("betaald.rig"), 90.0  # wervel op B + 40, nek op B + 64
    gevallen = (("Left shoulder", (-99, -30, 0), (99, 30, B + 50), (-99, -30, B + 51), (99, 30, 250), True),
                ("Left shoulder", (-99, -30, 0), (28, 30, 250), (29, -30, 0), (99, 30, 250), False),
                ("Neck", (-99, -30, 0), (99, 30, B + 50), (-99, -30, B + 51), (99, 30, 250), True),
                ("Neck", (-99, -30, 0), (99, 30, B + 70), (-99, -30, B + 71), (99, 30, 250), False))
    for naam, a0, a1, b0, b1, fout in gevallen:
        delen = [blok(a0, a1), blok(b0, b1)]
        bpy.context.view_layer.update()
        uit = rig._door_romp(bpy.context, arm, naam, delen)
        check(uit == fout, f"door de romp: {naam} {'geweigerd' if fout else 'goed gekeurd'} ({uit})")
        for o in delen:
            bpy.data.objects.remove(o)


def sleutelbeen_aan_nek():
    """1 jan (derde proef, Microsoft Rocketbox): in een skelet uit 3ds Max hangen de sleutelbeenderen aan de nek. De nek
    volgde het sleutelbeen in plaats van het hoofd en de snede liep schuin door de borst; een schouder zat aan het hoofd."""
    _mesh, arm = figuur(nek=True, biped=True)
    door_romp(arm)
    for i, b in enumerate(list(arm.data.bones)):  # keuring 1.2.38: dezelfde rig zoals Sketchfab hem geeft
        k = {"L": "L_", "R": "R_"}.get(b.name[-1], "")
        b.name = f"Bip001_{k}{b.name.split('.')[0].replace('_', '').replace('shin', 'calf')}_{i:03d}"
    d = mod("betaald.rig").naar_kind(arm, next(b for b in arm.pose.bones if "neck" in b.name))
    check(d is not None and d.z > 0.99, f"sleutelbeen aan nek, Sketchfab-namen: nek wijst naar het hoofd ({d and tuple(round(c, 2) for c in d)})")
    _mesh, arm = figuur(nek=True, biped=True)
    rig, top = mod("betaald.rig"), 90.0 + 65.0  # bovenkant van de romp
    d = rig.naar_kind(arm, arm.pose.bones["neck"])
    check(d is not None and d.z > 0.99, f"sleutelbeen aan nek: nek wijst naar het hoofd ({d and tuple(round(c, 2) for c in d)})")
    try:
        bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        log(f"sleutelbeen aan nek: fout {e}")
    delen = {o.name: o for o in bpy.context.scene.objects if o.get("cj_figuur") == "avatar" and o.visible_get()
             and o.type == "MESH" and o.get("cj_deel")}
    hoofd = delen.get("avatar head")
    if hoofd is None:
        check(bpy.app.version < (4, 5, 0), f"sleutelbeen aan nek: hoofd los ({sorted(delen)})")
        return
    laag = min((hoofd.matrix_world @ v.co).z for v in hoofd.data.vertices)
    check(laag > top - 12.0, f"sleutelbeen aan nek: niets van de borst aan het hoofd (laagste punt {laag:.1f}, romp tot {top:.0f})")



def dunne_armen():
    """1.2.39 (Mint van 100Avatars, armen van 7 mm): past er geen schouderkogel, dan een scharnier met de as midden in de
    arm. In T-houding buigt hij omlaag, zodat de armen langs het lijf kunnen."""
    _mesh, arm = figuur(nek=True, arm_r=3.6)
    rig = mod("betaald.rig")
    try:
        bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        log(f"dunne armen: fout {e}")
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == "avatar" and o.visible_get()
             and o.type == "MESH" and o.get("cj_deel")]
    for k, s in (("Left", 1), ("Right", -1)):
        raak = rig.deel_met(bpy.context, delen, Vector((s * 45, 0, 145)))
        ok = raak is not None and raak.name == f"avatar {k.lower()} upper arm"
        check(ok or bpy.app.version < (4, 5, 0), f"dunne armen: {k} upper arm los ({getattr(raak, 'name', None)})")
        d = next((o for o in bpy.context.scene.objects if o.get("cj_naam") == f"{k} shoulder" and "cj_buigkant" in o), None)
        if d is None:
            check(bpy.app.version < (4, 5, 0), f"dunne armen: {k} shoulder is een scharnier")
            continue
        buig = Vector(d["cj_buigkant"]).normalized()
        check(buig.z < -0.9, f"dunne armen: {k} shoulder buigt omlaag ({tuple(round(c, 2) for c in buig)})")
        check(d["cj_bereik_graden"] >= 80, f"dunne armen: {k} shoulder buigt ver genoeg ({d['cj_bereik_graden']:.0f} graden)")


main()
