"""Drie tekstloze hoofdbeelden (2:1, 2400x1200) voor Click Bind op Superhive. Geen nieuwe render: alleen uitsnijden, schalen en de achtergrond kleuren.
De figuren zelf worden niet bewerkt. Bronnen staan in dortus-uitgaven en worden alleen gelezen.
  python ontwerp/winkelset/bind-hoofdbeeld/maak.py
Figuren: KayKit Knight (Kay Lousberg, CC0) en VRoid AvatarSample_D (VRoid Project, CC0)."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HIER = Path(__file__).resolve().parent; BRON = HIER.parents[3] / "dortus-uitgaven" / "winkelset-2212"
RID = BRON / "langbind" / "vol" / "ridder"; REN = BRON / "gumroad-rest" / "renders"
ROOD, GROEN = (150, 40, 42), (18, 118, 104)

def tint(im, kleur, sterk, extra=()):
    """Kleurt alleen de grijze Blender-achtergrond: donkere pixels die vanaf de rand te bereiken zijn. Het figuur blijft pixel voor pixel gelijk."""
    a = np.asarray(im).astype(float); licht = a.max(2)
    neutraal = a.max(2) - a.min(2) <= 2; vlak = neutraal & (licht > 56) & (licht < 69)      # het egale grijs van het venster; het harnas is blauwer of lichter
    dicht = np.asarray(Image.fromarray((vlak * 255).astype("uint8")).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))) > 0
    grijs = vlak | (dicht & (licht < 100))                                  # dunne rasterlijnen erbij
    vul = Image.fromarray((grijs * 255).astype("uint8")).copy()
    rand = [(i, j) for i in range(0, im.width, 5) for j in (0, im.height - 1)] + [(i, j) for j in range(0, im.height, 5) for i in (0, im.width - 1)]
    for p in [*rand, *extra]:
        if vul.getpixel(p) == 255: ImageDraw.floodfill(vul, p, 128)
    mk = (np.asarray(vul) == 128).astype("uint8") * 255
    mk = np.asarray(Image.fromarray(mk).filter(ImageFilter.GaussianBlur(0.8))).astype(float)[..., None] / 255 * (np.asarray(vul) == 128)[..., None]
    y, x = np.mgrid[0:im.height, 0:im.width]; r = np.hypot((x - im.width / 2) / im.width, (y - im.height * .45) / im.height)
    gloed = np.clip(1.25 - 1.3 * r, .35, 1.25)[..., None]                  # licht achter het figuur, donker naar de hoeken
    grond = np.array(kleur, float) * gloed * (a.mean(2, keepdims=True) / 62)
    return Image.fromarray(np.clip(a * (1 - mk * sterk) + grond * mk * sterk, 0, 255).astype("uint8"))

def samen(l, r, naam):
    uit = Image.new("RGB", (2400, 1200))
    for i, p in enumerate((l, r)): uit.paste(p.resize((1200, 1200), Image.LANCZOS), (i * 1200, 0))
    ImageDraw.Draw(uit).rectangle((1197, 0, 1202, 1199), fill=(240, 240, 240))
    uit.save(HIER / naam, quality=93, subsampling=0, optimize=True); uit.resize((300, 150), Image.LANCZOS).save(HIER / naam.replace(".jpg", "-300.jpg"), quality=90); print("goed", naam)

def open_(p, vak): return Image.open(p).convert("RGB").crop(vak)
# 1. Ridder, schermopname uit Blender 5.3: links na de gratis route (By Loose Parts en opnieuw binden), rechts na Click Bind 0.2.4. Zelfde houding en camera: beeld 33 van beide opnames (243 + 33 en 536 + 33).
v = (590, 165, 1340, 915); tussen = [(368, 640), (372, 610), (365, 660), (378, 625)]      # tussen de benen
z = (125, 0, 705, 580)                                                      # dichterbij: van kuif tot riem, zodat de hand ook op 300 pixels opvalt
samen(tint(open_(RID / "b0276.png", v), ROOD, .8, tussen).crop(z), tint(open_(RID / "b0569.png", v), GROEN, .8, tussen).crop(z), "hoofd-1-losse-delen.jpg")
# 2. VRoid, hele figuur, render: links Blenders Automatic Weights (staafjes = armbotten), rechts Click Bind 0.2.3 (zelfde werking als 0.2.4)
v = (0, 250, 1200, 1450)
samen(open_(REN / "bind-voor.png", v), open_(REN / "bind-na.png", v), "hoofd-2-vroid-heel.jpg")
# 3. VRoid, dichtbij
v = (240, 300, 960, 1020)
samen(open_(REN / "bind-voor.png", v), open_(REN / "bind-na.png", v), "hoofd-3-vroid-dichtbij.jpg")
