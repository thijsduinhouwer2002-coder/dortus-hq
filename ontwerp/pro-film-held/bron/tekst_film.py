"""Tekst en eindkaart op de heldenfilm van Click Joints Pro (29 nov 2026, hoofdchat, #418).

python3 tekst_film.py <framesmap> <film.json> <fontmap> <icoon.svg> <uit.mp4>

framesmap: f_0000.png tot f_0334.png uit film.blend. Alle getallen (aantal gewrichten, stop van de knie) komen uit
film.json, dus uit wat de add-on zelf meldde. Zelfde letters en kleuren als het GESLAAGDE hoofdbeeld.
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FRAMES, META, FONTS, ICOON, UIT = sys.argv[1:6]
W, H, FPS = 1920, 1080, 30
EIND, TOTAAL = 334, 390
CREME, GOUD, ZACHT, DONKER = (255, 246, 230), (255, 196, 84), (226, 216, 232), (24, 16, 30)
meta = json.load(open(META, encoding="utf-8"))
N = len(meta.get("gewrichten", []))
STOP = round(float((meta.get("knie") or {}).get("stop") or 0))
X0 = int(W * 0.055)


def font(naam, maat, gewicht):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


F_MERK = font("Inter.ttf", 34, "SemiBold")
F_GROOT = font("Bricolage.ttf", 118, "ExtraBold")
F_SUB = font("Inter.ttf", 38, "Medium")
F_KNOP = font("Inter.ttf", 30, "SemiBold")
F_EIND = font("Bricolage.ttf", 132, "ExtraBold")
F_SLAG = font("Bricolage.ttf", 64, "Bold")
F_PIL = font("Inter.ttf", 32, "SemiBold")


def icoon(maat):
    p = f"/tmp/_film_icoon_{maat}.png"
    if not os.path.exists(p):
        subprocess.run(["rsvg-convert", "-w", str(maat), ICOON, "-o", p], check=True)
    return Image.open(p).convert("RGBA")


def glad_uit(t):
    t = min(1.0, max(0.0, t))
    return 1 - (1 - t) ** 3


def schaduw(laag, stukken, blur):
    sch = Image.new("RGBA", laag.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sch)
    for (x, y), t, f, _k in stukken:
        d.text((x, y + blur // 3), t, font=f, fill=(0, 0, 0, 200))
    laag.alpha_composite(sch.filter(ImageFilter.GaussianBlur(blur)))
    d = ImageDraw.Draw(laag)
    for (x, y), t, f, k in stukken:
        d.text((x, y), t, font=f, fill=k)


def met_alfa(laag, a):
    if a >= 0.999:
        return laag
    r, g, b, al = laag.split()
    al = al.point(lambda v: int(v * a))
    return Image.merge("RGBA", (r, g, b, al))


_donker = None


def links_donker(img):
    global _donker
    if _donker is None:
        m = Image.new("L", (W, 1), 0)
        for x in range(W):
            t = x / (W * 0.58)
            m.putpixel((x, 0), int(140 * max(0.0, 1 - t) ** 1.6))
        _donker = (Image.new("RGBA", (W, H), (10, 6, 14, 255)), m.resize((W, H)))
    img.paste(_donker[0], (0, 0), _donker[1])


def merk(img):
    ic = icoon(76)
    y = int(H * 0.085)
    img.alpha_composite(ic, (X0, y))
    laag = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    schaduw(laag, [((X0 + ic.width + 22, y + ic.height // 2 - 22), "Click Joints Pro", F_MERK, ZACHT)], 8)
    img.alpha_composite(laag)


# (van, tot, regels groot [(tekst, kleur)], onderregel)
ZINNEN = [
    (0, 56, [("Your rigged", CREME), ("figure.", CREME)], None),
    (60, 102, [("One click.", CREME)], "knop"),
    (104, 180, [(f"{N} joints.", CREME)], "Ball joints and hinges, as separate parts."),
    (214, 266, [("Knees stop", CREME), (f"at {STOP}°.", GOUD)], "The bend range comes from your rig."),
    (282, EIND + 1, [("Rig in.", CREME), ("Joints out.", GOUD)], None),
]


def knop(laag, x, y, f):
    """Knop zoals in het paneel van de add-on, met een muis die erop klikt (klik op beeld 68)."""
    d = ImageDraw.Draw(laag)
    tekst = "Figure from rig"
    bb = d.textbbox((0, 0), tekst, font=F_KNOP)
    bw, bh = bb[2] - bb[0] + 64, 58
    ingedrukt = 68 <= f <= 73
    vul = (84, 120, 200, 255) if ingedrukt else (71, 114, 179, 255)
    sch = Image.new("RGBA", laag.size, (0, 0, 0, 0))
    ImageDraw.Draw(sch).rounded_rectangle((x, y + 6, x + bw, y + bh + 6), radius=10, fill=(0, 0, 0, 150))
    laag.alpha_composite(sch.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(laag)
    d.rounded_rectangle((x, y, x + bw, y + bh), radius=10, fill=vul, outline=(140, 170, 230, 255), width=2)
    d.text((x + 32, y + bh // 2), tekst, font=F_KNOP, fill=(255, 255, 255, 255), anchor="lm")
    if ingedrukt:   # korte gouden ring rond de knop bij de klik
        g = int(255 * (1 - (f - 68) / 6))
        d.rounded_rectangle((x - 6, y - 6, x + bw + 6, y + bh + 6), radius=14, outline=GOUD + (g,), width=3)
    # muis: komt van rechtsonder aanglijden, staat op de knop bij beeld 66
    t = glad_uit((f - 60) / 6.0)
    mx = int(x + bw * 0.72 + (1 - t) * 260)
    my = int(y + bh * 0.62 + (1 - t) * 150)
    s = 0.86 if ingedrukt else 1.0
    pijl = [(0, 0), (0, 34), (9, 26), (15, 40), (21, 37), (15, 24), (27, 24)]
    pijl = [(mx + px * s * 1.25, my + py * s * 1.25) for px, py in pijl]
    d.polygon(pijl, fill=(255, 255, 255, 255), outline=(20, 20, 24, 255), width=2)


def zinnen(img, f):
    for van, tot, regels, onder in ZINNEN:
        if not (van <= f < tot):
            continue
        a_in = glad_uit((f - van) / 9.0) if van > 0 else 1.0
        a_uit = min(1.0, (tot - f) / 7.0) if tot <= EIND else 1.0
        a = min(a_in, a_uit)
        dy = int((1 - a_in) * 34)
        laag = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        y = int(H * 0.36) + dy
        stukken = []
        for tekst, kleur in regels:
            stukken.append(((X0 - 4, y), tekst, F_GROOT, kleur))
            y += 128
        schaduw(laag, stukken, 14)
        y += 24
        if onder == "knop":
            knop(laag, X0, y, f)
        elif onder:
            schaduw(laag, [((X0, y), onder, F_SUB, ZACHT)], 8)
        img.alpha_composite(met_alfa(laag, a))


KNIE_SCHERM = {int(k): v for k, v in (meta.get("knie_scherm") or {}).items()}


def knie_label(img, f):
    """Plaatje bij de knie (positie per beeld uit film.json), zodra hij op zijn stop staat."""
    if not (232 <= f < 268) or f not in KNIE_SCHERM:
        return
    a = min(glad_uit((f - 232) / 8.0), (268 - f) / 6.0)
    px, py = KNIE_SCHERM[f]
    laag = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(laag)
    tekst = f"Knee 0–{STOP}°"
    bb = d.textbbox((0, 0), tekst, font=F_PIL)
    bw, bh = bb[2] - bb[0] + 40, 60
    bx, by = int(px - 150 - bw), int(py - bh / 2 - 40)
    sch = Image.new("RGBA", laag.size, (0, 0, 0, 0))
    ImageDraw.Draw(sch).rounded_rectangle((bx, by + 6, bx + bw, by + bh + 6), radius=bh // 2, fill=(0, 0, 0, 150))
    laag.alpha_composite(sch.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(laag)
    d.line((px, py, bx + bw, by + bh // 2), fill=GOUD + (255,), width=3)
    d.ellipse((px - 10, py - 10, px + 10, py + 10), fill=GOUD + (255,), outline=(20, 12, 24, 255), width=3)
    d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=bh // 2, fill=DONKER + (235,), outline=GOUD + (255,), width=2)
    d.text((bx + 20, by + bh // 2), tekst, font=F_PIL, fill=CREME, anchor="lm")
    img.alpha_composite(met_alfa(laag, a))


_kaart = None


def eindkaart(basis, rauw, f):
    """Laatste beeld wazig en donker (de render zonder tekst), in het midden merk, slagzin en twee feiten."""
    global _kaart
    if _kaart is None:
        b = rauw.filter(ImageFilter.GaussianBlur(16))
        b = Image.blend(b, Image.new("RGBA", (W, H), (10, 6, 14, 255)), 0.58)
        laag = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ic = icoon(150)
        laag.alpha_composite(ic, ((W - ic.width) // 2, 230))
        d = ImageDraw.Draw(laag)

        def midden(t, f_, y, k, blur):
            bb = d.textbbox((0, 0), t, font=f_)
            schaduw(laag, [(((W - (bb[2] - bb[0])) // 2 - bb[0], y), t, f_, k)], blur)
        midden("Click Joints Pro", F_EIND, 410, CREME, 14)
        midden("Rig in. Joints out.", F_SLAG, 580, GOUD, 10)
        pillen = ["Add-on for Blender 4.2 and newer", "Free version to try"]
        bbs = [d.textbbox((0, 0), p, font=F_PIL) for p in pillen]
        ws = [bb[2] - bb[0] + 56 for bb in bbs]
        x = (W - (sum(ws) + 24)) // 2
        for p, bb, w_ in zip(pillen, bbs, ws):
            d.rounded_rectangle((x, 720, x + w_, 784), radius=32, fill=DONKER + (235,), outline=GOUD + (255,), width=2)
            d.text((x + 28, 752), p, font=F_PIL, fill=CREME, anchor="lm")
            x += w_ + 24
        _kaart = (b, laag)
    a = glad_uit((f - (EIND + 1)) / 12.0)
    uit = Image.blend(basis, _kaart[0], a)
    uit.alpha_composite(met_alfa(_kaart[1], a))
    return uit


def main():
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", UIT + ".tmp.mp4"]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    laatste = laatste_rauw = None
    for f in range(TOTAAL):
        if f <= EIND:
            pad = os.path.join(FRAMES, f"f_{f:04d}.png")
            if not os.path.exists(pad):
                pad = pad[:-4] + ".jpg"
            img = Image.open(pad).convert("RGBA")
            if img.size != (W, H):
                img = img.resize((W, H), Image.LANCZOS)
            rauw = img.copy()
            links_donker(img)
            merk(img)
            zinnen(img, f)
            knie_label(img, f)
            if f == EIND:
                laatste, laatste_rauw = img.copy(), rauw
        else:
            img = eindkaart(laatste, laatste_rauw, f)
        p.stdin.write(img.convert("RGB").tobytes())
        if f in (0, 80, 150, 240, 300, 380):
            img.convert("RGB").save(UIT.replace(".mp4", f"-beeld{f:03d}.jpg"), quality=92)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit("ffmpeg mislukt")
    os.replace(UIT + ".tmp.mp4", UIT)
    print("klaar", UIT, N, "gewrichten, knie", STOP)


main()
