"""Assemble clip (issue #722, lat: Papercraft Pro has a button that animates its build).

One click after a split: every piece flies in from outside to its real place, one after the other in glue
order (the piece numbers), and a camera with a light looks at all of them. The scene is set to 1080 x 1920
(9:16), 24 fps, so Render Animation (Ctrl+F12) gives a clip for a Short without more clicks.

The motion sits on delta_location keyframes; the mesh and the location stay put. uit_elkaar.echte_plek takes
the action off for a moment, so the export always has the real position, on any frame."""
import math

import bpy
from mathutils import Vector

from .eigenschappen import eenheid_per_mm

AFSTAND = 1.0       # a piece starts this part of its distance to the middle further out
OMHOOG = 0.2        # and this part of the model size higher
VLIEG = 24          # frames one piece needs to fly in (1 s)
NA = 16             # frames between the starts of two pieces, if the clip has room for it
SAMEN_MIN = 96      # all pieces are in place on frame 1 + samen, samen between these two (4 to 7.5 s)
SAMEN_MAX = 180
RUST = 48           # frames the finished model stays in view while the camera moves in (2 s)
FPS = 24
CAMERA = "Click Cuts camera"
LICHT = "Click Cuts light"
ACTIE = "Click Cuts clip"


def samen_voor(n):
    """Frames until every piece is in place: each piece gets its own moment, the whole clip stays 6 to 10 s
    (a Short that has time to show the build, not a blink)."""
    return min(max(VLIEG + (n - 1) * NA, SAMEN_MIN), SAMEN_MAX)


def _stukken(scene):
    return sorted((o for o in scene.objects if o.get("sj_stuk")), key=lambda o: o["sj_stuk"])


def fcurves(ob):
    """F-curves of the object's action in 4.2 (action.fcurves) and 4.4+/5.x (layered actions)."""
    ad = ob.animation_data
    act = ad.action if ad else None
    if act is None:
        return []
    slot = getattr(ad, "action_slot", None)
    if slot is not None:
        try:
            from bpy_extras.anim_utils import action_get_channelbag_for_slot
            bag = action_get_channelbag_for_slot(act, slot)
            if bag is not None:
                return list(bag.fcurves)
        except ImportError:
            pass
    return list(getattr(act, "fcurves", []))


def wis(scene):
    """Remove the clip motion (the pieces stand at their real place again) and show what the clip hid."""
    for o in scene.objects:
        if o.get("sj_clip"):
            o.animation_data_clear()
            del o["sj_clip"]
    for naam in scene.get("sj_clip_verborgen", []):
        o = bpy.data.objects.get(naam)
        if o is not None:
            o.hide_render = False
    if "sj_clip_verborgen" in scene:
        del scene["sj_clip_verborgen"]


def verschuiving(ob, midden, maat, u):
    """Start offset of a piece in scene units: away from the middle and a little up, so it drops into place."""
    d = (Vector(ob.get("sj_midden_mm", midden)) - midden)
    if d.length < 0.05 * maat:  # a piece in the middle (or a single piece) comes from above
        d = Vector((0.0, 0.0, 1.0)) * maat
    return (d * AFSTAND + Vector((0.0, 0.0, OMHOOG * maat))) * u


def _hoeken(ob, extra=Vector()):
    return [ob.matrix_world @ Vector(c) + extra for c in ob.bound_box]


def _midden(punten):
    lo = Vector(tuple(min(p[i] for p in punten) for i in range(3)))
    hi = Vector(tuple(max(p[i] for p in punten) for i in range(3)))
    return (lo + hi) / 2.0


def afstand(punten, c, kijk, rot, tan_h, tan_v, marge):
    """Smallest camera distance from c along kijk at which every point is inside the frame with this margin
    (part of the width or height on each side): depth - x / tan >= 0 for the x and y of each point."""
    x_as, y_as = rot @ Vector((1.0, 0.0, 0.0)), rot @ Vector((0.0, 1.0, 0.0))
    th, tv = tan_h * (1.0 - 2.0 * marge), tan_v * (1.0 - 2.0 * marge)
    d = 0.0
    for p in punten:
        q = p - c
        d = max(d, q.dot(kijk) + abs(q.dot(x_as)) / th, q.dot(kijk) + abs(q.dot(y_as)) / tv)
    return d


def _camera(scene, uit, echt, laatst, samen):
    """uit: the corners of the pieces at their start, echt: at their place, laatst: frame the last piece starts.
    The camera holds the wide shot until the last piece starts, then moves in so the model fills the frame."""
    cam = bpy.data.objects.get(CAMERA)
    if cam is None or cam.type != "CAMERA":
        cam = bpy.data.objects.new(CAMERA, bpy.data.cameras.new(CAMERA))
        scene.collection.objects.link(cam)
    elif cam.name not in scene.objects:
        scene.collection.objects.link(cam)
    cam.animation_data_clear()
    data = cam.data
    data.lens = 35.0
    data.sensor_fit = "HORIZONTAL"  # the narrow side of 9:16 decides what fits
    data.sensor_width = 36.0
    tan_h = data.sensor_width / 2.0 / data.lens
    tan_v = tan_h * 1920.0 / 1080.0
    kijk = Vector((0.55, -1.0, 0.5)).normalized()  # front right, a little from above
    q = (-kijk).to_track_quat("-Z", "Y")
    c1, c2 = _midden(uit + echt), _midden(echt)
    d1 = afstand(uit + echt, c1, kijk, q, tan_h, tan_v, 0.05)
    d2 = afstand(echt, c2, kijk, q, tan_h, tan_v, 0.10)
    r = max((p - c1).length for p in uit + echt) or 1.0
    data.clip_start = max(min(d1, d2) - 2.0 * r, min(d1, d2) * 0.01)
    data.clip_end = max(d1, d2) + 3.0 * r
    cam.rotation_euler = q.to_euler()
    eind = 1 + samen + RUST
    for frame, c, d in ((1, c1, d1), (laatst, c1, d1), (1 + samen, c2, d2), (eind, c2, d2 * 0.96)):
        cam.location = c + kijk * d
        cam.keyframe_insert("location", frame=frame)
    for fc in fcurves(cam):
        for k in fc.keyframe_points:
            k.interpolation = "SINE"
            k.easing = "EASE_IN_OUT"
    return cam, c2, r


def _licht(scene, c, r):
    licht = bpy.data.objects.get(LICHT)
    if licht is None or licht.type != "LIGHT":
        licht = bpy.data.objects.new(LICHT, bpy.data.lights.new(LICHT, "SUN"))
        scene.collection.objects.link(licht)
    elif licht.name not in scene.objects:
        scene.collection.objects.link(licht)
    licht.data.energy = 3.0
    if hasattr(licht.data, "angle"):
        licht.data.angle = math.radians(8.0)
    licht.location = c + Vector((-1.0, -1.0, 2.0)).normalized() * r * 3.0
    licht.rotation_euler = (math.radians(40.0), math.radians(-20.0), math.radians(-35.0))
    return licht


def _video_uit(scene):
    """Render Animation writes an MP4 next to the .blend; a Blender without FFmpeg keeps its own setting."""
    s = scene.render.image_settings
    try:
        if hasattr(s, "media_type"):  # 5.x: pick video first
            s.media_type = "VIDEO"
        s.file_format = "FFMPEG"
        scene.render.ffmpeg.format = "MPEG4"
        scene.render.ffmpeg.codec = "H264"
        scene.render.ffmpeg.constant_rate_factor = "HIGH"
    except (TypeError, AttributeError):
        return False
    scene.render.filepath = "//click_cuts_clip_"
    return True


def maak(scene):
    """Builds the clip; gives the number of pieces."""
    lijst = _stukken(scene)
    if not lijst:
        return 0
    inst = scene.split_joints
    if inst.uit_elkaar:
        inst.uit_elkaar = False  # its update clears an old clip and puts every piece back
    wis(scene)
    for o in lijst:
        o.delta_location = (0.0, 0.0, 0.0)
    u = eenheid_per_mm(scene)
    midden = Vector(scene.get("sj_midden_mm", (0.0, 0.0, 0.0)))
    alle_mm = [Vector(o.get("sj_midden_mm", midden)) for o in lijst]
    maat = max([(p - midden).length for p in alle_mm] + [0.0]) * 2.0
    if maat <= 0.0:
        maat = max(max(o.dimensions) for o in lijst) / u
    bpy.context.view_layer.update()
    n = len(lijst)
    samen = samen_voor(n)
    stap = (samen - VLIEG) / max(n - 1, 1)
    uit, echt = [], []
    for i, o in enumerate(lijst):
        v = verschuiving(o, midden, maat, u)
        echt += _hoeken(o)
        uit += _hoeken(o, v)
        begin = 1 + round(i * stap)
        o.delta_location = v
        o.keyframe_insert("delta_location", frame=begin)
        o.delta_location = (0.0, 0.0, 0.0)
        o.keyframe_insert("delta_location", frame=begin + VLIEG)
        if o.animation_data and o.animation_data.action:
            o.animation_data.action.name = ACTIE
        for fc in fcurves(o):
            for k in fc.keyframe_points:
                k.interpolation = "CUBIC"
                k.easing = "EASE_OUT"  # fast in, soft landing
        o["sj_clip"] = True
    # the hidden original and the pin plates stay out of the render (wis() shows them again)
    verborgen = []
    for o in scene.objects:
        if o.type == "MESH" and not o.get("sj_stuk") and not o.hide_render and (o.get("sj_pennen") or not o.visible_get()):
            o.hide_render = True
            verborgen.append(o.name)
    scene["sj_clip_verborgen"] = verborgen
    cam, c, r = _camera(scene, uit, echt, 1 + round((n - 1) * stap), samen)
    _licht(scene, c, r)
    scene.camera = cam
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1920
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS
    scene.render.fps_base = 1.0
    scene.frame_start = 1
    scene.frame_end = 1 + samen + RUST
    _video_uit(scene)
    scene.frame_set(1)
    return n


class SPLIT_JOINTS_OT_assemble_clip(bpy.types.Operator):
    bl_idname = "split_joints.assemble_clip"
    bl_label = "Assemble clip"
    bl_description = ("Animate the pieces flying in to their place, with a camera and a light, 9:16 for a Short. "
                      "Press Space to play, Ctrl+F12 to render. The export keeps the real position")
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return any(o.get("sj_stuk") for o in context.scene.objects)

    def execute(self, context):
        scene = context.scene
        n = maak(scene)
        if not n:
            self.report({"WARNING"}, "Split the model first")
            return {"CANCELLED"}
        s = (scene.frame_end - scene.frame_start + 1) / FPS
        self.report({"INFO"}, f"Assemble clip: {n} parts, {s:.1f} s, 1080 x 1920. "
                              "Space plays it, Ctrl+F12 renders the video")
        return {"FINISHED"}


KLASSEN = (SPLIT_JOINTS_OT_assemble_clip,)
