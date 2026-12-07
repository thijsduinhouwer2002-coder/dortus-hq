"""Beeldjes-modus (opschaalplan 7 dec): een figuur in pose wordt één dicht beeldje met ronde voet en magneetgat.

Waarom: hangt niet af van het bewijs dat gewrichten klikken, en het past bij kopers die hun avatar als beeldje willen
(Pose to Print laat die vraag zien). Werkwijze: alles op de rig (haar, kleren) in de pose zoals je hem ziet, via
dezelfde dichte kopie als Make watertight; dan een ronde voet onder de laagste voet, 1 mm erin gezonken, en van
onderen een gat voor een schijfmagneet. Het origineel blijft staan (verborgen)."""
import os

import bmesh
import bpy
import numpy as np
from mathutils import Matrix

from .. import gesloten
from ..eigenschappen import eenheid_per_mm
from ..exporteer import exportmap

ZINK_MM = 1.0  # zo ver zakken de voeten in de voet, zodat ze er vast aan zitten
MARGE_MM = 4.0  # voet zoveel breder dan de voetafdruk
MIN_STRAAL_MM = 10.0
# Eigen beeld 7 dec: een avatar van 233 mm op één voet kreeg een voet van 36 mm. Staat wel (zwaartepunt erboven), maar
# oogt wiebelig en één tik gooit hem om. Voet minstens 24% van de hoogte breed (GOK, geen printproef).
MIN_STRAAL_HOOGTE = 0.12
CONTACT_MM = 3.0  # punten tot zo hoog boven de laagste raken de grond
DAK_MM = 1.0  # minstens zoveel voet boven het magneetgat


def _punten(me):
    co = np.empty(len(me.vertices) * 3, dtype=np.float64)
    me.vertices.foreach_get("co", co)
    return co.reshape(-1, 3)


def voet_maat(co, u, extra_mm=0.0):
    """(midden_xy, straal, zwaartepunt_xy) van de voet voor punten co (wereld, Blender-eenheden).

    Wat de grond raakt: punten tot CONTACT_MM boven de laagste (een opgetild been telt niet mee). Het midden ligt
    tussen dat contact en het zwaartepunt (gemiddelde van de punten, na remesh gelijkmatig over de huid), en de voet
    is zo groot dat beide er met MARGE_MM ruim op vallen: anders valt het beeldje om of steekt de voet scheef uit
    (eigen beeld 7 dec: met de onderste 10% van de hoogte telde de opgetilde voet mee en stond het standbeen op de
    rand van een voet van 68 mm)."""
    zmin = co[:, 2].min()
    laag = co[co[:, 2] <= zmin + CONTACT_MM * u][:, :2]
    zwaar = co[:, :2].mean(axis=0)
    contact = (laag.max(axis=0) + laag.min(axis=0)) / 2
    midden = (contact + zwaar) / 2
    straal = max(float(np.linalg.norm(laag - midden, axis=1).max()), float(np.linalg.norm(zwaar - midden)))
    hoogte = co[:, 2].max() - zmin
    straal = max(straal + (MARGE_MM + extra_mm) * u, MIN_STRAAL_MM * u, MIN_STRAAL_HOOGTE * hoogte)
    return midden, straal, zwaar


def _cilinder(naam, midden, straal, z0, z1, segmenten=96):
    me = bpy.data.meshes.new(naam)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segmenten, radius1=straal, radius2=straal,
                          depth=z1 - z0, matrix=Matrix.Translation((midden[0], midden[1], (z0 + z1) / 2)))
    bm.to_mesh(me)
    bm.free()
    return bpy.data.objects.new(naam, me)


def maak(context, bron, voet_mm=5.0, magneet_mm=6.0, magneet_diep_mm=3.0, speling_mm=0.2):
    """Nieuw object: dicht beeldje van bron (met alles op dezelfde rig). (object, melding); object None bij fout."""
    u = eenheid_per_mm(context.scene)
    inst = context.scene.click_joints
    mee, buiten = gesloten.figuur_delen(context, bron)
    kopie, fout = gesloten.dichte_kopie(context, mee, inst.voxel_mm * u, bron.name + "_figurine")
    if kopie is None:
        return None, "Make figurine failed: " + gesloten.fout_tekst(fout), mee, buiten
    me = kopie.data
    me.transform(kopie.matrix_world)  # alles in wereldcoördinaten, de voet ligt dan echt onderaan
    kopie.matrix_world = Matrix.Identity(4)
    co = _punten(me)
    zmin = float(co[:, 2].min())
    midden, straal, _ = voet_maat(co, u)
    gat_r = (magneet_mm / 2 + speling_mm) * u
    gat_diep = (magneet_diep_mm + speling_mm) * u
    voet_h = max(voet_mm * u, gat_diep + DAK_MM * u) if magneet_mm > 0 else voet_mm * u
    boven = zmin + ZINK_MM * u
    onder = boven - voet_h
    voet = _cilinder("cj_voet_tmp", midden, straal, onder, boven)
    context.scene.collection.objects.link(voet)
    tijdelijk = [voet]
    from ..gewricht import solver_naam
    mod = kopie.modifiers.new("cj_voet", "BOOLEAN")
    mod.operation, mod.object, mod.solver = "UNION", voet, solver_naam()
    if magneet_mm > 0:
        gat = _cilinder("cj_gat_tmp", midden, gat_r, onder - 0.5 * u, onder + gat_diep, 48)
        context.scene.collection.objects.link(gat)
        tijdelijk.append(gat)
        mod = kopie.modifiers.new("cj_magneet", "BOOLEAN")
        mod.operation, mod.object, mod.solver = "DIFFERENCE", gat, solver_naam()
    for o in tijdelijk:
        o.hide_set(True)
    dg = context.evaluated_depsgraph_get()
    nieuw = bpy.data.meshes.new_from_object(kopie.evaluated_get(dg))
    kopie.modifiers.clear()
    oud = kopie.data
    kopie.data = nieuw
    nieuw.name = oud.name
    bpy.data.meshes.remove(oud)
    for o in tijdelijk:
        m = o.data
        bpy.data.objects.remove(o)
        bpy.data.meshes.remove(m)
    ok, slecht = gesloten.is_gesloten(nieuw)
    if not ok:
        bpy.data.objects.remove(kopie)
        return None, (f"Make figurine failed: the base did not join into one closed mesh ({slecht} bad edges). "
                      "Your model was not changed. Try a larger voxel size."), mee, buiten
    kopie["cj_beeldje"] = True
    kopie["cj_bron"] = bron.name
    if len(mee) > 1:
        kopie["cj_delen"] = [o.name for o in mee]
    kopie["cj_voet_mm"] = round(2 * straal / u, 1)
    kopie["cj_magneet_mm"] = magneet_mm
    maat = gesloten.maten(nieuw) / u
    kopie["cj_maat_mm"] = [round(float(x), 1) for x in maat]
    return kopie, "", mee, buiten


def exporteer(context, ob):
    """Schrijft het beeldje als binaire STL in mm naar de exportmap. Pad, of None zonder STL-export."""
    if "stl_export" not in dir(bpy.ops.wm):
        return None
    map_ = exportmap(context.scene)
    os.makedirs(map_, exist_ok=True)
    for o in context.view_layer.objects:
        if o is not None:
            o.select_set(False)
    ob.select_set(True)
    context.view_layer.objects.active = ob
    pad = os.path.join(map_, bpy.path.clean_name(ob.name) + ".stl")
    bpy.ops.wm.stl_export(filepath=pad, export_selected_objects=True, global_scale=1.0 / eenheid_per_mm(context.scene),
                          use_scene_unit=False, ascii_format=False, apply_modifiers=True)
    ob["cj_stl"] = pad
    return pad


class CLICK_JOINTS_OT_maak_beeldje(bpy.types.Operator):
    bl_idname = "click_joints.maak_beeldje"
    bl_label = "Make figurine"
    bl_description = ("Turn the posed figure (with hair and clothes on the same rig) into one watertight statue "
                      "with a round base and a hole for a disc magnet, and save it as an STL. The original is kept, "
                      "hidden")
    bl_options = {"REGISTER", "UNDO"}

    voet_mm: bpy.props.FloatProperty(name="Base height (mm)", default=5.0, min=1.0, max=50.0)
    magneet_mm: bpy.props.FloatProperty(
        name="Magnet diameter (mm)", default=6.0, min=0.0, max=40.0,
        description="Diameter of the disc magnet. 0: no magnet hole")
    magneet_diep_mm: bpy.props.FloatProperty(name="Magnet height (mm)", default=3.0, min=0.5, max=20.0)
    speling_mm: bpy.props.FloatProperty(
        name="Clearance (mm)", default=0.2, min=0.0, max=1.0,
        description="Extra room around the magnet so it presses in")
    opslaan: bpy.props.BoolProperty(name="Save STL", default=True)

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        return ob is not None and ob.type == "MESH" and not ob.get("cj_beeldje")

    def execute(self, context):
        bron = context.active_object
        ob, melding, mee, buiten = maak(context, bron, self.voet_mm, self.magneet_mm, self.magneet_diep_mm,
                                        self.speling_mm)
        if ob is None:
            self.report({"ERROR"}, melding)
            return {"CANCELLED"}
        for o in mee:
            o.hide_set(True)
        context.view_layer.update()
        pad = exporteer(context, ob) if self.opslaan else None
        b, d, h = ob["cj_maat_mm"]
        samen = gesloten.delen_tekst(mee, buiten)
        tekst = (f"Figurine {ob.name}: {b:.0f} x {d:.0f} x {h:.0f} mm, base {ob['cj_voet_mm']:.0f} mm"
                 + (f", magnet hole {self.magneet_mm:g} x {self.magneet_diep_mm:g} mm" if self.magneet_mm > 0 else "")
                 + (f", from {samen}" if samen else "") + (f". Saved {pad}" if pad else ""))
        self.report({"INFO"}, tekst)
        return {"FINISHED"}


def teken_knop(layout, context):
    """Bovenaan het hoofdpaneel, onder Figure from rig: één knop, ook zonder rig (een gesculpt beeldje in pose)."""
    ob = context.active_object
    if ob is None or ob.type != "MESH" or ob.get("cj_deel"):
        return
    vak = layout.box()
    vak.label(text="Or keep this pose as one statue:", icon="OUTLINER_OB_ARMATURE")
    vak.operator(CLICK_JOINTS_OT_maak_beeldje.bl_idname, icon="MESH_CYLINDER")


KLASSEN = (CLICK_JOINTS_OT_maak_beeldje,)
