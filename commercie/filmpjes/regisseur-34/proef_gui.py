# Proef Regisseur 28 nov 2026: echte Shift + rechtsklik (xdotool) in Blender 5.3.0 met interface onder Xvfb 1080x1920, dan de preset (PRE=SHOULDER/ELBOW/KNEE) op de Knight-STL. Uitslag in voorlees.md.
import bpy, math, subprocess, sys, os
from mathutils import Vector, Quaternion
from bpy_extras.view3d_utils import location_3d_to_region_2d
ST={"i":0}
def gebied():
    w=bpy.context.window_manager.windows[0]
    a=[a for a in w.screen.areas if a.type=="VIEW_3D"][0]
    return w,a
def stap():
    i=ST["i"]; ST["i"]+=1
    sc=bpy.context.scene
    w,a=gebied(); r=[r for r in a.regions if r.type=="WINDOW"][0]; rv=a.spaces.active.region_3d
    if i==0:
        bpy.ops.extensions.package_install_files(filepath="/tmp/click_joints_betaald.zip", repo="user_default", enable_on_install=True)
        for o in list(sc.objects): bpy.data.objects.remove(o)
        sc.unit_settings.system="METRIC"; sc.unit_settings.scale_length=0.001; sc.unit_settings.length_unit="MILLIMETERS"
        bpy.ops.wm.stl_import(filepath="/tmp/r34/stl/figure.stl")
        a.spaces.active.clip_start=0.5; a.spaces.active.clip_end=100000
        return 1.0
    if i==1:
        el=float(os.environ.get("EL","15")); az=float(os.environ.get("AZ","90"))
        rv.view_perspective="PERSP"
        rv.view_rotation=Quaternion((0,0,1),math.radians(az))@Quaternion((1,0,0),math.radians(90-el))
        rv.view_location=Vector((float(os.environ.get("SX","34")),5.8,float(os.environ.get("SZ","170")))); rv.view_distance=float(os.environ.get('DIST','420')); a.tag_redraw()
        with bpy.context.temp_override(window=w):
            bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP', iterations=1)
        return 1.0
    if i==2:
        tgt=Vector((float(os.environ.get("SX","34")),float(os.environ.get("SY","5.8")),float(os.environ.get("SZ","173.5"))))
        q=location_3d_to_region_2d(r,rv,tgt)
        X=int(w.x+r.x+q.x); Y=int(w.y+w.height-(r.y+q.y))
        print("GUI scherm",X,Y,flush=True)
        subprocess.run(["xdotool","mousemove",str(X),str(Y)])
        subprocess.run(["xdotool","mousemove",str(X+3),str(Y+2)])
        return 0.5
    if i==3:
        subprocess.run(["xdotool","keydown","Shift_L"]); return 0.3
    if i==4:
        subprocess.run(["xdotool","mousedown","3"]); return 0.1
    if i==5:
        subprocess.run(["xdotool","mouseup","3"]); return 0.3
    if i==6:
        subprocess.run(["xdotool","keyup","Shift_L"]); subprocess.run(["import","-window","root","/tmp/r34/gui0.png"]); return 0.5
    if i==7:
        c=sc.cursor
        print("GUI cursor",[round(v,1) for v in c.location],"z",[round(v,2) for v in c.matrix.col[2].xyz],"as_bron",sc.click_joints.as_bron,flush=True)
        ob=bpy.data.objects[0]; ob.select_set(True); bpy.context.view_layer.objects.active=ob
        with bpy.context.temp_override(window=w,area=a,region=r):
            try:
                res=bpy.ops.click_joints.plaats_preset(deel=os.environ.get("PRE","SHOULDER"))
            except Exception as e: res=str(e)
        print("GUI shoulder",res,[o.name for o in sc.objects],flush=True)
        f=sys.modules[[m for m in sys.modules if m.endswith("click_joints.betaald.figuur")][0]]
        for o in sc.objects:
            if o.get("cj_deel"): print("GUI deel",o.name,o.get("cj_deel"),[f.regel(r) for r in f.lees(o)],"passing",o.get("cj_passing"),"dims",[round(d) for d in o.dimensions],flush=True)
        print("GUI actief",bpy.context.view_layer.objects.active.name,flush=True)
        subprocess.run(["import","-window","root","/tmp/r34/gui.png"])
        return 0.5
    bpy.ops.wm.quit_blender()
bpy.app.timers.register(stap, first_interval=2.0)
