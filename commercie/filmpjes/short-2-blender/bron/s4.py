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
    e=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
    D={o['cj_lid']:o for o in bpy.data.objects if o.type=='MESH' and o.get('cj_lid') and not o.hide_get()}; print('D',sorted(D))
    A=bpy.data.objects['Armature']
    yield from begin(); vrij(); area().spaces.active.show_region_hud=False; paneel(True); reg('UI').active_panel_category='Click Joints'; A.hide_set(True)
    bpy.context.scene.click_joints.toon_bereik=False; links(1,232); yield 25; foto('e_los')
    bpy.context.scene.click_joints.uit_elkaar=False; yield .6
    L0={k:o.location.copy() for k,o in D.items()}
    foto('e_dicht')
    for o in bpy.context.selected_objects: o.select_set(False)
    bpy.context.view_layer.objects.active=None
    paneel(False)
    B=dict(head=(0,0,34),); B['body']=(0,0,0)
    for z,s in (('left',-1),('right',1)):
        B[z+' upper arm']=(s*22,0,0); B[z+' forearm']=(s*50,0,0); B[z+' thigh']=(s*5,0,-26); B[z+' shin']=(s*8,0,-62)
    n=44
    for i in range(n):
        t=i/(n-1); u=e(t/.6)
        for k,o in D.items(): o.location=L0[k]+Vector(B[k])*u+Vector((0,0,22*u))
        links(1-e(t/.35),232-60*e(t)); 
        r=area().spaces.active.region_3d; r.view_distance+=95*u
        yield .03; foto(f'f{i:02d}'); yield .01
