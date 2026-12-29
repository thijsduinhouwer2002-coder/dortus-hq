import bpy,sys,os,time,traceback,json,subprocess,math
STAP=sys.argv[-1]
sys.path.insert(0,'/tmp/w/addons'); import click_joints; click_joints.register()
UIT=os.environ['UIT']; os.makedirs(UIT,exist_ok=True); BW,BH=1080,1920
P=bpy.context.preferences; P.view.show_splash=False; P.view.ui_scale=float(os.environ.get('UI','1.9')); P.view.show_tooltips=False; P.view.smooth_view=0; P.view.show_developer_ui=False; P.use_preferences_save=False
W=bpy.context.window_manager.windows[0]
def area(): return next(a for a in W.screen.areas if a.type=='VIEW_3D')
def reg(t): return next(r for r in area().regions if r.type==t)
def foto(n):
    with bpy.context.temp_override(window=W): bpy.ops.wm.redraw_timer(type='DRAW_WIN_SWAP',iterations=1)
    subprocess.run(['ffmpeg','-v','error','-y','-f','x11grab','-draw_mouse','0','-video_size',f'{BW}x{BH}','-i',os.environ['DISPLAY'],'-frames:v','1','-q:v','2',f'{UIT}/{n}.jpg'],check=True)
def ev(t,v,x,y,**k): W.event_simulate(type=t,value=v,x=int(x),y=int(y),**k)
def zweef(x,y): ev('MOUSEMOVE','NOTHING',x,W.height-y); yield .3
def klik(x,y):
    y=W.height-y; ev('MOUSEMOVE','NOTHING',x,y); yield .15
    ev('LEFTMOUSE','PRESS',x,y); yield .12
    ev('LEFTMOUSE','RELEASE',x,y); yield .35
def kijk(doel,afst,rot):
    from mathutils import Euler,Vector
    r=area().spaces.active.region_3d; r.view_perspective='PERSP'; r.view_location=Vector(doel); r.view_distance=afst; r.view_rotation=Euler([math.radians(x) for x in rot]).to_quaternion(); area().tag_redraw()
def begin():
    s=area().spaces.active; s.clip_end=20000; s.clip_start=1; s.overlay.show_cursor=False; s.lens=70
    if len([a for a in W.screen.areas if a.type=="PROPERTIES"]):
     with bpy.context.temp_override(window=W,area=area(),region=reg("WINDOW")): bpy.ops.screen.screen_full_area()
    yield .6
    area().spaces.active.show_region_ui=True; yield .5
exec(open(STAP).read()); G=film()
def tik():
    try: return next(G) or .1
    except StopIteration: print('OPNAME KLAAR',flush=True)
    except Exception: traceback.print_exc()
    sys.stdout.flush(); os._exit(0)
bpy.app.timers.register(tik,first_interval=1.5)
