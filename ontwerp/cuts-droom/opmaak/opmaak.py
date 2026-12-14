"""Click Cuts droombeelden (14 dec 2026): tekst op de renders, per winkel het juiste formaat. Geen Blender nodig.

python3 ontwerp/cuts-droom/opmaak/opmaak.py <rendermap> <uitmap> <fontmap> <icoon.png>
<rendermap>: de bestanden uit release cuts-droom-r<ronde> (held_held.png, held_held.json, ...).
<fontmap>: Bricolage.ttf (Bricolage Grotesque), Instrument.ttf (Instrument Sans), NotoSansJP.ttf; alle drie OFL.

Formule van Click Joints (marketing/wachtrij/2026-12-12-eerste-16x9-en-1920x1080.jpg): twee regels droom (wit en
goud), de naam in een pil, één korte regel eronder, label Render in de hoek. Alle getallen komen uit de json van de
add-on (stukken, pennen, maat), niet verzonnen. Teksten staan in TEKST hieronder.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RM, UM, FM, ICOON = sys.argv[1:5]
os.makedirs(UM, exist_ok=True)
WIT, GOUD, CREME, NACHT, ZACHT = (255, 255, 255), (255, 196, 64), (250, 244, 232), (22, 14, 30), (226, 218, 236)
RENDER_EN = "Render in Blender, not a photo of a print."
RENDER_JA = "Blenderのレンダリング画像です。プリント品の写真ではありません。"


def lees(naam):
    p = os.path.join(RM, naam)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def font(soort, maat, gewicht="Bold"):
    f = ImageFont.truetype(os.path.join(FM, {"kop": "Bricolage.ttf", "tekst": "Instrument.ttf",
                                              "ja": "NotoSansJP.ttf"}[soort]), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def past(soort, tekst, breed, maat, gewicht="Bold", minimum=20):
    while maat > minimum:
        f = font(soort, maat, gewicht)
        if f.getbbox(tekst)[2] <= breed:
            return f
        maat -= 2
    return font(soort, minimum, gewicht)


def schaduw(img, xy, tekst, f, kleur, rand=0, blur=12, anchor="la", dekking=200):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text(xy, tekst, font=f, fill=(0, 0, 0, dekking), anchor=anchor,
                              stroke_width=rand, stroke_fill=(0, 0, 0, dekking))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(img).text(xy, tekst, font=f, fill=kleur, anchor=anchor,
                             stroke_width=rand, stroke_fill=NACHT if rand else None)


def pil(img, xy, tekst, f, icoon=None, vul=CREME, inkt=NACHT, anchor="l"):
    d = ImageDraw.Draw(img)
    bb = d.textbbox((0, 0), tekst, font=f)
    h = bb[3] - bb[1]
    px, py = int(h * 0.75), int(h * 0.55)
    iw = int(h * 1.35) if icoon else 0
    w = bb[2] - bb[0] + 2 * px + (iw + int(h * 0.45) if icoon else 0)
    H = h + 2 * py
    x, y = xy
    if anchor == "m":
        x -= w // 2
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).rounded_rectangle((x, y + 6, x + w, y + H + 6), radius=H // 3, fill=(0, 0, 0, 150))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(10)))
    d.rounded_rectangle((x, y, x + w, y + H), radius=H // 3, fill=vul)
    tx = x + px
    if icoon:
        ic = Image.open(ICOON).convert("RGBA").resize((iw, iw), Image.LANCZOS)
        img.alpha_composite(ic, (tx, y + (H - iw) // 2))
        tx += iw + int(h * 0.45)
    d.text((tx, y + py - bb[1]), tekst, font=f, fill=inkt)
    return x, y, x + w, y + H


def label(img, tekst, f, marge, plek="lo"):
    d = ImageDraw.Draw(img)
    bb = d.textbbox((0, 0), tekst, font=f)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    px, py = int(h * 0.6), int(h * 0.45)
    x = marge if plek[0] == "l" else img.width - marge - w - 2 * px
    y = img.height - marge - h - 2 * py
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).rounded_rectangle((x, y, x + w + 2 * px, y + h + 2 * py), radius=(h + 2 * py) // 3,
                                           fill=(14, 9, 20, 200))
    img.alpha_composite(laag)
    d.text((x + px, y + py - bb[1]), tekst, font=f, fill=ZACHT)


def onderschrift(img, xy, regels, f1, f2, anchor="ma"):
    x, y = xy
    schaduw(img, (x, y), regels[0], f1, WIT, blur=6, anchor=anchor, dekking=230)
    if len(regels) > 1:
        schaduw(img, (x, y + int(f1.size * 1.25)), regels[1], f2, GOUD, blur=6, anchor=anchor, dekking=230)


def opslaan(img, naam, maat=None):
    im = img.convert("RGB")
    if maat:
        im = im.resize(maat, Image.LANCZOS)
    p = os.path.join(UM, naam)
    im.save(p, quality=92, optimize=True)
    print("beeld", p, im.size)


# ------------------------------------------------------------------ teksten (Engels, en Japans voor BOOTH)
TEKST = {
    "en": {"kop": ["Life-size shield.", "Home printer."], "naam": "Click Cuts",
           "sub": "Pick your printer. Click once. Every part fits.", "render": RENDER_EN},
    "ja": {"kop": ["実物大の盾も、", "家庭用プリンターで。"], "naam": "Click Cuts",
           "sub": "ワンクリックで、ベッドに収まるパーツに分割。", "render": RENDER_JA},
}


def bijschriften(meta, taal):
    hoog = round(meta["hoogte_mm"])
    bed = round(meta["bed_mm"])
    printer = {"A1MINI": "Bambu Lab A1 mini", "A1": "Bambu Lab A1"}.get(meta["printer"], meta["printer"])
    n, p = meta["stukken"], meta["pennen"]
    if taal == "ja":
        return ([f"高さ{hoog / 1000:.2f} m", f"金の枠: {printer} ({bed} mm)"], [f"{n}パーツ、ピン{p}本", "すべてベッドに収まる"])
    return ([f"{hoog / 1000:.2f} m tall", f"gold box: {printer}, {bed} mm"], [f"{n} parts, {p} pins", "every part fits the bed"])


def held(render, meta, uit, maat=None, crop=None, taal="en", vorm="breed", bijschrift=True):
    """Hoofdbeeld. vorm breed: tekst links, tafereel rechts. vorm boven: tekst boven, tafereel onder."""
    img = Image.open(os.path.join(RM, render)).convert("RGBA")
    W0, H0 = img.size
    vak = {k: list(meta[k]) for k in ("vak_voor", "vak_na", "vak_bed")}
    if crop:
        x0, y0, x1, y1 = crop
        img = img.crop(crop)
        for k, v in vak.items():
            vak[k] = [(v[0] * W0 - x0) / (x1 - x0), (v[1] * W0 - x0) / (x1 - x0),
                      (v[2] * H0 - y0) / (y1 - y0), (v[3] * H0 - y0) / (y1 - y0)]
    W, H = img.size
    t = TEKST[taal]
    kop_soort = "ja" if taal == "ja" else "kop"
    tekst_soort = "ja" if taal == "ja" else "tekst"
    if vorm == "breed":
        x, kol = int(0.05 * W), 0.355 * W
        f1 = past(kop_soort, max(t["kop"], key=len), kol, int(0.095 * H), "ExtraBold")
        regel = int(f1.size * (1.3 if taal == "ja" else 1.12))
        fn = font(tekst_soort, int(f1.size * 0.5), "Bold")
        fs = past(tekst_soort, t["sub"], kol, int(f1.size * 0.36), "SemiBold")
        blok = 2 * regel + int(f1.size * 0.5) + int(fn.size * 2.1) + int(fs.size * 1.6)
        y = int(0.47 * H - blok / 2)
        schaduw(img, (x, y), t["kop"][0], f1, WIT, rand=0, blur=14)
        schaduw(img, (x, y + regel), t["kop"][1], f1, GOUD, rand=0, blur=14)
        y += 2 * regel + int(f1.size * 0.45)
        _, _, _, yb = pil(img, (x, y), t["naam"], fn, icoon=True)
        schaduw(img, (x, yb + int(fs.size * 0.9)), t["sub"], fs, ZACHT, blur=8)
    else:
        mx = W // 2
        kol = 0.9 * W
        f1 = past(kop_soort, max(t["kop"], key=len), kol, int(0.085 * H), "ExtraBold")
        regel = int(f1.size * (1.3 if taal == "ja" else 1.12))
        fn = font(tekst_soort, int(f1.size * 0.5), "Bold")
        y = int(0.045 * H)
        schaduw(img, (mx, y), t["kop"][0], f1, WIT, blur=14, anchor="ma")
        schaduw(img, (mx, y + regel), t["kop"][1], f1, GOUD, blur=14, anchor="ma")
        y += 2 * regel + int(f1.size * (0.45 if taal == "ja" else 0.3))
        pil_onder = pil(img, (mx, y), t["naam"], fn, icoon=True, anchor="m")[3]
    # pijl van het hele model naar de delen, met "1 click" (zoals Split 3D Print en ons paard)
    xa, xb_ = max(vak["vak_bed"][1], vak["vak_voor"][1]) * W, vak["vak_na"][0] * W
    d = ImageDraw.Draw(img)
    dik = max(3, int(0.006 * H))
    k = max(10, int(0.022 * H))
    woord = "1 click" if taal != "ja" else "ワンクリック"
    if vorm == "breed" and xb_ - xa > 0.05 * W:
        # pijl in de opening tussen de schilden; de tekst zo klein dat hij in die opening past (raakt geen schild)
        ya = 0.42 * H
        x1, x2 = int(xa + 0.18 * (xb_ - xa)), int(xb_ - 0.28 * (xb_ - xa))
        d.line((x1, ya, x2, ya), fill=GOUD, width=dik)
        d.polygon([(x2 + k, ya), (x2 - k // 2, ya - k), (x2 - k // 2, ya + k)], fill=GOUD)
        ruimte = 0.86 * (xb_ - xa)
        fk = font(tekst_soort, max(14, int(0.03 * H)), "Bold")
        while fk.size > 12 and fk.getlength(woord) > ruimte:
            fk = font(tekst_soort, fk.size - 1, "Bold")
        schaduw(img, (int((xa + xb_) / 2), int(ya - 0.018 * H)), woord, fk, GOUD, anchor="md", blur=6)
    elif vorm != "breed":
        # vierkant: de schilden staan te dicht op elkaar, dus de pijl gaat boven de schilden langs,
        # van het midden van het hele schild naar het midden van de delen
        top = min(vak["vak_voor"][2], vak["vak_na"][2]) * H
        # pijl in de strook tussen merkplaatje en schilden, met lucht boven en onder
        boven, onder = pil_onder + 0.018 * H, top - 0.012 * H
        k = int(max(6, min(k, (onder - boven) / 2)))
        dik = max(3, min(dik, int(k * 0.6)))
        ya = (boven + onder) / 2
        x1 = int((vak["vak_voor"][0] + vak["vak_voor"][1]) / 2 * W)
        x2 = int((vak["vak_na"][0] + vak["vak_na"][1]) / 2 * W)
        d.line((x1, ya, x2 - k // 2, ya), fill=GOUD, width=dik)
        d.line((x1, ya - k * 0.6, x1, ya + k * 0.6), fill=GOUD, width=dik)
        d.polygon([(x2 + k // 2, ya), (x2 - k, ya - k), (x2 - k, ya + k)], fill=GOUD)
        fk = font(tekst_soort, max(14, int(0.032 * H)), "Bold")
        if ya - 0.015 * H - fk.size > pil_onder + 0.01 * H:
            schaduw(img, ((x1 + x2) // 2, int(ya - 0.015 * H)), woord, fk, GOUD, anchor="md", blur=6)
        elif x1 - fk.getlength(woord) > 0.04 * W:  # geen plek onder het merkplaatje: tekst links van de pijl
            schaduw(img, (int(x1 - 0.015 * W), int(ya)), woord, fk, GOUD, anchor="rm", blur=6)
        else:
            schaduw(img, (int(x2 + k + 0.015 * W), int(ya)), woord, fk, GOUD, anchor="lm", blur=6)
    if not bijschrift:
        label(img, t["render"], font(tekst_soort, max(11, int(0.026 * H)), "SemiBold" if taal != "ja" else "Medium"),
              int(0.02 * H), plek="ro")
        opslaan(img, uit, maat)
        return
    # bijschriften onder het hele model en onder de delen
    bv, bn = bijschriften(meta, taal)
    fb1 = font(tekst_soort, max(14, int(0.022 * H)), "Bold")
    fb2 = font(tekst_soort, max(12, int(0.019 * H)), "Medium" if taal != "ja" else "Regular")
    yv = int(max(vak["vak_voor"][3], vak["vak_bed"][3]) * H + 0.012 * H)
    yn = int(vak["vak_na"][3] * H + 0.012 * H)
    y_onder = min(max(yv, yn), int(H - 0.075 * H - 2.5 * fb1.size))
    if vorm == "boven":  # vierkant: te smal voor twee bijschriften naast elkaar, dus één blok in het midden
        sep = "、" if taal == "ja" else " · "
        onderschrift(img, (W // 2, y_onder), [bv[0] + sep + bn[0], bv[1]], fb1, fb2)
    else:
        onderschrift(img, (int((vak["vak_bed"][0] + vak["vak_bed"][1]) / 2 * W), y_onder), bv, fb1, fb2)
        onderschrift(img, (int((vak["vak_na"][0] + vak["vak_na"][1]) / 2 * W), y_onder), bn, fb1, fb2)
    label(img, t["render"], font(tekst_soort, max(12, int(0.019 * H)), "SemiBold" if taal != "ja" else "Medium"),
          int(0.025 * H), plek="lo")
    opslaan(img, uit, maat)


def alle_held():
    m = lees("held_held.json")
    if not m:
        return
    held("held_held.png", m, "held-1920x1080.jpg", maat=(1920, 1080))
    mb = lees("held_held-breed.json")
    if mb:
        held("held_held-breed.png", mb, "held-2400x1200.jpg", maat=(2400, 1200))
    else:
        held("held_held.png", m, "held-2400x1200.jpg", crop=(0, 75, 2400, 1275))
    held("held_held.png", m, "held-ja-1920x1080.jpg", maat=(1920, 1080), taal="ja")
    mv = lees("held_held-vierkant.json")
    if mv:
        held("held_held-vierkant.png", mv, "held-vierkant-1200x1200.jpg", maat=(1200, 1200), vorm="boven")
        held("held_held-vierkant.png", mv, "held-vierkant-ja-1200x1200.jpg", maat=(1200, 1200), taal="ja", vorm="boven")
        held("held_held-vierkant.png", mv, "held-vierkant-600x600.jpg", maat=(600, 600), vorm="boven")
    mi = lees("held_held-itch.json")
    if mi:
        held("held_held-itch.png", mi, "held-itch-630x500.jpg", maat=(630, 500), vorm="boven", bijschrift=False)


def achtergrond(W, H):
    """Verloop zoals de studio in de renders (wand 2A1B36, wereld 1D1426), met een zachte gloed rechts."""
    img = Image.new("RGBA", (W, H), (29, 20, 38, 255))
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((int(0.45 * W), int(-0.3 * H), int(1.25 * W), int(1.1 * H)), fill=(92, 58, 130, 120))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(int(0.12 * W))))
    return img


def kaart(img, beeld, box, rand=GOUD, radius=None, bron=None):
    """Beeld in een kaart met afgeronde hoeken; bron = (x0, y0, x1, y1) uitsnede uit het beeld."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    b = Image.open(beeld).convert("RGBA") if isinstance(beeld, str) else beeld
    if bron:
        b = b.crop(bron)
    s = max(w / b.width, h / b.height)
    b = b.resize((max(w, int(b.width * s + 0.5)), max(h, int(b.height * s + 0.5))), Image.LANCZOS)
    b = b.crop(((b.width - w) // 2, (b.height - h) // 2, (b.width - w) // 2 + w, (b.height - h) // 2 + h))
    r = radius or int(0.03 * min(img.size))
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).rounded_rectangle((x0, y0 + 12, x1, y1 + 12), radius=r, fill=(0, 0, 0, 170))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(22)))
    masker = Image.new("L", (w, h), 0)
    ImageDraw.Draw(masker).rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=255)
    img.paste(b, (x0, y0), masker)
    if rand:
        ImageDraw.Draw(img).rounded_rectangle(box, radius=r, outline=rand + (255,), width=max(2, int(0.0025 * img.width)))


def tekstblok(img, kop, sub, x, kol, yc, feit=None, naam=True):
    W, H = img.size
    f1 = past("kop", max(kop, key=len), kol, int(0.085 * H), "ExtraBold")
    regel = int(f1.size * 1.12)
    fn = font("tekst", int(f1.size * 0.42), "Bold")
    fs = font("tekst", max(16, int(0.028 * H)), "Medium")
    # sub afbreken op de kolom
    regels, nu = [], ""
    for w_ in sub.split():
        probeer = (nu + " " + w_).strip()
        if fs.getbbox(probeer)[2] > kol and nu:
            regels.append(nu)
            nu = w_
        else:
            nu = probeer
    regels.append(nu)
    ff = font("tekst", max(14, int(0.026 * H)), "Bold") if feit else None
    blok = (int(fn.size * 2.3) if naam else 0) + 2 * regel + int(f1.size * 0.35) + len(regels) * int(fs.size * 1.38) \
        + (int(ff.size * 2.2) if feit else 0)
    y = int(yc - blok / 2)
    if naam:
        _, _, _, yb = pil(img, (x, y), "Click Cuts", fn, icoon=True)
        y = yb + int(fn.size * 0.9)
    schaduw(img, (x, y), kop[0], f1, WIT, blur=14)
    schaduw(img, (x, y + regel), kop[1], f1, GOUD, blur=14)
    y += 2 * regel + int(f1.size * 0.35)
    for r_ in regels:
        schaduw(img, (x, y), r_, fs, ZACHT, blur=6)
        y += int(fs.size * 1.38)
    if feit:
        y += int(ff.size * 0.6)
        schaduw(img, (x, y), feit, ff, GOUD, blur=6)


def galerij(naam, maken):
    """maken(W, H) geeft een RGBA-beeld; schrijft naam-1920x1080.jpg en naam-2400x1200.jpg."""
    opslaan(maken(1920, 1080), f"{naam}-1920x1080.jpg")
    opslaan(maken(2400, 1200), f"{naam}-2400x1200.jpg")


# ------------------------------------------------------------------ galerij
def g_paneel(W, H):
    m = lees("paneel_paneel.json")
    img = achtergrond(W, H)
    scherm = Image.open(os.path.join(RM, "paneel_paneel-scherm.png")).convert("RGBA")
    sw, sh = scherm.size
    ux, uy, uw, uh = m["zijbalk_px"]  # Blender: y van onder
    # kaart rechts: het venster, iets bijgesneden; daarbij het paneel vergroot, pixel voor pixel uit dezelfde opname
    x0, y0, x1, y1 = int(0.38 * W), int(0.09 * H), int(0.80 * W), int(0.91 * H)
    kaart(img, scherm, (x0, y0, x1, y1), rand=None,
          bron=(int(0.16 * sw), int(0.075 * sh), int(0.84 * sw), int(0.96 * sh)))
    x1 = int(0.965 * W)
    pb = (ux, sh - (uy + uh), ux + uw, sh - uy)
    p_ = scherm.crop(pb)
    # alleen het bovenste deel van de zijbalk (het paneel), tot de laatste regel met inhoud
    grijs = p_.convert("L")
    onder = p_.height
    for yy in range(p_.height - 1, 0, -2):
        rij = grijs.crop((0, yy, p_.width, yy + 1)).getextrema()
        if rij[1] - rij[0] > 40:
            onder = min(p_.height, yy + int(0.03 * p_.height))
            break
    p_ = p_.crop((0, 0, p_.width, onder))
    s = min(0.30 * W / p_.width, 0.80 * H / p_.height)
    pw, ph = int(p_.width * s), int(p_.height * s)
    px0, py0 = int(x1 - pw), int((H - ph) / 2)
    kaart(img, p_.resize((pw, ph), Image.LANCZOS), (px0, py0, px0 + pw, py0 + ph), rand=GOUD,
          radius=int(0.012 * W))
    uitslag = " ".join(m.get("uitslag", [])[:1]) if m.get("uitslag") else ""
    tekstblok(img, ["One click", "in Blender."],
              "Press N, open the Click Cuts tab, pick your printer and press Split to fit.", int(0.05 * W),
              0.32 * W, H * 0.5)
    label(img, "Screenshot of Blender with Click Cuts.", font("tekst", int(0.019 * H), "SemiBold"),
          int(0.025 * H))
    return img


def g_blokje(W, H):
    u = lees("blokje_uitslag.json")
    img = achtergrond(W, H)
    x0, y0, x1, y1 = int(0.43 * W), int(0.08 * H), int(0.965 * W), int(0.92 * H)
    kaart(img, os.path.join(RM, "blokje_b_closeup.png"), (x0, y0, x1, y1), rand=GOUD)
    tekstblok(img, ["Thin shell?", "Still pins."],
              f"Where a {u['helm']['wand_doel_mm']:.0f} mm wall is too thin for a pin hole, Click Cuts adds a "
              "small boss inside the wall, with the hole in it. The outside stays as it is.",
              int(0.05 * W), 0.34 * W, H * 0.5,
              feit=f"This helmet: {u['pennen']} pins, {u['pennen_in_blokjes']} in inner bosses")
    label(img, RENDER_EN, font("tekst", int(0.019 * H), "SemiBold"), int(0.025 * H))
    return img


def g_bed(W, H):
    m = lees("bed_bed.json")
    img = achtergrond(W, H)
    b = Image.open(os.path.join(RM, "bed_bed.png")).convert("RGBA")
    # uitsnede rond de bedden zelf (vak_bedden uit de render), met wat lucht; kaart met dezelfde verhouding
    vx0, vx1, vy0, vy1 = m.get("vak_bedden", [0.36, 0.99, 0.02, 0.98])
    lx, ly = 0.04 * b.width, 0.06 * b.height
    bron = (max(0, int(vx0 * b.width - lx)), max(0, int(vy0 * b.height - ly)),
            min(b.width, int(vx1 * b.width + lx)), min(b.height, int(vy1 * b.height + ly)))
    asp = (bron[2] - bron[0]) / (bron[3] - bron[1])
    vw, vh = 0.565 * W, 0.84 * H
    w, h = (vw, vw / asp) if vw / asp <= vh else (vh * asp, vh)
    cx, cy = 0.6825 * W, 0.5 * H
    x0, y0, x1, y1 = int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2)
    kaart(img, b, (x0, y0, x1, y1), rand=GOUD, bron=bron)
    bed = round(m.get("bed_mm", 180))
    tekstblok(img, ["Every part", "fits your bed."],
              f"Export lays every part flat on {bed} mm beds and writes one 3MF, ready for your slicer.",
              int(0.05 * W), 0.32 * W, H * 0.5,
              feit=f"This shield: {m.get('stukken')} parts on {m.get('bedden')} beds")
    label(img, RENDER_EN, font("tekst", int(0.019 * H), "SemiBold"), int(0.025 * H))
    return img


def g_delen(W, H):
    u = lees("blokje_uitslag.json")
    img = achtergrond(W, H)
    x0, y0, x1, y1 = int(0.40 * W), int(0.08 * H), int(0.965 * W), int(0.92 * H)
    kaart(img, os.path.join(RM, "blokje_a_exploded.png"), (x0, y0, x1, y1), rand=GOUD)
    tekstblok(img, [f"{u['stukken']} parts.", "One helmet."],
              "Split to fit plans every cut and checks each part: it fits the bed and it is watertight.",
              int(0.05 * W), 0.32 * W, H * 0.5,
              feit="All parts green" if all(v == "groen" for v in u["status_per_stuk"].values()) else None)
    label(img, RENDER_EN, font("tekst", int(0.019 * H), "SemiBold"), int(0.025 * H))
    return img


def g_vlak(W, H):
    m = lees("vlak_vlak.json") or {}
    img = achtergrond(W, H)
    x0, y0, x1, y1 = int(0.42 * W), int(0.08 * H), int(0.965 * W), int(0.92 * H)
    kaart(img, os.path.join(RM, "vlak_vlak.png"), (x0, y0, x1, y1), rand=GOUD)
    nr = str(m.get("label", ""))
    voorbeeld = f", like {nr} where part {nr.split('-')[0]} meets part {nr.split('-')[1]}" if "-" in str(nr) else ""
    tekstblok(img, ["Numbered for", "assembly."],
              f"Each cut face gets pin holes where a pin fits, and an engraved part number{voorbeeld}.",
              int(0.05 * W), 0.33 * W, H * 0.5,
              feit=(f"{m['pen_d_mm']:g} mm pins, {m['speling_mm']:.2f} mm clearance" if m.get("pen_d_mm") else None))
    label(img, RENDER_EN, font("tekst", int(0.019 * H), "SemiBold"), int(0.025 * H))
    return img


def alle_galerij():
    for naam, f, nodig in (("g2-paneel", g_paneel, "paneel_paneel.json"), ("g3-vlak", g_vlak, "vlak_vlak.png"),
                           ("g4-bed", g_bed, "bed_bed.json")):
        if os.path.exists(os.path.join(RM, nodig)):
            galerij(naam, f)
        else:
            print("ontbreekt", nodig)


if __name__ == "__main__":
    alle_held()
    alle_galerij()
