"""0.1.4 (#593, melding Regisseur 30 nov): Place joint na Shift + rechtsklik, aangeroepen vanuit test_achtergrond.

Shift + rechtsklik zet de 3D-cursor op de huid, met de Z-as naar de kijker (keymap orientation VIEW). Daar gaf
Place joint "Too thin here for a ball joint" (Knight en robot, GEZIEN door de Regisseur in Blender 5.3). Nu schuift
de cursor naar het midden van het lid. Nagespeeld met een kijker van voren (+Y), via de verborgen eigenschap
kijk_richting, want in Blender zonder venster is er geen 3D-weergave:
1. Staaf r 6 mm langs X, punt op de voorkant:
   (a) Axis View direction: geplaatst, Good fit, as binnen 3 graden van X, snijpunt binnen 0,3 mm van de as;
   (b) Axis 3D cursor, cursor-Z naar de kijker: idem;
   (c) Axis 3D cursor, cursor-Z langs de staaf maar op de huid: idem (alleen gecentreerd);
   (d) cursor binnen de staaf: niets bijgesteld, snijpunt op de cursor (oud gedrag blijft).
2. Robot van 220 mm (commercie/filmpjes/studio), zonder rig, zoals in de film van de Regisseur: punt op de voorkant
   van de linkerknie met View direction en van de rechterknie met 3D cursor: Good fit, twee gesloten delen,
   snijpunt binnen 3 mm (x, y) van het kniepunt, as binnen 15 graden van omhoog. Ter vergelijking wordt ook de
   oude stand gelogd (zonder kijker, dus zonder bijstellen): dat moet de melding van de Regisseur geven.
3. Schuin kijken (keuring Daan #614, moet 1): staaf r 6 mm langs X (120 mm lang) met View direction, bekeken onder
   20, 45 en 60 graden met de staaf, punt op de huid: geplaatst met de as binnen 10 graden van de staaf, of een
   weigering; nooit een snede in de lengte met Good fit. En de robotknie vanuit een schuin bovenaanzicht
   (kijk (0, 0.8, -0.6)): Good fit, snijpunt binnen 3 mm (x, y) van de knie, as binnen 15 graden van omhoog.
Wist de scene (de robot ruimt alles op), dus als laatste aanroepen."""
import math
import os
import sys

import bpy
from mathutils import Vector

import figuren
from hulp import delen, log, meting, stap, weg

KIJK = Vector((0, 1, 0))
HIER = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.abspath(os.path.join(HIER, "..", "..", "..", "commercie", "filmpjes", "studio"))


def _cursor(punt, z):
    figuren.zet_cursor(punt, z)


def _plaats(ob, as_bron, kijk=KIJK):
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.soort, inst.as_bron, inst.kogel_auto, inst.uit_elkaar = 0.2, "KOGEL", as_bron, True, False
    figuren.maak_actief(ob)
    try:
        r = bpy.ops.click_joints.plaats(kijk_richting=tuple(kijk))
    except RuntimeError as fout:
        r = f"fout {str(fout).strip()[:160]}"
    rood = [o for o in bpy.context.scene.objects if o.name.endswith("_joint_too_thin") and o.get("cj_bron") == ob.name]
    return r, delen(), rood


def _uitslag(label, r, lijst, rood):
    a = next((o for o in lijst if o.get("cj_deel") == "A"), None)
    log(f"HUID {label}: uitslag {r}, delen {len(lijst)}, rood {len(rood)}, passing {a.get('cj_passing') if a else None}, "
        f"kogel {round(2 * a['cj_kogel_r'], 2) if a else None} mm, wand {a.get('cj_wand_mm') if a else None} mm, "
        f"bijgesteld '{a.get('cj_bijgesteld', '') if a else ''}'")
    return a


def _staaf():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    figuren.mm_scene()
    return figuren.staaf("huid_staaf", 6.0)


def staaf():
    naar_kijker = Vector((0, -1, 0))
    gevallen = (("a View direction", "KIJK", naar_kijker), ("b 3D cursor, Z naar de kijker", "CURSOR", naar_kijker),
                ("c 3D cursor, Z langs de staaf", "CURSOR", Vector((1, 0, 0))))
    for label, as_bron, z in gevallen:
        st = _staaf()
        hit = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((2.0, -30.0, 0.37)), KIJK)
        punt = hit[1] if hit[0] else Vector((2.0, -6.0, 0.37))
        _cursor(punt, z)
        r, lijst, rood = _plaats(st, as_bron)
        a = _uitslag(f"staaf {label}", r, lijst, rood)
        ok = r == {"FINISHED"} and len(lijst) == 2 and a is not None
        stap(f"huid staaf {label}: geplaatst, twee delen", ok)
        if not ok:
            continue
        stap(f"huid staaf {label}: Good fit", a.get("cj_passing") == "groen")
        as_ = Vector(a["cj_as"]).normalized()
        hoek = math.degrees(math.acos(min(1.0, abs(as_.x))))
        sp = Vector(a["cj_snijpunt"])
        midden = math.hypot(sp.y, sp.z)
        log(f"HUID staaf {label}: punt {tuple(round(c, 3) for c in punt)}, as {tuple(round(c, 3) for c in as_)}, "
            f"hoek {hoek:.2f}, snijpunt tot de as {midden:.3f} mm")
        stap(f"huid staaf {label}: as langs de staaf (< 3 graden, {hoek:.2f})", hoek < 3.0)
        stap(f"huid staaf {label}: snijpunt in het midden (< 0.3 mm, {midden:.3f})", midden < 0.3)
        stap(f"huid staaf {label}: delen gesloten", all(meting(d)[0] == 0 for d in lijst))
        stap(f"huid staaf {label}: melding bewaard", "centred" in a.get("cj_bijgesteld", ""))
        weg(lijst)
    st = _staaf()
    binnen = Vector((2.0, -1.0, 0.37))
    _cursor(binnen, Vector((1, 0, 0)))
    r, lijst, rood = _plaats(st, "CURSOR")
    a = _uitslag("staaf d binnen", r, lijst, rood)
    ok = r == {"FINISHED"} and a is not None
    stap("huid staaf d: cursor binnen de staaf geplaatst", ok)
    if ok:
        sp = Vector(a["cj_snijpunt"])
        afwijking = math.hypot(sp.y - binnen.y, sp.z - binnen.z)
        stap(f"huid staaf d: niets bijgesteld, snijpunt op de cursor ({afwijking:.4f} mm)",
             a.get("cj_bijgesteld", "") == "" and afwijking < 1e-3)
    weg(lijst)


def schuin():
    for graden in (20, 45, 60):
        t = math.radians(graden)
        kijk = Vector((math.cos(t), math.sin(t), 0.0))
        for ob in list(bpy.data.objects):
            bpy.data.objects.remove(ob)
        figuren.mm_scene()
        st = figuren.staaf("huid_schuin", 6.0, lengte=120.0)
        doel = Vector((0.0, 0.0, 0.37))
        hit = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), doel - kijk * 200.0, kijk)
        stap(f"huid schuin {graden}: straal raakt de huid", bool(hit[0]))
        if not hit[0]:
            continue
        punt = hit[1]
        _cursor(punt, -kijk)
        r, lijst, rood = _plaats(st, "KIJK", kijk=kijk)
        a = _uitslag(f"schuin {graden}", r, lijst, rood)
        geplaatst = r == {"FINISHED"} and len(lijst) == 2 and a is not None
        if not geplaatst:
            log(f"HUID schuin {graden}: geweigerd ({r}), mag volgens Daan")
            stap(f"huid schuin {graden}: geweigerd zonder delen", len(lijst) == 0)
            weg(lijst + rood)
            continue
        as_ = Vector(a["cj_as"]).normalized()
        hoek = math.degrees(math.acos(min(1.0, abs(as_.x))))
        log(f"HUID schuin {graden}: punt {tuple(round(c, 2) for c in punt)}, as {tuple(round(c, 3) for c in as_)}, "
            f"hoek met de staaf {hoek:.1f}, passing {a.get('cj_passing')}")
        stap(f"huid schuin {graden}: as langs de staaf (< 10 graden, {hoek:.1f})", hoek < 10.0)
        stap(f"huid schuin {graden}: delen gesloten", all(meting(d)[0] == 0 for d in lijst))
        weg(lijst + rood)


def robot():
    sys.path.insert(0, STUDIO)
    import figuur_robot as R
    arm, fig, p = R.laad_robot(220.0)
    sc = bpy.context.scene
    for o in list(sc.objects):
        if o is not fig:
            bpy.data.objects.remove(o)
    mw = fig.matrix_world.copy()
    fig.modifiers.clear()
    fig.parent = None
    fig.matrix_world = mw
    fig.name = "Robot"
    for k in list(fig.keys()):
        del fig[k]
    bpy.context.view_layer.update()
    fout, vol = meting(fig)
    stap(f"huid robot: gesloten figuur zonder rig (foute_randen={fout})", fout == 0 and vol > 0)
    schuin_boven = Vector((0.0, 0.8, -0.6)).normalized()
    for sleutel, as_bron, kijk in (("l-knee", "KIJK", KIJK), ("r-knee", "CURSOR", KIJK), ("l-knee", "KIJK", schuin_boven)):
        knie = Vector(p[sleutel])
        if kijk is not KIJK:
            sleutel = sleutel + " schuin boven"
        dg = bpy.context.evaluated_depsgraph_get()
        hit = sc.ray_cast(dg, knie - kijk * 200.0, kijk)
        stap(f"huid robot {sleutel}: Shift-klik raakt de voorkant van de knie", bool(hit[0]))
        if not hit[0]:
            continue
        punt = hit[1]
        # Ter vergelijking het oude gedrag: zonder kijker wordt niets bijgesteld (zo werkte 0.1.3 altijd).
        _cursor(punt, -kijk)
        r0, l0, rood0 = _plaats(fig, "CURSOR", kijk=Vector((0, 0, 0)))
        log(f"HUID robot {sleutel} zonder bijstellen (oud gedrag): uitslag {r0}, delen {len(l0)}, rood {len(rood0)}")
        weg(l0 + rood0)
        fig.hide_set(False)
        _cursor(punt, -kijk)
        r, lijst, rood = _plaats(fig, as_bron, kijk=kijk)
        a = _uitslag(f"robot {sleutel} {as_bron}", r, lijst, rood)
        ok = r == {"FINISHED"} and len(lijst) == 2 and a is not None
        stap(f"huid robot {sleutel} ({as_bron}): geplaatst, twee delen", ok)
        if ok:
            stap(f"huid robot {sleutel}: Good fit", a.get("cj_passing") == "groen")
            stap(f"huid robot {sleutel}: delen gesloten", all(meting(d)[0] == 0 for d in lijst))
            sp = Vector(a["cj_snijpunt"])
            as_ = Vector(a["cj_as"]).normalized()
            vlak = math.hypot(sp.x - knie.x, sp.y - knie.y)
            hoek = math.degrees(math.acos(min(1.0, abs(as_.z))))
            log(f"HUID robot {sleutel}: knie {tuple(round(c, 1) for c in knie)}, punt {tuple(round(c, 1) for c in punt)}, "
                f"snijpunt {tuple(round(c, 1) for c in sp)}, as {tuple(round(c, 3) for c in as_)}")
            stap(f"huid robot {sleutel}: snijpunt midden in de knie (< 3 mm, {vlak:.2f})", vlak < 3.0)
            stap(f"huid robot {sleutel}: as omhoog langs het been (< 15 graden, {hoek:.1f})", hoek < 15.0)
        weg(lijst + rood)
        fig.hide_set(False)


def alles():
    staaf()
    schuin()
    robot()
