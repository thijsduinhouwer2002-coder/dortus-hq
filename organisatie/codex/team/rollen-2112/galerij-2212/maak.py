"""Vergelijkingsbeeld gratis tegen Pro, V5 GUMROAD-2112, ronde 2 (na galerij-2212-keuring.md).
Zelfde robot links en rechts, uit bestaande eigen renders (geen nieuwe render, geen AI-beeld):
  links   ontwerp/gratis-extensions/beelden/gratis-preview-1-place-r1  (gratis add-on, kogel in de knie)
  rechts  ontwerp/pro-galerij/beelden/klik  (Pro, Figure from rig: 4 scharnieren en 5 kogels, klik.json) en knie (stop 120 graden, knie.json)
Oude teksten in die beelden zijn weggehaald door de lege achtergrond door te trekken; aan robot en gewrichten is niets
veranderd, de rechterrender is alleen iets lichter gezet.

    python maak.py <uitmap>
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

UIT = sys.argv[1]
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../.."))
FONTS = os.path.join(REPO, "../dortus-site/assets/fonts")
WIT, GEEL, LILA, GRIJS, NACHT = (255, 251, 242), (255, 181, 71), (224, 219, 255), (178, 172, 214), (17, 16, 34)


def F(soort, px, gewicht):
    naam = {"kop": "bricolage-grotesque-latin-wght-normal.woff2", "tekst": "inter-latin-wght-normal.woff2"}[soort]
    f = ImageFont.truetype(os.path.join(FONTS, naam), px)
    f.set_variation_by_axes([gewicht])
    return f


def bron(pad):
    return Image.open(os.path.join(REPO, "ontwerp", pad)).convert("RGB")


def trek(im, van, x0, x1, weg=None):
    """Kolom rond x=van (lege achtergrond) doortrekken over x0 tot x1. weg=(y0, y1): strook in die kolom eerst dichtmaken."""
    k = im.crop((van, 0, van + 6, im.height)).resize((1, im.height), Image.BOX)
    if weg:
        a, b = k.getpixel((0, weg[0])), k.getpixel((0, weg[1]))
        for y in range(weg[0], weg[1]):
            t = (y - weg[0]) / (weg[1] - weg[0])
            k.putpixel((0, y), tuple(round(a[i] * (1 - t) + b[i] * t) for i in range(3)))
    im.paste(k.filter(ImageFilter.GaussianBlur(4)).resize((x1 - x0, im.height)), (x0, 0))


def links(verh):
    im = bron("gratis-extensions/beelden/gratis-preview-1-place-r1-1920x1080.jpg")
    lijn = lambda x: 758 - (x - 620) * 57 / 895  # noqa: E731  lijn van de cirkel naar de knie, gemeten
    trek(im, 1128, 0, 1131, (690, 760))
    b = 1080 * verh
    return im.crop((round(1880 - b), 0, 1880, 1080)), 1880 - b, 0, 1080, lijn


def rechts(verh):
    im = bron("pro-galerij/beelden/klik-1920x1080.jpg")
    im = im.point([round(255 * (v / 255) ** 0.85) for v in range(256)] * 3)  # iets lichter, gelijk aan de linkerrender
    im = im.crop((0, 0, 1920, 960))  # onder y 960 stond een label
    trek(im, 1036, 0, 1040)  # de pijl en de rig links
    h = 756
    return im, h


def rond(im, d):
    m = Image.new("L", (d * 4, d * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
    return im.resize((d, d), Image.LANCZOS), m.resize((d, d), Image.LANCZOS)


def label(d, x, y, s, f, p, rechts_max, kleur=GEEL, vul=NACHT):
    b = d.textbbox((0, 0), s, font=f)
    w, h = b[2] - b[0] + p(44), p(62)
    x = min(x, rechts_max - w / 2)
    d.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), h / 2, fill=vul, outline=kleur, width=p(3))
    d.text((x, y), s, font=f, fill=NACHT if vul == GEEL else WIT, anchor="mm")


def bouw(W, H, naam):
    s = H / 1080
    p = lambda n: round(n * s)  # noqa: E731
    im = Image.new("RGB", (W, H), NACHT)
    gloed = Image.new("L", (W, H), 0)
    ImageDraw.Draw(gloed).ellipse((W * .5, H * .1, W * 1.02, H * 1.1), fill=190)
    im.paste((66, 60, 128), mask=gloed.filter(ImageFilter.GaussianBlur(p(150))))
    d = ImageDraw.Draw(im)
    rand, tussen = p(56), p(48)
    kb = (W - 2 * rand - tussen) // 2
    ky, kh = p(340), H - p(340) - p(96)
    lf = F("tekst", p(36), 650)
    D = p(330)  # doorsnee van de cirkels
    for i, (tag, kop, sub) in enumerate((("FREE", "One joint at a time", "Ball joints and pins"),
                                         ("PRO", "Joints from your rig", "Plus hinges with an end stop"))):
        x, pro = rand + i * (kb + tussen), i == 1
        f = F("kop", p(64), 800)
        b = d.textbbox((0, 0), tag, font=f)
        d.rounded_rectangle((x, p(30), x + b[2] - b[0] + p(56), p(114)), p(42), fill=GEEL if pro else None, outline=GEEL if pro else WIT, width=p(5))
        d.text((x + p(28) - b[0], p(72) - (b[1] + b[3]) / 2), tag, font=f, fill=NACHT if pro else WIT)
        d.text((x, p(214)), kop, font=F("kop", p(86), 800), fill=GEEL if pro else WIT, anchor="ls")
        d.text((x, p(296)), sub, font=F("tekst", p(54), 550), fill=LILA, anchor="ls")
        k = Image.new("RGB", (kb, kh))
        kd = ImageDraw.Draw(k)
        if not pro:
            v, vx, _, vh, lijn = links(kb / kh)
            z = kh / vh
            k.paste(v.resize((kb, kh), Image.LANCZOS), (0, 0))
            cx = p(215)
            cy = round(lijn(cx / z + vx) * z)
            kd.line((cx, cy, (1131 - vx) * z, lijn(1131) * z), fill=(255, 193, 86), width=p(3))
            inzet = bron("gratis-extensions/beelden/gratis-preview-1-place-r1-1920x1080.jpg").crop((153, 573, 609, 1029))
            tekst = "Ball joint"
        else:
            v, h = rechts(kb / kh)
            z = kh / h
            vx = 1004  # robot links in het vak, cirkel rechts
            breed = round(kb / z)
            vol = Image.new("RGB", (breed, h))
            stuk = v.crop((vx, 162, 1920, 162 + h))
            vol.paste(stuk, (0, 0))
            if breed > stuk.width:
                rk = stuk.crop((stuk.width - 6, 0, stuk.width, h)).resize((1, h), Image.BOX)
                vol.paste(rk.resize((breed - stuk.width, h)), (stuk.width, 0))
            k.paste(vol.resize((kb, kh), Image.LANCZOS), (0, 0))
            cx, cy = kb - p(200), kh - p(200)
            kd.line(((1339 - vx) * z, (707 - 162) * z, cx, cy), fill=(255, 193, 86), width=p(3))
            inzet = bron("pro-galerij/beelden/knie-1920x1080.jpg").crop((840, 350, 1420, 930))
            tekst = "Hinge with end stop"
        q, m = rond(inzet, D)
        k.paste(q, (cx - D // 2, cy - D // 2), m)
        kd.ellipse((cx - D / 2, cy - D / 2, cx + D / 2, cy + D / 2), outline=GEEL, width=p(5))
        label(kd, cx, cy - D // 2 - p(44), tekst, lf, p, kb - p(24))
        if pro:
            label(kd, kb - p(262), p(56), "4 hinges + 5 ball joints", lf, p, kb - p(24), vul=GEEL)
        m = Image.new("L", (kb * 2, kh * 2), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, kb * 2 - 1, kh * 2 - 1), p(56), fill=255)
        im.paste(k, (x, ky), m.resize((kb, kh), Image.LANCZOS))
        d.rounded_rectangle((x, ky, x + kb - 1, ky + kh - 1), p(28), outline=GEEL if pro else (110, 106, 150), width=p(5 if pro else 3))
    vf = F("tekst", p(38), 500)
    d.text((rand, H - p(34)), "Renders. Parts shown pulled apart.", font=vf, fill=GRIJS, anchor="ls")
    d.text((rand + kb + tussen, H - p(34)), "One click on this rig. Results vary by model.", font=vf, fill=LILA, anchor="ls")
    doel = os.path.join(UIT, naam)
    im.save(doel, quality=93, subsampling=0)
    print(doel, im.size, os.path.getsize(doel))


bouw(1920, 1080, "gratis-vs-pro-2212-1920x1080.jpg")
bouw(2400, 1200, "gratis-vs-pro-2212-2400x1200.jpg")
