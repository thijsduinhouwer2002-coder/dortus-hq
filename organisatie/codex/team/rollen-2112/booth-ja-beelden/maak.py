"""Japanse BOOTH-beelden (V4, 22 dec 2026). Zelfde renders en opmaak als de Engelse beelden; alleen onze eigen tekst is vervangen.
Engelse tekst is weggehaald door de lege achtergrond ernaast door te trekken; aan figuren, gewrichten en Blender-schermen is niets veranderd.

    python maak.py <NotoSansJP.ttf>      (Noto Sans JP, OFL: github.com/google/fonts, ofl/notosansjp)
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = sys.argv[1]
HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, "../../../../.."))
LATIJN = os.path.join(REPO, "../dortus-site/assets/fonts/bricolage-grotesque-latin-wght-normal.woff2")
CREME, GOUD, ZACHT, PRUIM, GRIJS = (255, 246, 230), (255, 205, 96), (214, 203, 228), (46, 31, 58), (176, 162, 194)
WIT, GEEL, LILA, NACHT, ROOD = (255, 251, 242), (255, 181, 71), (224, 219, 255), (17, 16, 34), (255, 77, 77)


def J(px, dik=700):
    f = ImageFont.truetype(FONT, round(px))
    f.set_variation_by_axes([dik])
    return f


def L(px, dik=800):
    f = ImageFont.truetype(LATIJN, round(px))
    f.set_variation_by_axes([dik])
    return f


def bron(pad):
    return Image.open(os.path.join(REPO, pad)).convert("RGB")


def wis(im, x0, y0, x1, y1, glad=9):
    """Vlak vullen vanuit zijn vier randen (gladde achtergrond), met de fijne korrel van JPEG-achtergrond."""
    a = np.asarray(im).astype(float)
    h, b = y1 - y0, x1 - x0
    blur = lambda r: np.stack([np.convolve(np.pad(r[:, i], glad, "edge"), np.ones(2 * glad + 1) / (2 * glad + 1), "valid") for i in range(3)], 1)  # noqa: E731
    bo, on = blur(a[y0 - 4:y0, x0:x1].mean(0)), blur(a[y1:y1 + 4, x0:x1].mean(0))
    li, re = blur(a[y0:y1, x0 - 4:x0].mean(1)), blur(a[y0:y1, x1:x1 + 4].mean(1))
    t = ((np.arange(h) + .5) / h)[:, None, None]
    s = ((np.arange(b) + .5) / b)[None, :, None]
    vert, hor = bo[None] * (1 - t) + on[None] * t, li[:, None] * (1 - s) + re[:, None] * s
    dv, dh = np.minimum(t, 1 - t), np.minimum(s, 1 - s)
    uit = (vert * dh * b * 0 + vert * (1 / (dv * h + 1)) + hor * (1 / (dh * b + 1))) / (1 / (dv * h + 1) + 1 / (dh * b + 1))
    uit += np.random.default_rng(1).normal(0, .6, (h, b, 1))
    a[y0:y1, x0:x1] = uit
    im.paste(Image.fromarray(np.uint8(np.clip(a + .5, 0, 255))))


def T(d, x, y, s, px, kleur, dik=700, anker="ls", rand=0):
    f = J(px, dik)
    d.text((x, y), s, font=f, fill=kleur, anchor=anker, stroke_width=rand, stroke_fill=(0, 0, 0))
    return d.textlength(s, font=f)


def pil(d, x, y, s, px, vol=True, hoog=1.72, kleur=GOUD, tekst=None, midden=False, vul=None, dik=700):
    f = J(px, dik)
    w, h = d.textlength(s, font=f) + px * 1.15, px * hoog
    if midden:
        x -= w / 2
    d.rounded_rectangle((x, y, x + w, y + h), h / 2, fill=kleur if vol else vul, outline=kleur, width=max(2, round(px / 11)))
    d.text((x + w / 2, y + h / 2 + px * .02), s, font=f, fill=tekst or (PRUIM if vol else CREME), anchor="mm")
    return x + w


def bewaar(im, naam):
    p = os.path.join(HIER, naam)
    im.convert("RGB").save(p, quality=93, subsampling=0)
    print(naam, im.size, os.path.getsize(p) // 1024, "KB")


def pro_delen():  # r8, "One figure. 10 printable parts."
    im = bron("organisatie/codex/team/rollen-2112/galerij-2212/pro-bewijs-r8-1920x1080.jpg")
    for v in ((160, 88, 720, 146), (76, 200, 856, 416), (76, 440, 640, 804), (276, 850, 560, 966), (76, 996, 700, 1040),
              (1040, 950, 1200, 1036), (1540, 950, 1760, 1036), (1160, 530, 1292, 576)):
        wis(im, *v)
    d = ImageDraw.Draw(im)
    T(d, 172, 127, "Click Joints Pro ・ Blenderアドオン", 28, ZACHT, 500)
    T(d, 86, 292, "フィギュア1体を、", 88, CREME, 800)
    T(d, 86, 400, "10個のパーツに。", 88, GOUD, 800)
    for i, r in enumerate(("このサンプルでは、3Dプリント用の", "10パーツ（関節9か所）に分かれました。", "結果はモデルによって違います。")):
        T(d, 90, 490 + 50 * i, r, 33, ZACHT, 450)
    pil(d, 90, 634, "ひざは120°でストップ（このリグの設定）", 27)
    pil(d, 90, 700, "リグに角度制限がなければ 0°〜135°", 27)
    T(d, 292, 890, "ひざのヒンジ", 28, GOUD)
    T(d, 292, 930, "アドオンで生成した形状（分解表示）", 23, ZACHT, 500)
    T(d, 90, 1026, "Blenderのレンダー。関節はアドオンで作成。", 23, GRIJS, 500)
    T(d, 1226, 564, "120°でストップ", 22, CREME, 700, "ms", 3)
    for x, a, b in ((1120, "ポーズ例", "ひざ 95°"), (1650, "分解図", "10パーツ・関節9か所")):
        T(d, x, 984, a, 30, GOUD, 700, "ms")
        T(d, x, 1022, b, 25, ZACHT, 500, "ms")
    bewaar(im, "wacht-op-render/pro-delen-ja-1920x1080.jpg")


def pro_scherm():  # echte schermopname uit de demo (Exploded view aan), kop in het Japans
    film = os.path.join(REPO, "commercie/plaatsrij/2026-12-14-demo-pro/demo-pro-16x9.mp4")
    tmp = os.path.join(HIER, "_f.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "8.6", "-i", film, "-frames:v", "1", tmp], check=True)
    im = Image.open(tmp).convert("RGB")
    im.load()
    os.remove(tmp)
    a = np.asarray(im).astype(int)
    rood = [(x, y) for x in list(range(100, 420, 5)) + list(range(860, 1060, 5)) for y in [int(np.argmax(a[640:900, x, 0] - a[640:900, x, 1])) + 640]
            if a[y, x, 0] - a[y, x, 1] > 40]
    m, c = np.polyfit(*zip(*rood), 1)
    kl = tuple(int(v) for v in np.median([a[y, x] for x, y in rood], 0))
    y0, y1, x0, x1 = 770, 1010, 84, 800
    vlak = np.linspace(np.median(a[y0 - 6:y0, 100:300], (0, 1)), np.median(a[y1:y1 + 6, 100:760], (0, 1)), y1 - y0)
    b = a.copy()
    b[y0:y1, x0:x1] = vlak[:, None]
    im = Image.fromarray(np.uint8(b))
    lijn = Image.new("L", (1920 * 3, 1080 * 3), 0)
    ImageDraw.Draw(lijn).line((x0 * 3, (m * x0 + c) * 3, x1 * 3, (m * x1 + c) * 3), fill=255, width=5)
    masker = lijn.resize((1920, 1080), Image.LANCZOS)
    gebied = Image.new("L", (1920, 1080), 0)
    gebied.paste(masker.crop((x0, y0, x1, y1)), (x0, y0))
    im.paste(kl, mask=gebied)
    laag = Image.new("RGBA", im.size)
    d = ImageDraw.Draw(laag)
    d.text((98, 734), "CLICK JOINTS PRO", font=ImageFont.truetype(os.path.join(REPO, "commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"), 36), fill=(255, 201, 74), anchor="ls")
    T(d, 92, 844, "リグから関節を", 96, (255, 255, 255), 850)
    T(d, 92, 954, "ワンクリックで配置", 96, (255, 255, 255), 850)
    T(d, 98, 1020, "結果はモデルによって違います", 32, (235, 235, 235), 600)
    sch = laag.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, int(v * 1.4)))
    im.paste((0, 0, 0), mask=sch)
    im.paste(laag, mask=laag)
    bewaar(im, "pro-scherm-ja-1920x1080.jpg")


def gratis_pro():  # Codex vergelijk-r2, tekstloze bron (gratis 0.1.14, Pro 1.2.30)
    im = bron("organisatie/codex/winkelbeelden/galerij-2212/blank-vergelijk-r2-1920.jpg")
    zwart = im.getpixel((172, 604))
    d = ImageDraw.Draw(im)
    for x, tag, kop, sub, pro in ((56, "無料版", "関節を1か所ずつ", "ボールジョイントとピン", 0),
                                  (983, "Pro版", "リグから関節を配置", "ストッパー付きヒンジも", 1)):
        w = d.textlength(tag, font=J(56, 800)) + 60
        d.rounded_rectangle((x, 26, x + w, 112), 43, fill=GEEL if pro else None, outline=GEEL if pro else WIT, width=5)
        T(d, x + w / 2, 69, tag, 56, NACHT if pro else WIT, 800, "mm")
        T(d, x - 2, 212, kop, 90, GEEL if pro else WIT, 800)
        T(d, x, 294, sub, 54, LILA, 600)
    T(d, 56, 1046, "レンダー画像（パーツを離して表示）", 44, LILA, 600)
    T(d, 983, 1046, "結果はモデルによって違います", 44, LILA, 600)
    pil(d, 261, 549, "ボールジョイント", 38, False, kleur=GEEL, tekst=WIT, midden=True, vul=zwart)
    pil(d, 1652, 549, "ストッパー付きヒンジ", 37, False, kleur=GEEL, tekst=WIT, midden=True, vul=zwart)
    d.rounded_rectangle((1534, 352, 1838, 484), 26, fill=GEEL)
    T(d, 1686, 392, "ヒンジ 4か所", 42, NACHT, 800, "mm")
    T(d, 1686, 446, "ボール 5か所", 42, NACHT, 800, "mm")
    bewaar(im, "gratis-vs-pro-ja-1920x1080.jpg")


def merk(im, d, x, y, k=1.0):
    """Icoon uit het Engelse beeld, naam en 無料."""
    ic = bron("ontwerp/gratis-extensions/beelden/gratis-preview-2-bends-r2-1920x1080.jpg").crop((96, 70, 160, 134))
    n = round(64 * k)
    m = Image.new("L", (256, 256), 0)
    ImageDraw.Draw(m).rounded_rectangle((3, 3, 252, 252), 56, fill=255)
    im.paste(ic.resize((n, n), Image.LANCZOS), (x, y), m.resize((n, n), Image.LANCZOS))
    f = L(42 * k, 700)
    tx = x + n + 16 * k
    d.text((tx, y + n * .5), "Click Joints", font=f, fill=CREME, anchor="lm")
    pil(d, tx + d.textlength("Click Joints", font=f) + 18 * k, y + n * .5 - 23 * k, "無料", 27 * k, hoog=1.7, dik=800)


def gratis_plaats():  # vierkant, robot met het gewricht van gratis 0.1.14 (linkerdeel van blank-vergelijk-r2-2400)
    v = bron("organisatie/codex/winkelbeelden/galerij-2212/blank-vergelijk-r2-2400.jpg").crop((92, 374, 1170, 1104))
    a = np.asarray(v).astype(float)
    kol = a[:, 500:512].mean(1)
    leeg = np.stack([np.convolve(np.pad(kol[:, i], 6, "edge"), np.ones(13) / 13, "valid") for i in range(3)], 1)
    rng = np.random.default_rng(2)
    a[:, :500] = leeg[:, None] + rng.normal(0, .6, (a.shape[0], 500, 1))
    over = np.linspace(0, 1, 24)[None, :, None]
    a[:, 500:524] = leeg[:, None] * (1 - over) + a[:, 500:524] * over
    v = Image.fromarray(np.uint8(np.clip(a + .5, 0, 255)))
    S, z = 1200, 1.42
    groot = v.resize((round(v.width * z), round(v.height * z)), Image.LANCZOS)
    im = Image.new("RGB", (S, S), v.getpixel((560, 2)))
    im.paste(groot, (S - groot.width + 85, S - groot.height))
    d = ImageDraw.Draw(im)
    knie = (S - groot.width + 85 + round(822 * z), S - groot.height + round(494 * z))
    inzet = bron("organisatie/codex/winkelbeelden/galerij-2212/blank-vergelijk-r2-2400.jpg").crop((130, 753, 450, 1073))
    D, x, y = 430, 50, 700
    d.line((x + D - 14, y + D * .38, knie[0] - 34, knie[1]), fill=GOUD, width=4)
    d.ellipse((knie[0] - 34, knie[1] - 34, knie[0] + 34, knie[1] + 34), outline=GOUD, width=4)
    m = Image.new("L", (D * 4, D * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, D * 4 - 1, D * 4 - 1), fill=255)
    im.paste(inzet.resize((D, D), Image.LANCZOS), (x, y), m.resize((D, D), Image.LANCZOS))
    d.ellipse((x - 3, y - 3, x + D + 3, y + D + 3), outline=GOUD, width=6)
    merk(im, d, 60, 52, 1.2)
    T(d, 56, 262, "曲げたい場所に", 88, CREME, 850)
    T(d, 58, 364, "ボールジョイント", 78, GOUD, 850)
    T(d, 60, 440, "ワンクリックで1か所ずつ", 44, CREME, 700)
    pil(d, 60, 486, "ボール 13 mm", 34, False, kleur=(140, 118, 160), vul=(20, 12, 28))
    pil(d, 60, 560, "クリアランス 0.20 mm", 34, False, kleur=(140, 118, 160), vul=(20, 12, 28))
    pil(d, 1030, 1124, "レンダー", 30, True, kleur=(28, 24, 36), tekst=CREME)
    bewaar(im, "gratis-plaats-ja-1200x1200.jpg")


def paar(W, H, x, y, breed, tussen):
    """Twee kaarten: heel figuur links, zelfde figuur in delen rechts, zelfde stand en schaal (pose-2112-kleur r2, huidige kit van 30 cm)."""
    map_ = "organisatie/codex/winkelbeelden/pose-2112-kleur/"
    g = Image.open(os.path.join(REPO, map_ + "Beweging-r2.gif"))
    g.seek(g.n_frames - 1)
    heel, los = g.convert("RGB").resize((1920, 1080), Image.LANCZOS), bron(map_ + "Gumroad-r2.jpg")
    im = Image.new("RGB", (W, H), NACHT)
    hoog = round(breed * 1056 / 806)
    gl = Image.new("L", (W, H), 0)
    ImageDraw.Draw(gl).ellipse((x, y, x + 2 * breed + tussen, y + hoog), fill=200)
    im.paste((58, 54, 116), mask=gl.filter(ImageFilter.GaussianBlur(130)))
    d = ImageDraw.Draw(im)
    mid = []
    for i, (b, x0) in enumerate(((heel, 962), (los, 1006))):
        wis(b, 1676, 40, 1888, 116)
        k = b.crop((x0, 12, x0 + 806, 1068)).resize((breed, hoog), Image.LANCZOS)
        m = Image.new("L", (breed * 3, hoog * 3), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, breed * 3 - 1, hoog * 3 - 1), 66, fill=255)
        kx = x + i * (breed + tussen)
        im.paste(k, (kx, y), m.resize((breed, hoog), Image.LANCZOS))
        d.rounded_rectangle((kx - 1, y - 1, kx + breed, y + hoog), 22, outline=(116, 111, 176), width=3)
        mid.append(kx + breed / 2)
    return im, *mid, y + hoog


def vroid():
    BRON1 = "元データ：opengameartの無料VRoidサンプルアバター（CC0、初期のVRoid Studioアルファ版）"
    KLEUR = "Blenderのレンダー画像。色はイメージで、STLに色は付きません。"
    # Pro, plek 2: vervangt "あなたのアバターを可動フィギュアに" (rok links, korte broek rechts)
    im, h, l, o = paar(1200, 1200, 40, 330, 548, 24)
    d = ImageDraw.Draw(im)
    d.text((46, 74), "Click Joints Pro", font=L(42, 700), fill=WIT, anchor="ls")
    T(d, 1158, 72, "レンダー画像", 34, LILA, 600, "rs")
    f = J(118, 850)
    T(d, 38, 206, "うちの子に、", 118, WIT, 850)
    T(d, 38 + d.textlength("うちの子に、", font=f) - 46, 206, "関節を。", 118, GEEL, 850)
    T(d, 44, 288, "肩は球体関節、ひじとひざはヒンジ", 52, LILA, 650)
    T(d, h, o + 50, "組み立てイメージ", 40, GEEL, 700, "ms")
    T(d, l, o + 50, "分解図", 40, GEEL, 700, "ms")
    T(d, 600, o + 102, "VRoidサンプルアバター（CC0）の例。結果はモデルによって違います。", 30, LILA, 500, "ms")
    bewaar(im, "wacht-op-render/pro-uchinoko-ja-1200x1200.jpg")
    # Gratis kit, vierkant
    im, h, l, o = paar(1200, 1200, 68, 342, 520, 24)
    d = ImageDraw.Draw(im)
    T(d, 60, 126, "無料のSTLで作る", 98, WIT, 850)
    T(d, 60, 240, "可動フィギュア", 98, GEEL, 850)
    pil(d, 68, 264, "10パーツ・関節9か所・30cm", 35, kleur=GEEL, tekst=NACHT)
    T(d, h, o + 48, "組み立てイメージ", 38, GEEL, 700, "ms")
    T(d, l, o + 48, "分解図", 38, GEEL, 700, "ms")
    T(d, 600, o + 92, KLEUR, 28, LILA, 500, "ms")
    T(d, 600, o + 128, BRON1, 22, GRIJS, 500, "ms")
    bewaar(im, "wacht-op-render/kit-ja-1200x1200.jpg")
    # Gratis kit, liggend
    im, h, l, o = paar(1920, 1080, 884, 200, 484, 24)
    d = ImageDraw.Draw(im)
    T(d, 86, 280, "無料のSTLで作る", 98, WIT, 850)
    T(d, 86, 398, "可動フィギュア", 98, GEEL, 850)
    T(d, 90, 486, "VRoidのサンプルアバターを、Click Joints Proで", 33, LILA, 500)
    T(d, 90, 536, "関節付きのSTLパーツに分けました。", 33, LILA, 500)
    pil(d, 90, 584, "10パーツ・関節9か所・30cm", 36, kleur=GEEL, tekst=NACHT)
    pil(d, 90, 668, "ボールジョイント：首・肩", 33, False, kleur=GEEL, tekst=WIT)
    pil(d, 90, 746, "ヒンジ：ひじ・ひざ・股関節", 33, False, kleur=GEEL, tekst=WIT)
    T(d, h, o + 56, "組み立てイメージ", 40, GEEL, 700, "ms")
    T(d, l, o + 56, "分解図", 40, GEEL, 700, "ms")
    T(d, 90, 986, KLEUR, 27, LILA, 500)
    T(d, 90, 1028, BRON1, 23, GRIJS, 500)
    bewaar(im, "wacht-op-render/kit-ja-1920x1080.jpg")


def wacht():  # tekst klaar; render toont nog gratis 0.1.3 (lange hals)
    b = "ontwerp/gratis-extensions/beelden/gratis-preview-%s-r2-1920x1080.jpg"
    for naam, uit in (("2-bends", "gratis-buigen"), ("3-te-ver", "gratis-rood")):
        rood = naam[0] == "3"
        im = bron(b % naam)
        wis(im, 84, 60, 560, 144)
        wis(im, 84, 160, 1090, 530 if rood else 560)
        if rood:
            wis(im, 604, 868, 1066, 966)
            wis(im, 1612, 926, 1880, 992)
            wis(im, 1504, 939, 1612, 992)
        d = ImageDraw.Draw(im)
        merk(im, d, 96, 70)
        if not rood:
            T(d, 90, 262, "どこまで曲がるか、", 88, CREME, 850)
            T(d, 90, 372, "角度でわかる", 88, GOUD, 850)
            T(d, 96, 444, "プリント前に、自分のモデルで計測", 40, ZACHT, 500)
            pil(d, 96, 478, "可動域 ±20°", 46, False, vul=(22, 14, 30))
        else:
            T(d, 90, 262, "曲げすぎると", 88, CREME, 850)
            T(d, 90, 372, "赤くなる", 88, ROOD, 850)
            T(d, 96, 434, "何度オーバーしたかも表示", 40, ZACHT, 500)
            pil(d, 96, 450, "限界を15°オーバー", 40, False, kleur=ROOD, tekst=ROOD, vul=(22, 14, 30))
            T(d, 614, 904, "分解表示（Exploded view）", 32, CREME)
            T(d, 614, 950, "ぶつかる面が赤で表示されます", 32, ZACHT, 500)
            T(d, 1862, 978, "15°オーバー", 48, ROOD, 800, "rs", 5)
        bewaar(im, f"wacht-op-render/{uit}-ja-1920x1080.jpg")


if __name__ == "__main__":
    for f in ([globals()[n] for n in sys.argv[2:]] or (pro_delen, pro_scherm, gratis_pro, gratis_plaats, vroid, wacht)):
        f()
