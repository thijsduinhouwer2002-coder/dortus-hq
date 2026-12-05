"""BOOTH-vierkant Click Cuts met Japanse kop (Beeldmaker, za 5 dec 2026, issue #903).

Geen nieuwe render: dezelfde Blender-render als het GESLAAGDE paard-hoofdbeeld en het Gumroad-vierkant
(`ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg`; Horse Statue 01, Poly Haven, CC0; gesneden door de echte
knop Split to fit van Click Cuts, 12 stukken, 48 pennen, cijfers uit `paard.json`, GEZIEN). De uitsnede is
ruimer dan bij het Gumroad-vierkant, zodat er boven plek is voor een kop in twee regels.

Kop: モデルをベッドに / 収まるパーツへ分割 (uit de BOOTH-titel in
`producten/blender-splitser/winkel/plak-booth-cuts.md`). Lettertypes: Noto Sans CJK JP (SIL OFL),
Bricolage Grotesque (SIL OFL), Inter (SIL OFL).

python3 vierkant_cuts_jp.py <uitmap> <ronde>
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HQ = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
RENDER = os.path.join(HQ, "ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg")
META = os.path.join(HQ, "ontwerp/cuts-hoofdbeeld/beelden/paard.json")
ICOON = os.path.join(HQ, "producten/blender-splitser/merk/icoon.svg")
BRIC = "/mnt/skills/examples/canvas-design/canvas-fonts/BricolageGrotesque-Bold.ttf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
JPB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
UIT, RONDE = sys.argv[1], sys.argv[2]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD = (255, 246, 230), (255, 196, 84)
S = 1200
BOVEN, ONDER = 400, 1130          # lucht erbij boven, en tot waar de render loopt
H = BOVEN + ONDER                 # hoogte uitsnede in render-pixels
X1 = 2385
X0 = X1 - H                       # vierkant
F = S / H


def jp(maat, zwaar=False):
    return ImageFont.truetype(JPB if zwaar else JP, maat, index=0)  # index 0 = JP


def schaduwtekst(img, xy, tekst, f, kleur, schaduw=10, anchor="la"):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text(xy, tekst, font=f, fill=(0, 0, 0, 200), anchor=anchor)
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(schaduw)))
    ImageDraw.Draw(img).text(xy, tekst, font=f, fill=kleur, anchor=anchor)


def pijl(img, x0, y0, x1, y1, kleur, dik=8):
    d = ImageDraw.Draw(img)
    mx, my = (x0 + x1) / 2, min(y0, y1) - 55
    pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t ** 2 * x1,
            (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t ** 2 * y1) for t in (i / 40 for i in range(41))]
    d.line(pts[:-3], fill=kleur, width=dik, joint="curve")
    (ax, ay), (bx, by) = pts[-6], pts[-1]
    h = math.atan2(by - ay, bx - ax)
    L = 26
    d.polygon([(bx, by), (bx - L * math.cos(h - 0.45), by - L * math.sin(h - 0.45)),
               (bx - L * math.cos(h + 0.45), by - L * math.sin(h + 0.45))], fill=kleur)


def naar(x, y):
    return (x - X0) * F, (y + BOVEN) * F


meta = json.load(open(META))
r = Image.open(RENDER).convert("RGB").resize((2400, 1350), Image.LANCZOS)
stuk = r.crop((X0, 0, X1, ONDER))
doek = Image.new("RGB", (H, H))
lucht = stuk.crop((0, 0, H, 4)).resize((H, BOVEN + 40)).filter(ImageFilter.GaussianBlur(30))
doek.paste(lucht, (0, 0))
doek.paste(stuk, (0, BOVEN))
naad = doek.crop((0, BOVEN - 20, H, BOVEN + 40)).filter(ImageFilter.GaussianBlur(12))
doek.paste(naad, (0, BOVEN - 20))
img = doek.resize((S, S), Image.LANCZOS).convert("RGBA")
m = Image.new("L", (1, S), 0)
for y in range(S):
    m.putpixel((0, y), int(150 * max(0.0, 1 - y / 470) ** 1.3))
img.paste(Image.new("RGBA", (S, S), (12, 7, 18, 255)), (0, 0), m.resize((S, S)))
d = ImageDraw.Draw(img)

# Merk: icoon, naam en pil Blenderアドオン op één rij.
x = 60
ic = os.path.join(UIT, "_icoon.png")
os.system(f"rsvg-convert -w 92 '{ICOON}' -o '{ic}'")
img.alpha_composite(Image.open(ic).convert("RGBA"), (x, 48))
os.remove(ic)
fm = ImageFont.truetype(BRIC, 84)
schaduwtekst(img, (x + 114, 48 + 46), "Click Cuts", fm, CREME, schaduw=10, anchor="lm")
bx = x + 114 + d.textlength("Click Cuts", font=fm) + 26
fp = jp(30)
tp = "Blenderアドオン"
tw = d.textlength(tp, font=fp)
d.rounded_rectangle((bx, 48 + 18, bx + tw + 40, 48 + 76), radius=29, fill=(24, 16, 30, 235),
                    outline=GOUD + (255,), width=3)
d.text((bx + 20, 48 + 47), tp, font=fp, fill=CREME, anchor="lm")

# Kop in twee regels, groot genoeg voor de lijst van 300 px.
fk = jp(104, zwaar=True)
schaduwtekst(img, (x - 4, 172), "モデルをベッドに", fk, CREME, schaduw=14)
schaduwtekst(img, (x - 4, 300), "収まるパーツへ分割", fk, GOUD, schaduw=14)

# Scène: pijl en labels, posities uit paard.json (GEZIEN).
v, n, b = meta["vak_voor"], meta["vak_na"], meta["vak_bed"]
vx0, vy0 = naar(v[0] * 2400, v[2] * 1350)
vx1, vy1 = naar(v[1] * 2400, v[3] * 1350)
nx0, ny0 = naar(n[0] * 2400, n[2] * 1350)
nx1, ny1 = naar(n[1] * 2400, n[3] * 1350)
_, by0 = naar(0, b[2] * 1350)
_, by1 = naar(0, b[3] * 1350)
bx_mid, _ = naar((b[0] + b[1]) / 2 * 2400, 0)
py = by0 + 0.2 * (by1 - by0)
pijl(img, vx1 + 14, py, nx0 - 6, py, GOUD)
schaduwtekst(img, ((vx1 + nx0) / 2, py - 104), "1クリック", jp(44, zwaar=True), GOUD, anchor="ma")

onder = min(max(vy1, ny1) + 8, S - 132)
fl, fk2 = jp(44, zwaar=True), jp(38)
schaduwtekst(img, (bx_mid, onder), f"高さ {meta['hoogte_mm']:.0f} mm", fl, CREME, schaduw=6, anchor="ma")
schaduwtekst(img, (bx_mid, onder + 56), f"金の枠＝{meta['bed_mm']:.0f} mmのベッド", fk2, GOUD, schaduw=6, anchor="ma")
nm = (nx0 + nx1) / 2
schaduwtekst(img, (nm, onder), f"{meta['stukken']}パーツ・ピン{meta['pennen']}本", fl, CREME, schaduw=6, anchor="ma")
schaduwtekst(img, (nm, onder + 56), "全パーツが収まる", fk2, GOUD, schaduw=6, anchor="ma")

rgb = img.convert("RGB")
uit = os.path.join(UIT, "cuts-booth-1200x1200.jpg" if RONDE == "def" else f"cuts-booth-{RONDE}-1200x1200.jpg")
rgb.save(uit, quality=93, subsampling=0)
rgb.resize((300, 300), Image.LANCZOS).save(uit.replace("1200x1200", "300x300"), quality=90)
print(uit)
