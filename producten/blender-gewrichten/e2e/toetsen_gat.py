"""Toets: Make watertight op een figuur met een gat van een paar mm (Regisseur 2 dec, gratis 0.1.4).

Een tekenpop van 220 mm met een gat van ±3 mm in de dij werd een klont van 1.208 vlakken (108 x 27,5 x 215,5 mm in
plaats van 125,5 x 34,6 x 220) met toch de melding "Watertight copy made". Een STL van een modelsite heeft vaak zo'n
gaatje. Nu dicht gesloten.py ook bij één mesh eerst de gaten, en weigert hij als de kopie veel kleiner uitvalt.

Eisen:
- arm met een gat van straal 1,5 en 3 mm: kopie gesloten, elke zijde minstens 97% van het origineel, en een
  gewricht in de kopie geeft twee gesloten delen;
- vangnet: met het dichten uitgezet (zoals vóór de fix) komt er geen stille klont: of de kopie heeft de goede maat,
  of Make watertight weigert en maakt geen kopie (op deze arm gaf de oude code in 5.3.0 een lege kopie, nu
  "much smaller", en in 5.2.3 een open kopie, "bad edges");
- klont: een remesh die 15% kleiner uitvalt (zoals de tekenpop) geeft "much smaller" en geen kopie, met de raad
  uit Daan #786 (kleinere voxel, Fill Holes met Sides 0);
- losse punt: een gesloten arm met één losse punt 100 mm verderop (OBJ-rommel) geeft een kopie, geen valse
  "much smaller" (Daan #786 kan 2).
Wordt aangeroepen vanuit test_achtergrond.py, in de mm-scene."""
import bmesh
import bpy
from mathutils import Matrix, Vector

import figuren
from hulp import addon, gesloten_delen, log, meting, plaats, stap, weg


def arm_met_gat(naam, straal):
    """Ellipsoïde arm 60 x 12 x 12 mm; alle vlakken binnen straal mm van de bovenkant weg."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=256, v_segments=128, radius=1.0)
    for p in bm.verts:
        p.co = Vector((p.co.x * 30.0, p.co.y * 6.0, p.co.z * 6.0))
    top = Vector((0, 0, 6))
    weg_vlakken = [f for f in bm.faces if (f.calc_center_median() - top).length < straal]
    bmesh.ops.delete(bm, geom=weg_vlakken, context="FACES")
    ob = bpy.data.objects.new(naam, bpy.data.meshes.new(naam))
    bm.to_mesh(ob.data)
    bm.free()
    bpy.context.scene.collection.objects.link(ob)
    return ob, len(weg_vlakken)


def maten(ob):
    return [d for d in ob.dimensions]


def een_gat(straal):
    ob, n = arm_met_gat(f"arm_gat_{straal}", straal)
    voor = maten(ob)
    figuren.maak_actief(ob)
    bpy.context.scene.click_joints.voxel_mm = 0.4
    bpy.ops.click_joints.maak_gesloten()
    kopie = bpy.context.view_layer.objects.active
    fout, vol = meting(kopie)
    na = maten(kopie)
    log(f"GAT {straal} mm: {n} vlakken weg, kopie {kopie.name} {len(kopie.data.polygons)} vlakken, "
        f"maat {[round(d, 1) for d in na]} (was {[round(d, 1) for d in voor]}), foute_randen={fout}")
    stap(f"gat {straal} mm: kopie gesloten", kopie is not ob and fout == 0 and vol > 0)
    stap(f"gat {straal} mm: kopie op ware maat", all(b >= a * 0.97 for a, b in zip(voor, na)))
    lijst = plaats(f"gat {straal} mm", kopie, (0, 0, 0), (1, 0, 0))
    gesloten_delen(f"gat {straal} mm", lijst)
    weg(lijst + [kopie, ob])


def vangnet(straal):
    """Zonder dichten (zoals 0.1.4): nooit een stille klont."""
    g = addon("gesloten")
    oud = g.dicht_mesh
    g.dicht_mesh = lambda me: None
    ob, n = arm_met_gat(f"arm_vangnet_{straal}", straal)
    voor = maten(ob)
    figuren.maak_actief(ob)
    melding = None
    try:
        bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e:
        melding = str(e).strip()
    finally:
        g.dicht_mesh = oud
    nu = bpy.context.view_layer.objects.active
    if nu is ob:
        log(f"VANGNET {straal} mm: geweigerd: {melding}")
        # Weigeren is goed, met welke reden ook: 5.3.0 geeft "much smaller", 5.2.3 "bad edges" (CI 3 dec, GEZIEN).
        stap(f"vangnet {straal} mm: weigert netjes, geen stille kopie", bool(melding) and "Make watertight failed" in melding)
        weg([ob])
    else:
        na = maten(nu)
        log(f"VANGNET {straal} mm: kopie {[round(d, 1) for d in na]} (was {[round(d, 1) for d in voor]})")
        stap(f"vangnet {straal} mm: kopie zonder melding is op ware maat", all(b >= a * 0.92 for a, b in zip(voor, na)))
        weg([nu, ob])


def klont():
    """De remesh valt 15% kleiner uit, zoals bij de tekenpop van de Regisseur: geen stille kopie."""
    g = addon("gesloten")
    oud = g._remesh

    def krimp(*a):
        me = oud(*a)
        me.transform(Matrix.Scale(0.85, 4))
        return me

    g._remesh = krimp
    ob, _ = arm_met_gat("arm_klont", 0.0)
    figuren.maak_actief(ob)
    melding = None
    try:
        bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e:
        melding = str(e).strip()
    finally:
        g._remesh = oud
    nu = bpy.context.view_layer.objects.active
    log(f"KLONT: actief {nu.name}, melding: {melding}")
    stap("klont: weigert met 'much smaller'", bool(melding) and "much smaller" in melding)
    stap("klont: raad noemt kleinere voxel en Sides 0", bool(melding) and "smaller voxel size" in melding
         and "Sides to 0" in melding)
    stap("klont: geen kopie, origineel blijft actief", nu is ob
         and not any(o.get("cj_bron") == ob.name for o in bpy.context.scene.objects))
    weg([ob])


def losse_punt():
    """Een losse punt zonder vlak telt niet mee bij de maat van het origineel."""
    ob, _ = arm_met_gat("arm_losse_punt", 0.0)
    voor = maten(ob)
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.verts.new((100.0, 0.0, 0.0))
    bm.to_mesh(ob.data)
    bm.free()
    figuren.maak_actief(ob)
    bpy.context.scene.click_joints.voxel_mm = 0.4
    melding = None
    try:
        bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e:
        melding = str(e).strip()
    nu = bpy.context.view_layer.objects.active
    na = maten(nu)
    log(f"LOSSE PUNT: actief {nu.name}, maat {[round(d, 1) for d in na]} (arm {[round(d, 1) for d in voor]}), "
        f"melding: {melding}")
    stap("losse punt: kopie gemaakt, geen valse 'much smaller'", nu is not ob and not melding)
    stap("losse punt: kopie op maat van de arm", nu is not ob and all(b >= a * 0.97 for a, b in zip(voor, na)))
    weg([nu, ob] if nu is not ob else [ob])


def alles():
    for straal in (1.5, 3.0):
        een_gat(straal)
    for straal in (1.5, 3.0):
        vangnet(straal)
    klont()
    losse_punt()
