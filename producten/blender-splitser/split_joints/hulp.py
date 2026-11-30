"""Help: a ? button in the panel header and right click > Online Manual on every Click Cuts button.

Both open the guide on dortus.com in the browser (Blender's own wm.url_open). Click Cuts itself makes no
network connection. A film button after Draw cut and Cut piece opens our short video of that tool, also only on a
click. Gap from the lat (organisatie/lat/click-cuts.md, Paneel): Cleave has a ? button."""
import bpy

HULP = "https://dortus.com/click-cuts/"
# #582: our own Short per hard tool, like BagaPie's Tutorial button (lat, Uitleg). Only opens on a click.
VIDEO_DRAW_CUT = "https://youtube.com/shorts/lpwzHKMwZ-s"

# operator -> part of the guide (anchors on dortus.com/click-cuts/)
STUKKEN = (
    ("bpy.ops.split_joints.split_to_fit*", "#first-split"),
    ("bpy.ops.split_joints.exporteer", "#first-split"),
    ("bpy.ops.split_joints.zet_om_mm", "#faq"),
    ("bpy.ops.split_joints.passing_*", "#fit-test"),
    ("bpy.ops.split_joints.vrije_snede*", "#free-cut"),
    ("bpy.ops.split_joints.video_draw_cut", "#free-cut"),
    ("bpy.ops.split_joints.maak_gesloten", "#panel"),
    ("bpy.ops.split_joints.plan", "#panel"),
    ("bpy.ops.split_joints.snede_*", "#panel"),
    ("bpy.ops.split_joints.split", "#panel"),
    ("bpy.types.splitjointsinstellingen.verbinder", "#magnets"),
    ("bpy.types.splitjointsinstellingen.magneet", "#magnets"),
    ("bpy.types.splitjointsinstellingen.plat", "#flat"),
    ("bpy.types.splitjointsinstellingen.*", "#panel"),
)


def handboek():
    return HULP, STUKKEN


def knop(layout):
    op = layout.operator("wm.url_open", text="", icon="QUESTION", emboss=False)
    op.url = HULP


def open_link(url):
    """One place that hands a link to the browser; the e2e test puts a fake here."""
    return bpy.ops.wm.url_open(url=url)


class SPLIT_JOINTS_OT_video_draw_cut(bpy.types.Operator):
    bl_idname = "split_joints.video_draw_cut"
    bl_label = "Watch Draw cut"
    bl_description = "Watch Draw cut (short video)"

    def execute(self, context):
        open_link(VIDEO_DRAW_CUT)
        return {"FINISHED"}


def video_knop(layout):
    layout.operator("split_joints.video_draw_cut", text="", icon="FILE_MOVIE")  # keuring #595 K2: a film, not "play"


def koppel():
    bpy.utils.register_manual_map(handboek)


def ontkoppel():
    bpy.utils.unregister_manual_map(handboek)


KLASSEN = (SPLIT_JOINTS_OT_video_draw_cut,)
