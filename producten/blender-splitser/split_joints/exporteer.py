"""Operator split_joints.exporteer: every piece and every pin plate as STL or 3MF, in millimeters.
Same way of writing as Click Joints (exporteer.py and drie_mf.py)."""
import json
import os
from contextlib import contextmanager
import tempfile

import bpy
import numpy as np
from mathutils import Matrix

from . import bedden, beoordeel, drie_mf, leesmij, plat, rood
from .eigenschappen import bed, eenheid_per_mm
from .uit_elkaar import echte_plek
from .vertaal import t

STANDAARD = "//click_cuts/"


def exportmap(scene):
    pad = scene.split_joints.exportmap or STANDAARD
    if pad.startswith("//") and not bpy.data.filepath:
        return os.path.join(tempfile.gettempdir(), "click_cuts")
    return bpy.path.abspath(pad)


def niet_opgeslagen(scene, blend=None):
    """True when Export parts would write to the temp folder of the system (kopersreis #387: on Windows a
    hidden folder, and the main panel did not say so)."""
    pad = scene.split_joints.exportmap or STANDAARD
    return pad.startswith("//") and not (bpy.data.filepath if blend is None else blend)


def hint(scene):
    if scene.split_joints.exportmap:
        return None
    return "Saves next to the .blend" if bpy.data.filepath else "Saves to a temporary folder"


def bestandsnaam(ob):
    if ob.get("sj_stuk"):
        return f"piece_{int(ob['sj_stuk']):02d}"
    soort = "dpins" if ob.get("sj_pen_vorm") == "D" else "pins"
    return f"{soort}_{ob['sj_pen_d']:g}mm_x{int(ob['sj_pennen'])}".replace(".", "_")


def onderdelen(context):
    lijst = [o for o in context.view_layer.objects if o is not None and (o.get("sj_stuk") or o.get("sj_pennen"))]
    return sorted(lijst, key=lambda o: (0, o["sj_stuk"]) if o.get("sj_stuk") else (1, o.name))


def snij_punten(ob):
    """(point mm, axis) of every pin hole and number of a piece: they lie in its cut faces (plat.is_snijvlak).
    Free cuts store their normal "n", the straight cuts the axis "as" (0, 1, 2)."""
    uit = []
    for sleutel in ("sj_gaten", "sj_labels"):
        try:
            lijst = json.loads(ob.get(sleutel) or "[]")
        except ValueError:
            continue
        for g in lijst:
            if "n" in g:
                a = [float(x) for x in g["n"]]
            elif g.get("as") in (0, 1, 2):
                a = [1.0 if i == g["as"] else 0.0 for i in range(3)]
            else:
                continue
            uit.append(([float(x) for x in g["p"]], a))
    return uit


def plat_matrix(ob, u, bed_mm):
    """World matrix that lays piece ob flat (plat.kies_stand) with its lowest point on z = 0, x and y of the
    middle kept. None if no flat face fits the bed: then only the height changes (see stand)."""
    deps = bpy.context.evaluated_depsgraph_get()
    oe = ob.evaluated_get(deps)
    me = oe.to_mesh()
    try:
        m = np.array(oe.matrix_world)
        n = len(me.vertices)
        co = np.empty(n * 3)
        me.vertices.foreach_get("co", co)
        co = co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
        k = len(me.polygons)
        nrm, mid, opp = np.empty(k * 3), np.empty(k * 3), np.empty(k)
        me.polygons.foreach_get("normal", nrm)
        me.polygons.foreach_get("center", mid)
        me.polygons.foreach_get("area", opp)
    finally:
        oe.to_mesh_clear()
    inv = np.linalg.inv(m[:3, :3]).T  # normals go with the inverse transpose
    nrm = nrm.reshape(-1, 3) @ inv.T
    nrm /= np.maximum(np.linalg.norm(nrm, axis=1), 1e-12)[:, None]  # unit length again after a scale
    mid = mid.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
    schaal = abs(np.linalg.det(m[:3, :3])) ** (1.0 / 3.0)
    opp = opp * schaal * schaal / (u * u)
    snij = snij_punten(ob)
    r, _a, rang, ob["sj_plat_snijvlak"] = plat.kies_stand(nrm, mid / u, opp, co / u, bed_mm, snij)
    if r is None:
        r = np.eye(3)
    w = co @ r.T
    midden = (co.min(axis=0) + co.max(axis=0)) / 2.0
    t = np.array([midden[0] - (w[:, 0].min() + w[:, 0].max()) / 2.0,
                  midden[1] - (w[:, 1].min() + w[:, 1].max()) / 2.0, -w[:, 2].min()])
    d = Matrix.Identity(4)
    for i in range(3):
        for j in range(3):
            d[i][j] = r[i, j]
        d[i][3] = t[i]
    return d @ ob.matrix_world, rang


@contextmanager
def _terug_verborgen(lijst):
    """Shows what Assemble clip hid from the render while the export writes, and always hides it again."""
    try:
        for o in lijst:
            o.hide_render = False
        yield
    finally:
        for o in lijst:
            try:
                o.hide_render = True
            except ReferenceError:
                pass


def samen_naam(scene):
    """File name of the one 3MF with every part (#729): the model name, else click_cuts."""
    bron = scene.split_joints.bron
    if bron.endswith("_watertight") and len(bron) > len("_watertight"):  # the copy of Make watertight (gesloten.py)
        bron = bron[:-len("_watertight")]
    return (bpy.path.clean_name(bron) if bron else "click_cuts") + "_parts.3mf"


def leg_op_bedden(delen, bed_mm, marge):
    """delen: [(ob, name, points mm, triangles)]. Moves the points of every part onto a bed (bedden.pak): lowest
    point on z = 0, bed 0 from (marge, marge) like the plate of the slicer, every next bed beside it in X.
    Returns (number of beds, the objects that fit no empty bed)."""
    maten, kaders = [], []
    for _ob, _naam, punten, _lijst in delen:
        p = np.asarray(punten, dtype=float).reshape(-1, 3)
        mn, mx = p.min(axis=0), p.max(axis=0)
        kaders.append((mn, mx))
        maten.append((float(mx[0] - mn[0]), float(mx[1] - mn[1])))
    plekken, n, te_groot = bedden.pak(maten, (bed_mm[0], bed_mm[1]))
    stap = bedden.stap_x(bed_mm, marge)
    for i, ((ob, naam, punten, lijst), (mn, mx), (b, x, y, gedraaid)) in enumerate(zip(delen, kaders, plekken)):
        p = np.asarray(punten, dtype=float).reshape(-1, 3) - mn  # corner at the origin, bottom on z = 0
        if gedraaid:  # 90 degrees around Z, then back to the corner
            p = np.column_stack((maten[i][1] - p[:, 1], p[:, 0], p[:, 2]))
        p[:, 0] += marge + b * stap + x
        p[:, 1] += marge + y
        delen[i] = (ob, naam, [tuple(v) for v in p], lijst)
    return n, [delen[i][0] for i in te_groot]


def deel_naam(ob):
    return t("Part {}", int(ob['sj_stuk'])) if ob.get("sj_stuk") else ob.name


def bedden_tekst(delen, n):
    """'8 parts and 2 pin plates on 2 beds', or 'all on one bed' (#729, Daan #750)."""
    stuk = sum(1 for d in delen if d[0].get("sj_stuk"))
    pen = len(delen) - stuk
    tekst = t("{} parts" if stuk != 1 else "{} part", stuk)
    if pen:
        tekst += t(" and {} pin plates" if pen != 1 else " and {} pin plate", pen)
    return tekst + (t(" on {} beds", n) if n != 1 else t(", all on one bed"))


class SPLIT_JOINTS_OT_exporteer(bpy.types.Operator):
    bl_idname = "split_joints.exporteer"
    bl_label = "Export"
    bl_description = "Write every piece and the pins as STL or 3MF files in millimeters"

    def execute(self, context):
        formaat = context.scene.split_joints.formaat
        if formaat == "STL" and "stl_export" not in dir(bpy.ops.wm):
            self.report({"ERROR"}, "This Blender has no STL export (needs 4.2 or newer)")
            return {"CANCELLED"}
        lijst = onderdelen(context)
        if not lijst:
            self.report({"WARNING"}, "Split the model first")
            return {"CANCELLED"}
        map_ = exportmap(context.scene)
        os.makedirs(map_, exist_ok=True)
        schaal = 1.0 / eenheid_per_mm(context.scene)
        actief = context.view_layer.objects.active
        gekozen = [o for o in context.view_layer.objects if o is not None and o.select_get()]
        geschreven = []
        leg_plat = context.scene.split_joints.plat
        bed_mm = bed(context.scene)
        u = eenheid_per_mm(context.scene)
        samen = formaat == "3MF" and context.scene.split_joints.een_bestand
        delen = []
        # #722: Assemble clip keeps the pin plates out of the render; Blender 5.x then writes an empty STL
        verborgen = [o for o in lijst if o.hide_render]
        with _terug_verborgen(verborgen), echte_plek([o for o in lijst if o.get("sj_stuk")]):
            for ob in lijst:
                oud = ob.matrix_basis.copy()
                try:
                    if leg_plat and ob.get("sj_stuk"):  # pin plates are already flat on the bed
                        ob.matrix_world, ob["sj_plat_rang"] = plat_matrix(ob, u, bed_mm)
                        context.view_layer.update()
                    pad = os.path.join(map_, bestandsnaam(ob) + (".3mf" if formaat == "3MF" else ".stl"))
                    if samen:  # #729: gather now, lay out on beds and write once after the loop
                        punten, tri = drie_mf.driehoeken(ob, schaal)
                        ob["sj_3mf_driehoeken"] = len(tri)
                        delen.append((ob, bestandsnaam(ob), punten, tri))
                    elif formaat == "3MF":
                        ob["sj_3mf_driehoeken"] = drie_mf.schrijf(ob, pad, schaal)
                    else:
                        for o in context.view_layer.objects:
                            if o is not None:
                                o.select_set(False)
                        ob.select_set(True)
                        context.view_layer.objects.active = ob
                        bpy.ops.wm.stl_export(filepath=pad, export_selected_objects=True, global_scale=schaal,
                                              use_scene_unit=False, ascii_format=False, apply_modifiers=True)
                finally:
                    if ob.matrix_basis != oud:  # the piece stays where it was in the scene
                        ob.matrix_basis = oud
                        context.view_layer.update()
                if not samen:
                    ob["sj_bestand"] = pad
                    geschreven.append(pad)
        bed_tekst, groot_tekst = "", ""
        if samen:
            n_bedden, te_groot = leg_op_bedden(delen, bed_mm, context.scene.split_joints.marge_mm)
            pad = os.path.join(map_, samen_naam(context.scene))
            drie_mf.schrijf_samen([d[1:] for d in delen], pad)
            for ob, *_rest in delen:
                ob["sj_bestand"] = pad
            geschreven.append(pad)
            bed_tekst = bedden_tekst(delen, n_bedden)
            if te_groot:  # never left out silently (Print Prep skips it): say which one
                namen = ", ".join(deel_naam(o) for o in te_groot)
                groot_tekst = t("{} fits no empty bed, on its own bed" if len(te_groot) == 1 else "{} fit no empty bed, on their own bed", namen)
            context.scene["sj_export_bedden"] = n_bedden
        context.scene["sj_export_uitslag"] = bed_tekst
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(o in gekozen)
        context.view_layer.objects.active = actief
        context.scene["sj_laatste_export"] = geschreven
        # #1114: README.txt beside the parts, not in sj_laatste_export (that list is the parts only)
        context.scene["sj_leesmij"] = ""
        if context.scene.split_joints.leesmij:
            try:
                context.scene["sj_leesmij"] = leesmij.schrijf(context, map_, lijst, os.path.basename(geschreven[0]) if samen else "")
            except OSError as e:
                self.report({"WARNING"}, t("README.txt not written: {}", e))
        # #440: a red piece is written too, but the line says which one and why (MoldForge never writes it silently)
        waarschuwing = rood.tekst(lijst)
        context.scene["sj_export_rood"] = waarschuwing
        if samen:
            waar = t("a temporary folder: ") + map_ if niet_opgeslagen(context.scene) else map_
            melding = t("{}: {} in {}", bed_tekst, os.path.basename(geschreven[0]), waar)
            if niet_opgeslagen(context.scene):
                melding += t(". Save your .blend (Ctrl+S) and export again to get it next to it")
            if groot_tekst:
                melding += ". " + groot_tekst
        elif niet_opgeslagen(context.scene):  # #387: say it where people look, not only in More settings
            melding = t("{} {} files in a temporary folder: {}. Save your .blend (Ctrl+S) and export again to get them next to it", len(geschreven), formaat, map_)
        else:
            melding = t("{} {} files in {}", len(geschreven), formaat, map_)
        if waarschuwing:
            melding += ". " + waarschuwing
        self.report({"WARNING"} if waarschuwing or groot_tekst or niet_opgeslagen(context.scene) else {"INFO"}, melding)
        if not waarschuwing:  # #598: the 3rd export without a red piece asks for a rating, after this is done
            beoordeel.geslaagd()
        return {"FINISHED"}


KLASSEN = (SPLIT_JOINTS_OT_exporteer,)
