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


def tong(rig):
    """Laagste punt van de tong over alle clips, als deel van de hoogte."""
    ob = mesh_van(rig)
    vg = {g.index for g in ob.vertex_groups if g.name.startswith('tongue')}
    ids = [v.index for v in ob.data.vertices if any(g.group in vg for g in v.groups)]
    if not ids:
        return 0
    zet(rig, 'Disguise', 0)
    vloer, hoog = punten(ob)[:, 2].min(), np.ptp(punten(ob), axis=0).max()
    laag = 9
    for c in ('Idle', 'Wake', 'Hop', 'Chomp', 'Hurt', 'Hide', 'Death'):
        for d in np.linspace(0, 1, 9):
            zet(rig, c, d)
            laag = min(laag, (punten(ob)[ids, 2].min() - vloer) / hoog)
    return laag


def zakt(rig):
    """Hoe diep het hele monster in de vloer zakt, over alle clips."""
    ob = mesh_van(rig)
    zet(rig, 'Disguise', 0)
    vloer, hoog = punten(ob)[:, 2].min(), np.ptp(punten(ob), axis=0).max()
    diep = 0
    for c in ('Idle', 'Wake', 'Hop', 'Chomp', 'Hurt', 'Hide', 'Death'):
        for d in np.linspace(0, 1, 9):
            zet(rig, c, d)
            diep = max(diep, (vloer - punten(ob)[:, 2].min()) / hoog)
    return diep


def keur(naam, rig, streng=True):
    ob = mesh_van(rig)
    me = ob.data
    if streng:
        t = tong(rig)
        ok(naam + ': tong boven de vloer', t > -.01, f'{t:.1%}')
        d = zakt(rig)
        ok(naam + ': zakt niet in de vloer', d < .015, f'{d:.1%}')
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
    def zwaar_vol(bm):                              # veel kleine vlakken die niemand kan zien
        bmesh.ops.create_cube(bm, size=1)
        for i in range(12):
            bmesh.ops.create_icosphere(bm, subdivisions=5, radius=.1, matrix=Matrix.Translation(((i % 4) * .22 - .33, (i // 4) * .22 - .22, .05)))
    def stoel_poot(bm):                             # poot begint in de zitting en komt er boven uit
        kubus((1, 1, .2), (0, 0, .5))(bm)
        kubus((.1, .1, 1), (.3, .3, .95))(bm)
        kubus((.1, .1, 1), (-.3, .3, .95))(bm)
    return {'zwaar en vol': zwaar_vol, 'stijl uit zitting': stoel_poot, 'kubus': kubus(), 'cilinder': cil, 'kegel': kegel, 'bol': bol, 'open kom': kom, 'open doos': open_doos, 'dunne stoel': stoel, 'zwaar model': zwaar}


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
            ok('GLB: een materiaal voor al het vlees', len(kop['materials']) == 2 and len(kop['meshes'][0]['primitives']) == 2, [m['name'] for m in kop['materials']])
            ok('GLB: niets blijft achter', not bpy.data.images and len(bpy.data.meshes) == 2, len(bpy.data.meshes))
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


def binnenkant():
    """In de open bek mag geen stuk van een poot of inhoud hangen."""
    leeg()
    r = maak(mesh_ob('z', vormen()['stijl uit zitting']))
    ob = mesh_van(r[0])
    zet(r[0], 'Disguise', 0)
    me = ob.data
    nmat = len(me.materials) - 8
    vlees = [f for f in me.polygons if f.material_index >= nmat]
    h = np.mean([f.center.z for f in vlees])
    n = sum(1 for f in me.polygons if f.material_index < nmat and abs(f.center.x) < .4 and f.center.y > .2 and f.center.y < .4 and abs(f.normal.z) < .1 and abs(f.center.z - h) < .04)
    ok('stijl uit zitting: niets in de bek', n == 0, n)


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


def stukken(ob, groep):
    """Hoeveel losse stukken van het voorwerp hangen aan dit bot, en hoe groot is elk?"""
    me = ob.data
    gi = ob.vertex_groups[groep].index
    nmat = len(me.materials) - 8
    ouder = {}

    def top(a):
        while ouder.setdefault(a, a) != a:
            a = ouder[a]
        return a
    sleutel = [tuple(round(x, 4) for x in v.co) for v in me.vertices]
    for f in me.polygons:
        if f.material_index < nmat and me.vertices[f.vertices[0]].groups[0].group == gi:
            for v in f.vertices:
                ouder[top(sleutel[v])] = top(sleutel[f.vertices[0]])
    uit = {}
    for k in list(ouder):
        uit.setdefault(top(k), []).append(k)
    return [np.array(q) for q in uit.values()]


def meubels():
    """Gewone spelmeubels die in versie 1.0 misgingen (keuring van 24 december)."""
    def poten(b, d, h, t):
        return [((t, t, h), (x * (b / 2 - t), y * (d / 2 - t), h / 2)) for x in (-1, 1) for y in (-1, 1)]

    def uit(*delen):
        return lambda bm: [kubus(s, p)(bm) for s, p in delen]
    tafel = uit(((1.6, .8, .05), (0, 0, .73)), *poten(1.6, .8, .71, .06))
    kruk = uit(((.42, .42, .05), (0, 0, .62)), *poten(.42, .42, .6, .05))
    kast = uit(((.04, .3, 1.8), (-.43, 0, .9)), ((.04, .3, 1.8), (.43, 0, .9)), ((.86, .02, 1.8), (0, .14, .9)),
               *[((.84, .28, .03), (0, 0, z)) for z in (.03, .45, .9, 1.35, 1.78)])
    for n, m, breed in (('tafel', tafel, 1.6), ('kruk', kruk, .42), ('open kast', kast, .86)):
        leeg()
        r = maak(mesh_ob(n, m))
        ok(n + ': gelukt', len(r) == 1)
        keur(n, r[0])
        ob = mesh_van(r[0])
        tand = {g.index for g in ob.vertex_groups if g.name.startswith('teeth')}
        x = [v.co.x for v in ob.data.vertices if v.groups[0].group in tand]
        ok(n + ': bek over de volle breedte', x and max(x) - min(x) > .8 * breed, max(x) - min(x) if x else 0)
        ok(n + ': twee ogen', 'eye_2' in r[0].data.bones)
        if n != 'open kast':
            ok(n + ': poten heel, blad open', all(q[:, 2].max() > .3 for q in stukken(ob, 'body')) and all(q[:, 2].min() > .3 for q in stukken(ob, 'jaw')))
    # mouwen: hangen alleen aan de schouder, dus gaan heel mee omhoog
    leeg()
    jas = mesh_ob('jas', uit(((.6, .4, 1), (0, 0, .5)), ((.12, .12, .7), (-.5, 0, .55)), ((.12, .12, .7), (.5, 0, .55)), ((1.1, .12, .1), (0, 0, .92))))
    r = maak(jas)[0]
    st = stukken(mesh_van(r), 'jaw')
    ok('jas: mouwen heel aan de bovenkant', sum(q[:, 2].min() < .25 and abs(q[:, 0]).min() > .4 for q in st) == 2, [q[:, 2].min() for q in st])
    # oor van een mok: zit aan beide helften, dus wordt doorgesneden en netjes dicht gemaakt
    leeg()
    def mok(bm):
        kubus((.8, .8, 1), (0, 0, .5))(bm)
        for s, p in (((.3, .1, .1), (.5, 0, .85)), ((.3, .1, .1), (.5, 0, .15)), ((.1, .1, .8), (.65, 0, .5))):
            kubus(s, p)(bm)
    r = maak(mesh_ob('mok', mok), smile=0)[0]
    ob = mesh_van(r)
    nmat = len(ob.data.materials) - 8
    dop = [f for f in ob.data.polygons if f.material_index < nmat and abs(f.normal.z) > .99 and .3 < f.center.z < .8]
    ok('mok: oor dicht aan beide kanten', abs(sum(f.area for f in dop) - 2 * .01) < 1e-3, sum(f.area for f in dop))
    # letters
    leeg()
    obs = [mesh_ob(f'L{i}', kubus((.8 if i else 1.2, .3, 1), (i * 1.3, 0, 0))) for i in range(3)]
    r = maak(*obs, together=True)[0]
    ok('losse delen ernaast blijven heel', sum(abs(np.ptp(q[:, 2]) - 1) < 1e-3 for q in stukken(mesh_van(r), 'body')) == 2)
    # kist met een deksel als kind
    for klik in ('romp', 'deksel', 'beide'):
        leeg()
        a, b = mesh_ob('romp', kubus((1.4, 1, .6), (0, 0, .3))), mesh_ob('deksel', kubus((1.4, 1, .3), (0, 0, .75)))
        b.parent = a
        bpy.context.view_layer.update()
        r = maak(*{'romp': [a], 'deksel': [b], 'beide': [a, b]}[klik])
        ok(f'kist met deksel, {klik} aangeklikt: een monster met beide delen', len(r) == 1 and len(r[0].mimic_sources) == 2, len(r))
        ok(f'kist met deksel, {klik}: beide verborgen', a.hide_get() and b.hide_get())
        bpy.ops.mimic.back()
        ok(f'kist met deksel, {klik}: beide terug', not a.hide_get() and not b.hide_get())
    # meer tegelijk: ieder een eigen gezicht, en een schuif verandert alleen wat je versleept
    leeg()
    obs = [mesh_ob(f'K{i}', kubus((1.4, 1, 1), (i * 3, 0, 0))) for i in range(5)]
    kies(*obs)
    S = bpy.context.scene.mimic
    bpy.ops.mimic.make()
    rs = [o for o in bpy.context.selected_objects if o.get('mimic')]
    ok('vijf tegelijk: vijf kleuren', len({r['mimic_settings']['style'] for r in rs}) == 5, len(rs))
    a, b = rs[0], rs[1]
    oud, S.live = dict(b['mimic_settings']), False
    kies(b)
    S.smile = .123
    bpy.ops.mimic.rebuild()
    nu = dict(bpy.context.object['mimic_settings'])
    ok('schuif op een andere mimic verandert alleen die ene instelling', {k for k in nu if nu[k] != oud[k]} == {'smile'}, {k for k in nu if nu[k] != oud[k]})
    b = bpy.context.object
    kies(a)
    bpy.ops.mimic.load()
    kies(b)
    bpy.ops.mimic.rebuild()
    ok('uiterlijk kopieren met het pipet', dict(bpy.context.object['mimic_settings']) == dict(a['mimic_settings']))
    # de naam blijft bij opnieuw bouwen, dus ook de naam van het bestand
    naam = bpy.context.object.name
    for _ in range(3):
        bpy.ops.mimic.random()
        g = bpy.context.object
        ok('naam blijft na Surprise Me', g.name == naam and mesh_van(g).name == g['mimic_mesh'], g.name)
        ok('namen van de clips blijven', all(q.name.endswith('_' + c) for c, q in clips.of_rig(g).items()), [q.name for q in clips.of_rig(g).values()])
    leeg()
    kies(*[mesh_ob(f'K{i}', kubus((1.4, 1, 1), (i * 3, 0, 0))) for i in range(3)])
    bpy.context.scene.mimic.mix = False
    bpy.ops.mimic.make()
    ok('uitgezet: allemaal gelijk', len({r['mimic_settings']['style'] for r in bpy.context.selected_objects}) == 1)
    # een dunne zitting: het tandvlees blijft in de plank
    leeg()
    def stoel(bm):
        for s, p in (((1, 1, .12), (0, 0, .5)), ((1, .1, .5), (0, .45, 1.0)), ((.1, .1, .44), (0, 0, .22)), ((.1, .1, .3), (0, .45, .7))):
            kubus(s, p)(bm)
    r = maak(mesh_ob('stoel', stoel))[0]
    ob = mesh_van(r)
    keel = {i for f in ob.data.polygons if ob.data.materials[f.material_index].name.startswith('Mimic') and 'Throat' in ob.data.materials[f.material_index].name for i in f.vertices}
    ok('stoel: keel komt niet door de zitting', keel and all(.44 < ob.data.vertices[i].co.z < .56 for i in keel), len(keel))
    ok('stoel: heeft ogen', sum(b.name.startswith('eye') for b in r.data.bones) >= 2)
    # licht genoeg
    leeg()
    ob = mesh_ob('Kist', kubus((1.4, 1, 1)))
    for d, top in (('LOW', 1800), ('MEDIUM', 4500)):
        r = maak(ob, detail=d)[0]
        ok(f'{d}: hooguit {top} driehoeken', r['mimic_tris'] <= top, r['mimic_tris'])
        print('  driehoeken', d, r['mimic_tris'])
        bpy.ops.mimic.back()


if os.environ.get('MIMIC_MODELLEN'):
    modellen(os.environ['MIMIC_MODELLEN'])
else:
    meubels()
    binnenkant()
    alles()
print(f'KLAAR: {len(fout)} FOUT, {goed} goed, Blender {bpy.app.version_string}')
