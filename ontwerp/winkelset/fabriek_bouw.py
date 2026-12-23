"""Filmfabriek, stap `bouw` en `proef` (zonder scherm). Starten met fabriek.sh, niet los.
  bouw   haalt een figuur uit de lijst binnen in rusthouding, voorkant -y, voeten op 0, op maat in mm, dicht met Make watertight, met kleuren, rig eraan.
         Nog niet gesneden. Schrijft figuur.blend en meta.json. Het origineel wordt alleen gelezen.
  proef  snijdt hetzelfde figuur een keer met Figure from rig en telt wat eruit komt: proef.json. Alleen voor figuren die Pro nog nooit haalde.
blender -b --factory-startup --python fabriek_bouw.py -- <bouw|proef> <pro.zip> <figuur.json> <map>      afsluitcode 0 goed, 7 figuur valt af, anders storing"""
import importlib, json, math, os, shutil, sys, traceback
import bpy
from mathutils import Matrix, Vector
STAP, ZIP, CFG, MAP = sys.argv[sys.argv.index("--") + 1:][:4]
HIER = os.path.dirname(os.path.abspath(__file__)); STUDIO = os.path.normpath(os.path.join(HIER, "..", "..", "commercie", "filmpjes", "studio"))
sys.path[:0] = [HIER, STUDIO]
import fabriek_kleur as FK          # noqa: E402
import figuur_laden as FL           # noqa: E402
import numpy as np                  # noqa: E402
F = json.load(open(CFG, encoding="utf-8")); sc = bpy.context.scene


def zeg(t): print(f"[fabriek] {t}", flush=True)
class ValtAf(Exception): pass


def klaar(code): sys.stdout.flush(); os._exit(code)


def pro():
    if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
        try: bpy.ops.preferences.addon_enable(module="bl_ext.user_default.click_joints")
        except Exception as e: zeg(f"Pro nog niet aan ({e}), ik installeer de zip")      # noqa: BLE001
    if "figuur_uit_rig" not in dir(bpy.ops.click_joints): bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    if "figuur_uit_rig" not in dir(bpy.ops.click_joints): raise RuntimeError("Pro staat niet aan")


def leeg_doek():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    us = sc.unit_settings; us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"


def kies(obs, act):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = act


def dicht(body):
    """Make watertight van Pro; geeft het dichte figuur."""
    if F.get("voxel"): sc.click_joints.voxel_mm = float(F["voxel"])
    FL.actief(body); hoogte = body.dimensions.z; bpy.ops.click_joints.maak_gesloten(); n = bpy.context.view_layer.objects.active
    if n is body: zeg("LET OP: Make watertight gaf geen nieuwe kopie")
    if n.dimensions.z < hoogte * 0.9: raise ValtAf(f"na Make watertight is het figuur {n.dimensions.z:.0f} in plaats van {hoogte:.0f} mm hoog")
    return n


def model():
    """Vreemd model met eigen rig. Zelfde stappen als figuur_laden.laad, plus fbx en vrm, keuze van onderdelen en behoud van textuurplekken."""
    pad = F["bron"]; leeg_doek(); los = pad.lower()
    if los.endswith(".vrm"): glb = os.path.join(MAP, "bron.glb"); shutil.copyfile(pad, glb); pad = los = glb
    if los.endswith(".blend"):
        with bpy.data.libraries.load(pad, link=False) as (van, naar): naar.objects = list(van.objects)
        for o in naar.objects:
            if o is not None: sc.collection.objects.link(o)
    elif los.endswith(".fbx"): bpy.ops.import_scene.fbx(filepath=pad)
    else: bpy.ops.import_scene.gltf(filepath=pad)
    rigs = [o for o in sc.objects if o.type == "ARMATURE"]
    if not rigs: raise ValtAf("geen skelet in het bestand")
    if F.get("hernoem"):
        a, b = F["hernoem"].split(">")
        for r in rigs:
            for q in r.data.bones: q.name = q.name.replace(a, b)
    arm = max(rigs, key=lambda r: (len(FK.herkend(r)), len(r.data.bones))); weet = FK.herkend(arm)
    zeg(f"skelet {arm.name}: {len(arm.data.bones)} botten, Pro kent er {len(weet)}: {', '.join(sorted({v[1] for v in weet.values()}))}")
    if len({v[1] for v in weet.values()}) < 4: raise ValtAf("Pro herkent minder dan vier gewrichten in dit skelet")
    for pb in arm.pose.bones: [pb.constraints.remove(c) for c in list(pb.constraints)]
    arm.hide_set(False); arm.hide_viewport = False; FL.rust(arm)
    if not F.get("armen"): arm.data.pose_position = "REST"
    else: FL.armen_omlaag(arm, float(F["armen"]))
    houd, weg = F.get("objecten"), [w.lower() for w in F.get("weg", [])]
    def hoort(o):
        q = o.parent
        while q is not None and q is not arm: q = q.parent
        return q is arm or any(m.type == "ARMATURE" and m.object is arm for m in o.modifiers)
    bron = [o for o in sc.objects if o.type == "MESH" and (o.name in houd if houd else hoort(o)) and not any(w in o.name.lower() for w in weg)]
    zeg(f"onderdelen: {[o.name for o in bron]}")
    if not bron: raise ValtAf("geen onderdelen gevonden bij dit skelet")
    for o in bron: o.hide_set(False); o.hide_viewport = False
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); nieuw = []
    for o in bron:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        if not len(me.polygons): continue
        act = me.uv_layers.active
        if act:                                         # overal een en dezelfde laag, anders raakt Ctrl+J de plekken kwijt
            for l in [l.name for l in me.uv_layers if l.name != act.name]: me.uv_layers.remove(me.uv_layers[l])
            me.uv_layers[0].name = "UVMap"
        else: me.uv_layers.new(name="UVMap")
        n = bpy.data.objects.new("deel", me); sc.collection.objects.link(n); n.matrix_world = o.matrix_world.copy(); nieuw.append(n)
    if F.get("armen"):
        FL.actief(arm); bpy.ops.object.mode_set(mode="POSE"); bpy.ops.pose.select_all(action="SELECT"); bpy.ops.pose.armature_apply(selected=False); bpy.ops.object.mode_set(mode="OBJECT")
    mw = arm.matrix_world.copy(); arm.parent = None; arm.matrix_world = mw
    for o in list(sc.objects):
        if o is not arm and o not in nieuw: bpy.data.objects.remove(o)
    arm.data = arm.data.copy() if arm.data.users > 1 else arm.data; arm.data.pose_position = "POSE"
    if los.endswith((".glb", ".gltf")):
        try: FL.staarten(arm)
        except Exception as e: zeg(f"LET OP: botstaarten niet gezet: {e}"); bpy.context.mode == "OBJECT" or bpy.ops.object.mode_set(mode="OBJECT")      # noqa: BLE001
    kies(nieuw, nieuw[0]); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    if len(nieuw) > 1: bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    links = [arm.matrix_world @ arm.data.bones[n].head_local for n, h in weet.items() if h[1] in ("Left elbow", "Left knee", "Left shoulder")]
    if links and sum(p.x for p in links) < 0:           # Pro rekent met voorkant -y, dan zit links op +x
        for o in (arm, body): o.matrix_world = Matrix.Rotation(math.pi, 4, "Z") @ o.matrix_world
        zeg("figuur keek naar +y: 180 graden gedraaid")
    bpy.context.view_layer.update(); P = FK.punten(body.data, body.matrix_world); lo, hi = P.min(0), P.max(0); f = float(F["hoogte"]) / (hi[2] - lo[2])
    M = Matrix.Scale(f, 4) @ Matrix.Translation(Vector((-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2])))
    for o in (arm, body): o.matrix_world = M @ o.matrix_world
    kies([arm, body], arm); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bron_me, bron_mw, mats = body.data.copy(), body.matrix_world.copy(), list(body.data.materials); fig = dicht(body)
    if fig is not body: bpy.data.objects.remove(body)
    kleuren = FK.verf(bron_me, bron_mw, mats, fig, arm, F.get("tinten"), F.get("textuur"), F.get("kleur") == "tinten", log=zeg)
    return arm, fig, kleuren


def vroid():
    """Zelfde weg als de goedgekeurde VRoid-films (studio/figuur_vroid.py): effen kleuren per kledingstuk en echte ogen."""
    os.environ["CJ_GLB"] = F["bron"]; import figuur_vroid as V
    eigen = {k: (*[float(x) for x in FK.lin(FK.hexk(h))], 1.0) for k, h in F.get("vroid_kleur", {}).items()}
    V.KLEUR = [(w, next((eigen[k] for k in eigen if k in w), c)) for w, c in V.KLEUR]
    if F.get("voxel"): sc.click_joints.voxel_mm = float(F["voxel"])
    arm, fig, _ = V.laad_vroid(float(F["hoogte"]))
    if V.BRON is None or fig.dimensions.z < float(F["hoogte"]) * 0.9: raise ValtAf("Make watertight maakte geen heel figuur")
    V.kleuren([fig]); ms = [np.array(FK.srgb(m.diffuse_color[:3])) if m else np.full(3, 0.7) for m in fig.data.materials]
    nr = np.empty(len(fig.data.polygons), np.int32); fig.data.polygons.foreach_get("material_index", nr); rond = [tuple(c.round(2)) for c in ms]; uniek = sorted(set(rond))
    nr = np.array([uniek.index(c) for c in rond])[nr]; FK.zet(fig, [np.array(u) for u in uniek], nr)
    links = [arm.matrix_world @ arm.data.bones[n].head_local for n, h in FK.herkend(arm).items() if h[1] in ("Left elbow", "Left knee", "Left shoulder")]
    if links and sum(p.x for p in links) < 0:           # net als bij model(): voorkant hoort op -y, dan zit links op +x
        oud = [(o, o.matrix_world.copy()) for o in (arm, fig)]
        for o, m in oud: o.matrix_world = Matrix.Rotation(math.pi, 4, "Z") @ m; bpy.context.view_layer.update()
        kies([arm, fig], fig); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); zeg("figuur keek naar +y: 180 graden gedraaid")
    return arm, fig, (["%02X%02X%02X" % tuple(int(round(float(x) * 255)) for x in u) for u in uniek], (np.bincount(nr, minlength=len(uniek)) / len(nr)).round(3).tolist())


def eigen():
    r = FL.laad_figuur(F["bron"], float(F["hoogte"])); fig = r[1]; nr = np.empty(len(fig.data.polygons), np.int32); fig.data.polygons.foreach_get("material_index", nr); ms = fig.data.materials
    for m in ms: m.use_fake_user = True
    return r[0], fig, (["%02X%02X%02X" % tuple(int(round(float(x) * 255)) for x in FK.srgb(m.diffuse_color[:3])) for m in ms], (np.bincount(nr, minlength=len(ms)) / len(nr)).round(3).tolist())


def bouw():
    pro(); inst = sc.click_joints; inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    arm, fig, (kleuren, delen) = {"eigen": eigen, "vroid": vroid, "model": model}[F["soort"]]()
    if not any(m.type == "ARMATURE" for m in fig.modifiers): fig.modifiers.new("Armature", "ARMATURE").object = arm
    fig.name = fig.data.name = F["naam"]; arm.name = arm.data.name = F["naam"] + " rig"; fig["fab_figuur"] = 1      # deze namen staan leesbaar in het paneel
    staat = FL.mesh_staat(fig); zeg(f"dicht figuur: {len(fig.data.polygons)} vlakken, {staat}")
    if staat["open_randen"]: raise ValtAf(f"het figuur is niet dicht ({staat['open_randen']} open randen)")
    if staat["stukken"] > 1: zeg(f"LET OP: {staat['stukken']} losse stukken")
    if len(fig.data.polygons) > 450000: raise ValtAf(f"{len(fig.data.polygons)} vlakken, dan rekent de knop te lang: zet voxel hoger in de lijst")
    FK.bewaar_origineel(fig); P = FK.punten(fig.data, fig.matrix_world); H = float(P[:, 2].max()); weet = FK.herkend(arm)
    nek = next((float((arm.matrix_world @ arm.data.bones[n].head_local).z) for n, h in weet.items() if h[0] == "NECK"), 0.0); nek = nek if 0.45 * H < nek < 0.95 * H else 0.80 * H
    kop = P[(P[:, 2] > nek) & (np.abs(P[:, 0]) < 0.22 * H)]; k0, k1 = kop.min(0), kop.max(0)
    meta = dict(id=F["id"], naam=F["naam"], hoogte=H, maat=(P.max(0) - P.min(0)).round(1).tolist(), nek=round(nek, 1), kop=((k0 + k1) / 2).round(1).tolist(), kop_r=round(float((k1 - k0).max() / 2), 1),
                vlakken=len(fig.data.polygons), stukken=staat["stukken"], herkend=sorted({h[1] for h in weet.values()}), kleuren=kleuren, kleurdeel=delen)
    FL.actief(fig); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(MAP, "figuur.blend"), compress=True)
    json.dump(meta, open(os.path.join(MAP, "meta.json"), "w", encoding="utf-8"), indent=1); zeg(f"KLAAR bouw: {meta}")


def proef():
    pro(); bpy.ops.wm.open_mainfile(filepath=os.path.join(MAP, "figuur.blend"), load_ui=False); s = bpy.context.scene
    i = s.click_joints; i.speling_mm, i.as_bron, i.uit_elkaar, i.kogel_auto = 0.2, "CURSOR", False, True
    fig = next(o for o in s.objects if o.get("fab_figuur") and o.name != "ORIGINEEL"); naam = fig.name; FL.actief(fig)
    try: r = str(bpy.ops.click_joints.figuur_uit_rig())
    except RuntimeError as e: r = str(e)[:300]
    d = [o for o in s.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()]; m = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    regels = [m.regel(x) for x in m.figuur_gewrichten(s.objects, naam)] if len(d) > 1 else []; over = next((str(o.get("cj_rig_overgeslagen")) for o in d if o.get("cj_rig_overgeslagen")), "")
    json.dump(dict(uitslag=r, delen=sorted(o.name for o in d), gewrichten=regels, overgeslagen=over), open(os.path.join(MAP, "proef.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    zeg(f"KLAAR proef: {len(regels)} gewrichten, {len(d)} delen; overgeslagen: {over or 'niets'}")
    if len(regels) < int(F["min"]): raise ValtAf(f"{len(regels)} gewrichten, minstens {F['min']} nodig")


try: os.makedirs(MAP, exist_ok=True); {"bouw": bouw, "proef": proef}[STAP]()
except ValtAf as e: zeg(f"VALT AF: {e}"); klaar(7)
except Exception as e: traceback.print_exc(); zeg(f"FOUT {e}"); klaar(1)      # noqa: BLE001
klaar(0)
