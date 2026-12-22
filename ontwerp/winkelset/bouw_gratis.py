"""Onze robot door de echte GRATIS versie (Click Joints 0.1.14): precies één kogelgewricht, rechterschouder. Voor F1 en F2 uit reeks.json.
EIGEN PROFIEL VERPLICHT: Pro en de gratis versie hebben allebei het id click_joints; in hetzelfde profiel overschrijft de een de ander.
mkdir -p <map>/bl_free; BLENDER_USER_RESOURCES=<map>/bl_free blender -b --factory-startup --python-exit-code 1 --python bouw_gratis.py -- <gratis.zip> <uit.blend>
Doet wat een gebruiker doet: Axis op 3D cursor, cursor in de bovenarm, Place joint (click_joints.plaats). De snede komt dus uit de gratis versie.
Alleen cj_figuur en de namen zet dit script er zelf op, zodat atelier.py de twee delen herkent. De rest (cj_soort, cj_centrum, cj_as, cj_hoek,
cj_kogel_r) schrijft de add-on; dat wordt hier nagekeken. Niets opslaan als er iets niet klopt."""
import bpy, bmesh, sys, os, json, tomllib
from mathutils import Matrix, Vector
ARG = sys.argv[sys.argv.index("--") + 1:]; ZIP, UIT = ARG[0], ARG[1]; VERSIE = "0.1.14"
S = "C:/Users/thijs/Projects/dortus-hq/commercie/filmpjes/studio"; sys.path.insert(0, S)
def log(t): print(f"[gratis] {t}", flush=True)
def stop(t): log("FOUT " + t); sys.stdout.flush(); os._exit(1)   # os._exit: Blender mag hierna niets meer opslaan

# ---------- alleen de gratis versie, in een eigen profiel ----------
if not os.environ.get("BLENDER_USER_RESOURCES"): stop("zet BLENDER_USER_RESOURCES op een eigen map (bl_free), anders overschrijft dit Pro")
MAN = os.path.join(bpy.utils.user_resource("EXTENSIONS"), "user_default", "click_joints", "blender_manifest.toml")
def versie():
    if not os.path.exists(MAN): return None
    with open(MAN, "rb") as f: m = tomllib.load(f)
    return m["version"], m["name"]
if versie() not in (None, (VERSIE, "Click Joints")): stop(f"in dit profiel staat al {versie()}: kies een ander BLENDER_USER_RESOURCES")
if "plaats" not in dir(bpy.ops.click_joints): bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
OPS = dir(bpy.ops.click_joints)
if versie() != (VERSIE, "Click Joints") or "plaats" not in OPS or "figuur_uit_rig" in OPS: stop(f"niet de gratis {VERSIE}: {versie()}, knoppen {OPS}")
log(f"versie {versie()} in {os.path.dirname(MAN)}, knoppen {[o for o in OPS if not o.startswith('_')]}")

# ---------- dezelfde robot als bouw_eigen.py ----------
import figuur_robot as R
rig, fig, p = R.laad_robot(220.0)
org = fig.copy(); org.data = fig.data.copy(); org.name = "ORIGINEEL"; bpy.context.scene.collection.objects.link(org); org.hide_set(True); org.hide_render = True
sc = bpy.context.scene; inst = sc.click_joints
inst.soort, inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = "KOGEL", 0.2, "CURSOR", False, True

SCHOUDER, ELLEBOOG, HAND = p["r-shoulder"], p["r-elbow"], p["r-hand"]   # rechts = -x, mm; de lijn door het midden van de bovenarm
AS = (ELLEBOOG - SCHOUDER).normalized()                                # van de romp af: deel A (romp) krijgt de kogel, deel B (arm) de kom, net als Pro
def inhoud(o): b = bmesh.new(); b.from_mesh(o.data); v = abs(b.calc_volume(signed=True) * o.matrix_world.determinant()); b.free(); return v
def stukken(o):
    b = bmesh.new(); b.from_mesh(o.data); over = set(b.verts); n = 0
    while over:
        n += 1; rij = [over.pop()]
        while rij:
            for e in rij.pop().link_edges:
                for w in e.verts:
                    if w in over: over.discard(w); rij.append(w)
    b.free(); return n
def kader(o): q = [o.matrix_world @ Vector(c) for c in o.bound_box]; return [min(v[i] for v in q) for i in range(3)], [max(v[i] for v in q) for i in range(3)]
HEEL = inhoud(fig)
def kies(o):
    bpy.context.view_layer.update()
    for x in bpy.context.view_layer.objects:
        if x is not None: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
def weg(voor):
    for o in [o for o in bpy.data.objects if o.name not in voor]: bpy.data.objects.remove(o, do_unlink=True)
    fig.hide_set(False)
def plaats(mm):
    """Cursor mm in de bovenarm, dan de knop Place joint. Geeft (romp, arm, gegevens) of (None, None, reden)."""
    voor = {o.name for o in bpy.data.objects}; kies(fig)
    x = AS.orthogonal().normalized(); m = Matrix.Identity(4)
    for i, v in enumerate((x, AS.cross(x).normalized(), AS)): m.col[i][:3] = v
    m.col[3][:3] = SCHOUDER + AS * mm
    sc.cursor.rotation_mode = "QUATERNION"; sc.cursor.matrix = m
    try: uitslag = bpy.ops.click_joints.plaats()
    except RuntimeError as e: weg(voor); return None, None, str(e).strip()[:200]
    bpy.context.view_layer.update()
    ab = {o["cj_deel"]: o for o in bpy.data.objects if o.name not in voor and o.get("cj_deel") in ("A", "B")}
    if set(ab) != {"A", "B"}: weg(voor); return None, None, f"geen twee delen ({uitslag})"
    romp, arm = ab["A"], ab["B"]; (rl, rh), (al, ah) = kader(romp), kader(arm)
    bereik = [round(float(g), 1) for g in arm.get("cj_buig_graden", [])]
    g = dict(mm=mm, passing=arm.get("cj_passing"), wand_mm=round(float(arm.get("cj_wand_mm", -1)), 2), kogel_mm=round(2 * float(arm["cj_kogel_r"]), 2), hoek=int(arm["cj_hoek"]),
             bereik=bereik, inhoud=round((inhoud(romp) + inhoud(arm)) / HEEL, 4), stukken=[stukken(romp), stukken(arm)], duur_s=arm.get("cj_duur_s"), solver=arm.get("cj_solver"))
    mis = []
    if not (rh[2] > p["head"].z and rl[2] < 3 and rh[0] > 30): mis.append("romp mist hoofd, voeten of linkerarm")
    if not (ah[0] < 0 and al[2] < HAND.z and ah[2] < p["neck"].z): mis.append("arm is niet precies de hele rechterarm")
    if g["stukken"] != [1, 1]: mis.append("los stukje")
    if not 0.97 < g["inhoud"] < 1.01: mis.append("model verloren of dubbel")
    if g["passing"] not in ("groen", "oranje"): mis.append("passing " + str(g["passing"]))
    if mis: weg(voor); return None, None, "; ".join(mis) + " " + json.dumps(g)
    return romp, arm, g
def goed(g): return g["passing"] == "groen" and g["kogel_mm"] >= 10 and min(g["bereik"] or [0]) >= 15
beste, klaar = None, None
for mm in (3.0, 3.5, 2.5, 4.0, 4.5, 2.0, 5.0, 5.5, 6.0):   # 3 mm: net buiten de borst, boven het witte pantser (11 mm)
    voor = {o.name for o in bpy.data.objects}; romp, arm, g = plaats(mm)
    log(f"plek {mm} mm: {g}")
    if romp is None: continue
    if goed(g): klaar = (romp, arm, g); break
    punt = (g["passing"] == "groen", min(g["bereik"] or [0]) >= 15, g["kogel_mm"])
    if beste is None or punt > beste[0]: beste = (punt, mm)
    weg(voor)
if klaar is None:
    if beste is None: stop("geen enkele plek gaf precies twee goede delen")
    log(f"geen plek haalt alles (groen, kogel 10 mm, 15 graden); de beste is {beste[1]} mm, kijk of dit goed genoeg is"); klaar = plaats(beste[1])
romp, arm, g = klaar
if romp is None: stop(f"de beste plek lukte de tweede keer niet: {g}")

# ---------- herkenbaar maken voor atelier.py ----------
for o, naam in ((romp, "Figuur torso"), (arm, "Figuur right upper arm")): o.name = o.data.name = naam; o["cj_figuur"] = "Figuur"
fig.hide_set(True); fig.hide_render = True; bpy.context.view_layer.update()
delen = [o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()]
if sorted(o.name for o in delen) != ["Figuur right upper arm", "Figuur torso"]: stop(f"atelier zou dit zien: {[o.name for o in delen]}")
mist = [k for k in ("cj_figuur", "cj_soort", "cj_centrum", "cj_as", "cj_hoek", "cj_kogel_r") if k not in arm]
if mist or arm["cj_soort"] != "KOGEL": stop(f"eigenschappen missen of geen kogel: {mist} {arm.get('cj_soort')}")
g.update(versie=VERSIE, centrum=[round(c, 2) for c in arm["cj_centrum"]], as_=[round(c, 3) for c in arm["cj_as"]], delen=[o.name for o in delen])
os.makedirs(os.path.dirname(os.path.abspath(UIT)), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=UIT); log("uitslag " + json.dumps(g)); log("KLAAR")
