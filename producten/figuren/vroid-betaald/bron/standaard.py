"""Standaard voor het betaalde VRoid-figuur AvatarSample_G (30 cm), 15 dec 2026.

Een ronde voet, een paal achter de figuur, een arm naar voren en een klem die van achteren om de taille klikt.
De klem volgt de echte taille van de torso-STL uit release voorbeeldfiguur-G (doorsneden z 203 tot 210 mm, de smalste
plek tussen rok en borst), met 0,30 mm speling. Hij loopt 8,5 mm voorbij het breedste punt van de taille, zodat hij
klikt en niet vanzelf losschiet. Het figuur zelf blijft ongewijzigd: geen gat, geen pen in de STL's.

    python3 standaard.py <torso.stl> <uitmap>

Schrijft stand_info.json (vorm van de klem en alle maten); standaard_blender.py bouwt daaruit in Blender de twee
standaard als één gesloten lichaam. De voeten van het figuur staan op de voet (z = 0 is de bovenkant van de voet);
de klem houdt de taille vast, zodat het figuur ook op één been of met een opgetrokken knie blijft staan.
Een hogere "vlieg"-standaard is bewust weggelaten: 255 mm past op te weinig printers.
"""
import os
import sys

import numpy as np
import shapely.geometry as sg
import shapely.ops as so
import trimesh
import json

TORSO, UIT = sys.argv[1], sys.argv[2]
os.makedirs(UIT, exist_ok=True)

Z0, Z1 = 203.0, 210.0      # klemhoogte in de figuur (mm), smalste taille
SPELING = 0.30             # speling tussen klem en taille
WAND = 3.2                 # wanddikte van de klem
VOORBIJ = 8.5             # klem loopt zoveel mm voorbij het breedste punt: opening ±0,9 mm smaller dan de taille (klik)
VOET_R, VOET_H = 60.0, 5.0
VOET_C = (0.0, -12.0)      # midden van de voet; figuur kijkt naar +y, voeten tussen y -13 en 19
PAAL_Y = -60.0             # paal achter de rok (rok reikt tot y -48,7)
PAAL_B, PAAL_D = 12.0, 9.0 # paal: breedte (x) en diepte (y)
ARM_B = 9.0                # arm: breedte (x); hoogte = klemhoogte

t = trimesh.load(TORSO)
lussen = []
for z in np.arange(Z0, Z1 + 0.01, 0.5):
    s = t.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    for e in s.discrete:
        if len(e) > 3:
            lussen.append(sg.Polygon(e[:, :2]).buffer(0))
taille = so.unary_union(lussen)
if taille.geom_type != "Polygon":
    taille = max(taille.geoms, key=lambda g: g.area)
taille = sg.Polygon(taille.exterior)
xs = np.array(taille.exterior.coords)
y_breed = float(xs[np.argmax(xs[:, 0]), 1] + xs[np.argmin(xs[:, 0]), 1]) / 2
y_snijd = y_breed + VOORBIJ
binnen = taille.buffer(SPELING, join_style="round")
buiten = taille.buffer(SPELING + WAND, join_style="round")
ring = buiten.difference(binnen)
b = ring.bounds
klem2d = ring.intersection(sg.box(b[0] - 1, b[1] - 1, b[2] + 1, y_snijd))
# randjes afronden zodat de punten van de C niet scherp zijn
klem2d = klem2d.buffer(0.6).buffer(-0.6)
if klem2d.geom_type != "Polygon":
    klem2d = max(klem2d.geoms, key=lambda g: g.area)
y_klem_achter = float(np.array(binnen.exterior.coords)[:, 1].min())

info = {"taille_x": [round(xs[:, 0].min(), 2), round(xs[:, 0].max(), 2)],
        "taille_y": [round(xs[:, 1].min(), 2), round(xs[:, 1].max(), 2)],
        "breedste_y": round(y_breed, 2), "klem_open_vanaf_y": round(y_snijd, 2),
        "opening_klem_mm": None}
# breedte van de opening voorin (wat de klem moet opbuigen): binnenmaat bij y_snijd tegen de breedste maat
lijn = sg.LineString([(-100, y_snijd), (100, y_snijd)]).intersection(binnen)
info["opening_klem_mm"] = round(lijn.length, 2)
info["taille_breedte_mm"] = round(float(xs[:, 0].max() - xs[:, 0].min()), 2)


info["klem"] = [[round(x, 3), round(y, 3)] for x, y in klem2d.exterior.coords]
info["klem_z"] = [Z0, Z1]
info["y_klem_achter"] = round(y_klem_achter, 3)
info["maten"] = {"VOET_R": VOET_R, "VOET_H": VOET_H, "VOET_C": VOET_C, "PAAL_Y": PAAL_Y, "PAAL_B": PAAL_B,
                 "PAAL_D": PAAL_D, "ARM_B": ARM_B, "SPELING": SPELING, "WAND": WAND, "VOORBIJ": VOORBIJ}
print({k: v for k, v in info.items() if k != "klem"})
json.dump(info, open(os.path.join(UIT, "stand_info.json"), "w"), indent=1)
