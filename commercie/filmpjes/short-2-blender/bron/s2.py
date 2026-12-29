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
    b=bpy.data.objects['Body']; a=bpy.data.objects['Armature']
    yield from begin(); vrij(); paneel(False); yield .6
    links(0,180); [o.select_set(False) for o in bpy.context.selected_objects]; yield 30; foto('p0')
    a.hide_set(False); b.select_set(False); [o.select_set(o==a) for o in bpy.data.objects if not o.hide_get()]; links(0,200); yield .4; foto('p1')
    for o in bpy.context.selected_objects: o.select_set(False)
    b.select_set(True); bpy.context.view_layer.objects.active=b
    paneel(True); reg('UI').active_panel_category='Click Joints'; links(1,232); yield .6; foto('p2')
