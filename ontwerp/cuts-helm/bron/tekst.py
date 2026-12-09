"""Winkelbeeld Click Cuts 1.1.21 "echte helm, dunne wand", stap 3: tekst op beeld a (zonder Blender).

python3 tekst.py <uitmap>/a_exploded.png <uitmap>/uitslag.json <uit.jpg> [<uitmap>/b_closeup.png]

1920x1080. Links boven de titel "Thin helmet shell? Pins go in small bosses on the inside", daaronder de echte
uitslagregel van Split to fit uit uitslag.json (letterlijk, zoals in het paneel). Met b_closeup.png erbij: een ronde
inzet rechts boven met dat blokje en zijn pen. Onderaan klein: "Render in Blender. Model: Sci-Fi Helmet, CC0".
Geen bewering dat het geprint is. Stijl als ontwerp/cuts-lite-eerste/bron/tekst.py (creme, goud, zachte schaduw).
Lettertype: Poppins als die er is (OFL 1.1), anders Segoe UI of DejaVu Sans; HELM_FONT_MAP wijst een eigen map aan.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

CREME, GOUD, ZACHT = (255, 246, 230), (255, 210, 92), (222, 212, 232)
W, H = 1920, 1080
TITEL = "Thin helmet shell? Pins go in small bosses on the inside"
VOET = "Render in Blender. Model: Sci-Fi Helmet, CC0"

MAPPEN = [os.environ.get("HELM_FONT_MAP", ""), "/usr/share/fonts/truetype/google-fonts",
          os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts"),
          "C:/Windows/Fonts", "/usr/share/fonts/truetype/dejavu"]
KEUZE = {"bold": ["Poppins-Bold.ttf", "segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"],
         "medium": ["Poppins-Medium.ttf", "segoeuisb.ttf", "segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"],
         "regular": ["Poppins-Regular.ttf", "segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"]}


def font(soort, maat):
    for naam in KEUZE[soort]:
        for m in MAPPEN:
            p = os.path.join(m, naam) if m else ""
            if p and os.path.exists(p):
                return ImageFont.truetype(p, maat)
    return ImageFont.load_default(maat)


def tekst(img, xy, t, f, kleur, anchor="la", schaduw=200):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text((xy[0], xy[1] + 3), t, font=f, fill=(0, 0, 0, schaduw), anchor=anchor)
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(img).text(xy, t, font=f, fill=kleur, anchor=anchor)


def passend(d, t, soort, maat, breed):
    """Grootste lettermaat (vanaf maat omlaag) waarbij t in breed px past."""
    while maat > 18:
        f = font(soort, maat)
        if d.textlength(t, font=f) <= breed:
            return f
        maat -= 2
    return font(soort, maat)


def main():
    if len(sys.argv) < 4:
        sys.exit("gebruik: python3 tekst.py <a_exploded.png> <uitslag.json> <uit.jpg> [<b_closeup.png>]")
    render, uitslag_pad, uit = sys.argv[1:4]
    close = sys.argv[4] if len(sys.argv) > 4 else None
    with open(uitslag_pad, encoding="utf-8") as f:
        u = json.load(f)
    regel = u.get("uitslagregel")
    if not regel or len(regel) < 2:
        sys.exit("uitslag.json heeft geen uitslagregel: draai helm.py opnieuw")
    if not u.get("pennen_in_blokjes"):
        sys.exit("uitslag.json: 0 pennen in blokjes; dan klopt de titel niet. Geen beeld gemaakt.")

    img = Image.open(render).convert("RGBA").resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    # donkere waas boven, zodat de tekst leesbaar blijft op elke render
    waas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wd = ImageDraw.Draw(waas)
    for y in range(300):
        wd.line((0, y, W, y), fill=(20, 12, 28, int(150 * (1 - y / 300) ** 1.6)))
    img.alpha_composite(waas)

    breed_tekst = W - 2 * 64 - (380 if close else 0)
    ft = passend(d, TITEL, "bold", 64, breed_tekst)
    tekst(img, (64, 48), TITEL, ft, CREME)
    # de echte uitslagregel, als een pil zoals het uitslagvak in het paneel
    fr = font("medium", 34)
    t_regel = f"{regel[0]}  |  {regel[1]}"
    lw = d.textlength(t_regel, font=fr)
    y = 48 + ft.size + 34
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((60, y, 60 + lw + 48, y + 58), 29, fill=(30, 20, 40, 225), outline=GOUD, width=3)
    d.text((60 + 24, y + 29), t_regel, font=fr, fill=CREME, anchor="lm")
    fk = font("regular", 24)
    tekst(img, (64, y + 74), "Split to fit in Click Cuts, Bambu Lab A1 mini. The result line from the panel.", fk, ZACHT)

    if close and os.path.exists(close):
        R = 170
        cx, cy = W - 64 - R, 56 + R
        iz = Image.open(close).convert("RGBA")
        z = min(iz.width, iz.height)  # vierkant uit het midden
        iz = iz.crop(((iz.width - z) // 2, (iz.height - z) // 2, (iz.width + z) // 2, (iz.height + z) // 2))
        iz = iz.resize((2 * R, 2 * R), Image.LANCZOS)
        masker = Image.new("L", (2 * R, 2 * R), 0)
        ImageDraw.Draw(masker).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
        laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(laag).ellipse((cx - R - 4, cy - R + 8, cx + R + 4, cy + R + 16), fill=(0, 0, 0, 180))
        img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(18)))
        img.paste(iz, (cx - R, cy - R), masker)
        d = ImageDraw.Draw(img)
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=GOUD, width=5)
        lab = "Inside: pin in a boss"
        fl = font("medium", 26)
        lw = d.textlength(lab, font=fl)
        d.rounded_rectangle((cx - lw / 2 - 18, cy + R - 6, cx + lw / 2 + 18, cy + R + 40), 22, fill=(30, 20, 40, 235),
                            outline=GOUD, width=2)
        d.text((cx, cy + R + 17), lab, font=fl, fill=CREME, anchor="mm")

    tekst(img, (W - 40, H - 28), VOET, font("regular", 22), ZACHT, anchor="rs", schaduw=160)
    img.convert("RGB").save(uit, quality=93)
    print("klaar", uit, "|", t_regel)


if __name__ == "__main__":
    main()
