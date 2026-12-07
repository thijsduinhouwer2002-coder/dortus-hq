"""Japans vierkant gratis kit, ronde 4 (#995, Beeldmaker, ma 7 dec 2026).

    python3 opmaak_kit_ja_r4.py <figuur.png> <kit-d-slicer.png> <uit.jpg>

Waarom: ronde 1 tot 3 stonden alle drie op plek 3,0 met als vaste klacht "render looks stiff" en (ronde 3) "cluttered
with slicer software views". Nu: nieuwe render (render_kit.py, AV_ALLEEN=figuur) vanuit een driekwart zijaanzicht
(AV_HOEK 245) met de knie hoog en beide ellebogen gebogen, zodat de pose leest als een pose en niet als een T-pose.
Alles met de schuiven en kogels van de add-on binnen hun bereik (zie kit-d-r4.json). De figuur vult het beeld; de echte
PrusaSlicer-schermafbeelding van #999 blijft als bewijs, maar klein in een hoek.
Tekst alleen uit de goedgekeurde BOOTH-titel en -tekst (plak-gratis-avatarkit.md deel 3, Daan ja #987) en de cijfers
van #999 (GEZIEN): PrusaSlicer 2.7.2, MK4, PLA 0.2 mm, 7時間32分, 134 g.
Ronde 5: bronregel zonder 「印刷はしていません」 (CLAUDE.md: nooit "not print tested"); render en slicer blijven eerlijk gelabeld.
"""
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FIG, SLICER, UIT = sys.argv[1:4]
W = H = 1200
CREME, GOUD, ZACHT, DONKER, GRIJS = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58), (176, 162, 194)
NOTO = "/usr/share/fonts/opentype/noto/NotoSansCJK-{}.ttc"


def jp(maat, dik="Bold"):
    return ImageFont.truetype(NOTO.format(dik), maat, index=0)  # index 0 = JP


def achtergrond(w, h):
    bg = Image.new("RGB", (w, h), (29, 20, 38))
    gl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(gl).ellipse([int(w * 0.30), int(h * 0.05), int(w * 1.15), int(h * 1.1)], fill=255)
    gl = gl.filter(ImageFilter.GaussianBlur(w * 0.12))
    bg = Image.composite(Image.new("RGB", (w, h), (84, 54, 104)), bg, gl)
    vl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(vl).rectangle([0, int(h * 0.90), w, h], fill=150)
    vl = vl.filter(ImageFilter.GaussianBlur(h * 0.05))
    return Image.composite(Image.new("RGB", (w, h), (22, 15, 29)), bg, vl)


im = achtergrond(W, H).convert("RGBA")

# figuur: bijsnijden op de alfa, groot rechts, voeten op de vloer
fig = Image.open(FIG).convert("RGBA")
fig = fig.crop(fig.getchannel("A").getbbox())
fh = 1000
fw = round(fig.width * fh / fig.height)
fig = fig.resize((fw, fh), Image.LANCZOS)
fx, fvoet = 1150 - fw, 1125
fy = fvoet - fh
# zachte schaduw op de vloer
sch = Image.new("L", (W, H), 0)
ImageDraw.Draw(sch).ellipse([fx + fw * 0.30, fvoet - 18, fx + fw * 0.95, fvoet + 18], fill=200)
sch = sch.filter(ImageFilter.GaussianBlur(18))
im.paste(Image.new("RGBA", (W, H), (12, 8, 16, 255)), (0, 0), sch)
im.alpha_composite(fig, (fx, fy))
d = ImageDraw.Draw(im)

# kop uit de BOOTH-titel
links = 66
tf = jp(80, "Black")
d.text((links, 44), "VRoidサンプルアバター", font=tf, fill=CREME)
d.text((links, 138), "可動フィギュア STL", font=tf, fill=GOUD)


def pil(x, y, t, f, vol=True, hoog=50):
    tw = d.textlength(t, font=f)
    if vol:
        d.rounded_rectangle([x, y, x + tw + 32, y + hoog], radius=hoog / 2, fill=GOUD)
        d.text((x + 16, y + hoog / 2), t, font=f, fill=DONKER, anchor="lm")
    else:
        d.rounded_rectangle([x, y, x + tw + 32, y + hoog], radius=hoog / 2, fill=(46, 31, 58, 255), outline=GOUD, width=2)
        d.text((x + 16, y + hoog / 2), t, font=f, fill=CREME, anchor="lm")
    return x + tw + 32


bf = jp(28, "Bold")
py = 262
x = pil(links, py, "無料・CC0", bf)
pil(x + 14, py, "10パーツ・9関節・30cm", bf, vol=False)
pf = jp(24, "Medium")
pil(links, py + 70, "ひじ・ひざ・股関節：ヒンジ", pf, vol=False, hoog=46)
pil(links, py + 128, "首・肩：ボールジョイント", pf, vol=False, hoog=46)

# kleine kaart met de echte slicer-schermafbeelding (alleen bijgesneden en verkleind)
sl = Image.open(SLICER).convert("RGB").crop((446, 300, 1300, 965))
kw = 400
kh = round(sl.height * kw / sl.width)
sl = sl.resize((kw, kh), Image.LANCZOS)
kx, ky = 66, 1040 - kh - 96
s2 = Image.new("L", (W, H), 0)
ImageDraw.Draw(s2).rounded_rectangle([kx + 5, ky + 12, kx + kw + 5, ky + kh + 12], radius=18, fill=170)
s2 = s2.filter(ImageFilter.GaussianBlur(14))
im.paste(Image.new("RGBA", (W, H), (10, 6, 14, 255)), (0, 0), s2)
mk = Image.new("L", (kw, kh), 0)
ImageDraw.Draw(mk).rounded_rectangle([0, 0, kw - 1, kh - 1], radius=16, fill=255)
im.paste(sl, (kx, ky), mk)
d = ImageDraw.Draw(im)
d.rounded_rectangle([kx, ky, kx + kw, ky + kh], radius=16, outline=GOUD, width=3)
tag = jp(20, "Bold")
tw = d.textlength("スライス画面", font=tag)
d.rounded_rectangle([kx + 12, ky + 12, kx + 12 + tw + 24, ky + 12 + 38], radius=19, fill=DONKER)
d.text((kx + 24, ky + 31), "スライス画面", font=tag, fill=GOUD, anchor="lm")
gy = ky + kh + 20
d.text((kx + 2, gy), "推定 7時間32分 ・ 134 g", font=jp(34, "Black"), fill=CREME, anchor="lt")
d.text((kx + 2, gy + 50), "1枚のベッド ・ PrusaSlicer 2.7.2 ・ MK4 ・ PLA 0.2 mm", font=jp(17, "Medium"), fill=ZACHT, anchor="lt")
print("KAART", kx, ky, kw, kh, "onder", gy + 50 + 20, "FIGUUR", fx, fy, fw, fh)

d.text((W / 2, 1160),
       "元データ：opengameart の無料VRoidサンプルアバター（CC0）。Blenderでレンダリングした画像。左下：PrusaSlicerのスライス画面。",
       font=jp(16, "Regular"), fill=GRIJS, anchor="mm")
im.convert("RGB").save(UIT, quality=92)
print("BEELD", UIT)
