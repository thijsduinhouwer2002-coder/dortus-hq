"""Pro 1.2.27: Convert to mm voor een figuur aan een rig (gratis schaal.py onveranderd, toets_zips eist dat).

12 dec (Pro-koper, MakeHuman-FBX, Blender 4.2): het figuur staat in Blender 17,48 m hoog (rig schaal 0,1). De gratis
beste_keuze laat mm voorgaan zodra dat binnen 5 tot 500 mm valt, dus 17,5 mm, en dan gaf elk gewricht "Too thin". Een mesh
aan een rig is een figuur, geen losse STL in mm: dan wint de grootste maat binnen 5 tot 500 mm (174,8 mm). Zonder rig blijft
de gratis keuze (een STL van 32 mm blijft 32 mm, keuring 9 dec). Pro omhult schaal.beste_keuze; de operator zoekt die naam
in de module op, dus het omhulsel werkt ook voor de knop."""

_oud = [None, None]  # (beste_keuze, de module schaal)


def met_rig(ob):
    """Hangt de mesh aan een armature (Armature-modifier met object, of een armature als ouder)?"""
    if any(m.type == "ARMATURE" and m.object is not None for m in ob.modifiers):
        return True
    p = ob.parent
    while p is not None:
        if p.type == "ARMATURE":
            return True
        p = p.parent
    return False


def beste_keuze_rig(ob):
    if not met_rig(ob):
        return _oud[0](ob)
    schaal = _oud[1]
    eenheden = max(ob.dimensions)
    goed = [(eenheden * f * 1000.0, f, eenheid) for f, eenheid in schaal.KEUZES
            if schaal.MIN_MM <= eenheden * f * 1000.0 <= schaal.MAX_MM]
    if not goed:
        return None
    _, f, eenheid = max(goed)
    return f, eenheid


def register(schaal):
    if _oud[0] is None:
        _oud[0], _oud[1] = schaal.beste_keuze, schaal
        schaal.beste_keuze = beste_keuze_rig


def unregister(schaal):
    if _oud[0] is not None:
        if schaal.beste_keuze is beste_keuze_rig:  # alleen terugzetten als het nog ons omhulsel is
            schaal.beste_keuze = _oud[0]
        _oud[0] = _oud[1] = None
