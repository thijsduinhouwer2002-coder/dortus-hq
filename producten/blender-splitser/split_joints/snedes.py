"""Plan cuts: cut planes as objects you can move along their axis (G), plus the model in millimeters.

A cut is a flat object in the collection "Click Cuts cut planes" with sj_as (0, 1, 2). Its position along
that axis (location) is the cut; the other axes are locked, so dragging it only slides the cut."""
import json
import bpy
import numpy as np
from mathutils import Vector

from . import plan
from .eigenschappen import bed, eenheid_per_mm
from .vertaal import t

COLLECTIE = "Click Cuts cut planes"
ASNAAM = "XYZ"


def mesh_mm(ob, scene):
    """(points N x 3, triangles M x 3) of the evaluated mesh in world coordinates, in mm."""
    u = eenheid_per_mm(scene)
    ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = ev.to_mesh()
    try:
        me.calc_loop_triangles()
        co = np.empty(len(me.vertices) * 3)
        me.vertices.foreach_get("co", co)
        tri = np.empty(len(me.loop_triangles) * 3, dtype=np.int64)
        me.loop_triangles.foreach_get("vertices", tri)
    finally:
        ev.to_mesh_clear()
    m = np.array(ob.matrix_world)
    p = co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
    tri = tri.reshape(-1, 3)
    if np.linalg.det(m[:3, :3]) < 0:  # #529: mirrored object, keep the triangles facing outward
        tri = tri[:, ::-1]
    return p / u, tri


def wereld_kader_mm(ob, scene):
    """(lo, hi) of the object's bounding box in world coordinates, in mm."""
    u = eenheid_per_mm(scene)
    hoeken = np.array([tuple(ob.matrix_world @ Vector(c)) for c in ob.bound_box]) / u
    return tuple(hoeken.min(axis=0)), tuple(hoeken.max(axis=0))


def collectie(scene, maak=True):
    col = bpy.data.collections.get(COLLECTIE)
    if col is None and maak:
        col = bpy.data.collections.new(COLLECTIE)
        scene.collection.children.link(col)
    return col


def snede_objecten(scene):
    col = collectie(scene, maak=False)
    if col is None:
        return []
    return sorted((o for o in col.objects if "sj_as" in o), key=lambda o: (o["sj_as"], o.location[o["sj_as"]]))


def lees(scene):
    """All cuts as (axis, position mm)."""
    u = eenheid_per_mm(scene)
    return [(int(o["sj_as"]), o.location[int(o["sj_as"])] / u) for o in snede_objecten(scene)]


def handtekening(scene):
    """The cuts as a sorted list of [axis, position mm rounded to 0.01], to see later if a cut moved."""
    return sorted([a, round(p, 2)] for a, p in lees(scene))


def verschoven(scene):
    """True when a cut was moved, added or removed after the last Split (keuring K6: only then the hint)."""
    oud = scene.get("sj_snedes_bij_split")
    if not oud or not snede_objecten(scene):
        return False
    return oud != json.dumps(handtekening(scene))


def eigen_plan(scene):
    """True when the cuts still are the ones Plan cuts placed: none moved, added or removed by hand."""
    return scene.get("sj_plan_snedes") == json.dumps(handtekening(scene))


def _van_plan(o, u):
    """True when Plan cuts made this very plane and it still is at that place."""
    as_ = int(o["sj_as"])
    return "sj_plan_mm" in o and abs(o.location[as_] / u - o["sj_plan_mm"]) < 0.01


def onthoud_geplakt(scene, vlakken):
    """After a split with only our own cuts: marks the cuts that did nothing, all parts stayed together ({(axis, mm)})."""
    u = eenheid_per_mm(scene)
    for o in snede_objecten(scene):
        as_ = int(o["sj_as"])
        o["sj_geplakt"] = _van_plan(o, u) and any(a == as_ and abs(p - o.location[as_] / u) < 0.02 for a, p in vlakken)


def mag_plakken(scene):
    """{(axis, mm)} of the cuts where parts may stay together now the user has moved or added others: cuts of the plan
    that nobody touched and that did nothing in the plan itself either. So no cut disappears that was there."""
    u = eenheid_per_mm(scene)
    return {(int(o["sj_as"]), o["sj_plan_mm"]) for o in snede_objecten(scene) if o.get("sj_geplakt") and _van_plan(o, u)}


def maak_snede(scene, as_, pos_mm, lo, hi):
    """Adds one cut plane, a bit larger than the model."""
    u = eenheid_per_mm(scene)
    a, b = (as_ + 1) % 3, (as_ + 2) % 3
    rand = 0.08 * max(hi[i] - lo[i] for i in range(3)) + 5.0
    hoeken = []
    for da, db in ((0, 0), (1, 0), (1, 1), (0, 1)):
        p = [0.0, 0.0, 0.0]
        p[a] = (lo[a] - rand if da == 0 else hi[a] + rand) * u
        p[b] = (lo[b] - rand if db == 0 else hi[b] + rand) * u
        hoeken.append(p)
    naam = f"Cut {ASNAAM[as_]}"
    me = bpy.data.meshes.new(naam)
    me.from_pydata(hoeken, [], [(0, 1, 2, 3)])
    ob = bpy.data.objects.new(naam, me)
    collectie(scene).objects.link(ob)
    ob.location[as_] = pos_mm * u
    ob["sj_as"] = as_
    ob.lock_location = [i != as_ for i in range(3)]
    ob.lock_rotation = (True, True, True)
    ob.lock_scale = (True, True, True)
    ob.display_type = "WIRE"
    ob.show_in_front = True
    ob.hide_render = True
    ob.color = (1.0, 0.55, 0.1, 1.0)
    return ob


def wis(scene):
    for o in snede_objecten(scene):
        me = o.data
        bpy.data.objects.remove(o)
        if me and me.users == 0:
            bpy.data.meshes.remove(me)


def model(context):
    """The model to split: the one the cuts belong to, else the active mesh."""
    naam = context.scene.split_joints.bron
    ob = bpy.data.objects.get(naam) if naam else None
    if ob is None or ob.type != "MESH":
        ob = context.active_object if context.active_object and context.active_object.type == "MESH" else None
    if ob is not None and (ob.get("sj_stuk") or ob.get("sj_pennen") or "sj_as" in ob or ob.get("sj_passing")
                           or ob.get("sj_vrij")):
        return None  # a piece, a pin plate, a cut plane or the fit test is never the model
    return ob


_stand = {"sleutel": None, "uitslag": None}


def stand(context):
    """Live check for the panel: (cells, cells that fit, largest cell mm) with the current cuts, or None.
    Kept until the cuts, the bed or the model change, so drawing the panel never recounts; above
    plan.MAX_CELLEN cells only the count (cells that fit: None), never the cells themselves."""
    ob = model(context)
    if ob is None:
        return None
    lo, hi = wereld_kader_mm(ob, context.scene)
    sn = lees(context.scene)
    b = bed(context.scene)
    sleutel = (ob.name, tuple(round(x, 3) for x in lo + hi), tuple((a, round(p, 3)) for a, p in sn), b)
    if sleutel == _stand["sleutel"]:
        return _stand["uitslag"]
    n = plan.aantal_cellen(lo, hi, sn)
    if n > plan.MAX_CELLEN:
        uit = (n, None, (0.0, 0.0, 0.0))
    else:
        lijst, _ = plan.cellen(lo, hi, sn)
        from .printers import past
        maten = [tuple(y - x for x, y in zip(mn, mx)) for _ijk, mn, mx in lijst]
        goed = sum(1 for m in maten if past(m, b))
        uit = (len(maten), goed, max(maten, key=lambda m: sorted(m, reverse=True)) if maten else (0, 0, 0))
    _stand["sleutel"], _stand["uitslag"] = sleutel, uit
    return uit


def te_groot_tekst(ob, scene):
    """Message when the model is far outside a printable size (wrong unit), or None."""
    from . import schaal
    if schaal.buiten_bereik(ob, scene):
        keuze = schaal.beste_keuze(ob)
        return plan.eenheid_tekst(ob.name, schaal.maat_mm(ob, scene), scene.unit_settings.scale_length,
                                  keuze[0] if keuze else None)
    return None


class SPLIT_JOINTS_OT_plan(bpy.types.Operator):
    bl_idname = "split_joints.plan"
    bl_label = "Plan cuts"
    bl_description = "Place cut planes so every piece fits on the bed, with as few pieces as possible"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        ob = context.active_object
        return ob is not None and ob.type == "MESH" and "sj_as" not in ob and not ob.get("sj_stuk") \
            and not ob.get("sj_pennen") and not ob.get("sj_passing") and not ob.get("sj_vrij")

    def execute(self, context):
        from . import eigen_snedes, proefsplitsing
        ob = context.active_object
        scene = context.scene
        melding = te_groot_tekst(ob, scene)
        if melding:
            self.report({"ERROR"}, melding)
            return {"CANCELLED"}
        andere = [o for o in context.selected_objects if o is not ob and o.type == "MESH"]
        punten, tri = mesh_mm(ob, scene)
        b = bed(scene)
        schone = scene.split_joints.schone_snedes
        schone, verbindt = self._schoon(punten, tri, scene) if schone else (False, None)
        uit = plan.maak(punten, b, tri, schone, verbindt, om_hoofd=scene.split_joints.schone_snedes,
                        teller=self._teller(punten, tri, scene) if scene.split_joints.schone_snedes and verbindt is None else None,
                        proef=self._proef(punten, tri, scene, verbindt), slechter=proefsplitsing.slechter)
        if uit is None:
            self.report({"ERROR"}, "No plan found: the model has no points")
            return {"CANCELLED"}
        if uit.get("fout") == "te_veel":
            maat = tuple(h - l for l, h in zip(uit["lo"], uit["hi"]))
            melding, paneel = plan.te_veel_tekst(ob.name, maat, b, uit["minimaal"])
            scene["sj_te_veel"] = "\n".join(paneel)  # Split to fit shows these lines in the panel (#385)
            self.report({"ERROR"}, melding)
            return {"CANCELLED"}
        wis(scene)
        lo, hi = uit["lo"], uit["hi"]
        for as_, pos in uit["snedes"]:
            maak_snede(scene, as_, pos, lo, hi)["sj_plan_mm"] = pos
        scene.split_joints.bron = ob.name
        eigen_snedes.onthoud(ob, scene)
        scene["sj_plan_snedes"] = json.dumps(handtekening(scene))
        scene["sj_plan"] = {"stukken": uit["stukken"], "n": list(uit["n"]), "cel": list(uit["cel"])}
        for o in context.view_layer.objects:
            if o is not None:
                o.select_set(False)
        ob.select_set(True)
        context.view_layer.objects.active = ob
        tekst = t("{} pieces, {} cuts. Move a cut with G if you like.", uit['stukken'], len(uit['snedes']))
        if andere:  # keuring A10b: the other selected objects are not silently ignored
            tekst += t(" Only {} is planned: {} other selected objects are not part of it", ob.name, len(andere))
            scene["sj_andere_gekozen"] = len(andere)
            self.report({"WARNING"}, tekst)
        else:
            scene["sj_andere_gekozen"] = 0
            self.report({"INFO"}, tekst)
        return {"FINISHED"}


    def _proef(self, punten, tri, scene, verbindt):
        """Cuts a plan for real, the way Split will: the joined skin when there is one (verbindt), else the model."""
        from . import proefsplitsing
        from .eigenschappen import verbind_opties
        from .splitsen import solver_naam
        inst = scene.split_joints
        p, t_ = (verbindt.punten, verbindt.tri) if verbindt is not None else (punten, tri)
        opties = dict(verbind_opties(inst), als_1121=verbindt is None)
        return lambda grenzen: proefsplitsing.tel(p, t_, [(a, c) for a in range(3) for c in grenzen[a]], bed(scene),
                                                  eenheid_per_mm(scene), opties, solver_naam(),
                                                  inst.hele_delen and verbindt is not None)

    def _teller(self, punten, tri, scene):
        """Counts joints on a hollow model or loose shells, the way splitsen.py places the pins there (als_1121)."""
        from . import verbindt
        from .eigenschappen import verbind_opties
        if not len(tri):
            return None
        return verbindt.Verbindt(punten, tri, dict(verbind_opties(scene.split_joints), als_1121=True))

    def _schoon(self, punten, tri, scene):
        """(clean cuts or not, the check that the chosen connector fits on a cut). A hollow model and shapes that
        cannot be joined into one skin get the even cuts (huid.py)."""
        from . import huid, verbindt
        from .eigenschappen import verbind_opties
        from .printers import past
        from .splitsen import solver_naam
        if not len(tri) or past(tuple(punten.max(axis=0) - punten.min(axis=0)), bed(scene)):
            return False, None
        een, gewoon = huid.bekijk(punten, tri, eenheid_per_mm(scene), solver_naam())
        if gewoon:
            return False, None
        return True, verbindt.Verbindt(*(een or (punten, tri)), verbind_opties(scene.split_joints))


class SPLIT_JOINTS_OT_snede_erbij(bpy.types.Operator):
    bl_idname = "split_joints.snede_erbij"
    bl_label = "Add cut"
    bl_description = "Add a cut plane through the middle of the model along this axis"
    bl_options = {"REGISTER", "UNDO"}
    as_: bpy.props.IntProperty(default=2, min=0, max=2)

    def execute(self, context):
        from . import eigen_snedes
        ob = model(context)
        if ob is None:
            self.report({"WARNING"}, "Select the model first")
            return {"CANCELLED"}
        lo, hi = wereld_kader_mm(ob, context.scene)
        context.scene.split_joints.bron = ob.name
        if not snede_objecten(context.scene):  # the first cut, without Plan cuts
            eigen_snedes.onthoud(ob, context.scene, met_bed=False)
        maak_snede(context.scene, self.as_, (lo[self.as_] + hi[self.as_]) / 2.0, lo, hi)
        return {"FINISHED"}


class SPLIT_JOINTS_OT_snede_weg(bpy.types.Operator):
    bl_idname = "split_joints.snede_weg"
    bl_label = "Remove cut"
    bl_description = "Remove this cut plane"
    bl_options = {"REGISTER", "UNDO"}
    naam: bpy.props.StringProperty()

    def execute(self, context):
        ob = bpy.data.objects.get(self.naam)
        if ob is None or "sj_as" not in ob:
            return {"CANCELLED"}
        me = ob.data
        bpy.data.objects.remove(ob)
        if me and me.users == 0:
            bpy.data.meshes.remove(me)
        return {"FINISHED"}


KLASSEN = (SPLIT_JOINTS_OT_plan, SPLIT_JOINTS_OT_snede_erbij, SPLIT_JOINTS_OT_snede_weg)
