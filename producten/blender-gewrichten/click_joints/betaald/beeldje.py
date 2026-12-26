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
# Lotte #1112 moet 1 (7 dec): met de voxel van Make watertight (0,5 mm) rafelde de pony en smolten de ogen van een
# VRoid-avatar van 23 cm. Een beeldje wordt niet gesneden, dus het mag fijner: hooguit 0,25 mm, en tot 1000 voxels op
# de langste zijde (233 mm: 0,25 mm). Plaatjes (haar, wimpers, ogen) krijgen eerst SCHIL_MM dikte naar binnen.
BEELD_VOXEL_MM = 0.25
BEELD_MAX_VOXELS = 1000
SCHIL_MM = 0.6
# Eigen beeld 7 dec: met de fijne voxel zijn de randen van haarslierten pluizig (trapjes van één voxel). Een paar
# keer licht gladmaken (elk punt half naar het gemiddelde van zijn buren) haalt dat weg zonder de vorm te verliezen.
GLAD_KEER = 2
# Met 0,25 mm kreeg een avatar van 23 cm 1,4 miljoen driehoeken, een STL van 70 MB (GEZIEN 7 dec). Vlakke stukken
# hebben die niet nodig: Decimate (collapse) naar dit deel van de vlakken.
MINDER = 0.35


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


def schil_erbij(context, bm, me, dikte):
    """Voegt aan bm een dichte schil van mesh me toe: elk vlak dikte naar binnen (tegen de normaal in).

    Waarom (Lotte #1112 moet 1): VRoid-haar, wimpers en ogen zijn losse plaatjes zonder dikte. Gaten dichten maakt
    er een dubbel plaatje van, en dat valt bij de voxel remesh weg of rafelt: gaten in de pony, gesmolten ogen. Met
    deze schil heeft elk plaatje minstens deze dikte. Bij een dicht lichaam ligt de schil binnen de huid, dus het
    beeldje wordt er niet dikker van. De Solidify-modifier met gewone dikte: bmesh.ops.solidify (even thickness)
    maakte op losse punten van VRoid pieken van tientallen mm (eigen proef 7 dec: 306 in plaats van 233 mm hoog)."""
    tmp = me.copy()
    ob = bpy.data.objects.new("cj_schil_tmp", tmp)
    context.scene.collection.objects.link(ob)
    mod = ob.modifiers.new("cj_schil", "SOLIDIFY")
    mod.thickness, mod.offset, mod.use_even_offset, mod.use_rim = dikte, -1.0, False, True
    dg = context.evaluated_depsgraph_get()
    uit = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    bpy.data.meshes.remove(tmp)
    bm.from_mesh(uit)
    bpy.data.meshes.remove(uit)


def dichte_beeld_kopie(context, delen, voxel, naam, schil):
    """Zoals gesloten.dichte_kopie (die blijft zoals gekeurd, hij zit ook in de gratis versie), maar voor een beeldje:
    elk deel met schil (schil_erbij), fijner raster (tot BEELD_MAX_VOXELS) en geen vlakkengrens (er wordt niet
    gesneden). (object, fout) zoals dichte_kopie.

    24 dec: alles in wereldmaten (naar = Identity). In de eigen maat van het object waren voxel en schil bij een
    niet vastgezette schaal net zoveel keer te groot of te klein: bij schaal 0,002
    raakte de voet het figuur niet en ruimde opruimen hem zonder melding op (e2e/toetsen_beeldje_schaal.py)."""
    from ..uit_elkaar import echte_matrix
    bron = delen[0]
    naar = Matrix.Identity(4)
    basis = gesloten.samen_mesh(context, delen, naar)  # zoals je ze ziet, gaten gedicht
    bm = bmesh.new()
    bm.from_mesh(basis)
    dg = context.evaluated_depsgraph_get()
    for o in delen:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        me.transform(echte_matrix(o))
        if echte_matrix(o).determinant() < 0:  # gespiegeld deel: anders gaat de schil naar buiten
            me.flip_normals()
        gesloten.zet_naar_buiten(me)
        schil_erbij(context, bm, me, schil)
        bpy.data.meshes.remove(me)
    bm.to_mesh(basis)
    bm.free()
    co = _punten(basis)
    if len(co):
        voxel = max(voxel, float((co.max(axis=0) - co.min(axis=0)).max()) / BEELD_MAX_VOXELS)
    me = gesloten._remesh(context, basis, naar, bron.name, voxel)
    voor, na = gesloten.maten(basis), gesloten.maten(me)
    bpy.data.meshes.remove(basis)
    me.name = naam
    ok, fout = gesloten.is_gesloten(me)
    if not ok or (voor is not None and (na is None or np.any(na < voor * gesloten.MIN_MAAT - 2 * voxel))):
        bpy.data.meshes.remove(me)
        return None, (fout if (fout and not ok) else "kleiner")
    kopie = bpy.data.objects.new(naam, me)
    for c in bron.users_collection:
        c.objects.link(kopie)
    kopie.matrix_world = naar
    kopie["cj_voxel"] = voxel
    return kopie, 0


def glad(me, keer):
    """Ter plekke licht gladmaken: keer maal elk punt half naar het midden van zijn buren."""
    if keer <= 0:
        return
    bm = bmesh.new()
    bm.from_mesh(me)
    for _ in range(keer):
        bmesh.ops.smooth_vert(bm, verts=bm.verts[:], factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bm.to_mesh(me)
    bm.free()


def minder(ob, context, deel):
    """Ter plekke minder vlakken (Decimate collapse, vorm blijft). Gaat het dicht-zijn mis, dan vangt de slicer-maat
    in maak() dat."""
    if deel >= 1.0:
        return
    mod = ob.modifiers.new("cj_minder", "DECIMATE")
    mod.decimate_type, mod.ratio, mod.use_collapse_triangulate = "COLLAPSE", deel, True
    dg = context.evaluated_depsgraph_get()
    nieuw = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    ob.modifiers.remove(mod)
    oud = ob.data
    ob.data = nieuw
    nieuw.name = oud.name
    bpy.data.meshes.remove(oud)


def vrije_hoogte(z, doel, voxel):
    """Hoogte vlak bij doel (binnen een halve voxel) zo ver mogelijk van elk punt van het figuur.

    Lotte #1112 moet 2: de voetbovenkant lag op dezelfde hoogte als een rij punten van de remesh (de platte zool),
    en dan raakt de voet de zool langs randen: nul-dikke flapjes. Ook met een halve voxel verschoven gebeurde dat
    nog (eigen proef 7 dec, 5 randen), want de laagste punt ligt niet op het raster. Dus: kijk naar de punten zelf."""
    dichtbij = z[np.abs(z - doel) < voxel]
    if not len(dichtbij):
        return doel
    kandidaten = doel + np.linspace(-0.5, 0.5, 41) * voxel
    afstand = np.abs(dichtbij[None, :] - kandidaten[:, None]).min(axis=1)
    return float(kandidaten[int(afstand.argmax())])


def opruimen(me, u):
    """Ter plekke: punten op dezelfde plek samen, platte vlakjes weg, en alleen het grootste stuk blijft.

    Lotte #1112 moet 2: na de voet-boolean zaten er 6 nul-dikke flapjes op de voet. Blender zag 0 foute randen, maar
    een slicer voegt punten op dezelfde plek samen en dan hebben die randen 4 vlakken. Losse snippers (een haarpunt
    die los kwam, een holte binnenin) horen niet bij het beeldje: weg."""
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4 * u)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges[:], dist=1e-4 * u)
    # Zelf in driehoeken, met Beauty: de voetbovenkant is na de boolean één groot veelhoek rond de zolen, en het
    # snelle knippen (ear clip, zoals de STL-export doet) gaf daar 7 randen met 4 vlakken (eigen proef 7 dec).
    bmesh.ops.triangulate(bm, faces=bm.faces[:], quad_method="BEAUTY", ngon_method="BEAUTY")
    bm.faces.ensure_lookup_table()
    gezien, stukken = set(), []
    for f in bm.faces:
        if f.index in gezien:
            continue
        stapel, stuk = [f], []
        gezien.add(f.index)
        while stapel:
            x = stapel.pop()
            stuk.append(x)
            for e in x.edges:
                for g in e.link_faces:
                    if g.index not in gezien:
                        gezien.add(g.index)
                        stapel.append(g)
        stukken.append(stuk)
    if len(stukken) > 1:
        stukken.sort(key=len, reverse=True)
        weg = [f for stuk in stukken[1:] for f in stuk]
        bmesh.ops.delete(bm, geom=weg, context="FACES")
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    bm.to_mesh(me)
    bm.free()
    return len(stukken)


def slicer_maat(me):
    """(foute randen, delen, genus) zoals een slicer de STL leest: punten op dezelfde plek (float32) zijn één punt.

    Genus = aantal doorgaande gaten. Een beeldje met armen langs het lijf heeft er een paar; een gerafelde pony
    tientallen (Lotte #1112 moet 3: eerste versie 32)."""
    co = np.empty(len(me.vertices) * 3, dtype=np.float32)
    me.vertices.foreach_get("co", co)
    uniek, terug = np.unique(co.reshape(-1, 3), axis=0, return_inverse=True)
    terug = terug.reshape(-1)
    me.calc_loop_triangles()
    tri = np.empty(len(me.loop_triangles) * 3, dtype=np.int64)
    me.loop_triangles.foreach_get("vertices", tri)
    f = terug[tri].reshape(-1, 3)
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
    e = np.sort(np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1)
    ue, n = np.unique(e, axis=0, return_counts=True)
    slecht = int(np.sum(n != 2))
    ouder = np.arange(len(uniek))
    veranderd = True
    while veranderd:  # labels langs de randen doorgeven tot ze stil staan (een lus per rand in Python is te traag)
        m = np.minimum(ouder[ue[:, 0]], ouder[ue[:, 1]])
        nieuw = ouder.copy()
        np.minimum.at(nieuw, ue[:, 0], m)
        np.minimum.at(nieuw, ue[:, 1], m)
        nieuw = nieuw[nieuw]
        veranderd = not np.array_equal(nieuw, ouder)
        ouder = nieuw
    gebruikt = np.unique(f)
    delen = len(np.unique(ouder[gebruikt]))
    euler = len(gebruikt) - len(ue) + len(f)
    genus = (2 * delen - euler) // 2
    return slecht, delen, int(genus)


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
    voxel = min(inst.voxel_mm, BEELD_VOXEL_MM) * u
    kopie, fout = dichte_beeld_kopie(context, mee, voxel, bron.name + "_figurine", SCHIL_MM * u)
    if kopie is None:
        return None, "Make figurine failed: " + gesloten.fout_tekst(fout), mee, buiten
    me = kopie.data  # staat al in wereldcoördinaten, dus de voet ligt echt onderaan
    glad(me, GLAD_KEER)
    minder(kopie, context, MINDER)
    me = kopie.data
    co = _punten(me)
    zmin = float(co[:, 2].min())
    midden, straal, _ = voet_maat(co, u)
    gat_r = (magneet_mm / 2 + speling_mm) * u
    gat_diep = (magneet_diep_mm + speling_mm) * u
    voet_h = max(voet_mm * u, gat_diep + DAK_MM * u) if magneet_mm > 0 else voet_mm * u
    boven = vrije_hoogte(co[:, 2], zmin + ZINK_MM * u, kopie.get("cj_voxel", voxel))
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
    opruimen(nieuw, u)
    if abs(float(_punten(nieuw)[:, 2].min()) - onder) > 0.1 * u:  # opruimen gooide de voet weg als los stuk
        bpy.data.objects.remove(kopie)
        return None, ("Make figurine failed: the base did not touch the figure. Your model was not changed. "
                      "Try a larger voxel size."), mee, buiten
    ok, slecht = gesloten.is_gesloten(nieuw)
    genus = None
    if ok:
        slecht, delen, genus = slicer_maat(nieuw)
        ok = slecht == 0 and delen == 1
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
    kopie["cj_genus"] = genus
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
            o.select_set(False)
        ob.select_set(True)
        context.view_layer.objects.active = ob  # ook zonder STL: het beeldje is daarna gekozen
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
