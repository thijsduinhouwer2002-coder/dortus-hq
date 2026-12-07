"""Click Cuts: cuts a model that is too big for the printer into pieces with pins that fit."""
from . import vertaal, beoordeel, clip, eigenschappen, exporteer, gesloten, hulp, in_een_klik, menu, paneel, passingproef, schaal, snedes, splitsen, vrije_snede, web_instellingen

MODULES = (eigenschappen, gesloten, schaal, snedes, splitsen, vrije_snede, in_een_klik, menu, exporteer, clip, passingproef, hulp, web_instellingen, paneel, beoordeel)


def register():
    import bpy
    vertaal.registreer()  # #901: Japanese panel when Blender is Japanese
    for m in MODULES:
        for k in m.KLASSEN:
            bpy.utils.register_class(k)
    eigenschappen.koppel()
    passingproef.koppel()
    vrije_snede.koppel()
    hulp.koppel()
    menu.koppel()


def unregister():
    import bpy
    menu.ontkoppel()
    hulp.ontkoppel()
    vrije_snede.ontkoppel()
    passingproef.ontkoppel()
    eigenschappen.ontkoppel()
    for m in reversed(MODULES):
        for k in reversed(m.KLASSEN):
            bpy.utils.unregister_class(k)
    vertaal.afmelden()
