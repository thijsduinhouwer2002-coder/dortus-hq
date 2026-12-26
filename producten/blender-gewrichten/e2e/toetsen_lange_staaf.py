"""Toets: Place joint op een lange, gladde staaf of kegel (keuring Pro 1.2.31, 25 dec).

los_stuk.kwijt telde huid die de boolean 0,10 tot 0,16 mm verlegt als verdwenen; 55 van 160 gewone staven van 300 en 400 mm
kregen geen gewricht ("Part of the model would disappear"), in 1.2.30 geen enkele.
Gebruik: blender -b --factory-startup --python e2e/toetsen_lange_staaf.py -- <zip>"""
import os
import sys

import bpy

LENGTES = (200, 300, 400)
PLEKKEN = (20, 25, 35, 50, 65, 75, 80)  # procent van de lengte


def main():
    bpy.ops.extensions.package_install_files(filepath=os.path.abspath(sys.argv[-1]), repo="user_default", enable_on_install=True)
    sc, fout, n = bpy.context.scene, 0, 0
    sc.click_joints.as_bron = "CURSOR"
    for top in (0.012, 0.009):  # staaf en kegel
        for mm in LENGTES:
            for plek in PLEKKEN:
                for o in list(bpy.data.objects):
                    bpy.data.objects.remove(o)
                bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=0.012, radius2=top, depth=mm / 1000)
                ob = bpy.context.object
                sc.cursor.matrix = ob.matrix_world.copy()
                sc.cursor.location = (0, 0, mm / 1000 * (plek / 100 - 0.5))
                n += 1
                try:
                    goed = bpy.ops.click_joints.plaats() == {"FINISHED"} and not ob.get("cj_weigering")
                except RuntimeError as e:
                    goed, ob["cj_weigering"] = False, str(e)
                if not goed:
                    fout += 1
                    print(f"[staaf] FOUT {mm} mm, top {top * 1000:g} mm, {plek}%: {ob.get('cj_weigering')}", flush=True)
    print(f"[staaf] KLAAR {fout} FOUT van {n}", flush=True)
    os._exit(1 if fout else 0)


main()
