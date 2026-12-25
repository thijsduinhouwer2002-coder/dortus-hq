import math
import bmesh
import bpy
from mathutils import Matrix
from mathutils.bvhtree import BVHTree


def sphere(radius):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=radius)
    return bpy.context.object


def add_boolean(obj, operation, tool):
    mod = obj.modifiers.new("Boolean", 'BOOLEAN')
    mod.solver = 'EXACT'
    mod.operation = operation
    mod.object = tool


def build(angle):
    """太さ 16 mm の円柱を、ボール側と受け側に分ける。angle: 円柱を Z 軸まわりに回す角度（度）"""
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj)

    bpy.ops.mesh.primitive_cylinder_add(radius=8, depth=60)  # 初期設定の 32 頂点
    ball_side = bpy.context.object
    ball_side.rotation_euler.z = math.radians(angle)

    ball = sphere(4.0)
    socket = sphere(4.2)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=2, depth=12, location=(0, 0, -6))
    neck = bpy.context.object
    bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=8.5, radius2=2.9, depth=10.5,
                                    location=(0, 0, -6.75))
    entrance = bpy.context.object
    seam_small = sphere(8.9)
    seam_large = sphere(9.1)
    bpy.ops.mesh.primitive_cube_add(size=100, location=(0, 0, 50.01))
    box = bpy.context.object

    socket_side = ball_side.copy()
    socket_side.data = ball_side.data.copy()
    bpy.context.collection.objects.link(socket_side)

    add_boolean(box, 'UNION', seam_small)
    add_boolean(ball_side, 'DIFFERENCE', box)
    add_boolean(ball_side, 'DIFFERENCE', seam_large)
    add_boolean(ball_side, 'UNION', ball)
    add_boolean(ball_side, 'UNION', neck)
    add_boolean(socket_side, 'INTERSECT', box)
    add_boolean(socket_side, 'DIFFERENCE', socket)
    add_boolean(socket_side, 'DIFFERENCE', entrance)
    for tool in (ball, socket, neck, entrance, seam_small, seam_large, box):
        tool.hide_set(True)  # 隠してもブーリアンは効く
    bpy.context.view_layer.update()
    return ball_side, socket_side


def evaluated(obj):
    """モディファイアー適用後の形を、ワールド座標の BMesh で返す"""
    ev = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    bm = bmesh.new()
    bm.from_mesh(ev.to_mesh())
    ev.to_mesh_clear()
    bm.transform(obj.matrix_world)
    return bm


def report(label, obj):
    bm = evaluated(obj)
    bad = sum(1 for e in bm.edges if not e.is_manifold)
    z = [v.co.z for v in bm.verts]
    bmesh.ops.triangulate(bm, faces=bm.faces)
    volume = bm.calc_volume(signed=True)
    bm.free()
    print(f"{label}: 非多様体エッジ {bad} / 体積 {volume:.0f} / z {min(z):.2f}..{max(z):.2f}")


def touches(a, b):
    trees = []
    for obj in (a, b):
        bm = evaluated(obj)
        bmesh.ops.triangulate(bm, faces=bm.faces)
        trees.append(BVHTree.FromBMesh(bm))
        bm.free()
    return bool(trees[0].overlap(trees[1]))


def tilt(obj, degrees, angle):
    """ボールの中心（原点）を軸に、X 軸まわりに傾ける"""
    obj.matrix_world = (Matrix.Rotation(math.radians(degrees), 4, 'X')
                        @ Matrix.Rotation(math.radians(angle), 4, 'Z'))
    bpy.context.view_layer.update()


# 落とし穴 1：0° と 1° を比べる
for angle in (0, 1):
    ball_side, socket_side = build(angle)
    report(f"円柱 {angle}° ボール側", ball_side)

# 落とし穴 2：ブーリアンを残したまま傾ける
for degrees in (20, 25, 27, 60):
    tilt(socket_side, degrees, 1)
    print(f"変換前 {degrees}°: ぶつかる = {touches(ball_side, socket_side)}")

# メッシュに変換してから傾ける
tilt(socket_side, 0, 1)
bpy.ops.object.select_all(action='DESELECT')
ball_side.select_set(True)
socket_side.select_set(True)
bpy.context.view_layer.objects.active = socket_side
bpy.ops.object.convert(target='MESH')
for degrees in (20, 25, 27, 60):
    tilt(socket_side, degrees, 1)
    print(f"変換後 {degrees}°: ぶつかる = {touches(ball_side, socket_side)}")
