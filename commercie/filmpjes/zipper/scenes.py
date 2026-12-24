"""Scenes voor de Zipper Anything-film. scenes.py <scene> <uit> [--proef f,f] [--deel k/n] [--klein] [--samples n]"""
import os, sys, math
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fruit as FR
import film as Z
import numpy as np, bpy, time
from mathutils import Vector
soepel = Z.soepel

def banaan():
    ob = FR.banaan()
    t = time.time()
    n, mod = Z.rits(ob, dict(inside="COPY", inside_color=(.93, .70, .33, 1), teeth="METAL", metal="GOLD", slider="TAB",
                            tape_color=(.02, .02, .025, 1), lining_color=(.90, .70, .30, 1), scale=WAARDE.get("scale", 1.2), width=WAARDE.get("width", 1.0)))
    print("REKENTIJD", time.time() - t, len(ob.data.polygons), flush=True)
    cam = Z.studio((.20, .50, .66), (0, -9, .5), (0, 0, 0), 60, min(v.co.z for v in ob.data.vertices) - .01)
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.size == 4:
            o.data.color, o.data.energy = (1, .90, .78), 330
    def stap(f):
        Z.zet(n, mod, Open=soepel(f, -8, 62))                       # 150 beelden = 5 seconden op 30
        a = .30 + .30 * f / 150
        ver = 7.6 if STAAND else 11.2
        Z.richt(cam, (ver * math.sin(a), .5 - ver * math.cos(a), 1.0), (0, .25, .12))
    return stap, 150

def meloen():
    ob, vlees = FR.meloen(2), FR.vruchtvlees()
    n, mod = Z.rits(ob, dict(inside="OBJECT", inside_object=vlees, teeth="METAL", metal="GOLD", slider="TAB",
                            tape_color=(.02, .02, .025, 1), lining_color=(.80, .88, .62, 1), width=1.2, scale=.85))
    print("LOS", [o.name for o in bpy.data.objects], flush=True); vlees.hide_render = True
    for o in bpy.data.objects:
        if o.name.startswith('Watermelon Inside'):
            o.location, o.scale = (0, 0, 0), (.93,) * 3               # met de hand passend gezet
    cam = Z.studio((.93, .66, .30), (0, -9, .5), (0, 0, 0), 60, -1.0)
    def stap(f):
        Z.zet(n, mod, Open=soepel(f, -8, 56))
        a = .16 + .22 * f / 96
        Z.richt(cam, (8.2 * math.sin(a), -8.2 * math.cos(a), 2.2), (0, 0, 0))
    return stap, 96
STAAND = os.environ.get("STAAND") == "1"
WAARDE = {k[2:]: float(v) for k, v in os.environ.items() if k.startswith("W_")}
Z.SCENES.update(banaan=banaan, meloen=meloen)
if __name__ == "__main__":
    if STAAND:                                                       # 1080x1920, zet de maat vlak voor het renderen
        def maat(s, *a):
            s.render.resolution_x, s.render.resolution_y = (540, 960) if "--klein" in sys.argv else (1080, 1920)
        bpy.app.handlers.persistent(maat)
        oud = Z.SCENES["banaan"]
        def staand():
            st, n = oud()
            def f2(f):
                maat(bpy.context.scene)
                st(f)
            return f2, n
        Z.SCENES["banaan"] = staand
    Z.main(); sys.stdout.flush(); os._exit(0)
