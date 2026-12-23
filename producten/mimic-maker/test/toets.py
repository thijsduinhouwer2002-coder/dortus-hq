"""Toetsen voor Mimic Maker. Draai: blender -b --factory-startup --python test/toets.py   (of met python en de bpy-module)
Extra eigen modellen: zet MIMIC_MODELLEN op een map met .glb of .gltf bestanden."""
import glob
import json
import math
import os
import random
import struct
import sys
import tempfile
import time
import bpy
import bmesh
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.environ.get('MIMIC_MAP', os.path.dirname(HIER)))
import mimic_maker                                                   # noqa: E402
from mimic_maker import build, clips                                 # noqa: E402

fout, goed = [], 0


def ok(wat, waar, extra=''):
    global goed
    if waar:
        goed += 1
    else:
        fout.append(wat)
        print('FOUT', wat, extra, flush=True)


def leeg():
    mimic_maker_aan = hasattr(bpy.types.Scene, 'mimic')
    if mimic_maker_aan:
        mimic_maker.unregister()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    mimic_maker.register()


def kies(*obs):
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[-1]


def mesh_ob(naam, maak):
    me = bpy.data.meshes.new(naam)
    bm = bmesh.new()
    maak(bm)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def kubus(s=(1, 1, 1), p=(0, 0, 0)):
    return lambda bm: bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation(p) @ Matrix.Diagonal((*s, 1)))


def punten(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = ev.to_mesh()
    a = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get('co', a)
    ev.to_mesh_clear()
    a = a.reshape(-1, 3)
    m = np.array(ob.matrix_world)
    return a @ m[:3, :3].T + m[:3, 3]


def mesh_van(rig):
    return next(c for c in rig.children if c.type == 'MESH')


def zet(rig, clip, deel):
    a = clips.of_rig(rig)[clip]
    clips.show(bpy.context, rig, a)
    f = a.frame_end * deel
    bpy.context.scene.frame_set(int(f), subframe=f % 1)
    bpy.context.view_layer.update()


def zichtbaar(rig):
    """Vermomd: hoeveel van de nieuwe punten zijn van buiten te zien?"""
    ob = mesh_van(rig)
    p = punten(ob)
    me = ob.data
    nmat = len(me.materials) - 8
    oud, nieuw = [], set()
    for f in me.polygons:
        if f.material_index < nmat:
            oud.append(tuple(f.vertices))
        else:
            nieuw.update(f.vertices)
    t = BVHTree.FromPolygons([Vector(q) for q in p], oud)
    size = np.ptp(p, axis=0).max()
    dirs = [Vector(d).normalized() for d in ((1, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 1, 0), (.6, -1, .3), (-.6, -1, .3), (.8, .8, .2), (-.8, .8, .2), (0, -1, .6), (.3, -1, .1), (-.3, -1, .1))]
    ids = list(nieuw)[::7]
    n = 0
    for i in ids:
        q = Vector(p[i])
        for d in dirs:
            if t.ray_cast(q + d * size * 1e-5, d, size * 4)[0] is None:
                n += 1
                break
    return n / max(1, len(ids))


def keur(naam, rig, streng=True):
    ob = mesh_van(rig)
    me = ob.data
    ok(naam + ': gewichten', all(v.groups and len(v.groups) <= 4 and abs(sum(g.weight for g in v.groups) - 1) < 1e-4 for v in me.vertices))
    ok(naam + ': acht clips', set(clips.of_rig(rig)) == {c[0] for c in clips.CLIPS})
    ok(naam + ': getallen heel', np.isfinite(punten(ob)).all())
    for c, _, lus in clips.CLIPS:
        if lus:
            zet(rig, c, 0)
            a = punten(ob)
            zet(rig, c, 1)
            ok(f'{naam}: {c} loopt rond', np.abs(a - punten(ob)).max() < 2e-3 * np.ptp(a, axis=0).max(), np.abs(a - punten(ob)).max())
    for van, naar in (('Disguise', 'Wake'), ('Wake', 'Idle'), ('Hop', 'Idle'), ('Chomp', 'Idle'), ('Hurt', 'Idle'), ('Hide', 'Disguise')):
        zet(rig, van, 1)
        a = punten(ob)
        zet(rig, naar, 0)
        g = np.ptp(a, axis=0).max()
        ok(f'{naam}: {van} sluit aan op {naar}', np.abs(a - punten(ob)).max() < 5e-3 * g, np.abs(a - punten(ob)).max() / g)
    zet(rig, 'Disguise', 0)
    z = zichtbaar(rig)
    if streng:
        ok(naam + ': vermomd niets te zien', z < .01, f'{z:.1%}')
    zet(rig, 'Idle', 0)
    return z


def maak(*obs, **kw):
    s = bpy.context.scene.mimic
    s.live = False
    for k, v in kw.items():
        setattr(s, k, v)
    kies(*obs)
    r = bpy.ops.mimic.make()
    return [o for o in bpy.context.selected_objects if o.get('mimic')] if r == {'FINISHED'} else []


# --------------------------------------------------- vormen
def vormen():
    def cil(bm): bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=.5, radius2=.5, depth=1.2)
    def kegel(bm): bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=.6, radius2=.05, depth=1.2)
    def bol(bm): bmesh.ops.create_icosphere(bm, subdivisions=3, radius=.5)
    def kom(bm):                                    # open, zonder dikte
        bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=.5)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > .1], context='VERTS')
    def open_doos(bm):
        kubus()(bm)
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z > .9], context='FACES')
    def stoel(bm):
        kubus((1, 1, .12), (0, 0, .5))(bm)
        kubus((1, .1, 1), (0, .45, 1))(bm)
        for x in (-.45, .45):
            for y in (-.45, .45):
                kubus((.05, .05, .5), (x, y, .25))(bm)
    def zwaar(bm): bmesh.ops.create_icosphere(bm, subdivisions=7, radius=.5)
    return {'kubus': kubus(), 'cilinder': cil, 'kegel': kegel, 'bol': bol, 'open kom': kom, 'open doos': open_doos, 'dunne stoel': stoel, 'zwaar model': zwaar}


def alles():
    for n, m in vormen().items():
        leeg()
        ob = mesh_ob(n, m)
        voor = punten(ob)
        t = time.time()
        r = maak(ob)
        dt = time.time() - t
        ok(n + ': gelukt', len(r) == 1)
        if not r:
            continue
        ok(n + ': snel genoeg', dt < 20, dt)
        z = keur(n, r[0], streng=n not in ('open kom', 'open doos'))
        ok(n + ': origineel gelijk en verborgen', np.array_equal(voor, punten(ob)) and ob.hide_get() and ob.hide_render)
        print(f'  {n}: {dt:.2f} s, vermomd zichtbaar {z:.1%}', flush=True)

    # plaats, draaiing, schaal
    leeg()
    ob = mesh_ob('Scheef', kubus((1, .7, .8)))
    ob.matrix_world = Matrix.Translation((5, -3, 2)) @ Matrix.Rotation(.7, 4, 'Z') @ Matrix.Diagonal((-2, 3, .5, 1))
    bpy.context.view_layer.update()
    voor = punten(ob)
    r = maak(ob)[0]
    zet(r, 'Disguise', 0)
    na = punten(mesh_van(r))
    ok('schaal niet toegepast: zelfde plek en maat', np.abs(voor.min(0) - na.min(0)).max() < 1e-3 and np.abs(voor.max(0) - na.max(0)).max() < 1e-3, (voor.min(0), na.min(0)))
    keur('schaal niet toegepast', r)
    for s, n in ((1e-3, 'heel klein'), (1e4, 'heel groot')):
        leeg()
        ob = mesh_ob(n, kubus((s, s, s)))
        keur(n, maak(ob)[0])
    for fr, as_, teken in (('-Y', 1, -1), ('+Y', 1, 1), ('+X', 0, 1), ('-X', 0, -1)):
        leeg()
        r = maak(mesh_ob('Kant', kubus((1, 1, 1))), front=fr)[0]
        zet(r, 'Idle', 0)
        p = punten(mesh_van(r))
        ok(f'voorkant {fr}: tong hangt daar', (p[:, as_] * teken).max() > .55 and abs((-p[:, as_] * teken).max()) < .75, (p.min(0), p.max(0)))

    # kapot maken
    leeg()
    vl = mesh_ob('Vlak', lambda bm: bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=1))
    ok('plat vlak: nette melding', maak(vl) == [])
    ok('plat vlak: blijft zichtbaar', not vl.hide_get())
    leeg()
    e = bpy.data.objects.new('Leeg', bpy.data.meshes.new('Leeg'))
    bpy.context.scene.collection.objects.link(e)
    ok('lege mesh: nette melding', maak(e) == [])
    leeg()
    bpy.ops.object.empty_add()
    ok('empty: knop staat uit', not bpy.ops.mimic.make.poll())
    leeg()
    ob = mesh_ob('Rare naam: ❤ "x"/\\\'] ' + 'lang' * 12, kubus())
    r = maak(ob)[0]
    keur('rare naam', r)
    with tempfile.TemporaryDirectory() as d:
        bpy.context.scene.mimic.folder = d
        ok('rare naam: export', bpy.ops.mimic.export() == {'FINISHED'} and len(os.listdir(d)) == 1)
    leeg()
    bpy.ops.object.text_add()
    t = bpy.context.object
    t.data.extrude = .2
    t.rotation_euler.x = math.pi / 2
    bpy.context.view_layer.update()
    ok('tekst: gelukt', len(maak(t)) == 1)

    # veel tegelijk, samen, twee keer klikken, opnieuw, terug
    leeg()
    obs = [mesh_ob(f'P{i}', kubus((1, 1, 1), (i * 2, 0, 0))) for i in range(4)]
    r = maak(*obs)
    ok('vier tegelijk', len(r) == 4)
    ok('twee keer klikken doet niets extra', not bpy.ops.mimic.make.poll())
    leeg()
    obs = [mesh_ob('A', kubus()), mesh_ob('B', kubus((1.2, 1.2, .2), (0, 0, .6)))]
    ok('losse delen als een voorwerp', len(maak(*obs, together=True)) == 1)
    s = bpy.context.scene.mimic
    r = bpy.context.object
    n0 = (len(bpy.data.objects), len(bpy.data.actions), len(bpy.data.armatures))
    r.location.x += 3
    bpy.context.view_layer.update()
    plek = r.matrix_world.copy()
    for i in range(3):
        s.eyes, s.style = 5, 'VOID'
        ok('opnieuw bouwen', bpy.ops.mimic.rebuild() == {'FINISHED'})
    r = bpy.context.object
    ok('opnieuw: niets blijft achter', n0 == (len(bpy.data.objects), len(bpy.data.actions), len(bpy.data.armatures)), (n0, len(bpy.data.objects), len(bpy.data.actions)))
    ok('opnieuw: zelfde plek', max(abs(a - b) for x, y in zip(plek, r.matrix_world) for a, b in zip(x, y)) < 1e-5)
    ok('opnieuw: vijf ogen', 'eye_5' in r.data.bones)
    echt = random.Random
    for q in range(16):
        mimic_maker.random.Random = lambda q=q: echt(q)      # elke keer dezelfde zestien
        bpy.ops.mimic.random()
        keur(f'verrassing {q}', bpy.context.object)
    mimic_maker.random.Random = echt
    bpy.ops.mimic.back()
    ok('terug naar het voorwerp', not obs[0].hide_get() and not [o for o in bpy.data.objects if o.get('mimic')] and not bpy.data.actions)

    # uitersten van alle schuiven
    for kw in (dict(smile=1, lips=2.5, mouth_depth=2, opening=1.8, tooth_size=2, tooth_count=2, tongue_size=2, eyes=12, eye_size=2),
               dict(smile=-1, lips=.3, mouth_depth=0, opening=.4, tooth_size=.3, tooth_count=.4, tongue_size=.4, eyes=1, eye_size=.4),
               dict(teeth='NONE', tongue=False, eyes=0), dict(auto_height=False, height=.08), dict(auto_height=False, height=.92)):
        leeg()
        r = maak(mesh_ob('Uiterst', vormen()['cilinder']), **kw)
        ok(f'uiterste {list(kw.items())[:2]}', len(r) == 1)
        if r:
            keur(f'uiterste {list(kw.items())[:2]}', r[0], streng=False)

    # export en weer openen
    for soort in ('GLB', 'FBX'):
        leeg()
        ob = mesh_ob('Kist', kubus((1.4, 1, 1)))
        bpy.context.scene.render.fps = 24
        r = maak(ob, front='+X')[0]          # ook dan kijkt het bestand gewoon naar voren
        r.location = (4, 0, 0)
        bpy.context.view_layer.update()
        terug = np.array(r.matrix_world.inverted())
        mt = {}
        for c in ('Idle', 'Chomp', 'Wake', 'Hop'):
            for deel in (.25, .5):
                zet(r, c, deel)
                mt[c, deel] = punten(mesh_van(r)) @ terug[:3, :3].T + terug[:3, 3]
        voor = (len(bpy.data.actions), len(r.animation_data.nla_tracks), r.location.copy())
        d = tempfile.mkdtemp()
        s = bpy.context.scene.mimic
        s.folder, s.kind = d, soort
        kies(r)
        ok(soort + ': bewaard', bpy.ops.mimic.export() == {'FINISHED'})
        ok(soort + ': scene ongewijzigd', voor == (len(bpy.data.actions), len(r.animation_data.nla_tracks), r.location.copy()))
        pad = os.path.join(d, os.listdir(d)[0])
        if soort == 'GLB':
            with open(pad, 'rb') as b:
                n = struct.unpack('<I', b.read(20)[12:16])[0]
                kop = json.loads(b.read(n))
            ok('GLB: namen in het bestand', [a['name'] for a in kop['animations']] == [c[0] for c in clips.CLIPS], [a['name'] for a in kop['animations']])
        leeg()
        bpy.context.scene.render.fps = 24
        (bpy.ops.import_scene.gltf if soort == 'GLB' else bpy.ops.import_scene.fbx)(filepath=pad)
        r2 = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
        m2 = next(o for o in bpy.data.objects if o.type == 'MESH' and o.find_armature() == r2)
        namen = {a.name.split('|')[1 if soort == 'FBX' and '|' in a.name else 0].split('_')[0].split('.')[0]: a for a in bpy.data.actions}
        ok(soort + ': acht clips met nette namen', {c[0] for c in clips.CLIPS} <= set(namen), list(namen))
        for (c, deel), p in mt.items():
            a = next((x for n, x in namen.items() if n == c), None)
            if not a:
                continue
            for t in r2.animation_data.nla_tracks:
                t.mute = True
            r2.animation_data.action = a
            if hasattr(a, 'slots') and len(a.slots):
                r2.animation_data.action_slot = a.slots[0]
            n = round({q[0]: q[1] for q in clips.CLIPS}[c] * 24)
            f = a.frame_range[0] + n * deel
            bpy.context.scene.frame_set(int(f), subframe=f % 1)
            q = punten(m2)
            # de lezer mag punten splitsen: elk punt van toen moet er nog zijn
            from mathutils.kdtree import KDTree
            k = KDTree(len(q))
            for i, x in enumerate(q):
                k.insert(x, i)
            k.balance()
            af = max(k.find(x)[2] for x in p[::11])
            ok(f'{soort}: {c} op {deel} staat gelijk', af < .012, round(af, 4))


def modellen(map_):
    for f in sorted(glob.glob(os.path.join(map_, '**', '*.gl*'), recursive=True)):
        if not f.endswith(('.glb', '.gltf')):
            continue
        leeg()
        n = os.path.basename(f).split('.')[0]
        bpy.ops.import_scene.gltf(filepath=f)
        obs = [o for o in bpy.context.scene.objects if o.type == 'MESH']
        r = maak(*obs, together=True)
        ok(n + ': gelukt', len(r) == 1)
        if r:
            print(f'  {n}: vermomd zichtbaar {keur(n, r[0], streng=False):.1%}', flush=True)


if os.environ.get('MIMIC_MODELLEN'):
    modellen(os.environ['MIMIC_MODELLEN'])
else:
    alles()
print(f'KLAAR: {len(fout)} FOUT, {goed} goed, Blender {bpy.app.version_string}')
