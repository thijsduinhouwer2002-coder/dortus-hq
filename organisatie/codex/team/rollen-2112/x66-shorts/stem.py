"""Stem per zin (Kokoro am_michael, zelfde stem als de lange film). python stem.py <werkmap>"""
import json, os, sys, numpy as np, soundfile as sf, onnxruntime as ort
from kokoro_onnx import Kokoro
W = sys.argv[1]; K = "C:/Users/thijs/tools/kokoro"
Z = {
 1: ["Did your avatar's dress come out like this?",
     "That's because it's a flat sheet, with no thickness at all.",
     "First, split it from the body. In Edit Mode, press A, then P, and pick By Material.",
     "Now click the dress, and add a modifier: Generate, Solidify.",
     "Set the thickness to one and a half millimeters. That's for a figure of thirty centimeters.",
     "Then convert, join and remesh. And now the dress stays in one piece."],
 2: ["Blender can't open a V R M file on its own.",
     "It's not in the import list.",
     "But inside, it's just a G L B file, with a few extras.",
     "So make a copy, and change dot V R M, to dot G L B.",
     "Then go to File, Import, G L T F, and pick the copy.",
     "And there's your avatar, with its textures and its bones.",
     "No add-on needed."],
 3: ["Don't print your avatar in a T-pose.",
     "The arms stick straight out, and that's hard to print.",
     "In Blender, click the armature, and switch to Pose Mode.",
     "Look straight from the front, click an upper arm, press R, and bring it down.",
     "Do the other side too, and bend an elbow if you like.",
     "Then, in Object Mode, select the meshes, and choose Object, Convert, Mesh.",
     "That locks the pose. And this is how your figure will stand."]}
o = ort.SessionOptions(); o.intra_op_num_threads = 2
k = Kokoro.from_session(ort.InferenceSession(f"{K}/kokoro-v1.0.onnx", o, providers=["CPUExecutionProvider"]), f"{K}/voices-v1.0.bin")
uit = {}
for n, zs in Z.items():
    for i, z in enumerate(zs):
        a, sr = k.create(z, voice="am_michael", speed=1.08, lang="en-us"); a = np.asarray(a).ravel()
        s = np.flatnonzero(np.abs(a) > .012); a = a[max(0, s[0] - 480):s[-1] + 1200]
        a = a * min(.1 / np.sqrt((a[np.abs(a) > .01] ** 2).mean()), .89 / np.abs(a).max())
        sf.write(f"{W}/s{n}-{i}.wav", a, sr); uit[f"{n}-{i}"] = round(len(a) / sr, 3)
json.dump(uit, open(f"{W}/duur.json", "w"), indent=1)
for n in Z: print(n, [uit[f"{n}-{i}"] for i in range(len(Z[n]))], round(sum(v for q, v in uit.items() if q[0] == str(n)), 1))
