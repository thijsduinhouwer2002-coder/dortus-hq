"""Bundelbeelden (omslag 1280x720, thumbnail 600x600) uit de bestaande echte winkelbeelden van de 3 producten.
Alleen Pillow, geen AI. Gebruik: python3 maak_beelden.py"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
UIT = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(R, *a)
KOP = P("commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf")
TXT = P("commercie/filmpjes/regisseur-31/fonts/Montserrat.ttf")
def f(p, s, w=None):
    ft = ImageFont.truetype(p, s)
    if w:
        try: ft.set_variation_by_axes([w])
        except Exception: pass
    return ft
BG = (14, 12, 20); KAART = (28, 24, 38); GOUD = (255, 205, 80); WIT = (255, 248, 232); GRIJS = (190, 184, 200)

def bronnen():
    pro_bron = Image.open(P("ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg")).convert("RGB")
    # de laatste letter van de titel ("s") wegwerken met lege achtergrond van hetzelfde beeld, recht erboven
    def lap(src, dst):  # zacht overgaand stuk lege achtergrond
        stuk = pro_bron.crop(src)
        m = Image.new("L", stuk.size, 0); ImageDraw.Draw(m).rectangle([10, 10, stuk.width - 11, stuk.height - 11], fill=255)
        pro_bron.paste(stuk, dst, m.filter(ImageFilter.GaussianBlur(6)))
    lap((815, 80, 975, 240), (815, 220))   # "s" van de titel
    lap((815, 520, 912, 660), (815, 635))  # eind van de opsommingsregels
    pro = pro_bron.crop((835, 85, 1880, 1030))
    pro_heel = pro_bron.crop((835, 100, 1840, 1020))  # hele figuur met hele labels en knie-inzet
    cuts = Image.open(P("ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg")).convert("RGB").crop((1040, 110, 2360, 1060))
    split = Image.open(P("producten/blender-splitser/winkel/split-pro-beeld/bron/full3_c.png")).convert("RGBA")
    cuts_delen = Image.open(P("ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg")).convert("RGB").crop((1720, 100, 2380, 1080))
    # loep met magneetjes en label, uit de GESLAAGDE Split Pro-omslag zelf
    inset = Image.open(P("producten/blender-splitser/winkel/split-pro-beeld/split-pro-omslag-1280x720.png")).convert("RGB").crop((884, 124, 1246, 550))
    return pro, cuts, split, cuts_delen, inset, pro_heel

def vul(img, w, h):
    """Schaal tot hij het vak vult en snij het midden uit."""
    s = max(w / img.width, h / img.height)
    im = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def past(img, w, h):
    s = min(w / img.width, h / img.height)
    return img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)

def split_met_loep(split, inset, w, h):
    vak = Image.new("RGB", (w, h), (244, 243, 250))
    d = ImageDraw.Draw(vak)
    for x in range(0, w, 24): d.line([(x, 0), (x, h)], fill=(232, 230, 242))
    for y in range(0, h, 24): d.line([(0, y), (w, y)], fill=(232, 230, 242))
    lt = past(split, int(w * 0.42), int(h * 0.94))
    vak.paste(lt, (int(w * 0.04), (h - lt.height) // 2), lt)
    # alleen de loep en het label overnemen, niet de stukjes vuurtoren en nummers eromheen
    mk = Image.new("L", inset.size, 0); md = ImageDraw.Draw(mk)
    cx, cy, r = 1065 - 884, 305 - 124, 182
    md.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    md.rounded_rectangle([930 - 884, 492 - 124, 1234 - 884, 546 - 124], 8, fill=255)
    s_ = min(int(w * 0.54) / inset.width, int(h * 0.94) / inset.height)
    sz = (round(inset.width * s_), round(inset.height * s_))
    lp, mk = inset.resize(sz, Image.LANCZOS), mk.resize(sz, Image.LANCZOS)
    vak.paste(lp, (w - lp.width - int(w * 0.02), (h - lp.height) // 2), mk)
    return vak

def split_vak(split, w, h, bg):
    vak = Image.new("RGB", (w, h), bg)
    # lichte ondergrond zoals op de echte Split Pro-pagina (browsertool)
    d = ImageDraw.Draw(vak)
    for x in range(0, w, 24): d.line([(x, 0), (x, h)], fill=(232, 230, 242))
    for y in range(0, h, 24): d.line([(0, y), (w, y)], fill=(232, 230, 242))
    lt = past(split, int(w * 0.9), int(h * 0.92))
    vak.paste(lt, ((w - lt.width) // 2, (h - lt.height) // 2), lt)
    return vak

def rond(img, r):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.width - 1, img.height - 1], r, fill=255)
    return m

def omslag():
    pro, cuts, split, cuts_delen, inset, pro_heel = bronnen()
    W, H = 1280, 720
    doek = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(doek)
    d.text((56, 40), "3D Print Toolkit", font=f(KOP, 64), fill=WIT)
    d.text((58, 122), "Make figures poseable. Make big models fit your bed.", font=f(TXT, 28, 600), fill=GOUD)
    kw, kh, gap, top = 376, 470, 26, 200
    x0 = (W - (3 * kw + 2 * gap)) // 2
    items = [
        (vul(pro, kw, 330), "Click Joints Pro", "Blender add-on", "Ball joints and hinges from your rig"),
        (vul(cuts, kw, 330), "Click Cuts", "Blender add-on", "Splits a model so every part fits"),
        (split_met_loep(split, inset, kw, 330), "Split Pro", "Browser tool, no install", "Magnet holes in the free STL splitter"),
    ]
    for i, (beeld, naam, soort, regel) in enumerate(items):
        x = x0 + i * (kw + gap)
        kaart = Image.new("RGB", (kw, kh), KAART)
        kaart.paste(beeld, (0, 0))
        kd = ImageDraw.Draw(kaart)
        kd.text((20, 344), naam, font=f(KOP, 30), fill=WIT)
        kd.text((20, 386), soort, font=f(TXT, 20, 700), fill=GOUD)
        kd.text((20, 418), regel, font=f(TXT, 19, 500), fill=GRIJS)
        doek.paste(kaart, (x, top), rond(kaart, 18))
    doek.save(os.path.join(UIT, "bundel-omslag-1280x720.png"))
    return doek

def thumb():
    pro, cuts, split, cuts_delen, inset, pro_heel = bronnen()
    S = 1200; m = 40; g = 20
    doek = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(doek)
    d.text((56, 30), "3D Print Toolkit", font=f(KOP, 116), fill=WIT)
    d.text((62, 182), "3 tools for figures and big prints", font=f(TXT, 50, 600), fill=GOUD)
    # rij 1: Click Joints Pro, hele figuur links, naam rechts
    y1, h1 = 270, 440; w1 = S - 2 * m
    kaart = Image.new("RGB", (w1, h1), KAART)
    fig = past(pro_heel, int(w1 * 0.6), h1)
    vak = Image.new("RGB", (int(w1 * 0.6), h1), pro_heel.getpixel((5, 5)))
    vak.paste(fig, ((vak.width - fig.width) // 2, 0)); kaart.paste(vak, (0, 0))
    kd = ImageDraw.Draw(kaart); tx = vak.width + 30
    kd.text((tx, 120), "Click Joints", font=f(KOP, 64), fill=WIT)
    kd.text((tx, 196), "Pro", font=f(KOP, 64), fill=WIT)
    kd.text((tx, 290), "Blender add-on", font=f(TXT, 38, 700), fill=GOUD)
    doek.paste(kaart, (m, y1), rond(kaart, 26))
    # rij 2: Click Cuts en Split Pro
    y2 = y1 + h1 + g; h2 = S - y2 - m; w2 = (S - 2 * m - g) // 2; bh = h2 - 130
    for i, (beeld, naam, soort) in enumerate([(vul(cuts, w2, bh), "Click Cuts", "Blender add-on"),
                                              (split_met_loep(split, inset, w2, bh), "Split Pro", "Browser tool")]):
        x = m + i * (w2 + g)
        kaart = Image.new("RGB", (w2, h2), KAART); kaart.paste(beeld, (0, 0))
        kd = ImageDraw.Draw(kaart)
        kd.text((24, bh + 12), naam, font=f(KOP, 54), fill=WIT)
        kd.text((26, bh + 80), soort, font=f(TXT, 34, 700), fill=GOUD)
        doek.paste(kaart, (x, y2), rond(kaart, 26))
    doek.resize((600, 600), Image.LANCZOS).save(os.path.join(UIT, "bundel-thumb-600x600.png"))
    doek.save(os.path.join(UIT, "bundel-thumb-1200x1200.png"))

omslag(); thumb(); print("klaar")
