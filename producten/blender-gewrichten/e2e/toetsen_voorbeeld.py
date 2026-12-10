"""0.1.8: knop "Load sample character" (click_joints.voorbeeld), aangeroepen vanuit test_achtergrond.

1. Het paneel tekent de knop in stap 1 (bron van paneel.py), de operator bestaat en heeft de tekst van de knop.
2. In de scene in meters (standaard van Blender) en in de mm-scene: één nieuw object "Sample character", actief en
   als enige geselecteerd, op de 3D-cursor, 100 tot 140 mm groot (dus geen schaalwaarschuwing), gesloten (elke rand
   twee vlakken, volume groter dan 0), hooguit 120.000 driehoeken; cursor, eenheden en instellingen onveranderd; geen
   hulpobject of hulpmesh achtergebleven.
3. Place joint werkt erop: elleboog (cursor in de onderarm, as langs de arm, Axis 3D cursor, Auto) en knie zoals na
   Shift + rechtsklik (punt op de voorkant van de knie, kijker van voren, Axis View direction): elk twee gesloten
   delen en geen rode passing.
Ruimt alles op wat het maakte en eindigt in de mm-scene."""
import inspect

import bpy
from mathutils import Vector

import figuren
from hulp import addon, delen, gesloten_delen, log, meting, stap, u, weg


LAAD_S = [0.0]


def _nieuw(label):
    voor = set(bpy.data.objects)
    meshes_voor = set(bpy.data.meshes)
    cursor = bpy.context.scene.cursor.location.copy()
    eenheid = (bpy.context.scene.unit_settings.scale_length, bpy.context.scene.unit_settings.length_unit)
    inst = bpy.context.scene.click_joints
    instellingen = (inst.as_bron, inst.kogel_auto, inst.speling_mm, inst.soort)
    import time
    t0 = time.perf_counter()
    r = bpy.ops.click_joints.voorbeeld()
    LAAD_S[0] = time.perf_counter() - t0
    nieuw = [o for o in bpy.data.objects if o not in voor]
    stap(f"voorbeeld {label}: uitslag FINISHED ({r})", r == {"FINISHED"})
    stap(f"voorbeeld {label}: precies één nieuw object ({[o.name for o in nieuw]})", len(nieuw) == 1)
    if len(nieuw) != 1:
        return None
    ob = nieuw[0]
    stap(f"voorbeeld {label}: geen hulpmesh achtergebleven",
         [m.name for m in bpy.data.meshes if m not in meshes_voor] == [ob.data.name])
    stap(f"voorbeeld {label}: naam Sample character", ob.name.startswith("Sample character"))
    stap(f"voorbeeld {label}: actief en als enige geselecteerd", bpy.context.view_layer.objects.active is ob
         and [o for o in bpy.context.view_layer.objects if o.select_get()] == [ob])
    stap(f"voorbeeld {label}: op de 3D-cursor", (ob.location - cursor).length < 1e-6)
    stap(f"voorbeeld {label}: cursor, eenheden en instellingen onveranderd",
         (bpy.context.scene.cursor.location - cursor).length < 1e-9
         and eenheid == (bpy.context.scene.unit_settings.scale_length, bpy.context.scene.unit_settings.length_unit)
         and instellingen == (inst.as_bron, inst.kogel_auto, inst.speling_mm, inst.soort))
    schaal = addon("schaal")
    maat = schaal.maat_mm(ob, bpy.context.scene)
    driehoeken = sum(len(p.vertices) - 2 for p in ob.data.polygons)
    fout, vol = meting(ob)
    log(f"VOORBEELD {label}: maat {maat:.1f} mm, afmetingen {[round(d / u(), 1) for d in ob.dimensions]} mm, "
        f"driehoeken {driehoeken}, foute_randen {fout}, volume {vol:.0f} mm3")
    stap(f"voorbeeld {label}: 100 tot 140 mm en geen schaalwaarschuwing",
         100.0 <= maat <= 140.0 and not schaal.buiten_bereik(ob, bpy.context.scene))
    stap(f"voorbeeld {label}: gesloten (foute randen {fout}, volume {vol:.0f})", fout == 0 and vol > 0)
    stap(f"voorbeeld {label}: hooguit 120.000 driehoeken ({driehoeken})", driehoeken <= 120000)
    return ob


def _place(label, ob, punt_mm, as_richting, as_bron, kijk=(0, 0, 0)):
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.soort, inst.as_bron, inst.kogel_auto, inst.uit_elkaar = 0.2, "KOGEL", as_bron, True, False
    figuren.zet_cursor(ob.location + Vector(punt_mm) * u(), as_richting)
    figuren.maak_actief(ob)
    try:
        r = bpy.ops.click_joints.plaats(kijk_richting=tuple(kijk))
    except RuntimeError as e:
        r = f"fout {str(e).strip()[:160]}"
    lijst = delen()
    rood = [o for o in bpy.context.scene.objects if o.get("cj_passing") == "rood" and o.get("cj_bron") == ob.name]
    a = next((o for o in lijst if o.get("cj_deel") == "A"), None)
    log(f"VOORBEELD {label}: uitslag {r}, delen {len(lijst)}, passing {a.get('cj_passing') if a else None}, "
        f"kogel {round(2 * a['cj_kogel_r'] / u(), 2) if a else None} mm, wand {a.get('cj_wand_mm') if a else None} mm")
    gesloten_delen(f"voorbeeld {label}", lijst)
    stap(f"voorbeeld {label}: geen rode passing", not rood and a is not None and a.get("cj_passing") != "rood")
    weg(lijst + rood)
    for o in list(bpy.context.scene.objects):
        if o.get("cj_bron") == ob.name:
            weg([o])


def alles():
    paneel = addon("paneel")
    bron_paneel = inspect.getsource(paneel.CLICK_JOINTS_PT_paneel.draw)
    stap("voorbeeld: knop bovenaan het paneel, vóór stap 1 (0.1.9)",
         0 <= bron_paneel.find('operator("click_joints.voorbeeld"') < bron_paneel.find('"1  Place"'))
    stap("voorbeeld: operator bestaat met tekst Load sample character",
         "voorbeeld" in dir(bpy.ops.click_joints)
         and bpy.ops.click_joints.voorbeeld.get_rna_type().name == "Load sample character")
    for o in list(bpy.context.scene.objects):
        o.hide_set(True)

    figuren.meter_scene()
    bpy.context.scene.cursor.location = (0.3, -0.2, 0.1)
    ob = _nieuw("meters")
    if ob is not None:
        _place("meters elleboog", ob, (46, 0, 80), (1, 0, 0), "CURSOR")
        bron = [o for o in bpy.data.objects if o.name.startswith("Sample character")]
        weg(bron)

    figuren.mm_scene()
    bpy.context.scene.cursor.location = (0, 0, 0)
    # eerst een object weghalen zonder update: de lijst van de view layer gaf toen een lege plek (None), GEZIEN 10 dec
    tijdelijk = bpy.data.objects.new("cj_tijdelijk", None)
    bpy.context.scene.collection.objects.link(tijdelijk)
    bpy.context.view_layer.update()
    bpy.data.objects.remove(tijdelijk)
    ob = _nieuw("mm")
    # keuring Kan 1: actieve collectie uitgesloten: het figuur komt dan in de scene zelf, gesloten en zichtbaar
    uit = bpy.data.collections.new("cj_uitgesloten")
    bpy.context.scene.collection.children.link(uit)
    laag = bpy.context.view_layer.layer_collection.children[uit.name]
    bpy.context.view_layer.active_layer_collection = laag
    laag.exclude = True
    bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children[uit.name]
    extra = _nieuw("uitgesloten collectie")
    stap("voorbeeld uitgesloten collectie: in de scene zelf en zichtbaar",
         extra is not None and extra.name in bpy.context.scene.collection.objects and extra.visible_get())
    if extra is not None:
        weg([extra])
    bpy.data.collections.remove(uit)
    bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection
    if ob is not None:
        figuren.maak_actief(ob)
    if ob is not None:
        # knie: voorkant van het rechterbeen (x = -11, straal 7,5) op z = 26, kijker van voren, zoals Shift + rechtsklik
        raak, punt, _, _ = ob.ray_cast(Vector((-11, -60, 26)) * u(), Vector((0, 1, 0)))
        stap("voorbeeld mm: voorkant van de knie geraakt", raak)
        huid = tuple(punt / u()) if raak else (-11, -7.5, 26)
        import time
        t0 = time.perf_counter()
        _place("mm knie (huid, View direction)", ob, huid, (0, -1, 0), "KIJK", kijk=(0, 1, 0))
        log(f"VOORBEELD TIJD: Place joint op de knie {time.perf_counter() - t0:.1f} s, laden {LAAD_S[0]:.1f} s")
        stap(f"voorbeeld: laden plus eerste gewricht onder 20 s ({LAAD_S[0] + time.perf_counter() - t0:.1f} s, zonder klikken)",
             LAAD_S[0] + time.perf_counter() - t0 < 20.0)
        _place("mm elleboog", ob, (-46, 0, 80), (-1, 0, 0), "CURSOR")
        weg([o for o in bpy.data.objects if o.name.startswith("Sample character")])
