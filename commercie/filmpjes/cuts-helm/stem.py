"""Voorleesstem (Kokoro, Apache 2.0) per regel uit stem.json. python3 stem.py <map met kokoro-bestanden> <uitmap>"""
import json, os, sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro(f"{sys.argv[1]}/kokoro-v1.0.onnx", f"{sys.argv[1]}/voices-v1.0.bin"); os.makedirs(sys.argv[2], exist_ok=True); tot = 0; uit = {}
for n, t in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stem.json"))):
    a, sr = k.create(t, voice="am_michael", speed=1.02, lang="en-us"); sf.write(f"{sys.argv[2]}/{n}.wav", a, sr); uit[n] = round(len(a) / sr, 2)
json.dump(uit, open(f"{sys.argv[2]}/duur.json", "w")); print(uit, sum(uit.values()))
