#!/usr/bin/env python3
"""yt-lang: plak de opname van de gratis sessie (beeld 0 tot WISSEL_N) en de Pro-sessie (vanaf WISSEL_N) tot één
opnamemap zoals monteer_lang.py hem verwacht (scherm-ruw.ts, muis.txt, film.json). Beide sessies liepen op dezelfde
tijdlijn (tijden.json); WISSEL_N = eind van zin 12 plus 0,3 s, zoals lang.py.
    python3 voeg.py <gratismap> <promap> <tijden.json> <uitmap>"""
import json
import os
import subprocess
import sys

FPS = 30
g, p, tj, uit = sys.argv[1:5]
os.makedirs(uit, exist_ok=True)
t = json.load(open(tj))
n1 = int(round((t["zinnen"][11]["eind"] + 0.3) * FPS))
# gratis: precies n1 beelden (te kort: laatste beeld vasthouden), dan de Pro-opname erachter
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(g, "scherm-ruw.ts"), "-i", os.path.join(p, "scherm-ruw.ts"),
                "-filter_complex",
                f"[0:v]setpts=N/{FPS}/TB,tpad=stop_mode=clone:stop=-1,trim=end_frame={n1},setpts=N/{FPS}/TB[a];"
                f"[1:v]setpts=N/{FPS}/TB[b];[a][b]concat=n=2:v=1:a=0,fps={FPS}[v]",
                "-map", "[v]", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12", "-pix_fmt", "yuv420p",
                "-f", "mpegts", os.path.join(uit, "scherm-ruw.ts")], check=True)
with open(os.path.join(uit, "muis.txt"), "w") as f:
    for pad, deel in ((g, "g"), (p, "p")):
        for regel in open(os.path.join(pad, "muis.txt")):
            tt = float(regel.split()[0])
            if (deel == "g" and tt < n1 / FPS) or (deel == "p" and tt >= n1 / FPS):
                f.write(regel)
fg, fp = (json.load(open(os.path.join(x, "film.json"))) for x in (g, p))
film = {"fps": FPS, "echt": True, "wissel_n": n1,
        "delen": {**{f"gratis {k}": v for k, v in fg["delen"].items()}, **fp["delen"]},
        "kliks": [k for k in fg["kliks"] if k < n1 / FPS] + fp["kliks"],
        "metingen": {**{f"gratis_{k}": v for k, v in fg["metingen"].items()}, **fp["metingen"]},
        "vangnet": [f"gratis: {v}" for v in fg["vangnet"]] + fp["vangnet"],
        "laat": fg.get("laat", []) + fp.get("laat", []),
        "kliksync": fg.get("kliksync", []) + fp.get("kliksync", [])}
json.dump(film, open(os.path.join(uit, "film.json"), "w"), indent=1, ensure_ascii=False)
print("voeg: wissel op beeld", n1, "vangnet", film["vangnet"])
