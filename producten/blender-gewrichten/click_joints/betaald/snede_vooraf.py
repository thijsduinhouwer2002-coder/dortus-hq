"""Proef (voorstel, 23 dec): "Preview cuts" laat vóór het snijden zien waar Figure from rig gaat snijden.

Per gewricht komt er een schijf (het snijvlak, zo groot als de doorsnede), bij een kogel met de kogel erin, als gewoon
object. Groen: schuine snede op het gewricht. Geel: de lagere, rechte snede van voorheen. Rood: hier past op papier geen
kogel. Blauw: nek, ellebogen en knieën, die blijven zoals ze waren. De schijven van heup en schouder zijn ook het stuur:
verschuif of draai er een met G en R, en Figure from rig probeert die plek als eerste. Gewone objecten en geen getekende
overlay, zodat je ze kunt pakken en ze in elke Blender-versie werken."""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector

from .. import maat as maatmod
from .. import passing

VERZAMELING = "Click Joints preview"
KLEUREN = {"schuin": (0.0, 0.84, 0.59, 0.55), "recht": (1.0, 0.8, 0.1, 0.55), "niets": (1.0, 0.25, 0.25, 0.55),
           "overig": (0.35, 0.6, 1.0, 0.55)}
TEKST = {"schuin": "on the joint", "recht": "lower on the limb", "niets": "no room", "overig": "other joint"}
VERSCHOVEN_MM, VERSCHOVEN_GRADEN = 0.05, 0.5


def schijven(scene, fig):
    """{naam van het gewricht: object} van de voorbeeldschijven van deze figuur."""
    return {o["cj_vooraf_naam"]: o for o in scene.objects if o.get("cj_vooraf") == fig}


def ruim(fig=None):
    """Haal de schijven van een figuur weg (None: allemaal). Alleen onze eigen objecten."""
    for o in [o for o in bpy.data.objects if "cj_vooraf" in o and (fig is None or o["cj_vooraf"] == fig)]:
        me = o.data
        bpy.data.objects.remove(o, do_unlink=True)
        if me is not None and me.users == 0:
            bpy.data.meshes.remove(me)
    c = bpy.data.collections.get(VERZAMELING)
    if c is not None and not c.objects:
        bpy.data.collections.remove(c)


def verschoven(ob, u):
    """Heeft de gebruiker deze schijf verplaatst of gedraaid?"""
    oud = Matrix([ob["cj_vooraf_stand"][i:i + 4] for i in range(0, 16, 4)])
    nu = ob.matrix_world
    draai = oud.col[2].to_3d().angle(nu.col[2].to_3d(), 0.0)
    return ((oud.translation - nu.translation).length > VERSCHOVEN_MM * u
            or math.degrees(draai) > VERSCHOVEN_GRADEN)


def eigen_plek(scene, fig, naam, u):
    """Matrix (oorsprong op het kogelmidden, Z langs het lid) van een schijf die de gebruiker verzette, of None."""
    ob = schijven(scene, fig).get(naam)
    if ob is None or not verschoven(ob, u):
        return None
    return Matrix.LocRotScale(ob.matrix_world.to_translation(), ob.matrix_world.to_quaternion(), None)


def _omtrek(bvh, m, n=64):
    """Punten van de doorsnede in het vlak van m (lokaal), 4% ruimer zodat de rand buiten het figuur uitsteekt."""
    rot, o = m.to_3x3().normalized(), m.to_translation()
    uit = []
    for i in range(n):
        h = 2 * math.pi * i / n
        d = Vector((math.cos(h), math.sin(h), 0.0))
        hit = passing.straal(bvh, o, (rot @ d).normalized())
        uit.append(d * hit[3] * 1.04 if hit[0] is not None else None)
    bekend = [p.length for p in uit if p is not None]
    if not bekend:
        return None
    vast = sorted(bekend)[len(bekend) // 2]
    return [p if p is not None else Vector((math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n), 0)) * vast
            for i, p in enumerate(uit)]


def _materiaal(status):
    naam = f"Click Joints preview {status}"
    mat = bpy.data.materials.get(naam) or bpy.data.materials.new(naam)
    mat.diffuse_color = KLEUREN[status]
    return mat


def teken(context, fig, naam, bvh, m, straal, status):
    """Eén schijf met kogel. m: oorsprong op het kogelmidden, Z langs het lid."""
    omtrek = _omtrek(bvh, m)
    if omtrek is None:
        return None
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(p) for p in omtrek])
    if straal > 0:
        bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=straal)
    me = bpy.data.meshes.new(f"Cut {naam}")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(_materiaal(status))
    ob = bpy.data.objects.new(f"Cut {naam}", me)
    c = bpy.data.collections.get(VERZAMELING)
    if c is None:
        c = bpy.data.collections.new(VERZAMELING)
        context.scene.collection.children.link(c)
    c.objects.link(ob)
    ob.matrix_world = m
    ob.color = KLEUREN[status]
    ob.show_in_front = ob.show_wire = True
    ob.hide_render = True
    ob["cj_vooraf"], ob["cj_vooraf_naam"], ob["cj_vooraf_status"] = fig, naam, status
    ob["cj_vooraf_stand"] = [x for rij in m for x in rij]
    return ob


def bereken(context, arm, doel, lijst):
    """[(naam, matrix op het kogelmidden, kogelstraal, status)]: dezelfde keuze als Figure from rig, zonder te snijden."""
    from . import figuur, kogel_schuin, rig
    from .. import vormen
    from ..eigenschappen import eenheid_per_mm
    u = eenheid_per_mm(context.scene)
    inst = context.scene.click_joints
    bvh = rig.bvh_van(doel, context.evaluated_depsgraph_get())
    koppen = rig.gewricht_koppen(arm, lijst)
    uit, eerst = [], {}
    for botnaam, sleutel, naam in lijst:
        pb = arm.pose.bones.get(botnaam)
        kogel = figuur.PER_SLEUTEL[sleutel][2] != "HINGE"
        m = rig.cursor_matrix(arm, pb, 1, omgekeerd=kogel)
        lengte = ((arm.matrix_world @ pb.tail) - (arm.matrix_world @ pb.head)).length
        if not kogel:
            plek = (rig.scharnier_plekken(context, doel, m, lengte) or [(m, 0.0)])[0][0]
            uit.append((naam, plek, 0.0, "overig"))
            continue
        gewoon = rig.kogel_schuif(context, doel, m, lengte)[0][0]
        ander = rig.ander_kant(naam)
        if sleutel in ("HIP", "SHOULDER") and ander in koppen:
            tussen = (koppen[naam] + koppen[ander]) / 2
            schuin = kogel_schuin.plekken(context, doel, m, (koppen[naam] - tussen).normalized(), lengte, gewoon, tussen,
                                          eerst.get(sleutel), bvh)
            if schuin:
                f, _mm, g = schuin[0]
                eerst[sleutel] = (g["graden"], g["ruimte"], g["kogel_mm"])
                uit.append((naam, kogel_schuin.op_punt(f, g["midden"]), g["kogel_mm"] / 2 * u, "schuin"))
                continue
        f = vormen.frame_voor(gewoon.to_translation(), gewoon.col[2].to_3d().normalized())
        breedte = passing.smalste_breedte(bvh, f)
        if breedte is None:
            uit.append((naam, gewoon, 0.0, "niets"))
            continue
        mm = maatmod.kies_auto(inst, u, bvh, f, breedte / u)[0] if inst.kogel_auto else inst.kogel_mm
        ma, kleur, _w, _t = maatmod.beste_maat(inst, u, bvh, f, mm)
        plek = kogel_schuin.op_punt(gewoon, f @ Vector((0, 0, ma["midden_z"])))
        uit.append((naam, plek, ma["r"], "niets" if kleur == "rood" else "overig" if sleutel == "NECK" else "recht"))
    return uit


class CLICK_JOINTS_OT_snede_vooraf(bpy.types.Operator):
    bl_idname = "click_joints.snede_vooraf"
    bl_label = "Preview cuts"
    bl_description = ("Show where Figure from rig will cut, without changing your model. Green: on the joint. Yellow: "
                      "lower on the limb. Red: no room. Blue: the other joints. Move or rotate a hip or shoulder "
                      "disc to choose your own spot")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        return ob is not None and ob.type == "MESH" and "cj_vooraf" not in ob and context.mode == "OBJECT"

    def execute(self, context):
        from . import figuur, rig
        from .. import maat
        from ..eigenschappen import eenheid_per_mm
        from ..gesloten import dichte_kopie, figuur_delen, fout_tekst
        mesh = context.active_object
        arm = rig.zoek_armature(mesh)
        lijst = rig.gewrichten(arm, False) if arm is not None else []
        if not lijst:
            self.report({"WARNING"}, "No rig with known bone names found on this mesh.")
            return {"CANCELLED"}
        context.view_layer.update()
        fig = figuur.figuur_naam(mesh)
        ruim(fig)
        mee, _buiten = figuur_delen(context, mesh)
        doel = mesh
        if len(mee) > 1:  # net als Figure from rig: haar, kleding en lijf samen, hier alleen tijdelijk
            doel, fout = dichte_kopie(context, mee, context.scene.click_joints.voxel_mm * eenheid_per_mm(context.scene),
                                      mesh.name + "_preview")
            if doel is None:
                self.report({"ERROR"}, "Could not preview: " + fout_tekst(fout))
                return {"CANCELLED"}
        oud, maat.NEK_EERST[0] = maat.NEK_EERST[0], True
        try:
            uitslag = bereken(context, arm, doel, lijst)
            bvh = rig.bvh_van(doel, context.evaluated_depsgraph_get())
        finally:
            maat.NEK_EERST[0] = oud
            if doel is not mesh:
                me = doel.data
                bpy.data.objects.remove(doel, do_unlink=True)
                bpy.data.meshes.remove(me)
        for naam, m, r, status in uitslag:
            teken(context, fig, naam, bvh, m, r, status)
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(o is mesh)
        context.view_layer.objects.active = mesh
        tel = {s: sum(1 for x in uitslag if x[3] == s) for s in KLEUREN}
        self.report({"INFO"}, f"{len(uitslag)} cuts previewed: " + ", ".join(
            f"{n} {TEKST[s]}" for s, n in tel.items() if n) + ". Nothing was cut.")
        return {"FINISHED"}


class CLICK_JOINTS_OT_snede_vooraf_weg(bpy.types.Operator):
    bl_idname = "click_joints.snede_vooraf_weg"
    bl_label = "Clear preview"
    bl_description = "Remove the preview discs; your model stays as it is"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        ruim()
        return {"FINISHED"}


KLASSEN = (CLICK_JOINTS_OT_snede_vooraf, CLICK_JOINTS_OT_snede_vooraf_weg)
