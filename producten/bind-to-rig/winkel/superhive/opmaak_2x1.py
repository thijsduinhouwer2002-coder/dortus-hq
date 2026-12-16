"""Superhive-galerij Click Bind: vier beelden van 2400x1200 (2:1) in de donkere stijl van het 2:1-hoofdbeeld.
Zet alleen achtergrond (verloop met lichte gloed), tekst en kaders rond echte Blender-renders; de figuren zelf
blijven zoals Blender ze gaf (alleen verkleind of bijgesneden, nooit uitgerekt). Elk getal komt uit de meting.

  python3 opmaak_2x1.py <werkmap van ../maak.py> <werkmap van render_2x1.py> <uitmap>
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 2400, 1200
AW, CB = "Automatic Weights", "Click Bind"
WIT, LICHT, GROEN, ROOD, ORANJE, GRIJS = (245, 247, 250), (190, 200, 215), (120, 220, 160), (240, 95, 95), (240, 120, 40), (150, 158, 170)
LICHTVLAK = (214, 222, 234)


def font(g, vet=True):
    return ImageFont.truetype("C:/Windows/Fonts/" + ("segoeuib.ttf" if vet else "segoeui.ttf"), g)


def achtergrond(gloeden):
    """Verloop zoals het hoofdbeeld, met een lichte gloed (ellips cx, cy, rx, ry) achter elke figuur."""
    bg = Image.new("RGB", (W, H))
    px = bg.load()
    for y in range(H):
        t = y / H
        kl = (int(22 + 10 * t), int(27 + 12 * t), int(38 + 16 * t))
        for x in range(W):
            px[x, y] = kl
    m = Image.new("L", (W, H), 0)
    g = ImageDraw.Draw(m)
    for cx, cy, rx, ry in gloeden:
        g.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(150))
    return Image.composite(Image.new("RGB", (W, H), LICHTVLAK), bg, m).convert("RGBA")


def plak(bg, im, x, y, schaal=1.0):
    if schaal != 1.0:
        im = im.resize((round(im.width * schaal), round(im.height * schaal)), Image.LANCZOS)
    bg.alpha_composite(im, (round(x), round(y)))
    return im.size


def zijkanten_zacht(im, rand=140):
    """Laat de afgesneden armen aan de zijkant van een close-up zacht uitlopen (alleen alfa aan de rand)."""
    a = im.getchannel("A")
    ramp = Image.new("L", im.size, 255)
    d = ImageDraw.Draw(ramp)
    for i in range(rand):
        v = round(255 * i / rand)
        d.line([(i, 0), (i, im.height)], fill=v)
        d.line([(im.width - 1 - i, 0), (im.width - 1 - i, im.height)], fill=v)
    from PIL import ImageChops
    im.putalpha(ImageChops.multiply(a, ramp))
    return im


def schaduwtekst(d, xy, t, f, kl, **kw):
    d.text(xy, t, font=f, fill=kl, stroke_width=3, stroke_fill=(25, 30, 40), **kw)


def bewaar(im, uit, naam):
    pad = os.path.join(uit, naam)
    q = 90
    im.convert("RGB").save(pad, quality=q, optimize=True)
    while os.path.getsize(pad) > 1_500_000 and q > 60:
        q -= 5
        im.convert("RGB").save(pad, quality=q, optimize=True)
    print(naam, im.size, os.path.getsize(pad))


def g2(werk, uit):
    """Drie beelden uit de clip, alleen de Click Bind-figuur: T-pose, halverwege, arm omhoog."""
    vak = (760, 230, 1420, 1075)                      # rechterhelft van het clipkader (Click Bind)
    pw, ph = vak[2] - vak[0], vak[3] - vak[1]
    gap = 150
    x0 = (W - 3 * pw - 2 * gap) / 2
    y0 = H - ph - 75
    bg = achtergrond([(x0 + i * (pw + gap) + pw / 2, y0 + ph * 0.55, 330, 520) for i in range(3)])
    d = ImageDraw.Draw(bg)
    d.text((W / 2, 34), "Pose the rig. The mesh follows.", font=font(104), fill=WIT, anchor="mt")
    stappen = [(15, "T-pose"), (83, "Rotate the arm bone"), (195, "Arm up")]
    for i, (f, label) in enumerate(stappen):
        im = Image.open(os.path.join(werk, "clip", f"f{f:04d}.png")).convert("RGBA").crop(vak)
        x = x0 + i * (pw + gap)
        plak(bg, im, x, y0)
        schaduwtekst(d, (x + pw / 2, 190), f"{i + 1}. {label}", font(54), GROEN, anchor="mt")
        if i < 2:
            ax, ay = x + pw + gap / 2, y0 + ph * 0.5
            d.polygon([(ax - 34, ay - 46), (ax + 34, ay), (ax - 34, ay + 46)], fill=WIT)
    schaduwtekst(d, (W - 40, H - 24), "Click Bind on AvatarSample_D (VRoid, CC0), frames from the Blender render", font(34, False), WIT, anchor="rb")
    bewaar(bg, uit, "g2-arm-omhoog.jpg")


def g3(werk, sh, uit):
    m = json.load(open(os.path.join(werk, "avatar-meting.json"), encoding="utf-8"))
    log = open(os.path.join(werk, "binden-avatar.log"), encoding="utf-8", errors="replace").read()
    fout = "Bone Heat Weighting: failed to find solution for one or more bones"
    n = m["punten"]
    melding = (m[CB]["melding"] or "").split("|")
    botten = next(x for x in melding if "bones used" in x)
    # rechts: eigen close-up van het bovenlijf (render_2x1.py schouder), niet de render van het hoofdbeeld
    s, fy = 0.9, 300
    rw = round(760 * s)
    fx = [W - 2 * rw - 40, W - rw - 20]
    bg = achtergrond([(fx[0] + rw * 0.45, fy + 560, 330, 520), (fx[1] + rw * 0.45, fy + 560, 330, 520)])
    for i, k in enumerate(("aw", "cb")):
        plak(bg, zijkanten_zacht(Image.open(os.path.join(sh, f"schouder-{k}.png")).convert("RGBA")), fx[i], fy, s)
    d = ImageDraw.Draw(bg)
    for i, (t, kl, sub) in enumerate(((AW, ROOD, "mesh stays put"), (CB, GROEN, "arm follows"))):
        schaduwtekst(d, (fx[i] + rw / 2, 50), t, font(60), kl, anchor="mt")
        schaduwtekst(d, (fx[i] + rw / 2, 128), sub, font(46, False), WIT, anchor="mt")
    rx, ry = json.load(open(os.path.join(sh, "schouder-pos.json")))["aw"]["rig_top"]
    schaduwtekst(d, (fx[0] + rx * s - 30, fy + ry * s + 10), "arm bone", font(40), ORANJE, anchor="rm")
    d.line([((fx[0] + rw + fx[1]) / 2, fy + 40), ((fx[0] + rw + fx[1]) / 2, H - 40)], fill=GRIJS, width=3)
    x, y = 70, 50
    d.text((x, y), "Vertices without weight", font=font(80), fill=WIT)
    y += 130
    for t, kl, onder in ((AW, ROOD, ["Blender: \"Bone Heat Weighting: failed to", "find solution for one or more bones\""] if fout in log else []),
                         (CB, GROEN, ["Report: " + botten])):
        d.text((x, y), t, font=font(50, False), fill=LICHT)
        d.text((x, y + 56), f"{m[t]['lege_punten']:,} of {n:,}", font=font(110), fill=kl)
        y += 56 + 140
        for r in onder:
            d.text((x, y), r, font=font(40, False), fill=kl)
            y += 50
        y += 36
    for r in ("A weight on every vertex does", "not guarantee a good pose."):
        d.text((x, y), r, font=font(50), fill=WIT)
        y += 62
    d.text((x, y + 14), "AvatarSample_D (VRoid, CC0), Blender " + m["blender"] + ", same rig", font=font(38, False), fill=LICHT)
    print("g3 tekst tot y", y + 60)
    bewaar(bg, uit, "g3-meetbewijs.jpg")


def g4(werk, sh, uit):
    m = json.load(open(os.path.join(werk, "avatar-meting.json"), encoding="utf-8"))
    handen = next((x for x in (m[CB]["melding"] or "").split("|") if x.startswith("Hands:")), "")
    hand = Image.open(os.path.join(sh, "hand.png")).convert("RGBA")
    bg = achtergrond([(760, 600, 720, 420)])
    plak(bg, hand, 0, 0)
    d = ImageDraw.Draw(bg)
    x, y = 1540, 140
    for r in ("Fingers follow", "their bones"):
        d.text((x, y), r, font=font(100), fill=WIT)
        y += 120
    y += 30
    d.text((x, y), "Fine hands: on by default", font=font(56), fill=GROEN)
    y += 90
    for r in ("Extra detail around each", "hand, so fingers bend", "on their own."):
        d.text((x, y), r, font=font(50, False), fill=LICHT)
        y += 62
    y += 40
    for r in ("Click Bind on AvatarSample_D.", "Fingers bent 60° in Pose Mode,", "thumb straight.",
              "Report: " + handen.replace("Hands: ", "").replace(", ", ","), "Check both hands on your model."):
        if r.startswith("Report: "):
            y += 16
            d.text((x, y), "Report:", font=font(38, False), fill=GROEN)
            for h in r[8:].split(","):
                y += 46
                d.text((x, y), h.strip(), font=font(38, False), fill=GROEN)
            y += 16
        else:
            d.text((x, y), r, font=font(40, False), fill=LICHT)
        y += 54
    print("g4 tekst tot y", y)
    bewaar(bg, uit, "g4-handen.jpg")


def g5(werk, sh, uit):
    mc = json.load(open(os.path.join(werk, "cesium-meting.json"), encoding="utf-8"))
    knie = Image.open(os.path.join(sh, "knie.png")).convert("RGBA")
    zoom = Image.open(os.path.join(sh, "knie-zoom.png")).convert("RGBA")
    ces = Image.open(os.path.join(sh, "cesium.png")).convert("RGBA")
    kx, ky = 0, 200
    zx, zy, zs = 620, 470, 0.95
    cx, cy, cs = 1360, 210, 0.82
    bg = achtergrond([(kx + 360, ky + 560, 330, 520), (cx + 236, cy + 580, 280, 360), (cx + 676, cy + 580, 280, 360)])
    d = ImageDraw.Draw(bg)
    zw, zh = round(zoom.width * zs), round(zoom.height * zs)
    d.rectangle([zx - 6, zy - 6, zx + zw + 5, zy + zh + 5], fill=LICHTVLAK, outline=ROOD, width=6)
    plak(bg, knie, kx, ky)
    plak(bg, zoom, zx, zy, zs)
    d.line([(1200, 40), (1200, H - 40)], fill=GRIJS, width=3)
    d.text((50, 34), "Limit: shoe and knee deform", font=font(76), fill=ROOD)
    d.text((54, 132), "Click Bind, deep knee bend (close-up: the shoe)", font=font(44, False), fill=LICHT)
    d.text((1250, 34), "Clean mesh: both bind", font=font(76), fill=WIT)
    d.text((1254, 132), f"CesiumMan, vertices without weight: {mc[AW]['lege_punten']} and {mc[CB]['lege_punten']}", font=font(44, False), fill=LICHT)
    plak(bg, ces, cx, cy, cs)
    for x, t in ((cx + 236, AW), (cx + 676, CB)):
        schaduwtekst(d, (x, 250), t, font(52), WIT, anchor="mt")
    d.text((1800, H - 70), "On clean meshes, try Automatic Weights first.", font=font(50), fill=WIT, anchor="mb", stroke_width=3, stroke_fill=(25, 30, 40))
    schaduwtekst(d, (1800, H - 22), "CesiumMan by Cesium, CC BY 4.0 (Khronos glTF samples)", font(34, False), WIT, anchor="mb")
    bewaar(bg, uit, "g5-grenzen.jpg")


if __name__ == "__main__":
    werk, sh, uit = sys.argv[1:4]
    g2(werk, uit)
    g3(werk, sh, uit)
    g4(werk, sh, uit)
    g5(werk, sh, uit)
