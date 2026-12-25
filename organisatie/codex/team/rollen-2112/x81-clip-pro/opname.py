"""De klik op Figure from rig, echt opgenomen: AvatarSample_G (CC0) in kleur, Click Joints Pro, Blender 5.3 onder Xvfb. Starten met neem_op.sh.
  blender --gpu-backend opengl -p 0 0 1920 1080 avatar.blend --python opname.py -- <uitmap> <pro.zip> <avatar.glb>
Klok, echte X-muis, knoppen lezen en opnemen komen uit commercie/filmpjes/demo-pro/demo.py (in de cloud geslaagd op 14 dec); hier staat alleen een
ander verloop: avatar erin, op 30 cm, aanklikken, een klik op de knop, en dan twee seconden de uitkomst zonder dat de camera beweegt.
Uit: scherm-ruw.ts, muis.txt, film.json. Mist een klik, dan staat dat in `vangnet` en weigert clip.py. De add-on krijgt van dit script geen hulp."""
import os, sys
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5, "commercie", "filmpjes", "demo-pro", "demo.py")
_S = open(_D, encoding="utf-8").read(); _A, _B = "\ndef verloop():", "\n# ================================================================ Quick Start"
for _m in (_A, _B):
    if _S.count(_m) != 1: sys.exit(f"FOUT: demo.py is veranderd, {_m!r} niet precies een keer gevonden")

VERLOOP = '''
def verloop():
    yield from opzet()
    s = bpy.context.scene
    bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
    yield 0.3
    for o in list(s.objects):
        if o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o)
    rig = next(o for o in s.objects if o.type == "ARMATURE")
    bpy.context.view_layer.update()
    pt = [(o.matrix_world @ Vector(c)).z for o in zichtbaar() for c in o.bound_box]
    f_ = 0.300 / (max(pt) - min(pt))
    rig.scale = tuple(v * f_ for v in rig.scale)
    bpy.context.view_layer.update()
    for o in s.objects:
        o.select_set(o is rig or o.parent is rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    for o in s.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    body = bpy.data.objects.get("Body") or max(zichtbaar(), key=lambda o: len(o.data.polygons))
    film["metingen"]["body_m"] = round(body.dimensions.z, 3)
    yield 0.4
    w = rect("WINDOW")
    xzet(w[0] + w[2] // 2, w[1] + w[3] // 2)
    yield 0.3
    toets_combi("Control_L", "space")
    yield 0.8
    teken()
    w = rect("WINDOW")
    xzet(w[0] + w[2] // 2, w[1] + w[3] // 2)
    yield 0.2
    xtoets("n")
    yield 0.6
    for _ in range(12):
        teken()
        if tabblad():
            break
        yield 0.3
    film["metingen"]["tab"] = tabblad()
    yield 0.4
    sp = gebied_3d()[1].spaces.active
    sp.show_gizmo = False
    sp.overlay.show_text = False
    rv = sp.region_3d
    rv.view_location, rv.view_distance, rv.view_rotation = zicht_rechts(zichtbaar(), 1.2, VOOR, 0.5)   # ruimte voor de losse delen
    yield 0.4
    film["metingen"]["ui"], film["metingen"]["weergave"] = rect("UI"), rect("WINDOW")
    w = rect("WINDOW")
    xzet(w[0] + int(w[2] * 0.62), w[1] + int(w[3] * 0.62))
    yield 0.5
    teken()
    begin_opname()
    deel("start")
    yield 0.8
    yield from kies(body)
    deel("gekozen")
    yield 0.6
    q = yield from knop("Figure from rig", vak=rect("UI"), scrol=10)
    q = q and (q[0] + 66, q[1] + 5)          # rechts van de tekst op de knop, dan blijft die leesbaar
    film["metingen"]["knop"] = q
    if q is None:
        film["vangnet"].append("knop Figure from rig niet gevonden")
        return
    yield from naar(q[0], q[1], 0.6)
    yield 0.25
    voor = {o.name for o in s.objects}
    t1 = time.time()
    deel("klik")
    klik()
    yield 1.0 / FPS
    for _ in range(40):                     # de klik komt pas na het volgende beeld bij Blender aan
        if figuur_lijst():
            break
        yield 1.0 / FPS
    film["metingen"]["figuur_s"] = round(time.time() - t1, 1)
    film["metingen"]["gewrichten"] = lijst = figuur_lijst()
    film["metingen"]["delen"] = len(stukken())
    film["metingen"]["uit_elkaar"] = bool(s.click_joints.uit_elkaar)
    px = [q_ for q_ in (scherm_punt(o.matrix_world @ Vector(c)) for o in stukken() for c in o.bound_box) if q_]
    film["metingen"]["figuur_px"] = [min(p_[0] for p_ in px), max(p_[0] for p_ in px), min(p_[1] for p_ in px), max(p_[1] for p_ in px)] if px else None
    if len(lijst) < 8 or not ({o.name for o in s.objects} - voor):
        film["vangnet"].append(f"{len(lijst)} gewrichten na de klik, 8 verwacht")
    deel("klaar")
    yield 2.0
    deel("eind")

'''
_C = _S[:_S.index(_A)] + VERLOOP + _S[_S.index(_B):]
_G = globals(); _G["__file__"] = os.path.abspath(_D)
exec(compile(_C, "demo.py met het verloop van X81", "exec"), _G)
