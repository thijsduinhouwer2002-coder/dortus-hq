"""Click Joints: snijdt een figuur in twee printbare delen met een kogel- of pengewricht."""
import bpy

from . import eigenschappen, exporteer, gesloten, gewricht, meld, paneel, schaal, voorbeeld, waaier

MODULES = (eigenschappen, gesloten, gewricht, exporteer, schaal, voorbeeld, waaier, paneel, meld)  # meld na paneel: knop onderaan


def register():
    naam, versie = meld.manifest()
    # Een build met een andere naam houdt het oude gedrag. Is het manifest niet te lezen ("unknown"), dan ook.
    gewricht.EERSTE_HULP[0] = naam == "Click Joints" and versie != "unknown"
    for m in MODULES:
        for k in m.KLASSEN:
            bpy.utils.register_class(k)
    eigenschappen.koppel()
    waaier.koppel()


def unregister():
    waaier.ontkoppel()
    eigenschappen.ontkoppel()
    for m in reversed(MODULES):
        for k in reversed(m.KLASSEN):
            bpy.utils.unregister_class(k)
