"""Click Cuts droombeeld (14 dec 2026): een draagbare cosplay-helm die niet op het bed past, en dezelfde helm in delen.

blender -b --factory-startup --python hb_helm.py -- <click_cuts.zip> <modelmap SciFiHelmet> <uit.png> <json> [samples] [schaal%]
Omgeving: HELMB_BRON=<deze map> (verplicht), HB_PRINTER (standaard A1MINI), en de HB_*- en HELM_*-knoppen.

Gebruikt de functies van ../../cuts-hoofdbeeld/bron/hoofdbeeld.py (studio, goud, pennen, bouwvolume, camera) en
helmmodel.py (holle helm). Snijden met de echte knop Split to fit van Click Cuts uit de zip van main, met
Thin walls (binnenblokjes) aan zoals standaard. Kleuren per stuk komen van de add-on. Alleen voor het beeld: de
stukken staan uit elkaar en een gouden pen staat op elk gatenpaar halverwege de twee stukken.
Ook bruikbaar als <hoofdbeeld.py> voor ../../cuts-galerij/bron/bed.py (dat leest laad() en splits()).
Model: Sci-Fi Helmet (Khronos glTF-Sample-Assets, CC0 1.0). Render in Blender, geen foto van een print, geen AI-beeld.
"""
import os

_d = os.environ["HELMB_BRON"]
exec(compile(open(os.path.join(_d, "../../cuts-hoofdbeeld/bron/hoofdbeeld.py")).read().rsplit("\nmain()", 1)[0],
             "hoofdbeeld.py", "exec"))  # noqa: S102
exec(compile(open(os.path.join(_d, "helmmodel.py")).read(), "helmmodel.py", "exec"))  # noqa: S102

PRINTER = os.environ.get("HB_PRINTER", "A1MINI")
BED = {"A1MINI": 180.0, "MINI": 180.0, "A1": 256.0, "ENDER3": 220.0}.get(PRINTER, 256.0)
HELM_INFO = {}


def laad():
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    s = bpy.context.scene
    for o in list(s.objects):
        bpy.data.objects.remove(o)
    s.unit_settings.system = "METRIC"
    s.unit_settings.scale_length = 0.001
    s.unit_settings.length_unit = "MILLIMETERS"
    ob, dims, info = maak_helm(MODEL)
    HELM_INFO.update(info)
    log("model mm", [round(v, 1) for v in dims])
    return ob, dims


def echte_huid(stukken, echt):
    """Delen krijgen de normalen en de UV van het echte model (Data Transfer), zodat het oppervlak strak is zoals
    het origineel en niet gekreukt door de voxel remesh. De kleur van elk deel blijft, over de echte textuur heen
    (HB_TINT), zodat je het kruis van het schild ook rechts terugziet. Alleen voor het beeld: de vorm verandert niet."""
    beeld = None
    for m in echt.data.materials:
        if m and m.node_tree and "body" in m.name.lower():
            beeld = next((n.image for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image
                          and "diff" in n.image.name.lower()), None)
    if beeld is None:
        for m in echt.data.materials:
            if m and m.node_tree:
                beeld = beeld or next((n.image for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image), None)
    tint = float(os.environ.get("HB_TINT", "0.55"))
    afst = float(os.environ.get("HB_HUID_AFST", "2.5"))
    for o in stukken:
        if not o.data.uv_layers:
            o.data.uv_layers.new(name="UVMap")
        mod = o.modifiers.new("huid", "DATA_TRANSFER")
        mod.object = echt
        mod.use_loop_data = True
        mod.data_types_loops = {"CUSTOM_NORMAL", "UV"}
        mod.loop_mapping = "POLYINTERP_NEAREST"
        mod.use_max_distance = True
        mod.max_distance = afst
        for x in bpy.context.view_layer.objects:
            x.select_set(False)
        bpy.context.view_layer.objects.active = o
        o.select_set(True)
        try:
            bpy.ops.object.modifier_apply(modifier=mod.name)
        except Exception as e:  # noqa: BLE001
            print("[hb] huid niet toegepast", o.name, e)
            o.modifiers.remove(mod)
        if beeld is not None:
            m = o.data.materials[0]
            nt = m.node_tree
            b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
            kleur = tuple(b.inputs["Base Color"].default_value)
            tx = nt.nodes.new("ShaderNodeTexImage")
            tx.image = beeld
            mix = nt.nodes.new("ShaderNodeMix")
            mix.data_type = "RGBA"
            mix.blend_type = "MIX"
            mix.inputs[0].default_value = tint
            a_in = next(s for s in mix.inputs if s.identifier == "A_Color")
            b_in = next(s for s in mix.inputs if s.identifier == "B_Color")
            uit = next(s for s in mix.outputs if s.identifier == "Result_Color")
            nt.links.new(tx.outputs["Color"], a_in)
            b_in.default_value = kleur
            nt.links.new(uit, b.inputs["Base Color"])
            b.inputs["Roughness"].default_value = 0.55
    print("[hb] echte huid op", len(stukken), "delen, textuur", beeld.name if beeld else None)


def knip_echt(stukken, echt):
    """Weergave van de delen rechts: het echte schild (eigen vorm en textuur) geknipt langs dezelfde sneden die
    Split to fit maakte. Elk deel van de add-on is een cel tussen de snijvlakken; zijn grenzen (bounding box in
    modelruimte) zijn precies die vlakken. Het geknipte stuk komt op de plek van het echte deel, dat verborgen
    wordt in de render. Pennen, aantallen en maten komen van de echte delen. Alleen voor het hoofdbeeld."""
    import bmesh
    tint = float(os.environ.get("HB_TINT", "0.5"))
    rand = 0.3  # mm, zodat buren elkaar net raken op het snijvlak
    for o in stukken:
        ps = [v.co for v in o.data.vertices]
        lo = Vector([min(p[i] for p in ps) for i in range(3)])
        hi = Vector([max(p[i] for p in ps) for i in range(3)])
        bm = bmesh.new()
        bm.from_mesh(echt.data)
        for i in range(3):
            for waarde, teken in ((lo[i] - rand, -1), (hi[i] + rand, 1)):
                no = Vector((0, 0, 0))
                no[i] = teken
                co = Vector((0, 0, 0))
                co[i] = waarde
                geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
                bmesh.ops.bisect_plane(bm, geom=geom, plane_co=co, plane_no=no, clear_outer=True)
        me = bpy.data.meshes.new(f"knip_{o.name}")
        bm.to_mesh(me)
        bm.free()
        # het deel zelf krijgt de geknipte vorm als mesh (zelfde plek, zelfde naam), zodat alles wat daarna met
        # de delen gebeurt (kaders, zichtbaarheid per beeld) gewoon blijft werken
        kleur = tuple(o.color)
        k = o
        oud = o.data
        o.data = me
        for m0 in echt.data.materials:
            m = m0.copy()
            nt = m.node_tree
            b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
            if b is not None:
                inp = b.inputs["Base Color"]
                bron = inp.links[0].from_socket if inp.is_linked else None
                mix = nt.nodes.new("ShaderNodeMix")
                mix.data_type = "RGBA"
                mix.blend_type = "MIX"
                mix.inputs[0].default_value = tint
                a_in = next(s for s in mix.inputs if s.identifier == "A_Color")
                b_in = next(s for s in mix.inputs if s.identifier == "B_Color")
                tx = next((n for n in nt.nodes if n.type == "TEX_IMAGE" and n.image
                           and "diff" in n.image.name.lower()), None)
                if tx is not None:
                    nt.links.new(tx.outputs["Color"], a_in)
                elif bron is not None:
                    nt.links.new(bron, a_in)
                else:
                    a_in.default_value = tuple(inp.default_value)
                b_in.default_value = kleur
                nt.links.new(next(s for s in mix.outputs if s.identifier == "Result_Color"), inp)
            me.materials.append(m)
        # normalen van het echte schild (zelfde oppervlak, in modelruimte), anders strepen door de lange driehoeken
        mod = k.modifiers.new("normalen", "DATA_TRANSFER")
        mod.object = echt
        mod.use_object_transform = False
        mod.use_loop_data = True
        mod.data_types_loops = {"CUSTOM_NORMAL"}
        mod.loop_mapping = "POLYINTERP_NEAREST"
        for p_ in me.polygons:
            p_.use_smooth = True
        bpy.data.meshes.remove(oud)
    print("[hb] geknipt echt schild op", len(stukken), "delen; textuur",
          [n.image.name for m in echt.data.materials if m and m.node_tree for n in m.node_tree.nodes
           if n.type == "TEX_IMAGE" and n.image])


def main():
    global BX, BY
    ob, dims = laad()
    h = dims.z
    voor, stukken, bak = splits(ob)
    for b in bak:
        bpy.data.objects.remove(b)
    kleur_stukken(stukken)
    echt0 = next((o for o in bpy.context.scene.objects if o.get("droom_echt")), None)
    if echt0 is not None and os.environ.get("HB_ECHT_HUID", "0") == "1":
        echt0.hide_set(False)
        bpy.context.view_layer.update()
        echte_huid(stukken, echt0)
        echt0.hide_set(True)
    afstand = float(os.environ.get("HB_AFSTAND", str(BED * 1.9)))
    links, rechts = Vector((-afstand, 0, 0)), Vector((afstand * float(os.environ.get("HB_RECHTS", "0.6")), 0, 0))
    echt = next((o for o in bpy.context.scene.objects if o.get("droom_echt")), None)
    if echt is not None:  # het model met zijn eigen textuur links in beeld (het schild)
        bpy.data.objects.remove(voor)
        voor = echt
        voor.hide_set(False)
    else:
        voor.data.materials.clear()
        voor.data.materials.append(plastic("voor", srgb(os.environ.get("HB_VOOR_KLEUR", "C9C2CF")), rough=0.45, coat=0.1))
    voor.location = links
    voor.rotation_euler = (0, 0, float(os.environ.get("HB_VOOR_DRAAI", "0")))
    d = uit_elkaar(stukken, rechts)
    n_pen = pennen(stukken, d, rechts, goud())
    if echt is not None and os.environ.get("HB_KNIP", "1") == "1":
        knip_echt(stukken, echt)
    vol = bouwvolume(links)
    studio(h * float(os.environ.get("HB_STUDIO", "1.0")))
    s = bpy.context.scene
    # vloer naar voren verlengen: anders ziet de camera de voorrand van de studiovloer
    bpy.ops.mesh.primitive_plane_add(size=60 * h, location=(0, -25 * h, -0.4))
    vloer = bpy.context.active_object
    vloer.name = "wand vloer"
    vloer.data.materials.append(next(o for o in s.objects if o.name == "wand").data.materials[0])
    licht = float(os.environ.get("HB_LICHT", "1.0"))
    for o in s.objects:
        if o.type == "LIGHT":
            o.data.energy *= licht
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = SAMPLES
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 6
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = BX, BY, SCHAAL
    s.view_settings.view_transform = "AgX"
    try:
        s.view_settings.look = "AgX - Punchy"
    except Exception:  # noqa: BLE001
        pass
    bpy.context.view_layer.update()
    objs = [voor] + stukken + vol
    zichtbaar = set(objs) | {o for o in s.objects if o.get("hb_pen") or o.name.startswith("wand")}
    for o in s.objects:
        if o.type == "MESH":
            o.hide_render = o not in zichtbaar
    xb = (float(os.environ.get("HB_X0", "0.40")), float(os.environ.get("HB_X1", "0.975")))
    camera(objs, Vector((float(os.environ.get("HB_DRAAI", "0.3")), -1.0, float(os.environ.get("HB_KANTEL", "0.22")))),
           xb, (float(os.environ.get("HB_Y0", "0.17")), float(os.environ.get("HB_Y1", "0.90"))), lens=70)
    cam = s.camera

    def vak(lijst):
        uv = [world_to_camera_view(s, cam, p) for p in punten(lijst)]
        return [min(q.x for q in uv), max(q.x for q in uv), 1 - max(q.y for q in uv), 1 - min(q.y for q in uv)]

    def vak_stuk(o):
        return vak([o])

    maten = [sorted(round(v, 1) for v in o.dimensions) for o in stukken]
    meta = {"model": H_BRON, "hoogte_mm": round(h, 1), "breedte_mm": round(dims.x, 1), "diepte_mm": round(dims.y, 1),
            "printer": PRINTER, "bed_mm": BED, "stukken": len(stukken), "pennen": n_pen,
            "pennen_in_blokjes": int(s.get("sj_naven", 0)),
            "status": [o.get("sj_status") for o in stukken], "grootste_stuk_mm": max(maten, key=lambda m: m[2]),
            "alle_passen": all(m[2] <= BED for m in maten), "helm": HELM_INFO,
            "uitslag": s.split_joints.uitslag,
            "vak_voor": vak([voor]), "vak_bed": vak(vol[:1]), "vak_na": vak(stukken),
            "vak_stukken": {str(o["sj_stuk"]): vak_stuk(o) for o in stukken}}
    with open(META, "w") as f:
        json.dump(meta, f, indent=1)
    log("meta", json.dumps(meta))
    if os.environ.get("HB_BLEND"):
        bpy.ops.wm.save_as_mainfile(filepath=os.environ["HB_BLEND"])
    s.render.filepath = UIT
    bpy.ops.render.render(write_still=True)
    log("klaar", UIT)
    # extra kaders: HB_EXTRA="naam:BxH:x0,x1,y0,y1;..." (vak van het hele tafereel, y van onder), zelfde scene
    for deel in [x for x in os.environ.get("HB_EXTRA", "").split(";") if x.strip()]:
        naam, maat, v = deel.split(":")
        BX, BY = (int(x) for x in maat.split("x"))
        x0, x1, y0, y1 = (float(x) for x in v.split(","))
        s.render.resolution_x, s.render.resolution_y = BX, BY
        camera(objs, Vector((float(os.environ.get("HB_DRAAI", "0.3")), -1.0, float(os.environ.get("HB_KANTEL", "0.22")))),
               (x0, x1), (y0, y1), lens=70)
        cam = s.camera
        m2 = dict(meta, vak_voor=vak([voor]), vak_bed=vak(vol[:1]), vak_na=vak(stukken),
                  vak_stukken={str(o["sj_stuk"]): vak_stuk(o) for o in stukken}, maat=[BX, BY])
        with open(META.replace(".json", f"-{naam}.json"), "w") as f:
            json.dump(m2, f, indent=1)
        s.render.filepath = UIT.replace(".png", f"-{naam}.png")
        bpy.ops.render.render(write_still=True)
        log("klaar", s.render.filepath)


main()
