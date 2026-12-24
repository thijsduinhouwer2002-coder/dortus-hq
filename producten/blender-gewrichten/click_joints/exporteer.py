"""Operator click_joints.exporteer: elk zichtbaar gewrichtsdeel als STL of 3MF (keuze in het paneel), in millimeter."""
import os
import tempfile

import bpy

from . import drie_mf
from .eigenschappen import eenheid_per_mm
from .uit_elkaar import echte_plek


STANDAARD = "//click_joints/"


def exportmap(scene):
    pad = scene.click_joints.exportmap or STANDAARD
    if pad.startswith("//") and not bpy.data.filepath:
        return os.path.join(tempfile.gettempdir(), "click_joints")
    return bpy.path.abspath(pad)


def hint(scene):
    """Korte tekst voor het paneel: waar de bestanden heen gaan als de map leeg is."""
    if scene.click_joints.exportmap:
        return None
    if bpy.data.filepath:
        return "Saves next to the .blend"
    return "Saves to a temporary folder"


def delen(context):
    return [o for o in context.view_layer.objects if o is not None and o.get("cj_deel") and o.visible_get()]


def bestandsnamen(lijst):
    """Per deel een eigen bestandsnaam zonder extensie. clean_name maakt van "Arm:L" en "Arm_L" allebei "Arm_L", en
    Windows en macOS zien "Arm_L" en "arm_l" als hetzelfde bestand: het ene deel schreef stil over het andere heen."""
    bezet, uit = set(), []
    schoon = [bpy.path.clean_name(o.name) for o in lijst]
    eigen = {n.casefold() for n in schoon}
    for n in schoon:
        naam, k = n, 2
        while naam.casefold() in bezet or (naam != n and naam.casefold() in eigen):
            naam, k = f"{n}_{k}", k + 1
        bezet.add(naam.casefold())
        uit.append(naam)
    return uit


class CLICK_JOINTS_OT_exporteer(bpy.types.Operator):
    bl_idname = "click_joints.exporteer"
    bl_label = "Export"
    bl_description = "Write every visible joint part as an STL or 3MF file in millimeters"

    def execute(self, context):
        formaat = context.scene.click_joints.formaat
        lijst = delen(context)
        if not lijst:
            self.report({"WARNING"}, "There are no joint parts to export yet")
            return {"CANCELLED"}
        map_ = exportmap(context.scene)
        try:
            os.makedirs(map_, exist_ok=True)
        except OSError as e:
            self.report({"ERROR"}, f"Cannot make the export folder {map_} ({e.strerror}). Pick another Folder above Export.")
            return {"CANCELLED"}
        schaal = 1.0 / eenheid_per_mm(context.scene)  # Blender-eenheden naar mm
        actief = context.view_layer.objects.active
        gekozen = [o for o in context.view_layer.objects if o is not None and o.select_get()]
        geschreven, mis = [], ""
        try:
            with echte_plek(lijst):  # opengewerkt beeld even uit: het bestand krijgt de echte plek
                if formaat == "3MF":
                    geschreven = self.schrijf_3mf(context, lijst, map_, schaal)
                else:
                    geschreven = self.schrijf(context, lijst, map_, schaal)
        except OSError as e:  # map alleen lezen, schijf vol, of het bestand is nog open in de slicer
            mis = f"{e.strerror}: {e.filename}" if e.strerror else str(e)
        context.view_layer.update()
        for o in context.view_layer.objects:  # selectie terug zoals hij was (na Place joint: niets)
            if o is not None:
                o.select_set(o in gekozen)
        context.view_layer.objects.active = actief
        if mis:
            self.report({"ERROR"}, f"Export stopped: {mis}. Some files may be missing. Close them in other programs, or "
                                   "pick another Folder, then export again.")
            return {"CANCELLED"}
        context.scene["cj_laatste_export"] = geschreven
        waar = "" if bpy.data.filepath or context.scene.click_joints.exportmap else \
            " (temporary folder: save your .blend and export again to get them next to it)"
        self.report({"INFO"}, f"{len(geschreven)} {formaat} files in {map_}{waar}")  # reis nieuwe koper 11 dec
        return {"FINISHED"}

    @staticmethod
    def schrijf(context, lijst, map_, schaal):
        geschreven = []
        context.view_layer.update()
        for deel, naam in zip(lijst, bestandsnamen(lijst)):
            pad = os.path.join(map_, naam + ".stl")
            drie_mf.schrijf_stl(deel, pad, schaal)
            deel["cj_stl"] = pad
            geschreven.append(pad)
        return geschreven


    @staticmethod
    def schrijf_3mf(context, lijst, map_, schaal):
        geschreven = []
        context.view_layer.update()
        for deel, naam in zip(lijst, bestandsnamen(lijst)):
            pad = os.path.join(map_, naam + ".3mf")
            deel["cj_3mf_driehoeken"] = drie_mf.schrijf(deel, pad, schaal)
            deel["cj_3mf"] = pad
            geschreven.append(pad)
        return geschreven


KLASSEN = (CLICK_JOINTS_OT_exporteer,)
