"""Knop "Report a problem" onder het paneel (roestronde R5): opent een nieuwe melding op GitHub met de naam en versie
van de add-on, de Blender-versie en het systeem al ingevuld.

Alleen een link die de gebruiker zelf opent (wm.url_open), niets gaat vanzelf het netwerk op. Naam en versie komen uit
blender_manifest.toml naast dit bestand, zodat elke build zijn eigen naam en versie meestuurt zonder dat de code ze
noemt. Bewust geen template= in de URL: zolang het meldformulier nog niet in de loketrepo staat, werkt de link dan ook
(gewone melding met de body ingevuld). De velden version, blender en os hebben dezelfde id als in het formulier."""
import os
import platform
import tomllib
from urllib.parse import quote

import bpy

LOKET = "https://github.com/thijsduinhouwer2002-coder/click-joints"


def manifest():
    """(naam, versie) uit blender_manifest.toml van deze add-on."""
    try:
        with open(os.path.join(os.path.dirname(__file__), "blender_manifest.toml"), "rb") as f:
            m = tomllib.load(f)
        return m.get("name", "Click Joints"), m.get("version", "unknown")
    except (OSError, tomllib.TOMLDecodeError):
        return "Click Joints", "unknown"


def systeem():
    """Besturingssysteem zonder gebruikersnaam of paden, bijvoorbeeld "Linux 6.8.0 (x86_64)"."""
    return f"{platform.system()} {platform.release()} ({platform.machine()})"


def body(naam, versie, blender, os_tekst):
    return ("**What happened?**\n\n\n"
            "**What did you expect?**\n\n\n"
            "**Steps to reproduce** (a screenshot of the panel or a small .blend helps a lot)\n\n\n"
            "---\n"
            f"Add-on: {naam} {versie}\n"
            f"Blender: {blender}\n"
            f"OS: {os_tekst}")


def url(naam, versie, blender, os_tekst):
    velden = (("version", f"{naam} {versie}"), ("blender", blender), ("os", os_tekst),
              ("body", body(naam, versie, blender, os_tekst)))
    return f"{LOKET}/issues/new?" + "&".join(f"{k}={quote(v, safe='')}" for k, v in velden)


def url_hier():
    naam, versie = manifest()
    return url(naam, versie, bpy.app.version_string, systeem())


# Beoordelen (issue 70, gat 3 in de lat: Cleave, Split 3D Print en JointLab hebben er elk 3, wij 0). Eén rustige regel
# onder het paneel, geen popup, niets in ruil. Issue 100: pas na een Good fit én een export (eerder heeft de gebruiker
# nog niets om te printen), en weg na een klik op een winkel, ook in een ander bestand. Link nagekeken met curl op
# 25 nov (200). Een andere build zet hier zijn eigen winkels in (en zet bij uitzetten deze terug).
# Issue 981 (6 dec) haalde de vraag weg na de afwijzing van Click Cuts Lite ("intrusive pop-up asking for rating"). Die
# Lite opende een echt venster (invoke_popup); deze regel is geen venster en stond zo in 0.1.4, die op versions/ als
# Approved staat (GEZIEN 8 dec; GOK: nieuwe versies gaan mogelijk zonder handmatige keuring online). Regels 6.1 en 6.3 van de voorwaarden gaan over kopen en reclame,
# niet over beoordelen. Daarom terug in 0.1.6 (conversie, 8 dec): één knop "Rate Click Joints" (knoptekst_beoordeel),
# geen venster, weg na een klik of het kruisje. Leeg = geen regel.
# 0.1.9 (besluit hoofdchat 10 dec) had hier alleen een tekstregel na de eerste export. 0.1.11 (hoofdchat 13 dec,
# masterplan stap 2: 967 downloads en 0 reviews, GEZIEN op extensions.blender.org) zet de knop van 0.1.6 terug: na het
# eerste gewricht met Good fit, geen venster, weg na een klik of het kruisje. Link nagekeken met curl op 13 dec (200).
BEOORDEEL_GRATIS = (("Blender Extensions", "https://extensions.blender.org/add-ons/click-joints/reviews/"),)
# Tekstregel van 0.1.9, alleen nog voor een build zonder winkels (BEOORDEEL leeg). Leeg = geen regel.
TEKST_GRATIS = ()
BEOORDEEL = list(BEOORDEEL_GRATIS)
MERK = "rating_asked"
# Issue 660: in de gratis versie is het eerste gewricht met Good fit al het eerste succes. Wie vastloopt vóór een
# export zag de vraag nooit (0 reviews op 496 downloads, en zonder review onderaan elke tag op Extensions). Een andere
# build mag dit op True zetten (dan geldt issue 100: vraag pas na een export) en zet het bij uitzetten terug.
EXPORT_NODIG = [False]


def goed_resultaat(objecten):
    """True zodra er in de scène een gewricht met "Good fit" (groen) staat."""
    return any(ob.get("cj_passing") == "groen" for ob in objecten)


GEVRAAGD = [False]  # eenmaal gezien (klik of merkje): niet bij elke hertekening opnieuw het bestand lezen


def merkbestand(maak=False):
    """Pad van het merkje in de gebruikersmap van deze extensie (blijft over bestanden heen), of None als de add-on
    niet als extensie draait (dan alleen de scène)."""
    try:
        return os.path.join(bpy.utils.extension_path_user(__package__, create=maak), MERK)
    except Exception:
        return None


def al_gevraagd(scene):
    if GEVRAAGD[0] or scene.get("cj_beoordeeld"):
        return True
    pad = merkbestand()
    GEVRAAGD[0] = bool(pad and os.path.exists(pad))
    return GEVRAAGD[0]


def onthoud(scene):
    """Na een klik op een winkel of op het kruisje: niet meer vragen, in deze scène en (als het kan) in elk bestand."""
    scene["cj_beoordeeld"] = True
    GEVRAAGD[0] = True
    pad = merkbestand(maak=True)
    if pad:
        try:
            with open(pad, "w", encoding="utf-8") as f:
                f.write("1")
        except OSError:
            pass


def knoptekst_beoordeel(winkel):
    """Eén winkel: "Rate <naam uit het manifest>" (gratis: "Rate Click Joints"). Meer winkels: de naam van de winkel."""
    return f"Rate {manifest()[0]}" if len(BEOORDEEL) == 1 else winkel


def vraag_beoordeling(scene):
    """Regel tonen: Good fit en nog niet geklikt. Met EXPORT_NODIG ook pas na een export (exporteer.py zet
    cj_laatste_export). Zonder winkels (gratis build, issue 981) nooit."""
    if not BEOORDEEL:
        return False
    if EXPORT_NODIG[0] and "cj_laatste_export" not in scene:
        return False
    return goed_resultaat(scene.objects) and not al_gevraagd(scene)


def vraag_tekst(scene):
    """De rustige regel van de extensions-build: geen winkelknoppen, en de gebruiker heeft al eens geëxporteerd."""
    return not BEOORDEEL and bool(TEKST_GRATIS) and "cj_laatste_export" in scene


class CLICK_JOINTS_OT_beoordeel(bpy.types.Operator):
    """Winkelknop (url gevuld) of kruisje (url leeg): daarna vragen we niet meer."""
    bl_idname = "click_joints.beoordeel"
    bl_label = "Leave a rating"
    bl_options = {"INTERNAL"}

    url: bpy.props.StringProperty(options={"SKIP_SAVE"})

    @classmethod
    def description(cls, _context, properties):
        if not properties.url:
            return "Don't ask again"
        if "extensions.blender.org" in properties.url:
            return "Open the reviews on Blender Extensions"
        return "Open the reviews page to leave a rating"

    def execute(self, context):
        if self.url:
            bpy.ops.wm.url_open(url=self.url)
        onthoud(context.scene)
        return {"FINISHED"}


class CLICK_JOINTS_OT_meld(bpy.types.Operator):
    bl_idname = "click_joints.meld"
    bl_label = "Report a problem"
    bl_description = "Open a bug report on GitHub with the add-on, Blender and system versions filled in"

    def execute(self, context):
        bpy.ops.wm.url_open(url=url_hier())
        return {"FINISHED"}


class CLICK_JOINTS_PT_meld(bpy.types.Panel):
    """Subpaneel zonder kop onderaan het hoofdpaneel, zodat paneel.py gelijk blijft en de knop altijd als laatste
    staat, ook onder knoppen die andere code aan het hoofdpaneel hangt (een los paneel zonder kop zet Blender
    juist bovenaan, GEZIEN in Blender 4.2)."""
    bl_label = "Report a problem"
    bl_idname = "CLICK_JOINTS_PT_meld"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Click Joints"
    bl_parent_id = "CLICK_JOINTS_PT_paneel"
    bl_options = {"HIDE_HEADER"}

    def draw(self, context):
        if vraag_beoordeling(context.scene):
            kol = self.layout.column(align=True)
            kol.label(text="Happy with it?", icon="SOLO_OFF")  # past in een smalle zijbalk
            rij = kol.row(align=True)
            for winkel, link in BEOORDEEL:
                rij.operator(CLICK_JOINTS_OT_beoordeel.bl_idname, text=knoptekst_beoordeel(winkel), icon="URL").url = link
            rij.operator(CLICK_JOINTS_OT_beoordeel.bl_idname, text="", icon="X", emboss=False).url = ""
        elif vraag_tekst(context.scene):
            kol = self.layout.column(align=True)
            for regel in TEKST_GRATIS:
                kol.label(text=regel)
        self.layout.operator(CLICK_JOINTS_OT_meld.bl_idname, icon="URL", emboss=False)


KLASSEN = (CLICK_JOINTS_OT_meld, CLICK_JOINTS_OT_beoordeel, CLICK_JOINTS_PT_meld)
