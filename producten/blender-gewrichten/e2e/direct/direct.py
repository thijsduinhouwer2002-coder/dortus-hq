"""Alleen in de direct-zip (gratis download van dortus.com en GitHub, NIET op extensions.blender.org).

Onder de gratis knoppen drie Pro-functies met een slotje (kop KOP). Een klik geeft een klein venster (VENSTER plus de
uitleg uit UITLEG) met één knop KNOP naar de Pro-pagina; onderaan nog een knop ONDERAAN. Gumroad met
utm_source=free-addon en per functie een eigen utm_content (url_voor, 0.1.9). Geen prijs in Blender
(die verandert). Voorbeeld: TrailPrint3D (Afkijker 21 nov). maak_zip.sh direct zet dit bestand als direct.py in de zip
en het fragment init_direct.py achter __init__.py; de extensions-zip blijft byte voor byte gelijk.

Alleen een link die de gebruiker zelf opent (wm.url_open), niets gaat vanzelf het netwerk op."""
import bpy

ACTIEF = True
# 0.1.9 (masterplan stap 2, 10 dec): "Get Pro" met utm_source=free-addon; de droom eerst, de functienaam in het venster.
BASIS = "https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=free-addon&utm_medium=addon&utm_campaign=get-pro"
URL = BASIS + "&utm_content=panel"
FUNCTIES = ("Whole figure in one click", "Knees and elbows that stop", "Body-part buttons, no rig")
UITLEG = {
    "Whole figure in one click": ("Figure from rig reads your rig, places the", "joints it can and names the rest to place."),
    "Knees and elbows that stop": ("Hinges with an end stop at 90, 115 or 135", "degrees, so a knee stops like a real knee."),
    "Body-part buttons, no rig": ("Shoulder, hip, neck, elbow, knee and ankle:", "put the 3D cursor there and click."),
}
VENSTER = "Click Joints Pro does this for you."
KNOP = "Get Pro"
ONDERAAN = "Get Pro"
KOP = "Turn your character into a figure:"
REVIEWS = (("Blender Extensions", "https://extensions.blender.org/add-ons/click-joints/reviews/"),)
# 0.1.11 eigen build (14 dec, gekozen idee 2 uit gratis-tegen-pro-2026-12-14.md): vanaf het derde gewricht dat de
# gebruiker met de hand plaatste één regel boven "Get Pro", en die knop krijgt dan utm_content=teller. Eerlijk: Pro
# 1.2.25 Figure from rig leest het rig en plaatst de gewrichten die het kan (zie UITLEG), dus geen "all of them".
# Telt per bestand: elk Place joint maakt precies één nieuw deel A (cj_deel == "A"); geen opslag, geen venster.
TELLER_VANAF = 3
TELLER = ("{n} joints placed by hand.", "Pro reads your character's rig", "and places the joints it can", "in one click.")
URL_TELLER = BASIS + "&utm_content=teller"
# Feedbackvraag (commercie/plaatsrij/2026-12-14-feedback-gratis.md, gekeurd): pas na de eerste export (exporteer.py zet
# cj_laatste_export), dan heeft de gebruiker iets om over te vertellen. Opent de browser, zegt dat ook (regel 4.4).
FEEDBACK_VRAAG = "Did you get a print?"
FEEDBACK = "Tell us (opens browser)"
URL_FEEDBACK = "https://dortus.com/click-joints/feedback/?utm_source=free-addon-feedback&utm_medium=addon"


def met_de_hand(scene):
    """Aantal gewrichten in deze scène: elk Place joint maakt één deel A. In de gratis build is elk gewricht handwerk."""
    return sum(1 for o in scene.objects if o.get("cj_deel") == "A")


def teller_aan(scene):
    return met_de_hand(scene) >= TELLER_VANAF


def url_voor(functie):
    """Eigen utm_content per functie, zodat de Meter ziet welke droom tot een klik leidt."""
    slug = "".join(c if c.isalnum() else "-" for c in functie.lower()).strip("-")
    return BASIS + "&utm_content=" + (slug or "panel")


class CLICK_JOINTS_OT_pro_slot(bpy.types.Operator):
    bl_idname = "click_joints.pro_slot"
    bl_label = "Click Joints Pro"
    bl_description = "This is in Click Joints Pro"
    bl_options = {"INTERNAL"}

    functie: bpy.props.StringProperty(default="")

    def invoke(self, context, event):
        return context.window_manager.invoke_popup(self, width=260)

    def draw(self, context):
        kol = self.layout.column()
        if self.functie:
            kol.label(text=self.functie, icon="LOCKED")
            for regel in UITLEG.get(self.functie, ()):
                kol.label(text=regel)
        kol.label(text=VENSTER)
        kol.operator("wm.url_open", text=KNOP, icon="URL").url = url_voor(self.functie)

    def execute(self, context):
        return {"FINISHED"}


def teken(self, context):
    """Hangt onder het hoofdpaneel van de kern (CLICK_JOINTS_PT_paneel.append), boven "Report a problem"."""
    vak = self.layout.box()
    vak.label(text=KOP)
    kol = vak.column(align=True)
    for f in FUNCTIES:
        kol.operator(CLICK_JOINTS_OT_pro_slot.bl_idname, text=f, icon="LOCKED").functie = f
    n = met_de_hand(context.scene)
    url = URL
    if n >= TELLER_VANAF:
        tel = self.layout.column(align=True)
        tel.label(text=TELLER[0].format(n=n), icon="INFO")
        for regel in TELLER[1:]:
            tel.label(text=regel)
        url = URL_TELLER
    self.layout.operator("wm.url_open", text=ONDERAAN, icon="URL").url = url
    if "cj_laatste_export" in context.scene:
        self.layout.separator()
        fb = self.layout.column(align=True)
        fb.label(text=FEEDBACK_VRAAG, icon="QUESTION")
        fb.operator("wm.url_open", text=FEEDBACK, icon="URL").url = URL_FEEDBACK


KLASSEN = (CLICK_JOINTS_OT_pro_slot,)


def register():
    for k in KLASSEN:
        bpy.utils.register_class(k)
    bpy.types.CLICK_JOINTS_PT_paneel.append(teken)
    # Eigen winkels: de vraag om een beoordeling mag hier een knop zijn (besluit hoofdchat 10 dec); na Good fit.
    from . import meld
    meld.BEOORDEEL[:] = REVIEWS


def unregister():
    from . import meld
    meld.BEOORDEEL[:] = meld.BEOORDEEL_GRATIS
    paneel = getattr(bpy.types, "CLICK_JOINTS_PT_paneel", None)
    if paneel is not None:
        paneel.remove(teken)
    for k in reversed(KLASSEN):
        bpy.utils.unregister_class(k)
