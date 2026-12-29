"""Rem op sneden die niet in het geheugen passen (29 dec).

Blender vangt een vol geheugen niet op: het programma stopt en alles wat niet is opgeslagen, is weg. Gezien op een
speelgoedtrein (497.886 vlakken: 14,5 GB in een keer) en een robot (175.438 vlakken), steeds bij Exact met Self
Intersection. Gemeten op voxelfiguren, 4.2.0 en 5.3.0 (GEZIEN):

| vlakken (vierhoeken) | Exact | Exact met Self Intersection |
|---|---|---|
| 49.038 | 0,1 GB erbij | 1,7 GB erbij |
| 147.400 | 0,4 GB erbij | 5,7 GB erbij |
| 391.770 | 1,0 GB erbij | loopt vol bij 14 GB |

Dus ongeveer 20 KB per driehoek met Self Intersection en 1,5 KB zonder. Past dat niet in de helft van het geheugen van
de computer (de rest is voor het model, de ongedaan-lijst en andere programma's), dan snijden we niet en zeggen we dat.
"""
import os

PER_DRIEHOEK = {False: 1.5e3, True: 20e3}  # bytes: zonder en met Self Intersection
DEEL = 0.5
ONBEKEND = 8 * 2 ** 30  # het minimum dat Blender zelf vraagt
_totaal = [None]


class TeZwaar(RuntimeError):
    """De snede past niet in het geheugen. De tekst is Engels en gaat naar de gebruiker."""


def geheugen():
    """Geheugen van deze computer in bytes."""
    if _totaal[0] is None:
        try:
            if os.name == "nt":
                import ctypes

                class Stand(ctypes.Structure):
                    _fields_ = [("lengte", ctypes.c_ulong), ("bezet", ctypes.c_ulong)] + [
                        (n, ctypes.c_ulonglong) for n in ("totaal", "vrij", "blad", "blad_vrij", "virt", "virt_vrij", "extra")]
                s = Stand()
                s.lengte = ctypes.sizeof(s)
                _totaal[0] = s.totaal if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s)) else ONBEKEND
            else:
                _totaal[0] = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
        except (AttributeError, OSError, ValueError):
            _totaal[0] = ONBEKEND
        if _totaal[0] <= 0:
            _totaal[0] = ONBEKEND
    return _totaal[0]


def driehoeken(me):
    return max(0, len(me.loops) - 2 * len(me.polygons))


def schat(ob):
    """(bytes, driehoeken) voor de zwaarste Exact-snede op ob, ook in de gereedschappen waarmee gesneden wordt."""
    n = driehoeken(ob.data)
    ergst, meest = 0.0, n
    for m in ob.modifiers:
        if m.type != "BOOLEAN" or m.object is None:
            continue
        onder, k = schat(m.object)
        ergst, meest = max(ergst, onder), max(meest, k)
        if m.solver == "EXACT":
            ergst = max(ergst, (n + driehoeken(m.object.data)) * PER_DRIEHOEK[bool(m.use_self)])
    return ergst, meest


def past(bytes_):
    return bytes_ <= DEEL * geheugen()


def bewaak(ob):
    """Geeft TeZwaar als de Booleans op ob niet in het geheugen passen. Roep dit aan voor Blender ze uitrekent."""
    nodig, n = schat(ob)
    if not past(nodig):
        raise TeZwaar(f"This cut would need about {nodig / 1e9:.0f} GB of memory and could crash Blender ({n:,} triangles), "
                      "so nothing was cut. Try a spot a little further along the limb. If that does not help, go back "
                      "to your original model, set a larger Voxel size and click Make watertight again.")
