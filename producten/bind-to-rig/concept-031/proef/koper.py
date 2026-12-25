"""De fouten die een koper in 0.2.5 tegenkwam, op zelfgemaakte figuren (geen modellen van anderen).

Draaien:  blender -b --factory-startup --python-exit-code 1 -P koper.py -- <map met daarin click_bind>
Laatste regel: CB_KOPER_OK of een AssertionError.
"""
import sys

import bpy
import bmesh
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0, sys.argv[sys.argv.index("--") + 1])
import click_bind  # noqa: E402

click_bind.register()
BOT = {"hips": ((0, 0, .95), (0, 0, 1.1), None, .13), "spine": ((0, 0, 1.1), (0, 0, 1.45), "hips", .14),
       "neck": ((0, 0, 1.45), (0, 0, 1.57), "spine", .06), "head": ((0, 0, 1.57), (0, 0, 1.8), "neck", .11)}
for s, z in ((1, "L"), (-1, "R")):
    BOT.update({
        f"shoulder.{z}": ((.03 * s, 0, 1.42), (.17 * s, 0, 1.42), "spine", None),
        f"upper_arm.{z}": ((.17 * s, 0, 1.42), (.43 * s, 0, 1.42), f"shoulder.{z}", .05),
        f"forearm.{z}": ((.43 * s, 0, 1.42), (.68 * s, 0, 1.42), f"upper_arm.{z}", .045),
        f"hand.{z}": ((.68 * s, 0, 1.42), (.85 * s, 0, 1.42), f"forearm.{z}", .045),
        f"thigh.{z}": ((.1 * s, 0, .93), (.1 * s, -.01, .5), "hips", .08),
        f"shin.{z}": ((.1 * s, -.01, .5), (.1 * s, 0, .1), f"thigh.{z}", .06),
        f"foot.{z}": ((.1 * s, 0, .09), (.1 * s, -.18, .04), f"shin.{z}", .045)})


def leeg():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def staaf(bm, a, b, r):
    a, b = Vector(a), Vector(b)
    t = bmesh.new()
    bmesh.ops.create_uvsphere(t, u_segments=20, v_segments=12, radius=r)
    for v in t.verts:
        if v.co.z > 1e-6:
            v.co.z += (b - a).length
    t.transform(Matrix.Translation(a) @ (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4())
    me = bpy.data.meshes.new("t")
    t.to_mesh(me)
    t.free()
    bm.from_mesh(me)
    bpy.data.meshes.remove(me)


def figuur(bot=BOT, extra=None, huid=True, naam="Lijf"):
    """Poppetje met rig. huid=True: een gesloten huid, anders losse stukken."""
    bm = bmesh.new()
    for a, b, _, r in bot.values():
        if r:
            staaf(bm, a, b, r)
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(o)
    if huid:
        m = o.modifiers.new("r", "REMESH")
        m.mode, m.voxel_size = "VOXEL", .02
        n = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        o.modifiers.clear()
        o.data = n
    ad = bpy.data.armatures.new("Rig")
    a = bpy.data.objects.new("Rig", ad)
    bpy.context.scene.collection.objects.link(a)
    bpy.context.view_layer.objects.active = a
    bpy.ops.object.mode_set(mode="EDIT")
    for naam_, (h, t, p, _) in {**bot, **(extra or {})}.items():
        e = ad.edit_bones.new(naam_)
        e.head, e.tail = h, t
        if p:
            e.parent = ad.edit_bones[p]
    bpy.ops.object.mode_set(mode="OBJECT")
    return o, a


def bind(a, *ms):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        o.select_set(o in ms or o == a)
    bpy.context.view_layer.objects.active = a
    assert bpy.ops.object.click_bind() == {"FINISHED"}
    return bpy.context.window_manager["click_bind_last"]


def gewicht(o, *botten):
    """Per punt het gewicht op deze botten samen."""
    nr = {g.index for g in o.vertex_groups if g.name in botten}
    return np.array([sum(g.weight for g in v.groups if g.group in nr) for v in o.data.vertices])


def punten(o):
    return np.array([v.co[:] for v in o.data.vertices])


def zwaard():
    """Een lang zwaardbot aan een kant: het andere been houdt zijn eigen gewicht."""
    o, a = figuur(extra={"blade": ((.85, 0, 1.42), (1.8, 0, 1.42), "hand.L", None)})
    bind(a, o)
    P = punten(o)
    been = (P[:, 2] < .8) & (P[:, 2] > .15)
    for s, z in ((1, "L"), (-1, "R")):
        g = gewicht(o, "hips", f"thigh.{z}", f"shin.{z}", f"foot.{z}")[been & (P[:, 0] * s > .04)]
        assert g.min() > .95, (z, g.min())


def tentakel():
    """Vier botten omhoog vanaf de vloer: het onderste bot telt mee."""
    b = {f"Bone.{i}": ((0, 0, .5 * i), (0, 0, .5 * i + .5), f"Bone.{i - 1}" if i else None, .15) for i in range(4)}
    o, a = figuur(b)
    bind(a, o)
    assert gewicht(o, "Bone.0")[punten(o)[:, 2] < .2].min() > .9


def vloerbotten():
    """Een rijtje botten op de vloer boven de heup, zoals bij VRoid: geen enkel punt hangt eraan."""
    rij = {"Root": ((0, 0, 0), (0, 1, 0), None, None), "Global": ((0, 0, 0), (0, 1, 0), "Root", None),
           "Position": ((0, 0, 0), (0, 0, .9), "Global", None)}
    for n in (1, 2, 3):
        leeg()
        namen = list(rij)[:n]
        h, t, _, r = BOT["hips"]
        o, a = figuur({**{k: rij[k] for k in namen}, **BOT, "hips": (h, t, namen[-1], r)})
        bind(a, o)
        assert gewicht(o, *namen).max() == 0, (namen, gewicht(o, *namen).max())


def verdwaald_punt():
    """Een los punt op 200 m: het lijf bindt gewoon."""
    o, a = figuur()
    n = len(o.data.vertices)
    o.data.vertices.add(1)
    o.data.vertices[n].co = (0, 200, 0)
    bind(a, o)
    P = punten(o)
    assert gewicht(o, "head", "neck")[:n][P[:n, 2] > 1.65].min() > .9
    assert gewicht(o, "thigh.L", "shin.L", "foot.L")[:n][(P[:n, 2] < .7) & (P[:n, 0] > 0)].min() > .9


def vloer_en_buur():
    """Een vloer en een tweede figuur zijn per ongeluk mee geselecteerd: met rust gelaten en genoemd."""
    o, a = figuur()
    bpy.ops.mesh.primitive_plane_add(size=20)
    vloer = bpy.context.object
    vloer.name = "Vloer"
    buur = o.copy()
    buur.data, buur.name = o.data.copy(), "Buur"
    buur.location.x = 3
    bpy.context.scene.collection.objects.link(buur)
    t = bind(a, o, vloer, buur)
    assert "Left alone" in t and "Vloer" in t and "Buur" in t, t
    assert not vloer.vertex_groups and not buur.vertex_groups and gewicht(o, *BOT).min() > .99


def pop():
    """Losse harde stukken met een schouderbot (Mixamo): elk stuk volgt een bot, en de knie buigt."""
    o, a = figuur(huid=False)
    t = bind(a, o)
    assert "kept on their own bones" in t, t
    W = {b: gewicht(o, b) for b in BOT}
    n = len(o.data.vertices) // 16  # zestien staven na elkaar, in de volgorde van BOT
    for i, bot in enumerate(b for b in BOT if BOT[b][3]):
        assert W[bot][i * n:(i + 1) * n].min() > .99, (bot, {b: round(float(w[i * n:(i + 1) * n].mean()), 2) for b, w in W.items()})


def modifier_uit():
    """De Armature-modifier stond uit: na het binden beweegt het figuur."""
    o, a = figuur()
    bind(a, o)
    m = next(m for m in o.modifiers if m.type == "ARMATURE")
    m.show_viewport = False
    bind(a, o)
    a.pose.bones["upper_arm.R"].rotation_mode = "XYZ"
    a.pose.bones["upper_arm.R"].rotation_euler.x = 1
    bpy.context.view_layer.update()
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    assert max((e.matrix_world @ v.co - o.matrix_world @ w.co).length for v, w in zip(e.data.vertices, o.data.vertices)) > .2


def veel_stukjes():
    """3000 losse schubben op de huid: klaar in seconden."""
    import time
    o, a = figuur()
    rng = np.random.default_rng(1)
    P = punten(o)
    N = np.array([v.normal[:] for v in o.data.vertices])
    vs, fs = [], []
    for i in rng.integers(0, len(P), 3000):
        k = len(vs)
        u = np.cross(N[i], (0.3, 0.5, 0.8))
        u /= np.linalg.norm(u)
        w = np.cross(N[i], u)
        m = P[i] + .004 * N[i]
        vs += [tuple(m + .006 * x) for x in (u, w, -u, -w)]
        fs.append((k, k + 1, k + 2, k + 3))
    me = bpy.data.meshes.new("Schubben")
    me.from_pydata(vs, [], fs)
    s = bpy.data.objects.new("Schubben", me)
    bpy.context.scene.collection.objects.link(s)
    t = time.time()
    bind(a, o, s)
    assert time.time() - t < 20 and gewicht(s, *BOT).min() > .99


def blokfiguur():
    """Harde blokken op een Mixamo-achtig skelet, met een riem, kraag en een brede hoed. Elk blok volgt het goede bot."""
    o, a = figuur({k: (x, y, p, None) for k, (x, y, p, _) in BOT.items()}, huid=False)
    romp, hoofd = {"hips", "spine"}, {"neck", "head"}
    blok = [(romp, (-.16, -.1, .9), (.16, .1, 1.47)), (hoofd, (-.3, -.3, 1.5), (.3, .3, 1.95)),
            (hoofd, (-.45, -.45, 1.96), (.45, .45, 2.0)), (romp, (-.17, -.11, .92), (.17, .11, .98)),
            (romp, (-.13, -.12, 1.44), (.13, .12, 1.49)), (hoofd, (-.03, -.33, 1.65), (.03, -.3, 1.7))]
    for s, z in ((1, "L"), (-1, "R")):
        for bot, x0, x1 in ((f"upper_arm.{z}", .18, .42), (f"forearm.{z}", .44, .67), (f"hand.{z}", .69, .85)):
            blok.append(({bot}, (min(s * x0, s * x1), -.05, 1.36), (max(s * x0, s * x1), .05, 1.48)))
        x = sorted((s * .02, s * .17))
        blok += [({f"thigh.{z}"}, (x[0], -.08, .51), (x[1], .08, .88)), ({f"shin.{z}"}, (x[0], -.07, .12), (x[1], .07, .49)),
                 ({f"foot.{z}"}, (x[0], -.22, 0), (x[1], .07, .1))]
    vs, fs = [], []
    for _, lo, hi in blok:
        k = len(vs)
        vs += [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
        fs += [tuple(k + i for i in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    me = bpy.data.meshes.new("Blokken")
    me.from_pydata(vs, [], fs)
    o.data = me
    bind(a, o)
    for i, (goed, *_) in enumerate(blok):
        g = gewicht(o, *goed)[8 * i:8 * i + 8]
        assert g.min() > .99, (i, goed, [(b, round(float(gewicht(o, b)[8 * i:8 * i + 8].mean()), 2)) for b in BOT if gewicht(o, b)[8 * i] > .1])


def groot_hoofd():
    """Een skelet dat halverwege een reuzenhoofd stopt (AI-robot), ogen als losse objecten: het lijf doet gewoon mee."""
    bot = {k: (tuple(x * .5 for x in a), tuple(x * .5 for x in b), p, r and r * .5) for k, (a, b, p, r) in BOT.items()}
    o, a = figuur({**bot, "head": (bot["head"][0], bot["head"][1], "neck", None)})
    ogen = []
    for x, r, z, naam in ((0, .55, 1.3, "Hoofd"), (.15, .05, 1.4, "Oog.L"), (-.15, .05, 1.4, "Oog.R")):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(x, -.5 if r < .1 else 0, z))
        bpy.context.object.name = naam
        ogen.append(bpy.context.object)
    t = bind(a, o, *ogen)
    assert "Left alone" not in t, t
    assert gewicht(o, "shin.L")[(punten(o)[:, 2] < .2) & (punten(o)[:, 2] > .1) & (punten(o)[:, 0] > 0)].min() > .5
    for x in ogen:  # onderaan zit de bol om de armen heen, daar mag het gemengd zijn
        g = gewicht(x, "head", "neck")[(punten(x) + np.array(x.location))[:, 2] > 1.3]
        assert g.min() > .9, (x.name, g.min())


def open_shirt():
    """Losse armen, hoofd en laarzen met een open shirt eroverheen: het shirt volgt niet een enkele arm."""
    def buis(bm, a, b, r):
        a, b = Vector(a), Vector(b)
        t = bmesh.new()
        bmesh.ops.create_cone(t, cap_ends=False, segments=16, radius1=r, radius2=r, depth=(b - a).length)
        bmesh.ops.subdivide_edges(t, edges=[e for e in t.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > .01], cuts=6)
        t.transform(Matrix.Translation((a + b) / 2) @ (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4())
        me = bpy.data.meshes.new("t")
        t.to_mesh(me)
        t.free()
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
    zonder = {"hips", "spine", "upper_arm.L", "upper_arm.R", "thigh.L", "thigh.R"}
    o, a = figuur({k: (x, y, p, None if k in zonder else r) for k, (x, y, p, r) in BOT.items()}, huid=False)
    bm = bmesh.new()
    buis(bm, (-.42, 0, 1.42), (.42, 0, 1.42), .07)
    buis(bm, (0, 0, .95), (0, 0, 1.42), .16)
    me = bpy.data.meshes.new("Shirt")
    bm.to_mesh(me)
    bm.free()
    shirt = bpy.data.objects.new("Shirt", me)
    bpy.context.scene.collection.objects.link(shirt)
    bind(a, o, shirt)
    P = punten(shirt)
    for s, z in ((1, "L"), (-1, "R")):
        g = gewicht(shirt, f"shoulder.{z}", f"upper_arm.{z}", f"forearm.{z}")
        assert g[P[:, 0] * s > .3].min() > .9, (z, g[P[:, 0] * s > .3].min())
        assert g[P[:, 2] < 1.2].max() < .3, (z, g[P[:, 2] < 1.2].max())


for f in (zwaard, tentakel, vloerbotten, verdwaald_punt, vloer_en_buur, pop, modifier_uit, veel_stukjes,
          blokfiguur, groot_hoofd, open_shirt):
    leeg()
    f()
    print("CB_KOPER GOED", f.__name__, flush=True)
print("CB_KOPER_OK", bpy.app.version_string, flush=True)
