"""Een model: laden, een keer Add Zipper, vier beelden. python beeld.py <model> <map met zipper_anything> <uit> [origineel]
Met 'origineel' alleen een plaatje van het model zelf. Schrijft <uit>.json en <uit>-dicht/half/open/dichtbij.jpg."""
import hashlib, json, os, sys, time, traceback
import bpy
import numpy as np
from mathutils import Vector

model, code, uit = sys.argv[1:4]
alleen_origineel = "origineel" in sys.argv[4:]
R = {"model": os.path.basename(model)}
vl = lambda: bpy.context.view_layer


def punten(obs):
    dg, uitp = bpy.context.evaluated_depsgraph_get(), []
    for o in obs:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        p = np.empty(len(me.vertices) * 3, np.float32)
        me.vertices.foreach_get("co", p)
        ev.to_mesh_clear()
        m = np.array(o.matrix_world)
        uitp.append(p.reshape(-1, 3).astype(float) @ m[:3, :3].T + m[:3, 3])
    return np.concatenate(uitp)


def vinger(o):
    h = hashlib.sha1()
    for blok, veld, n, soort in ((o.data.vertices, "co", 3, np.float32), (o.data.loops, "vertex_index", 1, np.int32)):
        a = np.empty(len(blok) * n, soort)
        blok.foreach_get(veld, a)
        h.update(a.tobytes())
    h.update(repr([round(x, 5) for r in o.matrix_world for x in r]).encode())
    return h.hexdigest()


def foto(naam):
    s = bpy.context.scene
    s.render.filepath = uit + "-" + naam + ".jpg"
    bpy.ops.render.render(write_still=True)


def toneel(lo, hi):
    s = bpy.context.scene
    diag, mid = float(np.linalg.norm(hi - lo)), Vector((lo + hi) / 2)
    r = s.render
    r.engine, s.cycles.samples, s.cycles.device, s.cycles.use_denoising = "CYCLES", int(os.environ.get("SAMPLES", "20")), "CPU", True
    s.cycles.max_bounces = 4
    r.threads_mode, r.threads = "FIXED", int(os.environ.get("DRADEN", "1"))
    if alleen_origineel:
        s.cycles.samples = 8
    r.resolution_x = r.resolution_y = 320 if alleen_origineel else int(os.environ.get("MAAT", "640"))
    r.resolution_percentage = 100
    r.image_settings.file_format, r.image_settings.quality = "JPEG", 90
    s.view_settings.view_transform = "AgX"
    w = bpy.data.worlds.new("w")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.75, 0.82, 0.95, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    s.world = w
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    s.collection.objects.link(cam)
    s.camera = cam
    cam.data.lens, cam.data.clip_start, cam.data.clip_end = 60, diag / 500, diag * 40
    return cam, diag, mid


def licht(kijk, mid, diag, laag):
    s = bpy.context.scene
    v = Vector((kijk.x, kijk.y, 0))
    v = v.normalized() if v.length > 0.1 else Vector((0, -1, 0))
    for (a, b, c), watt, groot in (((-0.9, 1.6, 1.5), 330, 1.0), ((1.6, 1.4, 0.5), 110, 1.5), ((0.4, -1.6, 1.6), 260, 0.8)):
        l = bpy.data.lights.new("l", "AREA")
        l.energy, l.size = watt * diag * diag / 6, groot * diag
        o = bpy.data.objects.new("l", l)
        s.collection.objects.link(o)
        o.location = mid + (Vector((-v.y, v.x, 0)) * a + v * b + Vector((0, 0, c))) * diag
        o.rotation_euler = (mid - o.location).to_track_quat("-Z", "Y").to_euler()
    bpy.ops.mesh.primitive_plane_add(size=diag * 24, location=(mid.x, mid.y, laag - diag * 0.002))
    m = bpy.data.materials.new("vloer")
    m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.10, 0.32, 0.36, 1)
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
    vl().objects.active.data.materials.append(m)


def richt(cam, kijk, p, ruim):
    cam.rotation_euler = (-kijk).to_track_quat("-Z", "Y").to_euler()
    vl().update()
    plek, _ = cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), [float(x) for x in np.asarray(p).ravel()])
    cam.location = plek + kijk * ((plek - Vector(np.asarray(p).mean(0))).length * ruim)
    vl().update()


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=model)
    vl().update()
    mee = [o for o in vl().objects if o.type == "MESH" and o.visible_get() and len(o.data.polygons) > 0
           and not o.name.startswith("Icosphere")]
    R["delen"], R["vlakken"] = len(mee), sum(len(o.data.polygons) for o in mee)
    if not mee or R["vlakken"] < 500 or R["vlakken"] > 400000 or len(mee) > 60:
        R["fout"] = "valt buiten de maat"
        return
    p0 = punten(mee)
    lo, hi = p0.min(0), p0.max(0)
    R["maat"] = [round(float(x), 3) for x in hi - lo]
    dun = p0[:: max(1, len(p0) // 3000)]
    if alleen_origineel:
        cam, diag, mid = toneel(lo, hi)
        kijk = Vector((0.45, -0.9, 0.3)).normalized()
        licht(kijk, mid, diag, float(lo[2]))
        richt(cam, kijk, dun, 0.08)
        foto("origineel")
        R["klaar"] = True
        return
    sys.path.insert(0, code)
    import zipper_anything
    from zipper_anything import make, nodes
    zipper_anything.register()
    voor = {o.name: vinger(o) for o in mee}
    stond = {o.name for o in vl().objects}
    groot = max(mee, key=make.area_of)
    for o in vl().objects:
        o.select_set(o in mee)
    vl().objects.active = groot
    t = time.perf_counter()
    try:
        R["antwoord"] = ",".join(bpy.ops.zipper.add())
    except RuntimeError as err:
        R["antwoord"] = str(err).strip()[:300]
    R["seconden"] = round(time.perf_counter() - t, 1)
    rits = make.result_of(vl().objects.active) if R["antwoord"] == "FINISHED" else None
    vl().update()
    R["origineel_heel"] = {n: vinger(bpy.data.objects[n]) for n in voor} == voor
    if rits is None:
        cam, diag, mid = toneel(lo, hi)
        kijk = Vector((0.45, -0.9, 0.3)).normalized()
        licht(kijk, mid, diag, float(lo[2]))
        richt(cam, kijk, dun, 0.08)
        foto("geenrits")
        R["klaar"] = True
        return
    mod = nodes.modifier(rits)
    R["melding"], R["origineel"] = list(rits.get("uz_told") or []), make.original_of(rits).name
    # de lijn van de rits, om de camera recht voor te zetten
    mod.show_viewport = False
    vl().update()
    ev = rits.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = ev.to_mesh()
    soort, co = np.empty(len(me.vertices), np.int32), np.empty(len(me.vertices) * 3, np.float32)
    me.attributes["uz_kind"].data.foreach_get("value", soort)
    me.vertices.foreach_get("co", co)
    ev.to_mesh_clear()
    mod.show_viewport = True
    m = np.array(rits.matrix_world)
    co = co.reshape(-1, 3).astype(float) @ m[:3, :3].T + m[:3, 3]
    ids = np.nonzero(soort == 3)[0]
    lijn, buit = co[ids], co[ids + 2] - co[ids]
    buit /= np.maximum(np.linalg.norm(buit, axis=1, keepdims=True), 1e-12)
    lang = float(np.linalg.norm(np.diff(lijn, axis=0), axis=1).sum())
    R["lengte_pct"] = round(100 * lang / float(np.linalg.norm(hi - lo)), 1)

    def stand(x):
        nodes.put(mod, "Open", x)
        rits.update_tag()
        vl().update()
    stand(1.0)
    op = punten([rits])
    op = op[np.isfinite(op).all(1)][:: max(1, len(op) // 3000)]
    cam, diag, mid = toneel(lo, hi)
    d = Vector(buit.mean(0)).normalized()
    opzij = Vector((-d.y, d.x, 0))
    opzij = opzij.normalized() if opzij.length > 0.2 else Vector((0.5, -0.85, 0))
    kijk = d * 0.95 + opzij * 0.32
    kijk.z = max(kijk.z + 0.12, 0.10)
    kijk.normalize()
    licht(kijk, mid, diag, float(min(lo[2], op[:, 2].min())))
    richt(cam, kijk, np.concatenate([dun, op]), 0.08)
    for naam, x in (("dicht", 0.0), ("half", 0.5), ("open", 1.0)):
        stand(x)
        foto(naam)
    dwars = np.cross(np.gradient(lijn, axis=0), buit)
    dwars /= np.maximum(np.linalg.norm(dwars, axis=1, keepdims=True), 1e-12)
    richt(cam, kijk, np.concatenate([lijn, lijn + dwars * lang * 0.3, lijn - dwars * lang * 0.3]), 0.05)
    stand(0.75)
    foto("dichtbij")
    if os.environ.get("BEWAAR"):
        bpy.ops.wm.save_as_mainfile(filepath=uit + ".blend")
    R["klaar"] = True


try:
    main()
except Exception:
    R["fout"] = traceback.format_exc()[-900:]
with open(uit + ".json", "w") as f:
    json.dump(R, f, indent=1, ensure_ascii=False)
sys.stdout.flush()
os._exit(0)
