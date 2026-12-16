"""Zet de uitslag van breedte.sh naast elkaar: per model één jpg (eigen gewichten, v0.1, v0.2) en een tabel.

Draaien (gewone Python met Pillow):  python breedte_tabel.py <map met uitslag> <uitmap voor jpg>
"""
import glob
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

BRON, UIT = sys.argv[1], sys.argv[2]
os.makedirs(UIT, exist_ok=True)
try:
    FONT = ImageFont.truetype("arial.ttf", 22)
    KLEIN = ImageFont.truetype("arial.ttf", 18)
except OSError:
    FONT = KLEIN = ImageFont.load_default()


def pct(x):
    return f"{x * 100:.1f}%".replace(".", ",")


rijen = []
for js in sorted(glob.glob(os.path.join(BRON, "*.json"))):
    d = json.load(open(js, encoding="utf-8"))
    n = d["model"]
    delen = [("bron", "Eigen gewichten"), ("v01", "Click Bind 0.1"), ("v02", "Click Bind 0.2")]
    ims = []
    for tag, titel in delen:
        p = os.path.join(BRON, f"{n}-{tag}.png")
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert("RGB")
        doek = Image.new("RGB", (im.width, im.height + 110), (13, 13, 15))
        doek.paste(im, (0, 60))
        t = ImageDraw.Draw(doek)
        t.text((im.width // 2, 30), titel, fill=(235, 235, 235), font=FONT, anchor="mm")
        m = d.get(tag, {})
        if tag != "bron" and "afwijking_gem" in m:
            t.text((im.width // 2, im.height + 80), f"afwijking gem. {pct(m['afwijking_gem'])}, max {pct(m['afwijking_max'])}"
                   f"  |  rek {pct(m['rek_max'])}", fill=(200, 200, 200), font=KLEIN, anchor="mm")
        ims.append(doek)
    if ims:
        w = sum(i.width for i in ims)
        o = Image.new("RGB", (w, ims[0].height), (13, 13, 15))
        x = 0
        for i in ims:
            o.paste(i, (x, 0))
            x += i.width
        o.save(os.path.join(UIT, f"{n}.jpg"), quality=85)
    v1, v2 = d.get("v01", {}), d.get("v02", {})
    rijen.append((n, d["punten"], v1, v2))

print("| Model | Punten | v0.1 afwijking gem. / max | v0.1 rek | v0.2 afwijking gem. / max | v0.2 rek | delen v0.2 |")
print("|---|---:|---:|---:|---:|---:|---|")
for n, p, v1, v2 in rijen:
    f = lambda v: f"{pct(v['afwijking_gem'])} / {pct(v['afwijking_max'])}" if "afwijking_gem" in v else v.get("fout", "?")  # noqa: E731
    r = lambda v: pct(v["rek_max"]) if "rek_max" in v else "?"  # noqa: E731
    print(f"| [{n}](breedte/{n}.jpg) | {p} | {f(v1)} | {r(v1)} | {f(v2)} | {r(v2)} | {v2.get('delen', '?')} |")
