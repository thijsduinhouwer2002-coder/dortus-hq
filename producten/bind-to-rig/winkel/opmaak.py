"""Opmaak van de winkelbeelden Click Bind: zet alleen tekst, achtergrond en kaders rond de Blender-renders uit
maak.py; de figuren zelf blijven zoals Blender ze gaf. Daarna de clip met ffmpeg.

Draaien:  python3 opmaak.py <werkmap> <uitmap>
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

AW, CB = "Automatic Weights", "Click Bind"


def opmaak(werk, uit):
    F = "C:/Windows/Fonts/"
    def font(g, vet=True):
        return ImageFont.truetype(F + ("segoeuib.ttf" if vet else "segoeui.ttf"), g)
    os.makedirs(os.path.join(uit, "oud"), exist_ok=True)
    m = json.load(open(os.path.join(werk, "avatar-meting.json"), encoding="utf-8"))
    mc = json.load(open(os.path.join(werk, "cesium-meting.json"), encoding="utf-8"))
    ROOD, GROEN, DONKER, GRIJS = (190, 40, 40), (20, 130, 70), (30, 32, 36), (90, 94, 100)

    def labels(im, g, kop_y, sub=True, sub_g=None, xs=None):
        d = ImageDraw.Draw(im)
        W = im.width
        xs = xs or (W * 0.25, W * 0.75)
        for x, t, kl, s in ((xs[0], AW, ROOD, "mesh stays put"), (xs[1], CB, GROEN, "arm follows the rig")):
            d.text((x, kop_y), t, font=font(g), fill=kl, anchor="mt")
            if sub:
                d.text((x, kop_y + g * 1.15), s, font=font(sub_g or int(g * 0.62), False), fill=DONKER, anchor="mt")
        return d

    def bewaar(im, naam, q=90):
        pad = os.path.join(uit, naam)
        im.convert("RGB").save(pad, quality=q, optimize=True)
        while os.path.getsize(pad) > 1_000_000 and q > 60:
            q -= 5
            im.convert("RGB").save(pad, quality=q, optimize=True)
        print(naam, os.path.getsize(pad))

    pos = json.load(open(os.path.join(werk, "posities.json")))
    ORANJE = (225, 95, 10)

    def rig_noot(d, p, g):
        x, y = p["rig_top"]
        d.text((x - 14, y - 6), "arm bone", font=font(g), fill=ORANJE, anchor="rb")

    # 1. hoofdbeeld en vierkant
    im = Image.open(os.path.join(werk, "hoofd.png")).convert("RGB")
    d = labels(im, 78, 36, xs=(480, 1250))
    d.line([(960, 210), (960, 1050)], fill=(170, 174, 180), width=3)
    rig_noot(d, pos["hoofd"], 34)
    bewaar(im, "oud/1-hoofdbeeld-1920x1080-licht.jpg")
    im = Image.open(os.path.join(werk, "vierkant.png")).convert("RGB")
    d = labels(im, 56, 26, sub_g=38, xs=(300, 880))
    d.line([(600, 175), (600, 1180)], fill=(170, 174, 180), width=3)
    rig_noot(d, pos["vierkant"], 34)
    bewaar(im, "oud/1-hoofdbeeld-1200x1200-licht.jpg")
    breed(werk, uit, pos, font, bewaar, ORANJE)

    # 3. meetbewijs
    im = Image.new("RGB", (1920, 1080), (244, 245, 247))
    r = Image.open(os.path.join(werk, "meet.png")).convert("RGB")
    im.paste(r, (0, 0))
    d = ImageDraw.Draw(im)
    for x, t, kl in ((300, AW, ROOD), (900, CB, GROEN)):
        d.text((x, 30), t, font=font(52), fill=kl, anchor="mt")
    x0, y = 1235, 40
    d.text((x0, y), "Vertices without weight", font=font(50), fill=DONKER)
    y += 95
    n = m["punten"]
    log = open(os.path.join(werk, "binden-avatar.log"), encoding="utf-8", errors="replace").read()
    fout = "Bone Heat Weighting: failed to find solution for one or more bones"
    melding = (m[CB]["melding"] or "").split("|")
    onder = {AW: ["Blender: \"Bone Heat Weighting: failed to", "find solution for one or more bones\""] if fout in log else [],
             CB: ["Report: " + next((x for x in melding if "bones used" in x), "")]}
    for t, kl in ((AW, ROOD), (CB, GROEN)):
        d.text((x0, y), t, font=font(38, False), fill=DONKER)
        d.text((x0, y + 46), f"{m[t]['lege_punten']:,} of {n:,}", font=font(72), fill=kl)
        y += 140
        for regel in onder[t]:
            d.text((x0, y), regel, font=font(31, False), fill=kl)
            y += 40
        y += 30
    regels = [f"AvatarSample_D (VRoid, CC0), T-pose",
              f"Blender {m['blender']}, glTF import,", "bone heuristic TEMPERANCE.",
              "Original weights removed, then each",
              "method once on the same rig.",
              "A weight on every vertex does not",
              "guarantee a good pose."]
    for i, t in enumerate(regels):
        d.text((x0, y + (14 if i >= 5 else 0)), t, font=font(34, False), fill=DONKER)
        y += 44
    bewaar(im, "3-meetbewijs.jpg")

    # 4. handen: een hand groot
    im = Image.open(os.path.join(werk, "hand.png")).convert("RGB")
    d = ImageDraw.Draw(im)
    d.text((960, 40), "Click Bind: fingers follow their bones", font=font(68), fill=DONKER, anchor="mt")
    d.text((960, 1040), "AvatarSample_D, Fine hands on, fingers bent in Pose Mode. Check both hands.", font=font(36, False), fill=DONKER, anchor="mb")
    bewaar(im, "4-handen.jpg")

    # 5. grenzen
    im = Image.new("RGB", (1920, 1080), (244, 245, 247))
    knie = Image.open(os.path.join(werk, "knie.png")).convert("RGB")
    zoom = Image.open(os.path.join(werk, "knie-zoom.png")).convert("RGB").resize((380, 428))
    im.paste(knie, (0, 0))
    im.paste(zoom, (560, 610))
    d = ImageDraw.Draw(im)
    d.rectangle([558, 608, 941, 1039], outline=ROOD, width=4)
    im.paste(Image.open(os.path.join(werk, "cesium.png")).convert("RGB"), (960, 0))
    d.line([(960, 0), (960, 1080)], fill=(244, 245, 247), width=6)
    d.text((40, 30), "Limit: shoe and knee deform", font=font(50), fill=ROOD)
    d.text((40, 92), "Click Bind, deep knee bend (close-up: the shoe)", font=font(32, False), fill=DONKER)
    d.text((1000, 30), "Clean mesh: both work", font=font(50), fill=DONKER)
    d.text((1000, 92), f"CesiumMan, vertices without weight: {mc[AW]['lege_punten']} and {mc[CB]['lege_punten']}", font=font(30, False), fill=DONKER)
    d.text((1242, 160), AW, font=font(34), fill=DONKER, anchor="mt")
    d.text((1638, 160), CB, font=font(34), fill=DONKER, anchor="mt")
    d.text((1440, 1000), "On clean meshes, try Automatic Weights first.", font=font(32), fill=DONKER, anchor="mb")
    d.text((1440, 1050), "CesiumMan by Cesium, CC BY 4.0 (Khronos glTF samples)", font=font(22, False), fill=GRIJS, anchor="mb")
    bewaar(im, "5-grenzen.jpg")

    # clip: donkere stijl van het 16:9-hoofdbeeld; achtergrond onder, doorzichtige frames erop, tekst erover
    GROEN, WIT, LICHT = (120, 220, 160), (245, 247, 250), (180, 190, 205)

    def links(d):
        d.text((44, 470), "Click Bind", font=font(90), fill=WIT)
        d.text((49, 591), "Free Blender add-on", font=font(42), fill=GROEN)
        d.text((49, 680), "orange = arm bone", font=font(38), fill=ORANJE)
    bg, laag = donker(werk, pos["zestien"], 1920, 1080, 420, 0, None, 0.8, links, font, ORANJE, bot_label=False)
    bp, lp = os.path.join(werk, "clip-bg.png"), os.path.join(werk, "clip-tekst.png")
    bg.save(bp)
    laag.save(lp)
    mp4 = os.path.join(uit, "2-clip-arm-omhoog.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", bp,
                    "-framerate", "30", "-i", os.path.join(werk, "clip", "f%04d.png"), "-loop", "1", "-framerate", "30", "-i", lp,
                    "-filter_complex", "[0][1]overlay=420:0:shortest=1[a];[a][2]overlay=0:0:shortest=1,format=yuv420p",
                    "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-movflags", "+faststart", "-an", mp4], check=True)
    print("2-clip-arm-omhoog.mp4", os.path.getsize(mp4))



def donker(werk, p, W, H, ox, oy, render, s, titel, font, ORANJE, cb_kop=CB, fout_regels=None, halve=False,
           bot_label=True):
    """Donkere stijl van het geslaagde 2:1-hoofdbeeld: verloop met een lichte gloed achter elke figuur (alleen
    achtergrond), de Blender-render met zijn eigen alfa erop, dan tekst. s = lettergrootte ten opzichte van 2400x1200."""
    bg = Image.new("RGB", (W, H))
    px = bg.load()
    for y in range(H):
        t = y / H
        for x in range(W):
            px[x, y] = (int(22 + 10 * t), int(27 + 12 * t), int(38 + 16 * t))
    gloed = Image.new("L", (W, H), 0)
    g = ImageDraw.Draw(gloed)
    for kx, ky in p["koppen"]:
        cx, cy = ox + kx, oy + ky + 330 * s
        g.ellipse([cx - 430 * s, cy - 520 * s, cx + 430 * s, cy + 520 * s], fill=255)
    gloed = gloed.filter(ImageFilter.GaussianBlur(160 * s))
    bg = Image.composite(Image.new("RGB", (W, H), (214, 222, 234)), bg, gloed)
    if render:
        fig = Image.open(os.path.join(werk, render)).convert("RGBA")
        bg.paste(fig, (ox, oy), fig)
    laag = Image.new("RGBA", (W, H), (0, 0, 0, 0))   # tekst apart, zodat de clip hem over de beelden kan leggen
    d = ImageDraw.Draw(laag)
    (ax, ay), (bx, by) = p["koppen"]
    f = lambda g, vet=True: font(max(12, round(g * s)), vet)
    top = oy + 40 * s
    for x, t, kl, sub in ((ox + ax, AW, (205, 50, 50), "mesh stays put"), (ox + bx - 60 * s, cb_kop, (25, 140, 80), "arm follows the rig")):
        d.text((x, top), t, font=f(76), fill=kl, anchor="mt")
        d.text((x, top + 92 * s), sub, font=f(58), fill=(255, 255, 255), anchor="mt",
               stroke_width=max(2, round(4 * s)), stroke_fill=(35, 40, 50))
    regels = fout_regels or ["\"Bone Heat Weighting: failed to find solution\""]
    gf = 44 if fout_regels is None else 54
    breedte = max(d.textlength(t, font=f(gf)) for t in regels)
    rechts = (ox + (ax + bx) / 2 - 20 * s) if halve else W   # vierkant: binnen de linkerhelft
    fx = min(max(ox + ax, breedte / 2 + 30 * s), rechts - breedte / 2 - 30 * s)
    y = top + 182 * s
    vak = []
    for t in regels:
        vak.append(d.textbbox((fx, y), t, font=f(gf), anchor="mt"))
        y += gf * 1.2 * s
    x0, y0 = min(v[0] for v in vak), vak[0][1]
    x1, y1 = max(v[2] for v in vak), vak[-1][3]
    d.rounded_rectangle([x0 - 18 * s, y0 - 10 * s, x1 + 18 * s, y1 + 12 * s], radius=12 * s, fill=(150, 30, 30))
    y = top + 182 * s
    for t in regels:
        d.text((fx, y), t, font=f(gf), fill=(255, 255, 255), anchor="mt")
        y += gf * 1.2 * s
    rx, ry = p["rig_top"]
    lucht = oy + ry - (y1 + 12 * s)
    print(render, "lucht tussen foutvlak en staafje:", round(lucht), "px")
    midden = ox + (ax + bx) / 2
    if bot_label:   # naast de top van het staafje, en weg van de middenstreep
        g = 46
        while g > 26 and ox + rx + 12 * s + d.textlength("arm bone", font=f(g)) > midden - 80 * s:
            g -= 2
        d.text((ox + rx + 12 * s, oy + ry + 90 * s), "arm bone", font=f(g), fill=ORANJE, anchor="lm",
               stroke_width=1, stroke_fill=(40, 30, 20))
    d.line([(midden, oy + ry), (midden, H - 50 * s)], fill=(150, 158, 170, 255), width=3)
    titel(d)
    if render is None:
        return bg, laag
    bg = bg.convert("RGBA")
    bg.alpha_composite(laag)
    return bg.convert("RGB")


def breed(werk, uit, pos, font, bewaar, ORANJE):
    """2:1 (Superhive, 2400x1200 en 1200x600) en 16:9 (extensions.blender.org, 1920x1080): links naam en belofte;
    vierkant 1200x1200 (Gumroad-thumbnail): naam boven."""
    WIT, LICHT, GROEN = (245, 247, 250), (180, 190, 205), (120, 220, 160)
    belofte = ["For messy characters", "when Automatic Weights", "fails on your rig"]

    def links(x, y, s):
        def t(d):
            d.text((x, y), "Click Bind", font=font(round(116 * s)), fill=WIT)
            d.text((x + 6 * s, y + 155 * s), "Free Blender add-on", font=font(round(54 * s)), fill=GROEN)
            for i, r in enumerate(belofte):
                d.text((x + 6 * s, y + 250 * s + i * 56 * s), r, font=font(round(44 * s), False), fill=LICHT)
        return t
    bg = donker(werk, pos["breed"], 2400, 1200, 600, 0, "breed.png", 1.0, links(64, 560, 1.0), font, ORANJE)
    bewaar(bg, "1-hoofdbeeld-2400x1200.jpg")
    bewaar(bg.resize((1200, 600), Image.LANCZOS), "1-hoofdbeeld-1200x600.jpg")
    bg = donker(werk, pos["zestien"], 1920, 1080, 420, 0, "zestien.png", 0.8, links(44, 470, 0.78), font, ORANJE)
    bewaar(bg, "1-hoofdbeeld-1920x1080.jpg")

    def boven(d):
        d.text((40, 34), "Click Bind", font=font(110), fill=WIT)
        d.text((48, 168), "Free Blender add-on", font=font(50), fill=GROEN)
    bg = donker(werk, pos["vierkant-d"], 1200, 1200, 0, 240, "vierkant-d.png", 0.62, boven, font, ORANJE,
                cb_kop="With Click Bind", fout_regels=["\"Bone Heat Weighting:", "failed to find solution\""], halve=True)
    bewaar(bg, "1-hoofdbeeld-1200x1200.jpg")


if __name__ == "__main__":
    opmaak(sys.argv[1], sys.argv[2])
