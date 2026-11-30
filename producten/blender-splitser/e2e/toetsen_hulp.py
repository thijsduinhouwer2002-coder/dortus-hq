"""Help (issue #268): the ? in the panel header and right click > Online Manual lead to dortus.com/click-cuts/.
Video (#582): the film button after Cut piece hands our Short to the browser, checked with a fake, no network."""
import os
import types

import bpy

from hulp import stap

KORT = "https://youtube.com/shorts/lpwzHKMwZ-s"  # live since 29 nov (commercie/geplaatst.md)

VERWACHT = {
    "bpy.ops.split_joints.split_to_fit": "#first-split",
    "bpy.ops.split_joints.passing_maak": "#fit-test",
    "bpy.ops.split_joints.vrije_snede_tekenen": "#free-cut",
    "bpy.ops.split_joints.plan": "#panel",
    "bpy.types.SplitJointsInstellingen.verbinder": "#magnets",
    "bpy.types.SplitJointsInstellingen.plat": "#flat",
    "bpy.types.SplitJointsInstellingen.speling_mm": "#panel",
}


def alles(uitmap):
    from bl_operators.wm import WM_OT_doc_view_manual as Handboek
    for rna_id, anker in VERWACHT.items():
        url = Handboek._lookup_rna_url(rna_id, verbose=False)
        stap(f"handboek {rna_id}", url == "https://dortus.com/click-cuts/" + anker, f"{url}")
    paneel = bpy.types.SPLIT_JOINTS_PT_paneel
    stap("paneel heeft een ?-knop in de kop", hasattr(paneel, "draw_header_preset"))


class _NepLaag:
    """Stands in for a UILayout: records every operator button with the row it is in (#582)."""

    def __init__(self, log):
        self._log = log

    def __getattr__(self, naam):
        if naam in ("row", "column", "box", "split", "grid_flow", "column_flow"):
            return lambda *a, **k: _NepLaag(self._log)
        if naam == "operator":
            def knop(idname, **k):
                uit = types.SimpleNamespace()
                self._log.append((id(self), idname, k.get("icon"), k.get("text"), uit))
                return uit
            return knop
        return lambda *a, **k: types.SimpleNamespace()


def video(uitmap=None):
    """#582: a film button right after Cut piece opens our own Short of Draw cut, only on a click."""
    import importlib
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import modellen
    h = importlib.import_module("bl_ext.user_default.click_cuts.hulp")
    p = importlib.import_module("bl_ext.user_default.click_cuts.paneel")
    stap("video: link is onze Short van Draw cut", h.VIDEO_DRAW_CUT == KORT, h.VIDEO_DRAW_CUT)
    tip = bpy.ops.split_joints.video_draw_cut.get_rna_type().description
    stap("video: knoptip zegt wat het is", tip == "Watch Draw cut (short video)", tip)
    gezien = []
    oud = h.open_link
    h.open_link = gezien.append  # fake: no browser, no network in the test
    try:
        r = bpy.ops.split_joints.video_draw_cut()
    finally:
        h.open_link = oud
    stap("video: klik geeft precies die link door, één keer", r == {"FINISHED"} and gezien == [KORT], f"{r} {gezien}")

    s = modellen.mm_scene()
    s.split_joints.printer = "A1MINI"
    ob = modellen.doos(500.0, 150.0, 120.0)
    modellen.actief(ob)
    r = bpy.ops.split_joints.split_to_fit()
    log_ = []
    p.SPLIT_JOINTS_PT_paneel.draw(types.SimpleNamespace(layout=_NepLaag(log_)), bpy.context)
    namen = [k[1] for k in log_]
    i = namen.index("split_joints.vrije_snede_tekenen") if "split_joints.vrije_snede_tekenen" in namen else -1
    j = namen.index("split_joints.vrije_snede") if "split_joints.vrije_snede" in namen else -1
    v = namen.index("split_joints.video_draw_cut") if "split_joints.video_draw_cut" in namen else -1
    # keuring #595 M1: Draw cut and Cut piece together, the film button straight after Cut piece in its own row
    stap("video: filmknop direct na Cut piece, apart van de werkrij, zonder tekst",
         i >= 0 and j == i + 1 and v == j + 1 and log_[i][0] == log_[j][0] and log_[v][0] != log_[j][0]
         and log_[v][2] == "FILE_MOVIE" and log_[v][3] == "", f"{r} {[(k[0] % 1000, k[1], k[2]) for k in log_]}")
    stap("video: één filmknop in het paneel", namen.count("split_joints.video_draw_cut") == 1, f"{namen}")
