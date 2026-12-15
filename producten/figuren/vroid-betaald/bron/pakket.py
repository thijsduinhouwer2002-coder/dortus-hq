"""Maakt de zip van het betaalde figuur G: delen en fit test uit release voorbeeldfiguur-G (dezelfde bestanden als de
gratis kit van 15 dec 09:20 UTC, kogelopening 98%), de standaard en de printgids.

    python3 pakket.py <uitmap>

Schrijft <uitmap>/Poseable_Anime_Figure_G_30cm.zip met parts/ (9 STL), fit_test/ (26 STL), stand/stand_standing.stl
en print_guide.pdf. Leest de release met urllib (geen sleutel nodig, release is openbaar).
"""
import io
import json
import os
import sys
import urllib.request
import zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
MAP = os.path.dirname(HIER)
UIT = sys.argv[1]
os.makedirs(UIT, exist_ok=True)
API = "https://api." + "github.com/repos/thijsduinhouwer2002-coder/dortus-hq/releases/tags/voorbeeldfiguur-G"
rel = json.load(urllib.request.urlopen(API))
zip_pad = os.path.join(UIT, "Poseable_Anime_Figure_G_30cm.zip")
n_parts = n_fit = 0
with zipfile.ZipFile(zip_pad, "w", zipfile.ZIP_DEFLATED) as z:
    for a in rel["assets"]:
        naam = a["name"]
        if naam.startswith("AvatarSample_G_Body_") and naam.endswith(".stl"):
            data = urllib.request.urlopen(a["browser_download_url"]).read()
            z.writestr("parts/" + naam[len("AvatarSample_G_"):], data)
            n_parts += 1
        elif naam == "AvatarSample_G_fit_test.zip":
            data = urllib.request.urlopen(a["browser_download_url"]).read()
            with zipfile.ZipFile(io.BytesIO(data)) as f:
                for e in f.namelist():
                    if e.startswith("fit_test/") and e.endswith(".stl"):
                        z.writestr(e, f.read(e))
                        n_fit += 1
    z.write(os.path.join(MAP, "stand", "stand_standing.stl"), "stand/stand_standing.stl")
    z.write(os.path.join(MAP, "printgids.pdf"), "print_guide.pdf")
assert n_parts == 9 and n_fit == 26, f"verwacht 9 delen en 26 fit test, kreeg {n_parts} en {n_fit}"
print("[pakket] KLAAR", zip_pad, os.path.getsize(zip_pad), "bytes,", n_parts, "delen,", n_fit, "fit test")
