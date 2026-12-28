"""Maakt per schermmaat de lettertypes (BMFont) en het icoon van Talk Pace.
Lettertype: Inter (SIL Open Font License). Draaien: python3 hulp/maak_fonts.py"""
import os
from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRON = "/usr/share/fonts/opentype/inter/"
CIJFERS = "0123456789%-:"
ASCII = "".join(chr(c) for c in range(32, 127)) + "±·"
#        naam      bestand               maat (deel van de schermbreedte)  tekens
SOORTEN = [("Reus", "InterDisplay-Bold.otf", 0.300, CIJFERS),
           ("Oordeel", "InterDisplay-Bold.otf", 0.205, "TrueAlmostNot "),
           ("Groot", "InterDisplay-Bold.otf", 0.150, ASCII),
           ("Midden", "Inter-SemiBold.otf", 0.082, ASCII),
           ("Klein", "Inter-Medium.otf", 0.066, ASCII)]
MATEN = [260, 280, 390, 416, 454]


def font(map_, naam, bestand, px, tekens):
    tekens = "".join(dict.fromkeys(tekens))
    f = ImageFont.truetype(BRON + bestand, px)
    stijging, daling = f.getmetrics()
    hoog = stijging + daling
    breed_blad = 512 if px < 100 else 1024
    vakken, x, y = [], 1, 1
    for t in tekens:
        l, b, r, o = f.getbbox(t)
        w, h = max(1, r - l), max(1, o - b)
        if x + w + 1 > breed_blad:
            x, y = 1, y + hoog + 1
        vakken.append((t, x, y, w, h, l, b, round(f.getlength(t))))
        x += w + 2
    blad = Image.new("L", (breed_blad, y + hoog + 1), 0)
    d = ImageDraw.Draw(blad)
    for t, vx, vy, w, h, l, b, adv in vakken:
        d.text((vx - l, vy - b), t, font=f, fill=255)
    laag = naam.lower()
    blad.save(os.path.join(map_, laag + ".png"))
    with open(os.path.join(map_, laag + ".fnt"), "w") as u:
        u.write(f'info face="Inter" size={px} bold=0 italic=0 charset="" unicode=1 stretchH=100 smooth=1 aa=1 padding=0,0,0,0 spacing=1,1 outline=0\n')
        u.write(f"common lineHeight={hoog} base={stijging} scaleW={blad.width} scaleH={blad.height} pages=1 packed=0 alphaChnl=1 redChnl=0 greenChnl=0 blueChnl=0\n")
        u.write(f'page id=0 file="{laag}.png"\nchars count={len(vakken)}\n')
        for t, vx, vy, w, h, l, b, adv in vakken:
            u.write(f"char id={ord(t)} x={vx} y={vy} width={w} height={h} xoffset={l} yoffset={b} xadvance={adv} page=0 chnl=15\n")


def icoon(pad, n):
    """Drie geluidsstrepen in een open ring: praten plus tempo. Leesbaar op 40 px."""
    s = 8 * n
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, s - 1, s - 1), fill=(0, 0, 0, 255))
    oranje, dik = (255, 154, 71, 255), int(s * .085)
    m = int(s * .07)
    d.arc((m, m, s - m, s - m), -90, 180, fill=oranje, width=dik)
    for hoek_x, hoek_y in ((s / 2, m + dik / 2), (m + dik / 2, s / 2)):
        d.ellipse((hoek_x - dik / 2, hoek_y - dik / 2, hoek_x + dik / 2, hoek_y + dik / 2), fill=oranje)
    for i, h in enumerate((.20, .44, .28)):
        x = s * (.5 + (i - 1) * .155)
        b = s * .046
        d.rounded_rectangle((x - b, s / 2 - s * h / 2, x + b, s / 2 + s * h / 2), radius=b, fill=(255, 255, 255, 255))
    im.resize((n, n), Image.LANCZOS).save(pad)


for maat in MATEN:
    m = os.path.join(HIER, f"res-{maat}", "fonts")
    os.makedirs(m, exist_ok=True)
    regels = []
    for naam, bestand, deel, tekens in SOORTEN:
        font(m, naam, bestand, round(maat * deel), tekens)
        regels.append(f'    <font id="{naam}" filename="{naam.lower()}.fnt" antialias="true"/>')
    with open(os.path.join(m, "fonts.xml"), "w") as u:
        u.write("<fonts>\n" + "\n".join(regels) + "\n</fonts>\n")
d = os.path.join(HIER, "resources", "drawables")
os.makedirs(d, exist_ok=True)
icoon(os.path.join(d, "icoon.png"), 70)
with open(os.path.join(d, "drawables.xml"), "w") as u:
    u.write('<drawables>\n    <bitmap id="LauncherIcon" filename="icoon.png"/>\n</drawables>\n')
