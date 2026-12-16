"""Click Bind: controle vooraf. Alles wat het binden onveilig maakt, melden we voordat er iets verandert."""


def problemen(objs, arm):
    """Lijst met meldingen (Engels, voor de gebruiker). Leeg = veilig om te binden."""
    uit = []
    if arm is None or arm.type != "ARMATURE" or not arm.data.bones:
        return ["the armature has no bones"]
    vervormend = {b.name for b in arm.data.bones if b.use_deform}
    if not vervormend:
        uit.append("no bone has Deform turned on (Bone Properties > Deform)")
    if not objs or not any(len(o.data.vertices) for o in objs):
        uit.append("select at least one mesh with vertices")
    for o in objs:
        me = o.data
        gebruikers = me.users - (1 if me.use_fake_user else 0)
        if gebruikers > 1:
            uit.append(f"'{o.name}' shares its mesh data with {gebruikers - 1} other object(s): "
                       "use Object > Relations > Make Single User first")
        slot = [g.name for g in o.vertex_groups if g.lock_weight and g.name in vervormend]
        if slot:
            uit.append(f"'{o.name}' has locked vertex groups ({', '.join(slot[:3])}): unlock them or work on a copy")
        spiegel = [m.name for m in o.modifiers if m.type == "MIRROR"]
        if spiegel:
            uit.append(f"'{o.name}' has a Mirror modifier ({spiegel[0]}): Click Bind uses the mesh without "
                       "modifiers, apply or remove the Mirror first")
    return uit
