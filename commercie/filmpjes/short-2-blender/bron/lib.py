import bpy,sys,math,numpy as np
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
def mat(n,rgb,rough=.5,metal=0,attr=False,em=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if em: b.inputs['Emission Color'].default_value=(*rgb,1); b.inputs['Emission Strength'].default_value=em
    if attr:
        a=m.node_tree.nodes.new('ShaderNodeVertexColor'); a.layer_name='verf'; m.node_tree.links.new(a.outputs[0],b.inputs['Base Color'])
    return m
def scene(bg,floor,cam,look,lens=50,maat=300):
    S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=12; S.cycles.use_denoising=True
    S.cycles.max_bounces=3; S.cycles.use_adaptive_sampling=True; S.render.use_persistent_data=True
    S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=540,960,100; S.render.fps=24
    S.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; b1=nt.nodes['Background']; b1.inputs[0].default_value=(.8,.85,.95,1); b1.inputs[1].default_value=.55
    b2=nt.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(*bg,1); lp=nt.nodes.new('ShaderNodeLightPath'); mx=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); nt.links.new(b1.outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
    c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); S.collection.objects.link(c); S.camera=c; c.data.lens=lens; c.data.sensor_fit='VERTICAL'; c.data.clip_end=maat*40
    c.location=cam; c.rotation_euler=(Vector(look)-Vector(cam)).to_track_quat('-Z','Y').to_euler()
    bpy.ops.mesh.primitive_plane_add(size=maat*60); f=bpy.context.object; f.data.materials.append(mat('vloer',floor,.7,em=.45))
    for loc,e,s in (((-1.5,-2,3),9,1.2),((2,-1.2,1.6),4,1.6),((.6,2.2,2.6),8,1)):
        l=bpy.data.lights.new('l','AREA'); l.energy=e*maat*maat; l.size=s*maat
        o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=[x*maat for x in loc]
        o.rotation_euler=(Vector((0,0,maat*.45))-o.location).to_track_quat('-Z','Y').to_euler()
    return S,c
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def uit(t): t=max(0,min(1,t)); return 1-(1-t)**3
def back(t):
    t=max(0,min(1,t)); c=1.9; return 1+(c+1)*(t-1)**3+c*(t-1)**2
