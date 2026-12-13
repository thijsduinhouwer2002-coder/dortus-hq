"""1.2.9 (issue 70): volgorde van het paneel in de betaalde build, zonder scherm.

Het hoofdpaneel tekent in een nep-layout die elke regel en knop in volgorde opschrijft. Dan kijken we:
1. met een rig aan je mesh staat "Figure from rig" bovenaan, vóór stap 1 (zonder rig niet);
2. de proefstrip staat in stap 2 onder Clearance en vóór Place joint;
3. het scharnier staat in stap 2 onder Place joint en vóór stap 3 (niet meer los onder Export);
4. de regel om te beoordelen komt in Pro pas na een goed resultaat én een export (gratis al na Good fit, issue 660),
   met de twee winkels van Pro, en is weg na een
   klik op een winkel (issue 100);
5. bij een geplaatst scharnier zegt stap 3 "Hinge placed" (Daan #83 C2: stap 2 houdt Ball blauw voor het volgende).
Aangeroepen vanuit test_betaald.py met toets(stap, eigen)."""
import os
import sys
from types import SimpleNamespace

import bpy


OPS = []  # idname van elke getekende knop, in volgorde


class Nep:
    """Nep-UILayout: alles wat getekend wordt komt in één gedeelde lijst, in volgorde."""

    def __init__(self, log):
        self.log = log
        self.scale_y = 1.0
        self.alert = False
        self.enabled = True

    def _kind(self, *_a, **_k):
        return Nep(self.log)

    box = column = row = split = grid_flow = _kind

    def label(self, text="", **_k):
        self.log.append(("label", text))

    def prop(self, _data, naam, text=None, **_k):
        self.log.append(("prop", naam))

    def operator(self, idname, text=None, **_k):
        OPS.append(idname)
        self.log.append(("op", text if text is not None else idname))
        return SimpleNamespace()

    def separator(self, **_k):
        pass


def teken(eigen, ob):
    paneel = sys.modules[eigen + ".paneel"]
    log = []
    ctx = SimpleNamespace(scene=bpy.context.scene, active_object=ob, window_manager=bpy.context.window_manager)
    zelf = SimpleNamespace(layout=Nep(log))
    paneel.CLICK_JOINTS_PT_paneel.draw(zelf, ctx)
    return log


def plek(log, soort, tekst_begin):
    for i, (s, t) in enumerate(log):
        if s == soort and str(t).startswith(tekst_begin):
            return i
    return -1


def toets(stap, eigen):
    meld = sys.modules[eigen + ".meld"]
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.mesh.primitive_cube_add(size=0.02)
    lijf = bpy.context.active_object
    lijf.name = "paneel_lijf"

    zonder = teken(eigen, lijf)
    stap("paneel zonder rig: geen Figure from rig bovenaan", plek(zonder, "label", "Rig found") == -1)

    bpy.ops.object.armature_add()
    arm = bpy.context.active_object
    arm.name = "paneel_rig"
    mod = lijf.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    log = teken(eigen, lijf)
    print("[cj-betaald] paneel:", " | ".join(str(t) for _s, t in log))
    rig_i, stap1 = plek(log, "label", "Rig found"), plek(log, "label", "1  Place")
    stap("paneel met rig: Figure from rig vóór stap 1", 0 <= rig_i < stap1, f"({rig_i}, {stap1})")
    knop = plek(log, "op", "click_joints.figuur_uit_rig")
    stap("paneel met rig: grote knop Figure from rig bovenaan", 0 <= knop < stap1, f"({knop})")

    speling, proef = plek(log, "prop", "speling_mm"), plek(log, "label", "Not sure? Print a fit test")
    plaats, scharnier = plek(log, "op", "Place joint"), plek(log, "label", "Or a hinge")
    stap3, export = plek(log, "label", "3  Fit and export"), plek(log, "op", "Export")
    stap("paneel: proefstrip in stap 2 tussen Clearance en Place joint", 0 <= speling < proef < plaats,
         f"({speling}, {proef}, {plaats})")
    stap("paneel: scharnier in stap 2 onder Place joint, vóór stap 3", 0 <= plaats < scharnier < stap3,
         f"({plaats}, {scharnier}, {stap3})")
    stap("paneel: niets van Pro meer onder Export", export >= 0 and not any(
        str(t).startswith(("Not sure", "Or a hinge", "Rig found")) for _s, t in log[export:]))

    stap("beoordelen: Pro wijst naar Superhive en Gumroad", [w for w, _l in meld.BEOORDEEL] == ["Superhive", "Gumroad"])
    stap("beoordelen: gratis wijst alleen naar de reviews op Blender Extensions (0.1.11)",
         list(meld.BEOORDEEL_GRATIS) == [("Blender Extensions", "https://extensions.blender.org/add-ons/click-joints/reviews/")])
    scene = bpy.context.scene

    def schoon():
        merk = meld.merkbestand()
        if merk and os.path.exists(merk):
            os.remove(merk)
        for k in ("cj_laatste_export", "cj_beoordeeld"):
            if k in scene:
                del scene[k]
        meld.GEVRAAGD[0] = False

    schoon()
    # 0.1.11 (hoofdchat 13 dec, masterplan stap 2): extensions-build met één knop "Rate Click Joints" na de eerste
    # Good fit, zonder export, geen venster; weg na een klik of het kruisje. Geen Pro, prijs of winkel (regels 6.1, 6.3).
    pro_winkels, pro_export = list(meld.BEOORDEEL), meld.EXPORT_NODIG[0]
    meld.BEOORDEEL[:] = meld.BEOORDEEL_GRATIS
    meld.EXPORT_NODIG[0] = False  # zoals in de gratis build
    stap("beoordelen gratis: geen tekstregel meer naast de knop", not meld.vraag_tekst(scene))
    lijf["cj_passing"] = "groen"
    log_t = []
    OPS.clear()
    meld.CLICK_JOINTS_PT_meld.draw(SimpleNamespace(layout=Nep(log_t)), SimpleNamespace(scene=scene))
    knoppen = [t for s_, t in log_t if s_ == "op"]
    stap("beoordelen gratis: na Good fit zonder export de knop Rate Click Joints, kruisje en Report a problem",
         "cj_laatste_export" not in scene and plek(log_t, "label", "Happy with it") == 0
         and knoppen == [f"Rate {meld.manifest()[0]}", "", "click_joints.meld"], str(log_t))  # gratis manifest: Click Joints
    stap("beoordelen gratis: knop en kruisje via click_joints.beoordeel", OPS[:2] == ["click_joints.beoordeel"] * 2, str(OPS))
    stap("beoordelen gratis: geen Pro, prijs of winkel om te kopen in de knop",
         not any(w in " ".join(str(t) for s_, t in log_t if s_ != "op" or not str(t).startswith("Rate "))
                 for w in ("Pro", "$", "Gumroad", "Superhive", "buy", "Buy")))
    bpy.ops.click_joints.beoordeel(url="")  # het kruisje
    log_t = []
    meld.CLICK_JOINTS_PT_meld.draw(SimpleNamespace(layout=Nep(log_t)), SimpleNamespace(scene=scene))
    stap("beoordelen gratis: na het kruisje weg, Report a problem blijft",
         [t for s_, t in log_t if s_ == "op"] == ["click_joints.meld"], str(log_t))
    del lijf["cj_passing"]
    meld.EXPORT_NODIG[0] = pro_export
    meld.BEOORDEEL[:] = pro_winkels
    schoon()
    stap("beoordelen: niet zonder goed resultaat", not meld.goed_resultaat([lijf]) and not meld.vraag_beoordeling(scene))
    lijf["cj_passing"] = "groen"
    stap("beoordelen: Good fit telt", meld.goed_resultaat([lijf]))
    stap("beoordelen: Pro nog niet vóór een export (issue 100)", meld.EXPORT_NODIG[0] and not meld.vraag_beoordeling(scene))
    meld.EXPORT_NODIG[0] = False  # zoals in de gratis build, waar Pro dit nooit op True zet
    stap("beoordelen: gratis wel na Good fit zonder export (issue 660)",
         "cj_laatste_export" not in scene and meld.vraag_beoordeling(scene))
    lijf["cj_passing"] = "oranje"
    stap("beoordelen: Tight (oranje) telt niet als Good fit", not meld.goed_resultaat([lijf]))
    lijf["cj_passing"] = "groen"
    meld.EXPORT_NODIG[0] = True
    scene["cj_laatste_export"] = ["/tmp/paneel_lijf_A.stl"]  # wat exporteer.py na het schrijven zet
    stap("beoordelen: wel na Good fit en export", meld.vraag_beoordeling(scene))
    log = []
    OPS.clear()
    meld.CLICK_JOINTS_PT_meld.draw(SimpleNamespace(layout=Nep(log)), SimpleNamespace(scene=scene))
    stap("beoordelen: regel en twee knoppen boven Report a problem",
         plek(log, "label", "Happy with it") == 0 and [t for s, t in log if s == "op"][:2] == ["Superhive", "Gumroad"],
         str(log))
    stap("beoordelen: winkels en kruisje gaan via click_joints.beoordeel (onthoudt de klik)",
         OPS[:3] == ["click_joints.beoordeel"] * 3 and ("op", "") in log, str(OPS))
    uitslag = bpy.ops.click_joints.beoordeel(url="")  # het kruisje, echte operator, opent niets
    stap("beoordelen: kruisje werkt", uitslag == {"FINISHED"} and scene.get("cj_beoordeeld"), str(uitslag))
    log = []
    meld.CLICK_JOINTS_PT_meld.draw(SimpleNamespace(layout=Nep(log)), SimpleNamespace(scene=scene))
    stap("beoordelen: na een klik weg, Report a problem blijft",
         plek(log, "label", "Happy with it") < 0 and [t for s, t in log if s == "op"] == ["click_joints.meld"], str(log))
    merk = meld.merkbestand()
    print(f"[cj-paneel] merkje: {merk if merk else 'geen extensiemap, stap ander bestand overgeslagen'}")
    if merk:
        del scene["cj_beoordeeld"]
        meld.GEVRAAGD[0] = False  # zoals een nieuwe sessie met een ander bestand
        stap("beoordelen: ook in een ander bestand weg (merkje in de extensiemap)",
             os.path.exists(merk) and not meld.vraag_beoordeling(scene), merk)
    schoon()

    delen = []
    for deel in ("A", "B"):
        bpy.ops.mesh.primitive_cube_add(size=0.02)
        d = bpy.context.active_object
        d.name = f"paneel_scharnier_{deel}"
        for k, v in {"cj_soort": "SCHARNIER", "cj_bron": "paneel_lijf", "cj_deel": deel,
                  "cj_snijpunt": [0.0, 0.0, 0.0], "cj_bereik_graden": 135.0, "cj_stand": 0, "cj_passing": "groen"}.items():  # een Blender-object heeft geen update()
            d[k] = v
        delen.append(d)
    log = teken(eigen, delen[1])
    stap3, klaar = plek(log, "label", "3  Fit and export"), plek(log, "label", "Hinge placed")
    stap("scharnier geplaatst: stap 3 zegt Hinge placed", 0 <= stap3 < klaar, f"({stap3}, {klaar})")

    for o in [lijf, arm] + delen:
        bpy.data.objects.remove(o, do_unlink=True)
