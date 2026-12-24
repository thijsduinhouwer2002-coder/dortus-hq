"""Echt Blender-venster klaarzetten met Click Cuts en de helm; voert daarna python uit <werkmap>/opdracht.py uit.
Xvfb :9 1920x1080; blender --gpu-backend opengl --python scherm.py -- <click_cuts.zip> <helm.blend> <werkmap>"""
import bpy, os, sys, traceback
ZIP, HELM, W = sys.argv[sys.argv.index("--") + 1:][:3]
def v3():
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            if a.type == "VIEW_3D":
                return w, a, next(r for r in a.regions if r.type == "UI"), next(r for r in a.regions if r.type == "WINDOW")
def start():
    p = bpy.context.preferences; p.view.ui_scale = 1.45; p.view.show_splash = False
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    s = bpy.context.scene
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", .001, "MILLIMETERS"
    with bpy.data.libraries.load(HELM) as (a, b): b.objects = ["Helmet"]
    s.collection.objects.link(b.objects[0]); b.objects[0].select_set(False); bpy.context.view_layer.objects.active = None
    w, a, ui, hoofd = v3()
    with bpy.context.temp_override(window=w, area=a, region=hoofd): bpy.ops.screen.screen_full_area()
    print("KLAAR", flush=True)
def lus():
    p = f"{W}/opdracht.py"
    if os.path.exists(p):
        t = open(p).read(); os.remove(p)
        try: exec(compile(t, p, "exec"), globals())
        except Exception: traceback.print_exc()
        print("GEDAAN", flush=True)
    return .1
bpy.app.timers.register(start, first_interval=1.5); bpy.app.timers.register(lus, first_interval=4, persistent=True)
