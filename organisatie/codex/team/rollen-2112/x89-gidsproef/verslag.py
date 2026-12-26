"""X89: maakt verslag.txt, contactblad.jpg en jpg's uit gids.json en de png's van proef.py.   python3 verslag.py <opnamemap> <uitmap>
Code 0: de proef liep tot het eind (ook als een stap van de gids niet klopt). Code 1: afgebroken, of er is niets."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
IN, UIT = sys.argv[1], sys.argv[2]
os.makedirs(UIT, exist_ok=True)
pad = os.path.join(IN, "gids.json")
G = json.load(open(pad, encoding="utf-8")) if os.path.isfile(pad) else {"klaar": False, "fout": "geen gids.json, Blender startte niet", "machine": {}, "stappen": [], "metingen": {}}
S, M, P = G["stappen"], G["metingen"], G["machine"]


def letter(n):
    try:
        return ImageFont.truetype("DejaVuSans-Bold.ttf", n)
    except OSError:
        return ImageFont.load_default(n)


def knip(d, t, f, breed):
    while d.textlength(t, font=f) > breed and len(t) > 4:
        t = t[:-4].rstrip(". ") + "..."
    return t


tel = {w: sum(s["oordeel"] == w for s in S) for w in ("klopt", "klopt niet", "niet te zeggen")}
r = ["Startgids deel 2, stap 3 tot en met 12, nagespeeld met Click Joints Pro " + str(P.get("pro", "?")) + " in Blender " + str(P.get("blender", "?")),
     f"Machine: {P.get('processor', '?')}, {P.get('kernen', '?')} kernen, {P.get('geheugen_gb', '?')} GB geheugen, Linux zonder videokaart. Tijden op een gewone pc zijn anders.",
     "Uitslag: " + ("tot het eind gelopen" if G["klaar"] else f"AFGEBROKEN: {G['fout'] or 'Blender stopte midden in een stap (tijd op of vastgelopen)'}") + f". {tel['klopt']} klopt, {tel['klopt niet']} klopt niet, {tel['niet te zeggen']} niet te zeggen.", ""]
if tel["klopt niet"]:
    r += ["KLOPT NIET MET DE GIDS"] + [f"- stap {s['gids']}, {s['titel']}: dit zag ik: {s['zag']}" for s in S if s["oordeel"] == "klopt niet"] + [""]
r += ["ALLE STAPPEN"]
for i, s in enumerate(S, 1):
    r += [f"{i}. gids {s['gids']} | {s['titel']} | {s['oordeel'].upper()}", f"   zag: {s['zag']}",
          "   hoe: " + (("alleen gescrold, gelezen en gemeten" if s.get("lezen") else "echte muisklikken en toetsen") if not s["hulp"] else "DEELS NIET MET DE HAND: " + "; ".join(s["hulp"])), f"   beeld: {s['beeld']}"]
if M.get("figuur"):
    r += ["", "BEREIK PER GEWRICHT (Pro 's eigen meting; leg dit naast de beloften bovenaan de gids)".replace("Pro 's", "Pro's")] + ["  " + g for g in M["figuur"]["gewrichten"]]
if M.get("stl"):
    r += ["", "STL-BESTANDEN (mm: breed x diep x hoog)"] + [f"  {n}: {' x '.join(str(v) for v in d['mm'])}, {d['driehoeken']} driehoeken" for n, d in M["stl"].items()]
r += ["", "ANDERS DAN BIJ EEN GEWONE GEBRUIKER", "- Stap 1 en 2 vallen buiten de proef; Pro is vooraf met de operator geinstalleerd.",
      "- Voorkeuren: interface 1,4 keer zo groot, bestandsvenster in het grote vak, zijbalk naast het beeld, geen tooltips, geen welkomstvenster, geen doorlopende muis bij slepen.",
      "- De muis komt van het script en leest de knoppen van het scherm; het zocht een plek op het been waar het lijf echt vooraan ligt.",
      "- \"niet te zeggen\" betekent dat ons script iets miste, niet dat de gids fout is. Kijk dan zelf naar het beeld."]
open(os.path.join(UIT, "verslag.txt"), "w", encoding="utf-8").write("\n".join(r) + "\n")
json.dump(G, open(os.path.join(UIT, "metingen.txt"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

KLEUR = {"klopt": (46, 140, 80), "klopt niet": (190, 50, 45), "niet te zeggen": (190, 130, 30)}
bij = {s["beeld"][:-4]: (i, s) for i, s in enumerate(S, 1)}
tegels = []
for f in sorted(x for x in os.listdir(IN) if x.endswith(".png")):
    im = Image.open(os.path.join(IN, f)).convert("RGB")
    im.save(os.path.join(UIT, f[:-4] + ".jpg"), quality=86)
    if f[:-4] in bij:
        i, s = bij[f[:-4]]
        t = Image.new("RGB", (800, 450 + 44), KLEUR[s["oordeel"]])
        t.paste(im.resize((800, 450), Image.LANCZOS), (0, 44))
        d = ImageDraw.Draw(t)
        d.text((10, 10), knip(d, f"{i}. gids {s['gids']}: {s['titel']} | {s['oordeel']}", letter(20), 780), font=letter(20), fill="white")
        tegels.append((i, t))
if tegels:
    B = 3
    blad = Image.new("RGB", (B * 810 + 10, -(-len(tegels) // B) * 504 + 10), (30, 30, 30))
    for n, (_, t) in enumerate(sorted(tegels, key=lambda x: x[0])):
        blad.paste(t, (10 + n % B * 810, 10 + n // B * 504))
    blad.save(os.path.join(UIT, "contactblad.jpg"), quality=84)
print("\n".join(r))
sys.exit(0 if G["klaar"] else 1)
