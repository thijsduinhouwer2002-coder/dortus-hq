"""Echte schermfoto van het paneel, in Blender met venster (xvfb). Wordt gestart door de workflow."""
import os
import subprocess
import sys
import bpy

UIT = sys.argv[-1]
stap = 0


def view():
    w = bpy.context.window_manager.windows[0]
    a = max((a for a in w.screen.areas if a.type == 'VIEW_3D'), key=lambda a: a.width)
    return w, a, next(r for r in a.regions if r.type == 'WINDOW')


def foto(n):
    # van het scherm zelf: de eigen schermfoto van Blender is zwart zonder echte videokaart
    bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=3)
    subprocess.run(['import', '-window', 'root', os.path.join(UIT, n + '.png')], check=False)


def ga():
    global stap
    stap += 1
    w, a, r = view()
    with bpy.context.temp_override(window=w, area=a, region=r):
        if stap == 1:
            for o in list(bpy.data.objects):
                bpy.data.objects.remove(o)
            a.spaces.active.show_region_ui = True
            a.spaces.active.shading.type = 'SOLID'
            a.spaces.active.shading.color_type = 'MATERIAL'
            bpy.ops.mesh.primitive_cube_add(size=1)
            o = bpy.context.object
            o.name = 'Crate'
            o.scale = (1.4, 1, 1)
            m = bpy.data.materials.new('Wood')
            m.diffuse_color = (.35, .16, .06, 1)
            o.data.materials.append(m)
            b = o.modifiers.new('b', 'BEVEL')
            b.width = .04
        elif stap == 2:
            for q in a.regions:
                if q.type == 'UI':
                    try:
                        q.active_panel_category = 'Mimic'
                    except (AttributeError, TypeError) as e:
                        print('tab', e)
            bpy.ops.view3d.view_axis(type='FRONT')
            bpy.ops.view3d.view_orbit(angle=.4, type='ORBITRIGHT')
            bpy.ops.view3d.view_orbit(angle=.25, type='ORBITUP')
            bpy.ops.view3d.view_selected()
        elif stap == 4:
            foto('1-voor')
            print(bpy.ops.mimic.make())
        elif stap == 5:
            bpy.context.scene.frame_set(10)
            bpy.ops.view3d.view_selected()
        elif stap == 7:
            foto('2-na')
            s = bpy.context.scene.mimic
            s.eyes = 5                     # de schuif moet het monster vanzelf opnieuw bouwen
            s.style = 'VOID'
        elif stap == 10:
            foto('3-schuif')
            print('SCHUIF OK' if 'eye_5' in bpy.context.object.data.bones else 'SCHUIF FOUT')
            for hoe in ({'window': w}, {'window': w, 'screen': w.screen, 'area': a}, {}):
                try:
                    with bpy.context.temp_override(**hoe):
                        bpy.ops.ed.undo()
                    print('ONGEDAAN gelukt met', list(hoe))
                    break
                except RuntimeError as e:
                    print('ongedaan', list(hoe), e)
        elif stap == 12:
            foto('4-ongedaan')
            print('NA ONGEDAAN', [o.name for o in bpy.data.objects], bpy.context.scene.mimic.eyes)
            print('KLAAR SCHERM')
            bpy.ops.wm.quit_blender()
            return None
    return 1.0


bpy.app.timers.register(ga, first_interval=2.0)
