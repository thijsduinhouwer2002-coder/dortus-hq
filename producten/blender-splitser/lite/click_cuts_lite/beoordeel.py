"""Ask for a rating after the 3rd good result (#598, gat uit de lat: 3MF Import/Export vraagt na 5 geslaagde
exports en ging van 7 naar 91 reviews). Same file in Click Cuts and Click Cuts Lite (the Lite e2e checks that).

When: Click Cuts after the 3rd Export parts without a red piece, Lite after the 3rd Cut with pins without open
edges (Lite has no export button of its own). Never in the middle of work: the small window opens through
bpy.app.timers after the operator is done, and everything is in try/except so it can never break an export or a
cut. Three buttons: rate (opens the store page in the browser), later (again after 3 more), don't ask again.
After rate or don't ask: never again, also in another .blend (a small file in the user folder of the extension).
Nothing in return for a rating and no stars asked for: Blender Extensions and Gumroad allow no rewards."""
import json
import os
import tomllib

import bpy

DREMPEL = 3  # good results before the first question, and again after Later
BESTAND = "rating.json"


def _manifest():
    try:
        with open(os.path.join(os.path.dirname(__file__), "blender_manifest.toml"), "rb") as f:
            m = tomllib.load(f)
        return m.get("id", "click_cuts"), m.get("name", "Click Cuts")
    except (OSError, tomllib.TOMLDecodeError):
        return "click_cuts", "Click Cuts"


ID, NAAM = _manifest()
KORT = NAAM.split(":")[0]  # "Click Cuts Lite: Split for 3D Print" -> "Click Cuts Lite"
# Lite lives on Blender Extensions (reviews page of the extension); Click Cuts is sold on Gumroad, where a buyer
# rates on the product page. Both links checked with curl (the Lite page exists once it is approved).
WINKEL = (("Blender Extensions", f"https://extensions.blender.org/add-ons/{ID.replace('_', '-')}/reviews/")
          if ID.endswith("_lite") else ("Gumroad", "https://duinhouwer8.gumroad.com/l/click-cuts"))

_GEHEUGEN = {}  # used when the add-on does not run as an extension (no user folder): this session only
GEPLAND = []  # e2e: one entry per question that was due (also in background mode, where no window can open)


def _pad(maak=False):
    try:
        return os.path.join(bpy.utils.extension_path_user(__package__, create=maak), BESTAND)
    except Exception:
        return None


def stand():
    """{"aantal": good results so far, "volgende": ask at this count, "klaar": never ask again}."""
    s = {"aantal": 0, "volgende": DREMPEL, "klaar": False}
    pad = _pad()
    try:
        if pad and os.path.exists(pad):
            with open(pad, encoding="utf-8") as f:
                s.update(json.load(f))
        else:
            s.update(_GEHEUGEN)
    except (OSError, ValueError):
        s.update(_GEHEUGEN)
    return s


def bewaar(s):
    _GEHEUGEN.clear()
    _GEHEUGEN.update(s)
    pad = _pad(maak=True)
    if pad:
        try:
            with open(pad, "w", encoding="utf-8") as f:
                json.dump(s, f)
        except OSError:
            pass


def _venster():
    wm = bpy.context.window_manager
    return wm.windows[0] if wm and wm.windows else None


def _toon():
    try:
        win = _venster()
        if win is not None:
            with bpy.context.temp_override(window=win, screen=win.screen):
                getattr(getattr(bpy.ops, ID), "rate_prompt")("INVOKE_DEFAULT")
    except Exception:
        pass
    return None  # run once


def geslaagd():
    """Call after a good result. Counts it and, at the 3rd (or 3 after Later), opens the question once the
    operator is done. Returns True when the question is due. Never raises."""
    try:
        s = stand()
        s["aantal"] = int(s["aantal"]) + 1
        nu = not s["klaar"] and s["aantal"] >= int(s["volgende"])
        if nu:
            s["volgende"] = s["aantal"] + DREMPEL  # closing the window without a choice counts as Later
            GEPLAND.append(s["aantal"])
            if not bpy.app.background:
                bpy.app.timers.register(_toon, first_interval=0.4)
        bewaar(s)
        return nu
    except Exception:
        return False


def kies(keuze):
    """'rate', 'later' or 'never'."""
    s = stand()
    if keuze == "later":
        s["volgende"] = int(s["aantal"]) + DREMPEL
    else:
        s["klaar"] = True
    bewaar(s)


class Keuze(bpy.types.Operator):
    bl_idname = f"{ID}.rate_choice"
    bl_label = "Rate"
    bl_options = {"INTERNAL"}

    keuze: bpy.props.EnumProperty(items=(("rate", "Rate", ""), ("later", "Later", ""), ("never", "Never", "")),
                                  options={"SKIP_SAVE"})

    @classmethod
    def description(cls, _context, properties):
        return {"rate": f"Open the {WINKEL[0]} page in your browser to leave a rating",
                "later": f"Ask again after {DREMPEL} more", "never": "Don't ask again"}[properties.keuze]

    def execute(self, context):
        if self.keuze == "rate":
            bpy.ops.wm.url_open(url=WINKEL[1])
        kies(self.keuze)
        return {"FINISHED"}


class Vraag(bpy.types.Operator):
    bl_idname = f"{ID}.rate_prompt"
    bl_label = f"Enjoying {KORT}?"
    bl_options = {"INTERNAL"}

    def invoke(self, context, _event):
        return context.window_manager.invoke_popup(self, width=330)

    def execute(self, context):
        return {"FINISHED"}

    def draw(self, _context):
        kol = self.layout.column()
        kol.label(text=f"Enjoying {KORT}?", icon="SOLO_OFF")
        kol.label(text="A short rating helps other makers find it.")
        kol.separator()
        knop = kol.column()
        knop.scale_y = 1.3
        knop.operator(Keuze.bl_idname, text=f"Rate on {WINKEL[0]} (opens browser)", icon="URL").keuze = "rate"
        rij = kol.row(align=True)
        rij.operator(Keuze.bl_idname, text=f"Later ({DREMPEL} more)").keuze = "later"
        rij.operator(Keuze.bl_idname, text="Don't ask again").keuze = "never"


KLASSEN = (Keuze, Vraag)
