"""Japans vierkant voor de gratis kit op BOOTH (#995). Zelfde render en opbouw als kit-d-1200x1200.jpg (#983 ronde 2).

    python3 opmaak_kit_ja.py <kit-d-1200x1200.jpg> <icoon.svg> <uit.jpg> [kort|vol|slicer] [kit-d-slicer.png]

Ronde 3 "slicer" (#995, hoofdchat 22:45: beide zakten op 'geen bewijs dat het print'): links de onbewerkte
PrusaSlicer-schermafbeelding van #999 (10 delen op één MK4-bed, uitsnede van het bed) in plaats van de losse delen,
rechts de geposeerde render. Bovenregel met Blender-add-on eruit (rechter: "cluttered with Blender addon text").
Cijfers GEZIEN in #999: PrusaSlicer 2.7.2, Original Prusa MK4, Generic PLA, 0.20 mm, 7h32m, 134 g (schatting slicer).

Ronde 2 (#995, na blinde test 3,0): kop 「VRoidサンプルアバター / 可動フィギュア STL」 (uit de BOOTH-titel), 無料・CC0 als pil naast
10パーツ・9関節・30cm. "kort" laat de twee gewrichtpillen weg (rustiger, zoals het Engelse vierkant), "vol" houdt ze.

De renders van #983 staan niet in de repo. Daarom: het gekeurde Engelse vierkant als basis, de Engelse tekstvlakken
overgeschilderd met dezelfde achtergrond als opmaak_kit.py (zelfde formule, bijgesteld op de echte pixels rond elk vlak),
en daarop Japanse tekst in Noto Sans CJK JP (OFL). De figuren zelf blijven pixel voor pixel de render.
Japanse tekst alleen uit de goedgekeurde BOOTH-titel en -tekst (plak-gratis-avatarkit.md deel 3, Daan ja #987),
plus de korte bronregel "Blenderでレンダリングした画像です" (vertaling van "Rendered in Blender", ter keuring).
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASIS, ICOON, UIT = sys.argv[1:4]
SOORT = sys.argv[4] if len(sys.argv) > 4 else "kort"
SLICER = sys.argv[5] if len(sys.argv) > 5 else None
W = H = 1200
k = H / 1080
CREME, GOUD, ZACHT, DONKER, GRIJS = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58), (176, 162, 194)
NOTO = "/usr/share/fonts/opentype/noto/NotoSansCJK-{}.ttc"


def jp(maat, dik="Bold"):
    return ImageFont.truetype(NOTO.format(dik), maat, index=0)  # index 0 = JP


def achtergrond(w, h, gx=0.05):  # gelijk aan opmaak_kit.py
    bg = Image.new("RGB", (w, h), (29, 20, 38))
    gl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(gl).ellipse([int(w * gx), int(h * 0.0), int(w * 1.15), int(h * 1.2)], fill=255)
    gl = gl.filter(ImageFilter.GaussianBlur(w * 0.12))
    bg = Image.composite(Image.new("RGB", (w, h), (78, 50, 96)), bg, gl)
    vl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(vl).rectangle([0, int(h * 0.87), w, h], fill=150)
    vl = vl.filter(ImageFilter.GaussianBlur(h * 0.05))
    return Image.composite(Image.new("RGB", (w, h), (22, 15, 29)), bg, vl)


org = np.asarray(Image.open(BASIS).convert("RGB")).astype(np.float32)
bg = np.asarray(achtergrond(W, H)).astype(np.float32)

# Engelse tekstvlakken (uit opmaak_kit.py vierkant()), ruim genomen, en vrij van de renders (GEZIEN met Read).
VLAKKEN = [
    (60, 40, 900, 412),     # icoon, kopregel, titel, pil
    (150, 1068, 400, 1112),  # THE 10 PARTS
] if SOORT != "slicer" else [
    (60, 40, 900, 412),
    (60, 590, 490, 1114),    # de losse delen plus onderschrift (rand: alleen achtergrond, GEZIEN)
    (820, 1068, 1110, 1112),  # THE SAME PARTS
    (90, 1134, 1110, 1172),  # bronregel
]
uit = org.copy()
for x0, y0, x1, y1 in VLAKKEN:
    # bijstelling: verhouding echte pixels / formule op de randen, per pixel ingevuld (Coons), zodat schaduw en
    # verloop onderaan doorlopen zonder zichtbaar vlak
    q = (org + 0.5) / (bg + 0.5)
    r = 4

    def glad(a):
        n = 15
        kern = np.ones(n) / n
        pad = np.pad(a, ((n // 2, n // 2), (0, 0)), mode="edge")
        return np.stack([np.convolve(pad[:, c], kern, "valid") for c in range(3)], 1)

    boven = glad(q[y0 - r:y0, x0:x1].mean(0))
    onder = glad(q[y1:y1 + r, x0:x1].mean(0))
    li = glad(q[y0:y1, x0 - r:x0].mean(1))
    re = glad(q[y0:y1, x1:x1 + r].mean(1))
    t = np.linspace(0, 1, y1 - y0)[:, None, None]
    s = np.linspace(0, 1, x1 - x0)[None, :, None]
    v = boven[None] * (1 - t) + onder[None] * t
    h = li[:, None] * (1 - s) + re[:, None] * s
    hoek = (q[y0 - r:y0, x0 - r:x0].mean((0, 1)) * (1 - s) * (1 - t) + q[y0 - r:y0, x1:x1 + r].mean((0, 1)) * s * (1 - t)
            + q[y1:y1 + r, x0 - r:x0].mean((0, 1)) * (1 - s) * t + q[y1:y1 + r, x1:x1 + r].mean((0, 1)) * s * t)
    uit[y0:y1, x0:x1] = bg[y0:y1, x0:x1] * (v + h - hoek)
im = Image.fromarray(np.clip(uit, 0, 255).astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(im)

if SOORT == "slicer":
    links = int(66 * k)
    tf = jp(int(76 * k), "Black")
    d.text((links, int(44 * k)), "VRoidサンプルアバター", font=tf, fill=CREME)
    d.text((links, int(130 * k)), "可動フィギュア STL", font=tf, fill=GOUD)
    def pil(x, y, t, f, vol=True):
        tw = d.textlength(t, font=f)
        if vol:
            d.rounded_rectangle([x, y, x + tw + 30 * k, y + 46 * k], radius=23 * k, fill=GOUD)
            d.text((x + 15 * k, y + 23 * k), t, font=f, fill=DONKER, anchor="lm")
        else:
            d.rounded_rectangle([x, y, x + tw + 30 * k, y + 46 * k], radius=23 * k, outline=GOUD, width=2)
            d.text((x + 15 * k, y + 23 * k), t, font=f, fill=CREME, anchor="lm")
        return x + tw + 30 * k


    py = int(240 * k)
    bf = jp(int(26 * k), "Bold")
    x = pil(links, py, "無料・CC0", bf)
    pil(x + 14 * k, py, "10パーツ・9関節・30cm", bf, vol=False)
    if SOORT == "vol":
        pf = jp(int(23 * k), "Medium")
        pil(links, py + int(62 * k), "ひじ・ひざ・股関節：ヒンジ", pf, vol=False)
        pil(links, py + int(120 * k), "首・肩：ボールジョイント", pf, vol=False)

    # kaart met de echte slicer-schermafbeelding (alleen bijgesneden en verkleind)
    sl = Image.open(SLICER).convert("RGB").crop((446, 300, 1300, 965))
    kw = 720
    kh = round(sl.height * kw / sl.width)
    sl = sl.resize((kw, kh), Image.LANCZOS)
    kx, ky = 56, 372
    sch = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sch).rounded_rectangle([kx + 6, ky + 14, kx + kw + 6, ky + kh + 14], radius=22, fill=170)
    sch = sch.filter(ImageFilter.GaussianBlur(16))
    im.paste(Image.new("RGBA", (W, H), (10, 6, 14, 255)), (0, 0), sch)
    mk = Image.new("L", (kw, kh), 0)
    ImageDraw.Draw(mk).rounded_rectangle([0, 0, kw - 1, kh - 1], radius=20, fill=255)
    im.paste(sl, (kx, ky), mk)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([kx, ky, kx + kw, ky + kh], radius=20, outline=GOUD, width=3)
    tag = jp(int(22 * k), "Bold")
    tw = d.textlength("スライス画面", font=tag)
    d.rounded_rectangle([kx + 16, ky + 16, kx + 16 + tw + 28, ky + 16 + 44], radius=22, fill=DONKER)
    d.text((kx + 30, ky + 38), "スライス画面", font=tag, fill=GOUD, anchor="lm")
    # cijfers onder de kaart
    gy = ky + kh + 26
    d.text((kx + 4, gy), "推定 7時間32分 ・ 134 g", font=jp(int(40 * k), "Black"), fill=CREME, anchor="lt")
    d.text((kx + 4, gy + 62), "10パーツを1枚のベッドに ・ PrusaSlicer 2.7.2 ・ MK4 ・ PLA 0.2 mm",
           font=jp(int(20 * k), "Medium"), fill=ZACHT, anchor="lt")
    print("KAART", kx, ky, kw, kh, "onder", gy + 62 + 24)
else:
    # icoon en kopregel
    links = int(70 * k)
    subprocess.run(["rsvg-convert", "-w", str(int(52 * k)), "-h", str(int(52 * k)), ICOON, "-o", "/tmp/_ic.png"], check=True)
    im.alpha_composite(Image.open("/tmp/_ic.png").convert("RGBA"), (links, int(52 * k)))
    d.text((links + int(68 * k), int(78 * k)), "Click Joints Pro  ·  Blenderアドオン", font=jp(int(25 * k), "Medium"),
           fill=ZACHT, anchor="lm")

    # titel (uit de BOOTH-titel 【無料・CC0】VRoidサンプルアバター 可動フィギュア STL)
    tf = jp(int(78 * k), "Black")
    d.text((links, int(118 * k)), "VRoidサンプルアバター", font=tf, fill=CREME)
    d.text((links, int(206 * k)), "可動フィギュア STL", font=tf, fill=GOUD)
    print("BREEDTE kop", d.textlength("VRoidサンプルアバター", font=tf), d.textlength("可動フィギュア STL", font=tf))


    def pil(x, y, t, f, vol=True):
        tw = d.textlength(t, font=f)
        if vol:
            d.rounded_rectangle([x, y, x + tw + 30 * k, y + 46 * k], radius=23 * k, fill=GOUD)
            d.text((x + 15 * k, y + 23 * k), t, font=f, fill=DONKER, anchor="lm")
        else:
            d.rounded_rectangle([x, y, x + tw + 30 * k, y + 46 * k], radius=23 * k, outline=GOUD, width=2)
            d.text((x + 15 * k, y + 23 * k), t, font=f, fill=CREME, anchor="lm")
        return x + tw + 30 * k


    py = int(318 * k)
    bf = jp(int(26 * k), "Bold")
    x = pil(links, py, "無料・CC0", bf)
    pil(x + 14 * k, py, "10パーツ・9関節・30cm", bf, vol=False)
    if SOORT == "vol":
        pf = jp(int(23 * k), "Medium")
        pil(links, py + int(62 * k), "ひじ・ひざ・股関節：ヒンジ", pf, vol=False)
        pil(links, py + int(120 * k), "首・肩：ボールジョイント", pf, vol=False)

# onderschriften en bronregel
of = jp(int(25 * k), "Bold")
if SOORT != "slicer":
    d.text((274, 1089), "10パーツ", font=of, fill=GOUD, anchor="mm")
d.text((966, 1089), "可動フィギュア", font=of, fill=GOUD, anchor="mm")
d.text((W / 2, int(H - 44 * k)),
       "元データ：opengameart の無料VRoidサンプルアバター（CC0、初期のVRoid Studioアルファ版）。Blenderでレンダリングした画像です。"
       if SOORT != "slicer" else
       "元データ：opengameart の無料VRoidサンプルアバター（CC0）。右：Blenderでレンダリング。左：PrusaSlicerの画面（印刷はしていません）。",
       font=jp(int(16 * k), "Regular"), fill=GRIJS, anchor="mm")
im.convert("RGB").save(UIT, quality=92)
print("BEELD", UIT)
