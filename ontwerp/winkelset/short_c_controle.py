"""Short C, eerst dit: kijkt de hond na en maakt de ongesneden hond met rig. Starten met: bash ontwerp/winkelset/short_c.sh controle
blender -b --factory-startup --python short_c_controle.py -- <pro.zip> <figuren/hond.blend> <figuren/hond-rig.blend>
Leest hond.blend alleen. Maakt hond-rig.blend als die er nog niet is (overschrijft nooit). Laatste regel is GOED of FOUT; afsluitcode 0 of 1."""
import importlib, os, sys
import bpy
from mathutils import Vector
ZIP, HOND, RIG = sys.argv[sys.argv.index("--") + 1:][:3]
STUDIO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "commercie", "filmpjes", "studio")
FOUT = []


def zeg(t): print(f"[hond] {t}", flush=True)


def eis(goed, tekst):
    zeg(("goed  " if goed else "FOUT  ") + tekst)
    if not goed:
        FOUT.append(tekst)


def grenzen(obs):
    bpy.context.view_layer.update()
    p = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
    return [min(q[i] for q in p) for i in range(3)], [max(q[i] for q in p) for i in range(3)]


def midden(o):
    lo, hi = grenzen([o])
    return Vector([(a + b) / 2 for a, b in zip(lo, hi)])


def pro():
    if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
        try:
            bpy.ops.preferences.addon_enable(module="bl_ext.user_default.click_joints")
        except Exception as e:       # noqa: BLE001
            zeg(f"Pro stond nog niet klaar ({e}), ik installeer de zip")
    if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
        bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    eis("figuur_uit_rig" in dir(bpy.ops.click_joints), "Pro staat aan")


def gesneden():
    bpy.ops.wm.open_mainfile(filepath=HOND, load_ui=False)
    sc = bpy.context.scene
    sc.click_joints.uit_elkaar = False
    st = {o.name.lower().split(".")[0]: o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()}
    def d(eind): return next((o for n, o in st.items() if n.endswith(eind)), None)
    eis(len(st) == 10, f"{len(st)} zichtbare delen (10 verwacht): {', '.join(sorted(o.name for o in st.values()))}")
    namen = ("head", "body") + tuple(f"{z} {n}" for z in ("left", "right") for n in ("upper arm", "forearm", "thigh", "shin"))
    mist = [n for n in namen if d(n) is None]
    eis(not mist, f"alle namen gevonden{'; mist: ' + ', '.join(mist) if mist else ''}")
    if mist:
        return
    lo, hi = grenzen(st.values())
    maat = [b - a for a, b in zip(lo, hi)]
    eis(abs(maat[1] - 189) < 12 and abs(maat[2] - 172.5) < 8, f"maat {maat[0]:.0f} x {maat[1]:.0f} x {maat[2]:.0f} mm (51 x 189 x 172 verwacht), z van {lo[2]:.1f} tot {hi[2]:.1f}")
    eis(midden(d("head")).y < midden(d("body")).y - 30, f"kop aan de kant van -y (y {midden(d('head')).y:.0f}): VOORAAN 0 klopt")
    eis(midden(d("left forearm")).x > 0 > midden(d("right forearm")).x, "links is +x")
    k = midden(d("head"))
    eis((k - Vector((0, -76, 156))).length < 22, f"midden van de kop {k.x:.0f}, {k.y:.0f}, {k.z:.0f} mm (0, -76, 156 in het opnamescript)")
    eis(bpy.data.materials.get("cj_hond") is not None, "materiaal cj_hond bestaat")
    leeg = {o.name: sum(1 for p in o.data.polygons if p.material_index < len(o.data.materials) and o.data.materials[p.material_index] is None) for o in st.values()}
    zeg("grijze vlakken zonder materiaal (het opnamescript maakt ze bruin): " + (", ".join(f"{n} {v}" for n, v in leeg.items() if v) or "geen"))
    # bewegen met dezelfde functies van Pro als in de opname
    U = importlib.import_module("bl_ext.user_default.click_joints.uit_elkaar")
    for eind, kant in (("left forearm", -1), ("right forearm", -1), ("left shin", 1), ("right shin", 1)):
        o = d(eind)
        a = midden(o)
        o["cj_pose_graden"] = 80.0
        U.zet(o, False)
        v = midden(o) - a
        o["cj_pose_graden"] = 0.0
        U.zet(o, False)
        eis(o.get("cj_soort") == "SCHARNIER" and v.y * kant > 8, f"{eind} buigt naar {'voren' if kant < 0 else 'achteren'} (y {v.y:+.0f} mm, z {v.z:+.0f} mm bij 80 graden)")
    kop = d("head")
    r = U.richtingen(Vector(kop["cj_as"]).normalized())
    for w, kant in ((1, "links"), (-1, "rechts")):
        i = max(range(8), key=lambda q: r[q].x * w)
        gem = list(kop.get("cj_buig_graden", []))
        top = min([float(kop.get("cj_hoek", 20)), float(kop.get("cj_grens_graden", 90))] + ([float(gem[i])] if i < len(gem) else []))
        eis(top >= 9, f"kop kantelt naar {kant} tot {top:.0f} graden (richting {i}, {'gemeten' if gem else 'niet gemeten, grens uit cj_hoek'})")
    sc.click_joints.uit_elkaar = True
    lo, hi = grenzen(st.values())
    sc.click_joints.uit_elkaar = False
    zeg(f"Exploded view: {hi[0] - lo[0]:.0f} x {hi[1] - lo[1]:.0f} x {hi[2] - lo[2]:.0f} mm")


def ongesneden():
    if os.path.exists(RIG):
        zeg(f"bestaat al, niet opnieuw gemaakt: {RIG}")
        bpy.ops.wm.open_mainfile(filepath=RIG, load_ui=False)
    else:
        sys.path.insert(0, STUDIO)
        import figuur_hond as H
        rig, fig = H.laad_hond()[:2]
        fig.name = fig.data.name = "Dog"            # deze namen staan leesbaar in het paneel, en de delen heten straks Dog left forearm
        rig.name = rig.data.name = "Dog rig"
        i = bpy.context.scene.click_joints
        i.speling_mm, i.as_bron, i.uit_elkaar, i.kogel_auto = 0.2, "CURSOR", False, True
    zicht = [o for o in bpy.context.scene.objects if o.type == "MESH" and o.visible_get()]
    eis(len(zicht) == 1 and zicht[0].name == "Dog" and not zicht[0].get("cj_figuur"), f"een ongesneden hond in beeld: {[o.name for o in zicht]}")
    if len(zicht) != 1:
        return
    f = zicht[0]
    eis(bool(f.get("cj_voxel")) and bool(f.get("cj_gesloten")), f"dicht: {len(f.data.polygons)} vlakken, voxel {f.get('cj_voxel')}")
    eis(any(m.type == "ARMATURE" and m.object for m in f.modifiers), "de rig hangt eraan, dus Figure from rig staat in het paneel")
    if not FOUT and not os.path.exists(RIG):
        bpy.ops.wm.save_as_mainfile(filepath=RIG, compress=True)
        zeg(f"gemaakt: {RIG}")


try:
    pro()
    gesneden()
    ongesneden()
except Exception as e:       # noqa: BLE001
    import traceback
    traceback.print_exc()
    FOUT.append(repr(e))
zeg("GOED: door met short_c.sh begin" if not FOUT else f"FOUT: {len(FOUT)} punten, eerst oplossen: " + " | ".join(FOUT))
sys.stdout.flush()
os._exit(1 if FOUT else 0)
