"""Maakt blinde kaarten voor de keurders: vier beelden per model, oud en nieuw door elkaar onder een nummer.
python blind.py <map met oud/ en nieuw/> <gekozen.json> <doelmap> <lotnummer>   De sleutel komt in <map>/sleutel.json, niet in de doelmap."""
import json, os, random, sys
from PIL import Image, ImageDraw
bron, gekozen, doel, lot = sys.argv[1:5]
os.makedirs(doel, exist_ok=True)
stuks = [(v, n) for n in json.load(open(gekozen))["gekozen"] for v in ("oud", "nieuw") if os.path.exists("%s/%s/%s-dicht.jpg" % (bron, v, n))]
random.Random(int(lot)).shuffle(stuks)
sleutel = {}
for i, (v, n) in enumerate(stuks, 1):
    b = Image.new("RGB", (1288, 1324), "white")
    t = ImageDraw.Draw(b)
    for k, s in enumerate(("dicht", "half", "open", "dichtbij")):
        x, y = k % 2 * 648, k // 2 * 664
        t.text((x + 4, y + 4), s, fill="black")
        b.paste(Image.open("%s/%s/%s-%s.jpg" % (bron, v, n, s)), (x, y + 20))
    b.save("%s/%02d.jpg" % (doel, i), quality=90)
    sleutel["%02d" % i] = [v, n]
json.dump(sleutel, open(bron + "/sleutel.json", "w"), indent=1)
