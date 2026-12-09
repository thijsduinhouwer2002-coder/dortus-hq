"""Toets 9 dec (scharnier_buig.py): Place hinge op de elleboog van de MakeHuman-mens (CC0), 300 mm hoog. In rust
staat de linkerelleboog 47 graden gebogen. As-bron View direction, kijk langs de as waarom de elleboog buigt
(bovenarm x onderarm), cursor zonder rotatie (Z omhoog) in het midden van de doorsnede van de elleboog.
Gemeten 9 dec (Blender 4.2.23, Pro 1.2.19): geweigerd met "Tight: too little limb past this joint ... Try a spot
further from the end", ook gespiegeld (de stralen langs -Z verlaten de arm na 8,5 tot 12,8 mm). Met 1.2.20
(lidas uit de vorm): geplaatst, 0 tot 135 graden.
Eisen: (a) FINISHED; (b) twee gesloten delen; (c) bereik minstens 130 graden; (d) de melding zegt dat de lidas
uit de vorm komt; (e) de lidas van de delen ligt binnen 15 graden (keuring 9 dec, kan 5; gemeten 0,1) van de looprichting van de arm door de elleboog
(richting bovenarm plus richting onderarm).
Gebruik: blender -b --factory-startup --python e2e/toetsen_mens_buig.py -- <betaalde zip> <base.obj>
Uitslag: regels [cj-mens-buig], laatste regel "KLAAR n FOUT"."""
import importlib
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

os.environ["CJ_HOOGTE"] = "300"
HIER = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HIER, "proef_mens.py"), encoding="utf-8").read().replace("\nmain()\n", "\n")
M = {"__name__": "proef_mens", "__file__": os.path.join(HIER, "proef_mens.py")}
exec(compile(_src, "proef_mens.py", "exec"), M)
A = M["A"]
FOUT = [0]


def check(ok, t):
    print(f"[cj-mens-buig] {'OK' if ok else 'FOUT'} {t}", flush=True)
    FOUT[0] += 0 if ok else 1


def midden(ob, p, L):
    b = bmesh.new()
    b.from_mesh(ob.data)
    b.transform(ob.matrix_world)
    r = bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=p, plane_no=L)
    vs = [v.co.copy() for v in r["geom_cut"] if isinstance(v, bmesh.types.BMVert) and (v.co - p).length < 15]
    b.free()
    return sum(vs, Vector()) / len(vs) if vs else p


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    A["installeer"](args[0])
    A["leeg"]()
    ob, punten = M["laad_mens"](args[1])
    A["actief"](ob)
    bpy.ops.click_joints.maak_gesloten()
    n = bpy.context.view_layer.objects.active
    if n is not ob:
        bpy.data.objects.remove(ob)
        ob = n
    naam = ob.name
    el, hand, sch = punten["l-elbow"], punten["l-hand"], punten["l-shoulder"]
    boven, onder = (el - sch).normalized(), (hand - el).normalized()
    hoek = math.degrees(boven.angle(onder))
    check(35 < hoek < 60, f"linkerelleboog in rust {hoek:.1f} graden gebogen")
    bis = (boven + onder).normalized()
    kijk = boven.cross(onder).normalized()
    p = midden(ob, el, bis)
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.uit_elkaar, inst.as_bron = 0.2, False, "KIJK"
    m = Matrix.Translation(p)
    c = bpy.context.scene.cursor
    c.rotation_mode = "QUATERNION"
    c.matrix = m
    A["actief"](ob)
    try:
        r = bpy.ops.click_joints.plaats_scharnier(stand="135", kijk_richting=tuple(kijk), kijk_omhoog=(0, 0, 1))
    except RuntimeError as e:
        r = f"fout {str(e).strip()[:200]}"
    delen = [o for o in bpy.context.scene.objects if o.get("cj_soort") == "SCHARNIER" and o.get("cj_bron") == naam]
    a = next((o for o in delen if o.get("cj_deel") == "A"), None)
    check(r == {"FINISHED"} and len(delen) == 2, f"Place hinge op de elleboog: {r}, weigering {ob.get('cj_weigering')}")
    if a is None:
        return
    ges = importlib.import_module("bl_ext.user_default.click_joints.gesloten")
    buig = importlib.import_module("bl_ext.user_default.click_joints.betaald.scharnier_buig")
    check(all(ges.is_gesloten(o)[0] for o in delen), "twee gesloten delen")
    bereik = a.get("cj_bereik_graden") or 0
    check(bereik >= 130, f"bereik {bereik}")
    check(buig.MELDING in (a.get("cj_melding") or ""), f"melding: {a.get('cj_melding')}")
    L = Vector(a["cj_as"])
    afw = math.degrees(min(L.angle(bis), L.angle(-bis)))
    check(afw < 15, f"lidas {afw:.1f} graden van de looprichting van de arm (bovenarm plus onderarm)")


main()
print(f"[cj-mens-buig] KLAAR {FOUT[0]} FOUT", flush=True)
