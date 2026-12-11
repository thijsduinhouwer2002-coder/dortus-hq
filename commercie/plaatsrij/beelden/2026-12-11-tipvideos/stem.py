"""Stem voor de tipvideo's: Kokoro v1.0 (Apache 2.0) via kokoro-onnx 0.6.1, stem am_michael, snelheid 1,2.
    python stem.py <kokoro-v1.0.onnx> <voices-v1.0.bin> <uitmap>
Modelbestanden met de vaste sha256 uit .github/workflows/stem-proef.yml. Schrijft tip1.wav .. tip5.wav."""
import json
import os
import re
import sys

import numpy as np

import soundfile as sf
from kokoro_onnx import Kokoro

TEKST = {
    "tip1": "Printed ball joint stuck, or too loose to hold a pose? It's the gap between ball and socket. "
            "Stuck or fused: more clearance. Floppy: less clearance. "
            "And clearance is per side: zero point two means zero point two all around the ball. "
            "Click Joints places them for you in Blender. Free in Get Extensions.",
    "tip2": "What clearance does a printed joint need? There's no single number. "
            "Prusa says it depends on your printer, your material, and how the part lies on the bed. "
            "So test it: print a few gaps side by side, and keep the one that turns without wobble. "
            "Click Joints places them for you in Blender. Free in Get Extensions.",
    "tip3": "Why does your figure's knee flop sideways? A ball joint turns every way. "
            "A knee should bend one way, and stop. "
            "Use a hinge with an end stop: it bends forward, and stops before it folds too far. "
            "Click Joints Pro places them for you in Blender. Start free, with the ball joints.",
    "tip4": "Print a figure in one piece, or in parts? "
            "Prusa says splitting a model into parts lets you lay each part the best way on the bed, "
            "so it looks better and holds up better. And the joints are the natural place to split. "
            "Click Joints places them for you in Blender. Free in Get Extensions.",
    "tip5": "Where does a printed figure break? Between the layers. "
            "Like wood, a print is stronger one way than the other. "
            "A thin arm or pin printed standing up can snap along a layer line. "
            "Lay it down, so the layers run along the part. "
            "Click Joints places them for you in Blender, and cuts the figure into parts at the joints. Free.",
}

model, stemmen, uit = sys.argv[1:4]
os.makedirs(uit, exist_ok=True)
k = Kokoro(model, stemmen)
STIL = 0.18  # pauze tussen zinnen (s)
for naam, tekst in TEKST.items():
    zinnen = [z.strip() + ("" if z.strip()[-1] in "?:" else ".") for z in re.split(r"(?<=[.?])\s+", tekst) if z.strip()]
    zinnen = [z[:-1] if z.endswith("..") else z for z in zinnen]
    stukken, tijden, t, sr = [], [], 0.15, 24000
    stukken.append(np.zeros(int(0.15 * sr), dtype=np.float32))
    for z in zinnen:
        g, sr = k.create(z, voice="am_michael", speed=1.2, lang="en-us")
        tijden.append({"zin": z, "van": round(t, 3), "tot": round(t + len(g) / sr, 3)})
        stukken += [g.astype(np.float32), np.zeros(int(STIL * sr), dtype=np.float32)]
        t += len(g) / sr + STIL
    sf.write(os.path.join(uit, naam + ".wav"), np.concatenate(stukken), sr)
    json.dump(tijden, open(os.path.join(uit, naam + ".json"), "w"), indent=1)
    print(naam, round(t, 2), "s", len(zinnen), "zinnen")
