from mathutils import Vector
def vrij():
    s=area().spaces.active; s.shading.type='MATERIAL'; s.shading.studiolight_background_alpha=0; s.shading.use_scene_world=False; s.show_region_toolbar=False; s.show_gizmo=False; s.overlay.show_text=False; s.show_region_tool_header=False
    s.overlay.show_relationship_lines=False
def paneel(aan):
    s=area().spaces.active; s.show_region_ui=aan
# with the panel open the figure sits in the left half of the window
def links(u,g): 
    import math
    d=585+30*u; a=math.radians(g); k=62*u; kijk((k*math.cos(a),k*math.sin(a),150-8*u),d,(86,0,g))

def film():
    b=bpy.data.objects['Body']; a=bpy.data.objects['Armature']; e=lambda t:t*t*(3-2*t)
    yield from begin(); vrij(); paneel(False)
    for o in bpy.context.selected_objects: o.select_set(False)
    links(0,165); yield 30
    for i in range(24): links(0,165+22*i/23); yield .02; foto(f'a{i:02d}'); yield .02
    a.hide_set(False); a.select_set(True)
    for i in range(22): links(0,188+16*i/21); yield .02; foto(f'b{i:02d}'); yield .02
    a.select_set(False); b.select_set(True); bpy.context.view_layer.objects.active=b
    paneel(True); reg('UI').active_panel_category='Click Joints'
    for i in range(12): links(e(i/11),204+28*e(i/11)); yield .05; foto(f'c{i:02d}'); yield .02
    yield from zweef(300,1200); foto('d0')
    x,y=800,373; yield from zweef(x,y); foto('d1')
    ev('LEFTMOUSE','PRESS',x,W.height-y); yield .12; foto('d2')
    t=time.time(); ev('LEFTMOUSE','RELEASE',x,W.height-y); yield 2
    print('KLAAR NA',time.time()-t); foto('n0'); yield 3; foto('n1')
    for o in bpy.data.objects: print('OB',o.name,o.type,o.hide_get(),[round(v) for v in o.dimensions],o.get('cj_soort'),o.get('cj_lid'))
    print('REP',[k for k in bpy.context.scene.click_joints.keys()])
    bpy.ops.wm.save_as_mainfile(filepath='/tmp/w/figs/O_klaar.blend',copy=True); yield 1
