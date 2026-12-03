"""Opmaak bewijsbeeld Click Joints Pro (#788): de twee renders van bewijs_render.py (doorzichtig) op een pruimkleurige
studio, met titel, één regel wat het doet en de getallen van de gradenboog. Alle getallen komen uit de json van de
render (wat de add-on meldde), niet verzonnen.

    python3 opmaak.py <b-heel.png> <b-heel.json> <b-uit.png> <b-uit.json> <fontmap> <icoon.svg> <uitmap> <naam>

Maakt <naam>-1920x1080.jpg en <naam>-1200x1200.jpg; met BW_21=1 alleen <naam>-2400x1200.jpg (Superhive, #806).
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HEEL, HJ, UITR, UJ, FONTS, ICOON, UIT, NAAM = sys.argv[1:9]
KNIE = sys.argv[9] if len(sys.argv) > 9 else None   # ronde 4: close-up van de knie (bewijs_render.py shot knie)
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT, PRUIM = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58)
hj, uj = json.load(open(HJ, encoding="utf-8")), json.load(open(UJ, encoding="utf-8"))
DELEN, GEW = hj["delen"], hj["aantal_gewrichten"]
R6 = os.environ.get("BW_R6") == "1"   # ronde 6: onderschrift alleen de knie (Daan #801 moet 3)
R3 = "enkel_nul" in hj.get("boog_beeld", {})   # ronde 3: vlakke gradenboog (Daan #794 moet 1 en 2)
KNIE_POSE = hj["pose"]["Left knee"][0]
KNIE_STOP = round(hj["pose"]["Left knee"][1]) if R3 else hj["boog"]["getal"]
ELLE_POSE, ELLE_STOP = hj["pose"]["Left elbow" if R3 else "Right elbow"]
assert abs(ELLE_POSE - ELLE_STOP) < 0.5, "elleboog staat niet op de eindstop"
assert uj["delen"] == DELEN


def font(naam, maat, gewicht="Regular"):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def titel(maat):
    return font("Bricolage.ttf", maat, "Bold")


def tekst(maat, g="Regular"):
    return font("Inter.ttf", maat, g)


def achtergrond(w, h):
    """Pruim met een warme gloed achter de figuren en een donkere vloer onderaan, zoals stijl B."""
    bg = Image.new("RGB", (w, h), (29, 20, 38))
    gl = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(gl)
    d.ellipse([int(w * 0.25), int(h * 0.05), int(w * 1.15), int(h * 1.25)], fill=255)
    gl = gl.filter(ImageFilter.GaussianBlur(w * 0.12))
    bg = Image.composite(Image.new("RGB", (w, h), (78, 50, 96)), bg, gl)
    vl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(vl).rectangle([0, int(h * 0.86), w, h], fill=150)
    vl = vl.filter(ImageFilter.GaussianBlur(h * 0.05))
    return Image.composite(Image.new("RGB", (w, h), (22, 15, 29)), bg, vl).convert("RGBA")


def figuur(pad, hoogte, maxb=None):
    """Render op maat: hoogte van het hele renderbeeld, maar het zichtbare figuur nooit breder dan maxb."""
    im = Image.open(pad).convert("RGBA")
    box = im.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox()
    k = hoogte / im.height
    if maxb and (box[2] - box[0]) * k > maxb:
        k = maxb / (box[2] - box[0])
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS), k, box


def plak(bg, fig, cx, onder, box, k, schaduw_b=0.7):
    """Figuur zo plakken dat het midden van zijn zichtbare deel op cx valt en zijn voeten op onder, met een zachte
    schaduw op de vloer eronder (alleen sfeer; de render heeft geen wand of vloer)."""
    x = round(cx - (box[0] + box[2]) / 2 * k)
    y = round(onder - box[3] * k)
    bw = (box[2] - box[0]) * k * schaduw_b
    # schaduw onder de voeten: midden van wat in de onderste 6% van het figuur zit
    a = fig.getchannel("A")
    ond = a.crop((0, round(box[3] * k - (box[3] - box[1]) * k * 0.06), fig.width, round(box[3] * k))).getbbox()
    if ond:
        cx = x + (ond[0] + ond[2]) / 2
        bw = max(bw * 0.6, (ond[2] - ond[0]) * 1.6)
    sch = Image.new("L", bg.size, 0)
    ImageDraw.Draw(sch).ellipse([cx - bw / 2, onder - bw * 0.07, cx + bw / 2, onder + bw * 0.07], fill=170)
    sch = sch.filter(ImageFilter.GaussianBlur(bw * 0.06))
    bg.alpha_composite(Image.composite(Image.new("RGBA", bg.size, (8, 4, 12, 255)), Image.new("RGBA", bg.size, (0, 0, 0, 0)), sch))
    bg.alpha_composite(fig, (x, y))
    return x, y


def tekst_rond(d, xy, s, f, fill, anker="mm", schaduw=True):
    if schaduw:
        d.text((xy[0] + 2, xy[1] + 3), s, font=f, fill=(10, 6, 14, 200), anchor=anker)
    d.text(xy, s, font=f, fill=fill, anchor=anker)


def pil(d, x, y, s, f, kleur=GOUD, tekstkleur=PRUIM):
    bx = d.textbbox((0, 0), s, font=f)
    w, h = bx[2] - bx[0], bx[3] - bx[1]
    px, py = int(f.size * 0.55), int(f.size * 0.38)
    d.rounded_rectangle([x, y, x + w + 2 * px, y + h + 2 * py], radius=(h + 2 * py) // 2, fill=kleur)
    d.text((x + px - bx[0], y + py - bx[1]), s, font=f, fill=tekstkleur)
    return x + w + 2 * px


def icoon(maat):
    uit = os.path.join(UIT, f"_icoon{maat}.png")
    subprocess.run(["rsvg-convert", "-w", str(maat), "-h", str(maat), ICOON, "-o", uit], check=True)
    return Image.open(uit).convert("RGBA")


def boog_labels(d, x, y, W, H, schaal):
    """Getallen van de gradenboog op de plek die de render in de json zette (fractie van de render)."""
    bb = hj["boog_beeld"]

    def p(n):
        return x + bb[n][0] * W, y + bb[n][1] * H
    f = tekst(round(26 * schaal), "SemiBold")
    tekst_rond(d, p("label_0"), "0°", f, CREME)
    cx, cy = p("label")
    tekst_rond(d, (cx, cy + 4 * schaal), f"{KNIE_STOP}° stop", f, CREME)
    ex, ey = p("pose_eind")
    c0x, c0y = p("centrum")
    # de pose (95°) staat in het onderschrift; vlak naast "120° stop" werd het een kluwen


def plek(fig, cx, onder, box, k):
    """Zelfde linkerbovenhoek als plak()."""
    return round(cx - (box[0] + box[2]) / 2 * k), round(onder - box[3] * k)


def vlakke_boog(bg, x, y, W, H, straal, schaal):
    """Ronde 3: de gradenboog als vlakke laag achter het figuur. Middelpunt op het kniescharnier van de add-on, 0° op
    de lijn waar het onderbeen gestrekt (0°, de rust van de add-on) zou staan, dus in het verlengde van het dijbeen;
    streepjes per 10°, grens bij de stop van de add-on, de pose-lijn op de echte poshoek. Getekend op 3x en verkleind."""
    import math
    bb = hj["boog_beeld"]

    def p(n):
        return x + bb[n][0] * W, y + bb[n][1] * H
    kx, ky = p("knie")
    nx, ny = p("enkel_nul")
    ex, ey = p("enkel")
    a0 = math.atan2(ny - ky, nx - kx)
    ap = math.atan2(ey - ky, ex - kx)
    d = (ap - a0 + math.pi) % (2 * math.pi) - math.pi
    zin = 1 if d > 0 else -1
    hj["_boog_beeldhoek"] = round(abs(math.degrees(d)), 1)

    def rich(g, r):
        a = a0 + zin * math.radians(g)
        return kx + math.cos(a) * r, ky + math.sin(a) * r
    S = 3
    laag = Image.new("RGBA", (bg.width * S, bg.height * S), (0, 0, 0, 0))
    dl = ImageDraw.Draw(laag)

    def s3(q):
        return q[0] * S, q[1] * S
    r = straal
    # gevuld vlak van 0° tot de pose
    vlak = [s3((kx, ky))] + [s3(rich(g, r)) for g in [i * 0.5 for i in range(int(KNIE_POSE * 2) + 1)]]
    dl.polygon(vlak, fill=(255, 205, 96, 105))
    # boog van 0° tot de stop
    lijn = [s3(rich(g, r)) for g in [i * 0.5 for i in range(int(KNIE_STOP * 2) + 1)]]
    dl.line(lijn, fill=CREME + (255,), width=round(4 * S * schaal), joint="curve")
    for g in range(0, KNIE_STOP + 1, 10):
        lang = 22 if g % 30 == 0 else 13
        dl.line([s3(rich(g, r)), s3(rich(g, r + lang * schaal))], fill=CREME + (255,), width=round(3 * S * schaal))
    # 0°-lijn en stoplijn (dun), pose-lijn (dik goud)
    dl.line([s3((kx, ky)), s3(rich(0, r + 30 * schaal))], fill=CREME + (200,), width=round(3 * S * schaal))
    dl.line([s3((kx, ky)), s3(rich(KNIE_STOP, r + 30 * schaal))], fill=CREME + (200,), width=round(3 * S * schaal))
    dl.line([s3((kx, ky)), s3(rich(KNIE_POSE, r + 34 * schaal))], fill=GOUD + (255,), width=round(7 * S * schaal))
    rr = 7 * S * schaal
    dl.ellipse([kx * S - rr, ky * S - rr, kx * S + rr, ky * S + rr], fill=GOUD + (255,))
    bg.alpha_composite(laag.resize(bg.size, Image.LANCZOS))
    return rich, r


def boog_lijnen(bg, x, y, W, H, schaal):
    """Ronde 5: de boog die de render in het buigvlak van de knie maakte en met de camera in beeld zette, vlak getekend
    achter het figuur. Geeft een functie terug die de plekken voor de getallen levert."""
    bl = hj["boog_lijnen"]
    S = 3

    def p(f):
        return ((x + f[0] * W) * S, (y + f[1] * H) * S)
    laag = Image.new("RGBA", (bg.width * S, bg.height * S), (0, 0, 0, 0))
    dl = ImageDraw.Draw(laag)
    dl.polygon([p(f) for f in bl["vlak"]], fill=(255, 205, 96, 105))
    dl.line([p(f) for f in bl["boog"]], fill=CREME + (255,), width=round(4 * S * schaal), joint="curve")
    for _g, a, b in bl["streepjes"]:
        dl.line([p(a), p(b)], fill=CREME + (255,), width=round(3 * S * schaal))
    for k in ("nul", "stop"):
        dl.line([p(f) for f in bl[k]], fill=CREME + (200,), width=round(3 * S * schaal))
    dl.line([p(f) for f in bl["pose"]], fill=GOUD + (255,), width=round(7 * S * schaal))
    kx, ky = p(bl["nul"][0])
    rr = 7 * S * schaal
    dl.ellipse([kx - rr, ky - rr, kx + rr, ky + rr], fill=GOUD + (255,))
    bg.alpha_composite(laag.resize(bg.size, Image.LANCZOS))
    return lambda k: (x + bl[k][0] * W, y + bl[k][1] * H)


def boog_getallen_r5(d, pl, schaal):
    tekst_rond(d, pl("lbl_pose"), f"{KNIE_POSE:.0f}°", tekst(round(44 * schaal), "Bold"), GOUD)
    tekst_rond(d, pl("lbl_0"), "0°", tekst(round(24 * schaal), "SemiBold"), CREME)
    tekst_rond(d, pl("lbl_stop"), f"stop {KNIE_STOP}°", tekst(round(24 * schaal), "SemiBold"), CREME)


def boog_getallen(d, rich, r, schaal):
    """Eén getal groot bij de pose-lijn, klein de 0 en de stop aan de uiteinden van de boog."""
    tekst_rond(d, rich(KNIE_POSE * 0.5, r * 0.62), f"{KNIE_POSE:.0f}°", tekst(round(44 * schaal), "Bold"), GOUD)
    tekst_rond(d, rich(-9, r + 26 * schaal), "0°", tekst(round(24 * schaal), "SemiBold"), CREME)
    tekst_rond(d, rich(KNIE_STOP + 14, r + 40 * schaal), f"stop {KNIE_STOP}°", tekst(round(24 * schaal), "SemiBold"), CREME)


def knie_inzet(bg, cx, cy, r, schaal, label_onder):
    """Ronde 4: rond venster met de knie zoals de add-on hem snijdt (iets uit elkaar), gouden rand, kort label."""
    im = Image.open(KNIE).convert("RGBA")
    # alleen het midden: de twee helften van het scharnier groot in het venster
    w0 = im.width
    b = round(w0 * 0.27)
    im = im.crop((b, b + round(w0 * 0.02), w0 - b, w0 - b + round(w0 * 0.02)))
    S = 3
    D = 2 * r * S
    schijf = Image.new("RGBA", im.size, (40, 27, 52, 255))
    schijf.alpha_composite(im)
    schijf = schijf.resize((D, D), Image.LANCZOS)
    masker = Image.new("L", (D, D), 0)
    ImageDraw.Draw(masker).ellipse([0, 0, D - 1, D - 1], fill=255)
    rond = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    rond.paste(schijf, (0, 0), masker)
    rand = ImageDraw.Draw(rond)
    rand.ellipse([0, 0, D - 1, D - 1], outline=GOUD + (255,), width=round(4 * S * schaal))
    rond = rond.resize((2 * r, 2 * r), Image.LANCZOS)
    bg.alpha_composite(rond, (round(cx - r), round(cy - r)))
    d = ImageDraw.Draw(bg)
    if label_onder:
        tekst_rond(d, (cx, cy + r + 26 * schaal), "KNEE HINGE", tekst(round(24 * schaal), "Bold"), GOUD, schaduw=False)
        tekst_rond(d, (cx, cy + r + 58 * schaal), "as the add-on cuts it", tekst(round(21 * schaal)), ZACHT, schaduw=False)
    else:
        x = cx + r + 26 * schaal
        tekst_rond(d, (x, cy - 18 * schaal), "KNEE HINGE", tekst(round(24 * schaal), "Bold"), GOUD, "lm", False)
        tekst_rond(d, (x, cy + 16 * schaal), "as the add-on cuts it,", tekst(round(21 * schaal)), ZACHT, "lm", False)
        tekst_rond(d, (x, cy + 44 * schaal), "pulled apart", tekst(round(21 * schaal)), ZACHT, "lm", False)


def onderschrift(d, cx, y, kop, regel, schaal):
    tekst_rond(d, (cx, y), kop, tekst(round(25 * schaal), "Bold"), GOUD, schaduw=False)
    tekst_rond(d, (cx, y + 36 * schaal), regel, tekst(round(23 * schaal)), ZACHT, schaduw=False)


def maak_169():
    w, h = 1920, 1080
    bg = achtergrond(w, h)
    d = ImageDraw.Draw(bg)
    ic = icoon(64)
    bg.alpha_composite(ic, (90, 84))
    d.text((172, 116), "Click Joints Pro  ·  Add-on for Blender", font=tekst(28, "SemiBold"), fill=ZACHT, anchor="lm")
    d.text((86, 210), "One figure.", font=titel(86), fill=CREME)
    d.text((86, 308), f"{DELEN} printable parts.", font=titel(86), fill=GOUD)
    d.multiline_text((90, 460), f"Figure from rig cuts your rigged\ncharacter into {DELEN} parts with {GEW}\n"
                     "joints, each with a measured\nbend range.", font=tekst(32), fill=ZACHT, spacing=14)
    y = 680
    x = pil(d, 90, y, f"Elbow: stops at {ELLE_STOP:.0f}°", tekst(26, "SemiBold"))
    pil(d, 90, y + 66, f"Knee: bends 0° to {KNIE_STOP}°", tekst(26, "SemiBold"))
    d.text((90, 1000), "Rendered in Blender with the add-on's own joints.", font=tekst(22), fill=(150, 136, 168))
    # figuren
    fh, kh, bh = figuur(HEEL, 1010, 640)
    fu, ku, bu = figuur(UITR, 1010, 430)
    onder = 925
    rich = None
    if R3:
        px, py = plek(fh, 1120, onder, bh, kh)
        if "boog_lijnen" in hj:
            pl = boog_lijnen(bg, px, py, fh.width, fh.height, 1.0)
        else:
            rich, r = vlakke_boog(bg, px, py, fh.width, fh.height, 140, 1.0)
    hx, hy = plak(bg, fh, 1120, onder, bh, kh)
    plak(bg, fu, 1650, onder, bu, ku)
    d = ImageDraw.Draw(bg)
    if R3 and "boog_lijnen" in hj:
        boog_getallen_r5(d, pl, 1.0)
    elif R3:
        boog_getallen(d, rich, r, 1.0)
    else:
        boog_labels(d, hx, hy, fh.width, fh.height, 1.0)
    if KNIE:
        knie_inzet(bg, 178, 898, 88, 1.0, False)
        d = ImageDraw.Draw(bg)
    # r6 (Daan #801 moet 3): de elleboog leest niet als hoek, dus alleen de knie; de 140° staat al in de pil
    onderschrift(d, 1120, 975, "POSED", f"knee at {KNIE_POSE:.0f}°" if R6 else "elbow at its stop, knee at " + f"{KNIE_POSE:.0f}°", 1.0)
    onderschrift(d, 1650, 975, "TAKEN APART", f"{DELEN} parts, {GEW} joints", 1.0)
    return bg


def maak_vierkant():
    w = h = 1200
    bg = achtergrond(w, h)
    d = ImageDraw.Draw(bg)
    ic = icoon(52)
    bg.alpha_composite(ic, (64, 56))
    d.text((132, 82), "Click Joints Pro  ·  Add-on for Blender", font=tekst(24, "SemiBold"), fill=ZACHT, anchor="lm")
    d.text((60, 140), "One figure.", font=titel(84), fill=CREME)
    d.text((60, 234), f"{DELEN} printable parts.", font=titel(84), fill=GOUD)
    d.text((64, 352), f"Figure from rig: {GEW} joints, each with a measured bend range.", font=tekst(28), fill=ZACHT)
    fh, kh, bh = figuur(HEEL, 760, 520)
    fu, ku, bu = figuur(UITR, 760, 440)
    onder = 1090
    rich = None
    if R3:
        px, py = plek(fh, 330, onder - 22, bh, kh)
        if "boog_lijnen" in hj:
            pl = boog_lijnen(bg, px, py, fh.width, fh.height, 0.85)
        else:
            rich, r = vlakke_boog(bg, px, py, fh.width, fh.height, 110, 0.85)
    hx, hy = plak(bg, fh, 330, onder - 22 if R3 else onder, bh, kh)
    plak(bg, fu, 880, onder, bu, ku)
    d = ImageDraw.Draw(bg)
    if R3 and "boog_lijnen" in hj:
        boog_getallen_r5(d, pl, 0.85)
    elif R3:
        boog_getallen(d, rich, r, 0.85)
    else:
        boog_labels(d, hx, hy, fh.width, fh.height, 0.85)
    onderschrift(d, 330, 1118, "POSED", f"knee at {KNIE_POSE:.0f}°" if R6 else f"elbow at its {ELLE_STOP:.0f}° stop, knee at {KNIE_POSE:.0f}°" if R3
                 else f"elbow at its {ELLE_STOP:.0f}° stop", 0.95)
    if KNIE:
        knie_inzet(bg, 1020, 215, 100, 0.9, True)
        d = ImageDraw.Draw(bg)
    onderschrift(d, 880, 1118, "TAKEN APART", f"{DELEN} parts, {GEW} joints", 0.95)
    return bg


def maak_21():
    """#806: Superhive wil galerijbeelden in 2:1. Zelfde inhoud en tekst als maak_169, alles 1200/1080 groter; de extra
    breedte gaat in de ruimte tussen de tekstkolom en de figuren, zodat niets wordt bijgesneden of nieuw beweerd."""
    w, h = 2400, 1200
    s = h / 1080
    dx = 2400 - round(1920 * s)   # ruimte die overblijft; de figuren schuiven zoveel naar rechts

    def q(v):
        return round(v * s)
    bg = achtergrond(w, h)
    d = ImageDraw.Draw(bg)
    ic = icoon(q(64))
    bg.alpha_composite(ic, (q(90), q(84)))
    d.text((q(172), q(116)), "Click Joints Pro  ·  Add-on for Blender", font=tekst(q(28), "SemiBold"), fill=ZACHT, anchor="lm")
    d.text((q(86), q(210)), "One figure.", font=titel(q(86)), fill=CREME)
    d.text((q(86), q(308)), f"{DELEN} printable parts.", font=titel(q(86)), fill=GOUD)
    d.multiline_text((q(90), q(460)), f"Figure from rig cuts your rigged\ncharacter into {DELEN} parts with {GEW}\n"
                     "joints, each with a measured\nbend range.", font=tekst(q(32)), fill=ZACHT, spacing=q(14))
    y = q(680)
    pil(d, q(90), y, f"Elbow: stops at {ELLE_STOP:.0f}°", tekst(q(26), "SemiBold"))
    pil(d, q(90), y + q(66), f"Knee: bends 0° to {KNIE_STOP}°", tekst(q(26), "SemiBold"))
    d.text((q(90), q(1000)), "Rendered in Blender with the add-on's own joints.", font=tekst(q(22)), fill=(150, 136, 168))
    fh, kh, bh = figuur(HEEL, q(1010), q(640))
    fu, ku, bu = figuur(UITR, q(1010), q(430))
    onder = q(925)
    xh, xu = q(1120) + dx, q(1650) + dx
    px, py = plek(fh, xh, onder, bh, kh)
    pl = boog_lijnen(bg, px, py, fh.width, fh.height, s)
    plak(bg, fh, xh, onder, bh, kh)
    plak(bg, fu, xu, onder, bu, ku)
    d = ImageDraw.Draw(bg)
    boog_getallen_r5(d, pl, s)
    if KNIE:
        knie_inzet(bg, q(178), q(898), q(88), s, False)
        d = ImageDraw.Draw(bg)
    onderschrift(d, xh, q(975), "POSED", f"knee at {KNIE_POSE:.0f}°", s)
    onderschrift(d, xu, q(975), "TAKEN APART", f"{DELEN} parts, {GEW} joints", s)
    return bg


if os.environ.get("BW_21") == "1":   # alleen het 2:1-beeld (#806), de andere maten blijven zoals Daan ze keurde
    assert R6 and R3 and "boog_lijnen" in hj
    BEELDEN = ((maak_21(), "2400x1200"),)
else:
    BEELDEN = ((maak_169(), "1920x1080"), (maak_vierkant(), "1200x1200"))
for beeld, maat in BEELDEN:
    pad = os.path.join(UIT, f"{NAAM}-{maat}.jpg")
    beeld.convert("RGB").save(pad, quality=92)
    print(pad, "boog: hoek nul tot pose in het beeld", hj.get("_boog_beeldhoek"))
for f in os.listdir(UIT):
    if f.startswith("_icoon"):
        os.remove(os.path.join(UIT, f))
