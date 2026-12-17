import bpy,sys,os,numpy as np,math
from mathutils import Matrix
sys.path.insert(0,os.path.abspath(sys.argv[sys.argv.index('--')+1]))
from click_bind import kern
fix=kern.schoen_los
import inspect
src=inspect.getsource(fix)
start=src.index('    if not wortel')
end=src.index('    W = W.copy()')
ns=vars(kern).copy()
exec(src[:start]+ '    if not voeten: return W\n'+src[end:],ns)
origineel=ns['schoen_los']
def meet(obj,W,arm,botten):
    ref=fix(obj,W,arm,botten)
    a,m=arm.matrix_world.copy(),obj.matrix_world.copy()
    def verschil(X,Y):
        d=np.abs(X-Y).sum(axis=1)/2
        return [int((d>0.01).sum()),round(float(d.max()),5)]
    oud=origineel(obj,W.copy(),arm,botten)
    assert np.isfinite(ref).all()
    assert np.allclose(ref.sum(axis=1), W.sum(axis=1),atol=1e-5)
    out=[np.array_equal(W,ref),np.array_equal(oud,ref),verschil(W,ref)]
    for angle in (90,180,360):
        rot=Matrix.Rotation(math.radians(angle),4,'X')
        arm.matrix_world=rot@a
        obj.matrix_world=rot@m
        out.append(verschil(ref,fix(obj,W,arm,botten)))
    arm.matrix_world=a
    obj.matrix_world=m
    print('PROEF',os.path.basename(path),obj.name,len(W),out,flush=True)
    return ref
kern.schoen_los=meet
for path in sys.argv[sys.argv.index('--')+2:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if path.endswith('.fbx'): bpy.ops.import_scene.fbx(filepath=os.path.abspath(path),use_anim=False)
    else: bpy.ops.import_scene.gltf(filepath=os.path.abspath(path),bone_heuristic='TEMPERANCE')
    arm=next(o for o in bpy.context.scene.objects if o.type=='ARMATURE')
    arm.animation_data_clear()
    for bone in arm.pose.bones: bone.matrix_basis.identity()
    bpy.context.view_layer.update()
    meshes=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.find_armature()==arm]
    for o in meshes:
        mw=o.matrix_world.copy()
        o.parent=None
        o.matrix_world=mw
        for mod in list(o.modifiers):
            if mod.type=='ARMATURE': o.modifiers.remove(mod)
        o.vertex_groups.clear()
    print('RESULT',path,kern.bind(meshes,arm).get('lege_punten'),flush=True)
