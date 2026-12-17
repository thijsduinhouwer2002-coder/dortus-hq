#!/usr/bin/env python3
"""Schrijft yt.txt, tiktok.txt en bron.md per Short van reeks B (week 18 dec 2026)."""
import json
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
from zinnen import SHORTS  # noqa: E402

WERK = Path("C:/Users/thijs/dortus-lokaal/week-1218/b")
LINK = "https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source={bron}&utm_medium=short&utm_campaign=week1218"

INFO = {
    "B1": ("My Knight Came Out 5.6 mm Tall, So I Fixed Blender's Units",
           "Blender counts in meters, your slicer reads millimeters. Unit Scale 0.001 and Length: Millimeters make Blender show what your slicer will see (STL export with Scene Unit off, the default). Next step: scale it to 30 cm.",
           "knight", "Knight (Quaternius, CC0)", "#blender #3dprinting #blendertips #knight"),
    "B2": ("My 5.6 mm Knight Had to Be 30 cm, So I Scaled It in Blender",
           "300 mm divided by 5.6 mm is about 53.6: press S, type 53.6, Enter, then Ctrl A > Scale.",
           "knight", "Knight (Quaternius, CC0)", "#blender #3dprinting #blendertips #knight"),
    "B3": ("My 30 cm VRoid Figure Was One Stuck STL, So I Split It in Blender",
           "Tab, A, then P > By Loose Parts: every part becomes its own object.",
           "vroid", "VRoid AvatarSample_D (CC0, opengameart.org/content/vroid-studio-cc0-models), parts from our free 30 cm kit", "#blender #3dprinting #vroid #blendertips"),
    "B4": ("My 30 cm VRoid Figure's Arm Swung Away, So I Fixed the Origins",
           "After separating, every part keeps its origin on the floor. A, right click, Set Origin > Origin to Geometry.",
           "vroid", "VRoid AvatarSample_D (CC0, opengameart.org/content/vroid-studio-cc0-models), parts from our free 30 cm kit", "#blender #3dprinting #vroid #blendertips"),
    "B5": ("My 30 cm VRoid Figure Had 10 Parts to Export, So I Batched It",
           "Select all, File > Export > STL, tick Batch Export and Export Selected Objects: one STL file per part.",
           "vroid", "VRoid AvatarSample_D (CC0, opengameart.org/content/vroid-studio-cc0-models), parts from our free 30 cm kit", "#blender #3dprinting #vroid #blendertips"),
    "B6": ("My 30 cm Barbarian Had Faces Too Thin to Print, So I Checked in Blender",
           "Free 3D Print Toolbox extension: Edit Mode, N > 3D Print, Thickness 1 mm, click. Every selected face is thinner than that.",
           "barbarian", "Barbarian (KayKit Adventurers by Kay Lousberg, CC0)", "#blender #3dprinting #blendertips #miniatures"),
    "B7": ("My Barbarian Stood Stiff, So I Posed Him Before Cutting",
           "Ctrl Tab for Pose Mode, R to rotate a bone, then in Object Mode Ctrl A > Visual Geometry to Mesh. The pose is now in the mesh.",
           "barbarian", "Barbarian (KayKit Adventurers by Kay Lousberg, CC0)", "#blender #3dprinting #blendertips #rigging"),
}


def main():
    for naam, (titel, tip, _, model, tags) in INFO.items():
        d = HIER.parent / naam
        d.mkdir(exist_ok=True)
        nr = naam.lower()
        pro = ("Click Joints Pro for Blender cuts a rigged figure into printable parts with joints, with one button "
               "(Figure from rig): ")
        eind = ("Digital files only; we did not print this ourselves.\n"
                "Voice: AI text to speech (Kokoro).\n"
                f"Model: {model}.")
        (d / "yt.txt").write_text(
            f"{titel}\n\n{tip}\n\n{pro}{LINK.format(bron='yt-short-' + nr)}\n\n{eind}\n\n#shorts {tags}\n",
            encoding="utf-8")
        (d / "tiktok.txt").write_text(
            f"{titel}\n\n{tip}\n\n{pro}{LINK.format(bron='tiktok-short-' + nr)}\n\n{eind}\n\n{tags}\n",
            encoding="utf-8")
        tl = json.loads((WERK / naam / "tijdlijn.json").read_text())
        regels = "\n".join(f"| {s['start']:.2f} | {s['zin']} | {s['toets']} |" for s in tl["stukken"])
        (d / "bron.md").write_text(f"""# {naam}: {titel}

Reeks B (Blender-tips voor wie een figuur wil printen), week 18 dec 2026. Gemaakt do 17 dec 2026.

- **Beeld:** echte Blender 5.3.0-viewport (venster 586 x 1042, opgeschaald naar 1080 x 1920), scènestanden gescript in
  `../B-werk/neem_b.py`; de handelingen zijn echte operators (geen nagemaakt beeld). Toetsen en grote woorden zijn
  er in de montage bovenop gezet (`../B-werk/maak_b.py`). Geen AI-beelden.
- **Model:** {model}.
- **Stem:** Kokoro-82M v1.0, stem af_heart (Apache-2.0), AI text to speech. Ondertitels op de woordtijden van faster-whisper.
- **Lengte:** {tl['lengte']:.2f} s (GEZIEN, tijdlijn.json).
- **Eerlijk:** niets geprint door ons; geen claim dat iets klikt. De slotzin noemt alleen Figure from rig (Pro 1.2.x).
- Grote bronbeelden staan buiten git in `C:/Users/thijs/dortus-lokaal/week-1218/b/{naam}/`.

## Tijdlijn
| Start (s) | Zin | Toets in beeld |
|---|---|---|
{regels}
""", encoding="utf-8")
        print(naam, titel)


if __name__ == "__main__":
    main()
