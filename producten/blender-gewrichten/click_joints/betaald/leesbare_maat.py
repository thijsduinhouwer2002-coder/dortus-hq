"""Pro 1.2.10, issue 412 (kopersreis Iris 28 nov): de maat in stap 1 zonder "2.38e+05".

Een STL in mm in een standaardscene (meters) gaf "Mesh is 2.38e+05 mm in size" en bij Convert to mm "(was 2.38e+05 mm)".
De gratis code blijft gelijk aan de gekeurde stand: paneel en operator schrijven de maat met :.4g. Daarom omhult Pro
schaal.maat_mm (zelfde manier als kogel_huid.py) en geeft een getal terug dat bij een g-opmaak gewoon leest:
238000 -> "238,000", 2500 -> "2,500", 80 -> "80", 0.08 -> "0.08". Rekenen en vergelijken blijft gewoon float."""

_oud = [None]


def leesbaar(mm):
    """Getal in mm zonder wetenschappelijke notatie (zonder eenheid: de tekst eromheen zegt al "mm")."""
    mm = float(mm)
    a = abs(mm)
    if a >= 100.0:
        return f"{mm:,.0f}"
    if a >= 1.0:
        return f"{mm:.1f}".rstrip("0").rstrip(".")
    if a == 0.0:
        return "0"
    if a >= 0.0001:
        return f"{mm:.4f}".rstrip("0").rstrip(".")
    return "less than 0.0001"


class Maat(float):
    """float die bij een g-opmaak (zoals :.4g in paneel.py en schaal.py) een leesbaar getal geeft."""

    def __format__(self, spec):
        if spec.endswith("g"):
            return leesbaar(self)
        return float.__format__(float(self), spec)


def maat_mm_leesbaar(ob, scene):
    return Maat(_oud[0](ob, scene))


def register(schaal):
    if _oud[0] is None:
        _oud[0] = schaal.maat_mm
        schaal.maat_mm = maat_mm_leesbaar


def unregister(schaal):
    if _oud[0] is not None:
        if schaal.maat_mm is maat_mm_leesbaar:  # alleen terugzetten als het nog ons omhulsel is
            schaal.maat_mm = _oud[0]
        _oud[0] = None
