"""Zet Japanse tekst op de BOOTH-beelden van Click Grip en Click Flex.

Gebruik: python maak.py <map met 9550877-1.jpg ...> <NotoSansJP-700.ttf> <NotoSansJP-900.ttf> <uitmap>
Alleen tekst en labels veranderen, de render en de schermafdruk blijven gelijk.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

BRON, F700, F900, UIT = sys.argv[1:5]
WIT, GEEL, GRIJS, PIL = (250, 247, 240), (255, 176, 32), (200, 206, 214), (13, 20, 26)


def font(pad, maat):
    return ImageFont.truetype(pad, maat)


def wis(im, vak, drempel, rand=16):
    """Haalt lichte letters weg en vult het gat vloeiend op vanuit de achtergrond."""
    x0, y0, x1, y1 = vak
    m = 40
    a = np.asarray(im.crop((x0 - m, y0 - m, x1 + m, y1 + m))).astype(np.float32)
    gat = np.zeros(a.shape[:2], bool)
    gat[m:-m, m:-m] = (a.max(axis=2) > drempel)[m:-m, m:-m]
    gat = nd.binary_dilation(gat, iterations=rand)
    uit = a.copy()
    w = (~gat).astype(np.float32)
    klaar = ~gat
    for s in (6, 12, 24, 48, 96):
        g = nd.gaussian_filter(w, s)
        nieuw = (g > 0.02) & ~klaar
        for c in range(3):
            v = nd.gaussian_filter(a[..., c] * w, s) / np.maximum(g, 1e-6)
            uit[..., c][nieuw] = v[nieuw]
        klaar |= nieuw
    for _ in range(400):
        z = nd.uniform_filter(uit, (5, 5, 1))
        uit[gat] = z[gat]
    ruis = np.random.default_rng(1).normal(0, 0.8, uit.shape[:2])[..., None]
    uit = np.where(gat[..., None], uit + ruis, uit)
    im.paste(Image.fromarray(uit.clip(0, 255).round().astype(np.uint8)), (x0 - m, y0 - m))


def regel(d, x, midden, delen, f, rechts=False):
    b = sum(d.textlength(t, font=f) for t, _ in delen)
    if rechts:
        x -= b
    for t, kleur in delen:
        d.text((x, midden), t, font=f, fill=kleur, anchor="lm")
        x += d.textlength(t, font=f)
    return x


def label(d, vak, tekst, groot=False, vast="links", nummer=None):
    """Nieuw label, minstens zo breed als het oude; 'vast' is de kant waar de lijn zit."""
    x0, y0, x1, y1 = vak
    f = font(F700, 38 if groot else 30)
    pad = 27 if groot else 20
    delen = ([(nummer + "  ", GEEL)] if nummer else []) + [(tekst, WIT)]
    b = sum(d.textlength(t, font=f) for t, _ in delen)
    breed = max(x1 - x0, b + 2 * pad)
    if vast == "links":
        x1 = x0 + breed
    else:
        x0 = x1 - breed
    d.rounded_rectangle((x0, y0, x1, y1), 20 if groot else 16, fill=PIL)
    regel(d, (x0 + x1 - b) / 2, (y0 + y1) / 2 - 1, delen, f)


def balk(im, delen, rechts, maat=84):
    """Onderbalk: tekst links en het onderschrift rechts opnieuw, het logo blijft."""
    kolom = im.crop((1395, 832, 1396, 1080))
    im.paste(kolom.resize((1330, 248)), (60, 832))
    im.paste(im.crop((1395, 962, 1396, 1005)).resize((465, 43)), (1400, 962))
    d = ImageDraw.Draw(im)
    f = font(F900, maat)
    einde = regel(d, 94, 954, delen, f)
    assert einde < 1400, (delen, einde)
    regel(d, 1824, 982, [(rechts, GRIJS)], font(F700, 25), rechts=True)


def boven(im, tekst, vak):
    wis(im, vak, 95, 10)
    regel(ImageDraw.Draw(im), 1824, (vak[1] + vak[3]) / 2, [(tekst, GRIJS)], font(F700, 25), rechts=True)


def open_(naam):
    return Image.open(f"{BRON}/{naam}.jpg").convert("RGB")


def bewaar(im, naam):
    assert im.size == (1920, 1080)
    im.save(f"{UIT}/{naam}.jpg", quality=93, subsampling=0)


R, S = "3Dレンダー", "アドオンの画面"
L1, L2, L3, M2 = 25, 667, 1307, 987


def klein(x, b):
    return (x, 25, x + b, 81)


def groot(x, b):
    return (x, 729, x + b, 801)


# Click Grip
g = "9550877-"
im = open_(g + "1")
wis(im, (90, 132, 770, 192), 105)
wis(im, (86, 800, 640, 1012), 120)
boven(im, R, (1690, 70, 1830, 104))
d = ImageDraw.Draw(im)
regel(d, 95, 162, [("Blenderのポーズ用アドオン", GRIJS)], font(F700, 46))
regel(d, 92, 846, [("段をクリック。", WIT)], font(F900, 96))
regel(d, 92, 958, [("登っていく。", GEEL)], font(F900, 96))
label(d, (1656, 232, 1776, 290), "手")
label(d, (1662, 718, 1769, 776), "足")
bewaar(im, "grip-1")

im = open_(g + "2")
balk(im, [("押す。クリック。", WIT), ("握り方を選ぶ。", GEEL)], S)
d = ImageDraw.Draw(im)
label(d, groot(L1, 433), "Grab or Step を押す", True, nummer="1")
label(d, groot(L2, 334), "カップをクリック", True, nummer="2")
label(d, groot(L3, 412), "ホイールで選び、Enter", True, nummer="3")
bewaar(im, "grip-2")

im = open_(g + "3")
balk(im, [("1クリックで、", WIT), ("つかむ。", GEEL)], R)
d = ImageDraw.Draw(im)
label(d, klein(L1, 139), "クリック前")
label(d, klein(M2, 257), "1クリック後")
bewaar(im, "grip-3")

im = open_(g + "4")
balk(im, [("ホイールで、", WIT), ("別の握り方に。", GEEL)], R)
bewaar(im, "grip-4")

im = open_(g + "5")
balk(im, [("つかむ。", WIT), ("登る。", GEEL)], R)
d = ImageDraw.Draw(im)
label(d, klein(L1, 102), "カップ")
label(d, klein(L2, 136), "剣")
label(d, klein(L3, 145), "はしご")
bewaar(im, "grip-5")

# Click Flex
x = "9550901-"
im = open_(x + "1")
wis(im, (90, 132, 930, 196), 105)
wis(im, (86, 800, 640, 1012), 135)
boven(im, R, (1690, 70, 1830, 104))
d = ImageDraw.Draw(im)
regel(d, 95, 162, [("2種類の素材で3Dプリントするための", GRIJS), ("Blenderアドオン", GRIJS)], font(F700, 38))
regel(d, 92, 846, [("体は硬く。", WIT)], font(F900, 88))
regel(d, 92, 954, [("しっぽはやわらかく。", GEEL)], font(F900, 88))
label(d, (1102, 273, 1322, 331), "硬いフィラメント", vast="rechts")
label(d, (1596, 432, 1770, 490), "やわらかいTPU")
bewaar(im, "flex-1")

im = open_(x + "2")
balk(im, [("1つのモデルを、", WIT), ("2つの部品に。", GEEL)], R)
d = ImageDraw.Draw(im)
label(d, klein(L1, 139), "元のモデル")
label(d, klein(M2, 314), "部品（離して表示）")
bewaar(im, "flex-2")

im = open_(x + "3")
wis(im, (86, 795, 660, 1012), 135)
wis(im, (1690, 955, 1830, 998), 135, 10)
d = ImageDraw.Draw(im)
regel(d, 1824, 976, [(R, GRIJS)], font(F700, 25), rechts=True)
regel(d, 92, 846, [("アンカー", GEEL), ("は、", WIT)], font(F900, 96))
regel(d, 92, 958, [("体の中に。", WIT)], font(F900, 96))
label(d, (1193, 257, 1344, 315), "アンカー", vast="rechts")
label(d, (1537, 241, 1715, 299), "断面", vast="rechts")
bewaar(im, "flex-3")

im = open_(x + "4")
balk(im, [("選んで、", WIT), ("やわらかく。", GEEL)], S)
d = ImageDraw.Draw(im)
label(d, groot(L1, 315), "しっぽを選ぶ", True, nummer="1")
label(d, groot(L2, 365), "Make Soft Part", True, nummer="2")
label(d, groot(L3, 373), "結果：2つの部品", True)
bewaar(im, "flex-4")

im = open_(x + "5")
balk(im, [("チェックして、", WIT), ("書き出す。", GEEL)], S)
d = ImageDraw.Draw(im)
label(d, groot(L1, 318), "部品をチェック", True, nummer="3")
label(d, groot(M2, 330), "3MFで保存", True, nummer="4")
bewaar(im, "flex-5")

im = open_(x + "6")
balk(im, [("やわらかい場所は、", WIT), ("自分で選ぶ。", GEEL)], R)
d = ImageDraw.Draw(im)
label(d, klein(L1, 92), "しっぽ")
label(d, klein(L2, 236), "とさか・翼")
label(d, klein(L3, 104), "持ち手")
bewaar(im, "flex-6")

im = open_(x + "7")
wis(im, (86, 795, 640, 1012), 125)
boven(im, R, (1690, 70, 1830, 104))
d = ImageDraw.Draw(im)
regel(d, 92, 846, [("やわらかい層を、", WIT)], font(F900, 84))
regel(d, 92, 954, [("重ねる。", GEEL)], font(F900, 84))
label(d, (1013, 270, 1204, 328), "厚さ2 mmのやわらかい層")
bewaar(im, "flex-7")
