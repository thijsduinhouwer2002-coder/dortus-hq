"""Draait met: blender -b --factory-startup --python e2e/test_direct.py -- <direct zip>
Direct-zip (Pro-knoppen op slot, Afkijker 21 nov): installeren en aanzetten werkt, de kern doet het nog (operators,
paneel, Report a problem onderaan), het slot-deel is geladen (operator click_joints.pro_slot, tekenfunctie onder het
hoofdpaneel), er zit geen betaalde functie in (geen scharnier, geen betaald/), de knop opent geen link vanzelf, en
uit- en weer aanzetten laat niets achter. Het scherm zelf: scherm_direct.py. Regels [cj-direct]. Exit 1 bij elke fout."""
import os
import sys
import tempfile
import traceback

import addon_utils
import bpy

args = sys.argv[sys.argv.index("--") + 1:]
zip_direct = args[0]
fout = 0


def stap(naam, ok, extra=""):
    global fout
    print(f"[cj-direct] {'OK' if ok else 'FOUT'} {naam} {extra}".rstrip())
    fout += 0 if ok else 1


def aan():
    return [a.module for a in bpy.context.preferences.addons if a.module.endswith("click_joints")]


def tekenfuncties():
    draw = bpy.types.CLICK_JOINTS_PT_paneel.draw
    return list(getattr(draw, "_draw_funcs", []))


class Knop:
    url = ""


class Laag:
    """Neplayout: legt vast welke regels en knoppen teken() maakt, zonder venster."""

    def __init__(self, log=None):
        self.log = log if log is not None else []

    def box(self):
        return self

    def column(self, align=False):
        return self

    def separator(self, factor=1.0):
        self.log.append(("lijn", ""))

    def label(self, text="", icon="NONE"):
        self.log.append(("label", text))

    def operator(self, idname, text="", icon="NONE"):
        k = Knop()
        self.log.append(("knop", text, k))
        return k


def getekend(direct):
    laag = Laag()
    paneel = type("P", (), {"layout": laag})()
    direct.teken(paneel, bpy.context)
    return laag.log


def get_pro_url(log):
    return next((k.url for soort, *r in log if soort == "knop" and r[0] == "Get Pro" for k in [r[1]]), None)


def teller_en_feedback(direct):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import figuren
    figuren.mm_scene()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.soort, inst.as_bron, inst.kogel_auto, inst.uit_elkaar = 0.2, "KOGEL", "CURSOR", True, False
    log = getekend(direct)
    stap("teller: leeg bestand, geen tellerregel", not any(r[0] == "label" and "by hand" in r[1] for r in log))
    stap("teller: leeg bestand, Get Pro met utm_content=panel", (get_pro_url(log) or "").endswith("utm_content=panel"))
    stap("feedback: voor de export geen knop", not any(r[0] == "knop" and r[1] == direct.FEEDBACK for r in log))
    for i in range(3):
        # Elke staaf op de oorsprong (zoals test_achtergrond); de vorige delen even verborgen, ze tellen wel mee.
        for o in bpy.context.view_layer.objects:
            if o.get("cj_deel"):
                o.hide_set(True)
        st = figuren.staaf(f"staaf_{i}", 5.0)
        figuren.zet_cursor((0, 0, 0), (1, 0, 0))
        figuren.maak_actief(st)
        try:
            r = bpy.ops.click_joints.plaats()
        except RuntimeError as e:
            r = str(e)
        n = direct.met_de_hand(bpy.context.scene)
        stap(f"teller: gewricht {i + 1} geplaatst ({r}), teller {n}", r == {"FINISHED"} and n == i + 1)
        log = getekend(direct)
        regels = [t for soort, t, *_ in log if soort == "label"]
        heeft = any(t == f"{i + 1} joints placed by hand." for t in regels)
        if i < 2:
            stap(f"teller: na gewricht {i + 1} nog geen regel", not heeft and direct.teller_aan(bpy.context.scene) is False)
        else:
            stap("teller: na het derde gewricht de regel '3 joints placed by hand.'", heeft)
            stap("teller: uitleg eronder", all(t in regels for t in direct.TELLER[1:]))
            print("[cj-direct] paneelregels:", regels)
    stap("teller: Get Pro gaat nu naar utm_content=teller",
         get_pro_url(log) == direct.BASIS + "&utm_content=teller" and "utm_source=free-addon&" in get_pro_url(log))
    stap("feedback: na drie gewrichten zonder export nog geen knop",
         not any(r[0] == "knop" and r[1] == direct.FEEDBACK for r in log))
    for o in bpy.context.view_layer.objects:
        if o.get("cj_deel") and o.name.count("_") == 2:  # staaf_i_A en staaf_i_B weer zichtbaar
            o.hide_set(False)
    inst.exportmap = os.path.join(tempfile.gettempdir(), "cj_direct_export") + os.sep
    r = bpy.ops.click_joints.exporteer()
    bestanden = list(bpy.context.scene.get("cj_laatste_export", []))
    stap(f"export werkt ({r}, {len(bestanden)} bestanden)",
         r == {"FINISHED"} and len(bestanden) == 6 and all(os.path.getsize(b) > 84 for b in bestanden))
    log = getekend(direct)
    fb = [r[2] for r in log if r[0] == "knop" and r[1] == "Tell us (opens browser)"]
    stap("feedback: na de export de knop, met utm_source=free-addon-feedback",
         len(fb) == 1 and fb[0].url == "https://dortus.com/click-joints/feedback/?utm_source=free-addon-feedback&utm_medium=addon")
    stap("feedback: vraag 'Did you get a print?' erboven", ("label", "Did you get a print?") in [r[:2] for r in log])
    stap("feedback: onder Get Pro", [r[1] for r in log if r[0] == "knop"][-2:] == ["Get Pro", direct.FEEDBACK])


def main():
    print(f"[cj-direct] Blender {bpy.app.version_string}")
    bpy.ops.extensions.package_install_files(filepath=zip_direct, repo="user_default", enable_on_install=True)
    mods = aan()
    stap("direct-zip staat aan", len(mods) == 1, str(mods))
    if not mods:
        return
    eigen = mods[0]
    direct = sys.modules.get(eigen + ".direct")
    stap("slot-deel geladen", direct is not None and getattr(direct, "ACTIEF", False))
    stap("geen betaald deel", sys.modules.get(eigen + ".betaald") is None)
    for op in ("plaats", "controleer", "maak_gesloten", "exporteer", "meld", "pro_slot"):
        stap(f"operator click_joints.{op} bestaat", op in dir(bpy.ops.click_joints))
    for op in ("plaats_scharnier", "figuur_uit_rig", "testkaart"):
        stap(f"geen betaalde operator click_joints.{op}", op not in dir(bpy.ops.click_joints))
    stap("Report a problem blijft subpaneel onderaan",
         getattr(bpy.types, "CLICK_JOINTS_PT_meld", None) is not None
         and bpy.types.CLICK_JOINTS_PT_meld.bl_parent_id == "CLICK_JOINTS_PT_paneel")
    if direct is None:
        return
    stap("slotknoppen hangen onder het hoofdpaneel", direct.teken in tekenfuncties())
    stap("drie functies met slot", direct.FUNCTIES == ("Whole figure in one click", "Knees and elbows that stop",
                                                       "Body-part buttons, no rig"))
    stap("link Get Pro met utm_source=free-addon", direct.URL.startswith("https://duinhouwer8.gumroad.com/l/click-joints-pro?")
         and "utm_source=free-addon" in direct.URL and all("utm_source=free-addon" in direct.url_voor(f) for f in direct.FUNCTIES))
    stap("eigen utm_content per functie", len({direct.url_voor(f) for f in direct.FUNCTIES} | {direct.URL}) == 4)
    stap("teksten", (direct.VENSTER, direct.KNOP, direct.ONDERAAN, direct.KOP)
         == ("Click Joints Pro does this for you.", "Get Pro", "Get Pro", "Turn your character into a figure:"))
    stap("uitleg bij elke functie", all(direct.UITLEG.get(f) for f in direct.FUNCTIES))
    meld = sys.modules.get(eigen + ".meld")
    stap("eigen build: beoordelen als knop naar Blender Extensions",
         meld is not None and [w for w, _l in meld.BEOORDEEL] == ["Blender Extensions"])
    stap("geen prijs in Blender", not any("$" in t for t in (direct.KOP, direct.VENSTER, direct.KNOP, *direct.FUNCTIES)))
    # Zonder venster (achtergrond) doet de knop niets en opent hij geen link; het venster zelf staat op het scherm.
    try:
        uit = bpy.ops.click_joints.pro_slot("EXEC_DEFAULT", functie="Figure from rig")
    except Exception:
        traceback.print_exc()
        uit = None
    stap("knop met slot geeft FINISHED zonder venster", uit == {"FINISHED"})
    teller_en_feedback(direct)
    # Uit en weer aan: geen dubbele tekenfunctie, niets blijft hangen.
    addon_utils.disable(eigen, default_set=True)
    stap("uit: operator weg", "pro_slot" not in dir(bpy.ops.click_joints))
    stap("uit: paneel weg", not hasattr(bpy.types, "CLICK_JOINTS_PT_paneel"))
    addon_utils.enable(eigen, default_set=True)
    direct = sys.modules.get(eigen + ".direct")
    stap("weer aan: precies één tekenfunctie",
         hasattr(bpy.types, "CLICK_JOINTS_PT_paneel") and sum(f.__name__ == "teken" for f in tekenfuncties()) == 1)
    stap("weer aan: operator terug", "pro_slot" in dir(bpy.ops.click_joints))


try:
    main()
except Exception:
    traceback.print_exc()
    stap("test liep zonder fout", False)
print(f"[cj-direct] KLAAR {fout} FOUT")
sys.exit(1 if fout else 0)
