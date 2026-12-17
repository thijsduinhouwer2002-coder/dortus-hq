#!/usr/bin/env python3
"""Schrijft yt.txt en tiktok.txt voor C1 tot C7 (reeks C, week 18 dec 2026)."""
from pathlib import Path

HIER = Path(__file__).resolve().parent.parent
LINK = "https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source={bron}-short-{n}&utm_medium=short&utm_campaign=week1218"
EERLIJK = "Digital files only; we did not print this ourselves.\nVoice: AI text to speech"
D = "Avatar: VRoid AvatarSample_D (CC0, https://opengameart.org/content/vroid-studio-cc0-models)"
TAGS = "#3dprinting #blender #vroid #balljoint #articulated"
PRO = ("Shown in Blender with Click Joints Pro, an add-on that turns a rigged avatar into a poseable figure with "
       "ball joints and hinges, exported as STL parts.")
SHORTS = {
    "c1": ("This 30 cm VRoid Girl's Knee Needs an End Stop (Checked in Blender)",
           "A real knee bends one way. The hinge on this 30 cm figure has an end stop at 135 degrees. Push the pose "
           "past it and Blender shows the part in red; bring it back and it turns green, so you fix the pose before "
           "you print.",
           "Her knee needs an end stop. Here's why, in Blender."),
    "c2": ("Her VRoid Knee Bent 15° Too Far, and Blender Turned It Red",
           "In Blender a leg can bend anywhere. This knee has an end stop at 135 degrees; push past it and the part "
           "turns red, with a label that says how many degrees you are over. Bring it back and it turns green again.",
           "This pose bends the knee 15° too far. Blender shows it in red."),
    "c3": ("0.10 or 0.30 mm? Print These 5 Test Joints Before Your VRoid Figure",
           "Every printer prints a little differently. The fit test strip is five ball joints from 0.10 to 0.30 mm "
           "clearance, each with its number on top, plus a hinge strip. Print them, then use the clearance of the one "
           "that turns without wobble.",
           "Print these 5 test joints before your figure."),
    "c4": ("Her Hips Can't Be Ball Joints: a 30 cm VRoid Figure in Blender",
           "A ball joint needs room all around it. The shoulder has that room; between the thighs of this 30 cm VRoid "
           "figure there is not enough, so the hips get hinges that swing forward (0 to 56 degrees on this one). "
           "Ball where there's room, hinge where there isn't.",
           "Why her hips are hinges, not ball joints."),
    "c5": ("Her Neck Can't Be a Hinge: the Ball Joint on This 30 cm VRoid Figure, in Blender",
           "A head tilts, nods and turns, so the neck gets a ball joint instead of a hinge: on this 30 cm figure about "
           "20 degrees each way. The ball sits on top of the neck, the socket inside the head.",
           "Why her neck is a ball joint, not a hinge."),
    "c6": ("Don't Print This 30 cm VRoid Girl in One Piece: 10 Parts, Cut at the Joints",
           "Head, body, upper arms, forearms, thighs and shins: ten parts, cut at the joints and joined by nine "
           "joints. Each part saves as its own STL file. Shown in Blender.",
           "Where do you cut a figure? At the joints."),
    "c7": ("Her Skeleton Decided Where to Cut This 30 cm Figure, in Blender",
           "Your avatar already has a skeleton. Each big bend in the rig becomes a joint: a ball at the shoulder, a "
           "hinge at the knee, and ten parts cut right at the bones.",
           "The bones decide where to cut your figure."),
}
AVATAR = {"c1": D, "c2": D, "c3": None, "c4": "Avatars: VRoid sample avatars (CC0, https://opengameart.org/content/vroid-studio-cc0-models)",
          "c5": D, "c6": D, "c7": D}

for k, (titel, uitleg, kort) in SHORTS.items():
    m = HIER / k.upper()
    m.mkdir(exist_ok=True)
    av = f"\n{AVATAR[k]}" if AVATAR[k] else ""
    yt = f"{titel}\n\n{uitleg}\n\n{PRO}\nGet it: {LINK.format(bron='yt', n=k)}\n\n{EERLIJK}{av}\n\n{TAGS}\n"
    tt = f"{kort}\n\n{uitleg}\n\nAdd-on: {LINK.format(bron='tiktok', n=k)}\n{EERLIJK}{av}\n\n{TAGS} #bjd\n"
    (m / "yt.txt").write_text(yt, encoding="utf-8")
    (m / "tiktok.txt").write_text(tt, encoding="utf-8")
print("ok")
