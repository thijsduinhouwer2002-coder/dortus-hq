"""Sidebar (N), tab Click Cuts: printer, the model that will be cut, one big Split to fit button with a
one-line result, Export, and the four numbered steps folded under More settings."""
import bpy

from . import controle, exporteer, gesloten, hulp, in_een_klik, passingproef, plan, printers, schaal, snedes, volgorde, vrije_snede
from .eigenschappen import bed, magneten, staven
from .vertaal import eigen, t


def grote_knop(layout, idname, tekst, icoon):
    rij = layout.row()
    rij.scale_y = 1.6
    return rij.operator(idname, text=tekst, icon=icoon)


MAX_STAPPEN = 11  # glue steps shown in the panel; README.txt has them all
MAX_RIJEN = 20  # cut rows shown in the panel; more is drawn as one line
ICOON = {"groen": "CHECKMARK", "oranje": "ERROR", "rood": "CANCEL"}


class SPLIT_JOINTS_PT_paneel(bpy.types.Panel):
    bl_label = "Click Cuts"
    bl_idname = "SPLIT_JOINTS_PT_paneel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Click Cuts"

    def draw_header_preset(self, context):
        hulp.knop(self.layout)  # ? opens the guide on dortus.com, like the ? in Cleave's header (lat, Paneel)

    def draw(self, context):
        scene = context.scene
        inst = scene.split_joints
        layout = self.layout

        # one click: printer, Split to fit, result, export (keuring K3, opdracht hoofdchat 23 nov 23:35)
        layout.label(text="Your printer")
        layout.prop(inst, "printer", text="")
        if inst.printer == printers.EIGEN:  # issue #69: the size goes right under Custom, not hidden in More settings
            layout.label(text="Bed size in mm")  # keuring #74 K2: the unit without a hover
            rij = layout.row(align=True)
            rij.prop(inst, "eigen_x", text="X")
            rij.prop(inst, "eigen_y", text="Y")
            rij.prop(inst, "eigen_z", text="Z")
        if scene.get("sj_web_geladen"):  # #1094: settings came from the free web tool
            layout.label(text="Web tool settings loaded", icon="CHECKMARK")
        model = in_een_klik.kies_model(context)
        geen_mesh = in_een_klik.geen_mesh_tekst(context) if model is None else None
        if geen_mesh:  # #529: a text or curve was clicked; name it and give the one button that fixes it
            layout.label(text=geen_mesh, icon="INFO")
            layout.operator("object.convert", text="Convert to mesh", icon="MESH_DATA").target = "MESH"
        elif model is None:  # issue #69: say why Split to fit is grey, instead of a grey button alone
            layout.label(text=in_een_klik.GEEN_MODEL, icon="RESTRICT_SELECT_OFF")
        elif model.type == "MESH":
            layout.label(text=in_een_klik.model_tekst(model.name, len(model.data.polygons)), icon="MESH_DATA")
            if model.get("sj_dicht_weg"):  # #569: say which way the closed copy was made, in plain words
                weg = model["sj_dicht_weg"]
                kol = layout.column(align=True)
                for deel in weg.split(", "):  # two short lines: one was cut off (#582 photo)
                    kol.label(text=weg_regel(deel[0].upper() + deel[1:]), icon="BLANK1")  # keuring #595 K1: each line a capital
            # #692: type the size you want to print (BedSplit step 2), no unit or scale maths
            layout.prop(model, "sj_maat_mm", text="Print size (mm)")
        rij = layout.row()
        rij.scale_y = 2.0
        # depress: the only highlighted button, so the eye lands here first (keuring C2)
        rij.operator("split_joints.split_to_fit", text="Split to fit", icon="MOD_EXPLODE", depress=True)
        uit = in_een_klik.uitslag_tekst(scene)
        zwaar = in_een_klik.zwaar_tekst(context) if not uit and not inst.uitslag else None
        if zwaar:  # speed test 24 nov: estimate per solver (in_een_klik.SEC_PER_MILJOEN), say it before the click
            layout.label(text=zwaar, icon="TIME")
            geheugen = in_een_klik.geheugen_regel(context)
            if geheugen:
                layout.label(text=geheugen, icon="MEMORY")
        if inst.uitslag:
            vak = layout.box().column(align=True)
            vak.alert = True
            for i, regel in enumerate(inst.uitslag.split("\n")):  # #385: size and way out on their own lines
                vak.label(text=regel, icon="ERROR" if i == 0 else "BLANK1")
        elif uit:
            hoofd, detail, goed = uit
            vak = layout.box().column(align=True)
            verloren = gesloten.kwijt_regels(in_een_klik.kwijt_model(scene))
            if verloren:  # above the result: "all fit the bed" alone reads as "ready to print"
                let = vak.column(align=True)
                let.alert = True
                for i, regel in enumerate(verloren):
                    let.label(text=regel, icon="ERROR" if i == 0 else "BLANK1")
            vak.label(text=hoofd, icon="ERROR" if not goed else "INFO" if verloren else "CHECKMARK")
            vak.label(text=detail)
            if not goed:
                vak.label(text="See More settings, step 4")
            noten = in_een_klik.noten_regel(inst.meldingen, inst.meer)
            if noten:
                vak.label(text=noten, icon="INFO")
            if in_een_klik.maat_anders(scene, in_een_klik.kies_model(context)):  # #692
                vak.label(text="Size changed: press", icon="INFO")
                vak.label(text="Split to fit again")
            elif snedes.verschoven(scene):  # keuring K6: only after a moved cut, and name the button
                vak.label(text="Cuts changed: press", icon="INFO")
                vak.label(text="Split to fit again")  # two lines: one was cut off (keuring M2); keeps the cuts
            elif in_een_klik.speling_anders(scene):  # #227: another material can change the clearance
                vak.label(text="Clearance changed: press", icon="INFO")
                vak.label(text="Split to fit again")
        if uit and any(o.get("sj_stuk") for o in scene.objects):
            # issue #208: choose where a piece is cut, right under the result (not hidden in More settings)
            buiten = layout.row()
            rij = buiten.row(align=True)
            rij.operator("split_joints.vrije_snede_tekenen", text="Draw cut", icon=icoon("GREASEPENCIL", "LINE_DATA"))
            rij.operator("split_joints.vrije_snede", text="Cut piece", icon="MOD_BOOLEAN")
            # #582, keuring #595 M1: the video button stands apart after the work steps, so it is not read as "run"
            hulp.video_knop(buiten.row())
            if vrije_snede.stuk_van(context)[1] is not None:  # keuring #212 K1: the other part, without R 180
                layout.operator("split_joints.vrije_snede_om", text="Flip side", icon=icoon("ARROW_LEFTRIGHT", "UV_SYNC_SELECT"))
            volg_vorm(layout, context, inst)
        if uit:
            rij = layout.row()
            rij.scale_y = 1.3  # smaller than Split to fit (keuring C2)
            rij.operator("split_joints.exporteer", text=t("Export parts ({})", inst.formaat), icon="EXPORT")
            if exporteer.niet_opgeslagen(scene):  # #387: two short lines, the sidebar cuts long ones off
                waar = layout.column(align=True)
                waar.label(text="Not saved: files go to temp", icon="INFO")
                waar.label(text="Save first (Ctrl+S)")
        layout.prop(inst, "meer", icon="TRIA_DOWN" if inst.meer else "TRIA_RIGHT", emboss=False)
        if not inst.meer:
            return

        stap = layout.box()
        stap.label(text="1  Printer", icon="MOD_BUILD")  # printer and custom size are chosen at the top (keuring K5)
        b = bed(scene)
        stap.prop(inst, "marge_mm")
        stap.label(text=t("Usable: {:.0f} x {:.0f} x {:.0f} mm", b[0], b[1], b[2]))
        stap.operator("split_joints.laad_web", icon="IMPORT")  # #1094: zip or json from dortus.com/tools/split/

        stap = layout.box()
        stap.label(text="2  Cuts", icon="MOD_BOOLEAN")
        ob = context.active_object
        if ob is not None and ob.type == "MESH" and not ob.get("sj_stuk") and "sj_as" not in ob \
                and not ob.get("sj_pennen") and not ob.get("sj_passing") and not ob.get("sj_vrij"):
            if schaal.buiten_bereik(ob, scene):
                let = stap.column(align=True)
                let.alert = True
                let.label(text=t("Model is {}", plan.maat_tekst(schaal.maat_mm(ob, scene)).split(' (')[0]), icon="ERROR")
                let.label(text="Wrong unit? (mm model in a meter scene)")
                let.operator("split_joints.zet_om_mm", icon="SETTINGS")
            stap.operator("split_joints.maak_gesloten", icon="MOD_REMESH")
            stap.prop(inst, "voxel_mm")
        stap.prop(inst, "schone_snedes")
        stap.prop(inst, "hele_delen")
        grote_knop(stap, "split_joints.plan", "Plan cuts", "GRID")
        lijst = snedes.snede_objecten(scene)
        if lijst:
            kol = stap.column(align=True)
            for s in lijst[:MAX_RIJEN]:
                rij = kol.row(align=True)
                rij.prop(s, "sj_plek_mm", text=t("Cut {} (mm)", snedes.ASNAAM[int(s['sj_as'])]))
                rij.operator("split_joints.snede_weg", text="", icon="X").naam = s.name
            if len(lijst) > MAX_RIJEN:
                kol.label(text=t("and {} more cuts", len(lijst) - MAX_RIJEN))
            st = snedes.stand(context)
            if st:
                n, goed, groot = st
                if goed is None:
                    stap.label(text=t("{} cells: too many, remove cuts", n), icon="ERROR")
                else:
                    stap.label(text=t("{} cells, {} fit the bed", n, goed), icon="CHECKMARK" if goed == n else "ERROR")
        rij = stap.row(align=True)
        rij.label(text="Add cut:")
        for i, letter in enumerate("XYZ"):
            rij.operator("split_joints.snede_erbij", text=letter).as_ = i

        stap = layout.box()
        stap.label(text="3  Joints and numbers", icon="SNAP_FACE_CENTER")
        stap.row().prop(inst, "verbinder", expand=True)
        if inst.verbinder == "MAGNET":
            stap.prop(inst, "magneet")
        elif inst.verbinder == "ROD":
            stap.prop(inst, "staaf_mm")
            stap.prop(inst, "staaf_lengte_mm")
        else:
            stap.prop(inst, "pen_mm")
            stap.prop(inst, "pen_auto")
            stap.prop(inst, "pen_lengte_mm")
            stap.prop(inst, "naven")
        stap.prop(inst, "speling_mm")
        if inst.verbinder == "MAGNET":
            stap.label(text="Magnets use half: clearance on the diameter", icon="INFO")
        elif inst.verbinder == "ROD":
            stap.label(text="Rods: clearance on the diameter", icon="INFO")
        passingproef.teken(stap, context)
        stap.prop(inst, "wand_mm")
        stap.prop(inst, "labels")
        sub = stap.row()
        sub.enabled = inst.labels
        sub.prop(inst, "label_diepte_mm", text="Number depth (mm)")
        grote_knop(stap, "split_joints.split", "Split", "MOD_EXPLODE")

        stap = layout.box()
        stap.label(text="4  Check and export", icon="EXPORT")
        stukken = sorted((o for o in scene.objects if o.get("sj_stuk")), key=lambda o: o["sj_stuk"])
        if stukken:
            stap.prop(inst, "uit_elkaar")
            if len(stukken) > 1:  # #722: the pieces fly in, camera and light, 9:16 for a Short
                stap.operator("split_joints.assemble_clip", text="Assemble clip", icon="CAMERA_DATA")
            rij = stap.row(align=True)
            rij.prop(inst, "kleur", expand=True)
            kol = stap.column(align=True)
            for o in stukken:
                kol.label(text=t("{}: {}", int(o['sj_stuk']), controle.tekst(o)), icon=ICOON.get(o.get("sj_status"), "DOT"))
            pennen = [o for o in scene.objects if o.get("sj_pennen")]
            for p in pennen:
                if p.get("sj_pen_vorm") == "D":  # #695: one pin on a small face, flat side so the part cannot spin around it
                    tekst = t("{} D-pins of {:g} mm, {:g} mm long (flat side, one way)", int(p['sj_pennen']), p['sj_pen_d'], p['sj_pen_lengte'])
                else:
                    tekst = t("{} pins of {:g} mm, {:g} mm long", int(p['sj_pennen']), p['sj_pen_d'], p['sj_pen_lengte'])
                kol.label(text=tekst, icon="DOT")
            for k, n in sorted(magneten(scene).items()):
                kol.label(text=t("{} magnet holes of {} mm (magnets not included)", n, k), icon="DOT")
            for k, n in sorted(staven(scene).items()):
                kol.label(text=t("{} rods of {} mm (rods not included)", n, k), icon="DOT")
            if len(stukken) > 1:
                stappen = volgorde.lees(scene)  # not simply by number: a part can have pins in two directions
                kol.label(text="Fit and glue in these steps:" if stappen else "Try the fit before you glue", icon="INFO")
                for i, (a, b) in enumerate(stappen[:MAX_STAPPEN], 1):
                    kol.label(text=f"{i})  {', '.join(map(str, a))}  +  {', '.join(map(str, b))}")
                if len(stappen) > MAX_STAPPEN:
                    kol.label(text=t("and {} more, see README.txt", len(stappen) - MAX_STAPPEN))
        if stukken:
            vrij = stap.box()
            vrij.label(text="Free cut (one piece, any angle)", icon="MOD_LINEART")
            rij = vrij.row(align=True)
            rij.operator("split_joints.vrije_snede_erbij", text="Add free cut", icon="ADD")
            rij.operator("split_joints.vrije_snede", text="Cut piece", icon="MOD_BOOLEAN")
            vrij.operator("split_joints.vrije_snede_om", text="Flip side", icon=icoon("ARROW_LEFTRIGHT", "UV_SYNC_SELECT"))
            volg_vorm(vrij, context, inst, reik=True)
        if inst.meldingen:
            vak = stap.column(align=True)
            for regel in inst.meldingen.split("\n"):  # all of them (keuring winkeltekst K1: 8 of 16 showed)
                vak.label(text=regel, icon="INFO")
        rij = stap.row(align=True)
        rij.prop(inst, "formaat", expand=True)
        if inst.formaat == "3MF":  # #729
            stap.prop(inst, "een_bestand")
        stap.prop(inst, "plat")
        stap.prop(inst, "leesmij")
        rij = stap.split(factor=0.4)  # label in its own column: "フォルダー" was cut off (#901)
        rij.label(text=eigen("Folder"), translate=False)
        rij.prop(inst, "exportmap", text="")
        h = exporteer.hint(scene)
        if h:
            stap.label(text=h)
        grote_knop(stap, "split_joints.exporteer", t("Export {}", inst.formaat), "EXPORT")


def volg_vorm(layout, context, inst, reik=False):
    """Follow the shape (1.1.26): the switch, and with a cut placed the button that shows the seam first."""
    layout.prop(inst, "volg")
    if not inst.volg:
        return
    if reik:
        layout.prop(inst, "volg_mm")
    stuk, snede = vrije_snede.stuk_van(context)
    if stuk is None or snede is None:
        return
    klaar = vrije_snede.naad_klaar(stuk, snede) is not None
    layout.operator("split_joints.toon_naad", text="Seam shown: Cut piece uses it" if klaar else "Show seam",
                    icon="CHECKMARK" if klaar else "HIDE_OFF")


def weg_regel(regel):
    """#901: the stored line after Make watertight ("3 holes closed") in the language of Blender."""
    eerste = regel.split(" ")[0]
    if eerste.isdigit() and regel == f"{eerste} holes closed":
        return t("{} holes closed", int(eerste))
    return t(regel)


def icoon(*namen):
    """First icon name this Blender knows (icon names change between 4.2 and 5.x), else none."""
    bekend = bpy.types.UILayout.bl_rna.functions["operator"].parameters["icon"].enum_items.keys()
    return next((n for n in namen if n in bekend), "NONE")


KLASSEN = (SPLIT_JOINTS_PT_paneel,)
