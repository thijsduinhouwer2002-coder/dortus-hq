"""Gratis Click Joints: "Zie hoe ver het buigt" en "Te ver wordt rood", Japans en Engels (V4, 22 dec 2026).
Tekstloze renders van Codex met gratis 0.1.14 (winkelbeelden/free-014-2212). De gradenboog staat op de punten uit previews.json
(boog_dij: dezelfde meting als de add-on, getekend vanaf het bovenbeen). Rood in de cirkel is het materiaal van de add-on, niet bijgekleurd.

    python buigen.py <NotoSansJP.ttf>
"""
import json

from maak import *  # noqa: F403

MAP = "organisatie/codex/winkelbeelden/free-014-2212/"
M = json.load(open(os.path.join(REPO, MAP, "previews.json"), encoding="utf-8"))
INTER = os.path.join(REPO, "../dortus-site/assets/fonts/inter-latin-wght-normal.woff2")
VAK = (20, 12, 28)
assert M["gewricht"]["bends"] == 20 and M["rood"]["pose"] == 35 and M["boog"]["rode_vlakken"] == 0 and M["rood"]["rode_vlakken"] > 0


def I(px, dik=600):  # noqa: E743
    f = ImageFont.truetype(INTER, round(px))
    f.set_variation_by_axes([dik])
    return f


def render(naam):
    im = Image.new("RGBA", (1920, 1080), (4, 2, 9, 255))
    im.alpha_composite(Image.open(os.path.join(REPO, MAP, f"pv-{naam}-render.png")).convert("RGBA"))
    return im


def boog(im, b, extra):
    """Gradenboog in de stijl van de add-on, drie keer zo groot getekend en verkleind voor gladde lijnen."""
    k, c = 3, b["centrum"]
    p = lambda q: (q[0] * k, q[1] * k)  # noqa: E731
    laag = Image.new("RGBA", (1920 * k, 1080 * k))
    d = ImageDraw.Draw(laag)
    vlak = Image.new("RGBA", laag.size)
    v = ImageDraw.Draw(vlak)
    v.polygon([p(q) for q in [c] + b["boog"]], fill=(150, 146, 160, 95))
    if b["voorbij"]:
        v.polygon([p(q) for q in [c] + b["rood_vlak"]], fill=(*ROOD, 135))
    lijnen = [([c, b["as_eind"]], (205, 205, 210), 5), ([c, b["grens_eind"]], (255, 255, 255), 7), (b["boog"], (255, 255, 255), 7)]
    for g, a, _ in b["streepjes"]:
        r = np.array(a) - np.array(c)
        lijnen.append(([a, list(np.array(a) + r / np.hypot(*r) * (30 if g % 10 == 0 else 17))], (255, 255, 255), 5))
    lijnen.append(([c, b["pose_eind"]], ROOD if b["voorbij"] else (255, 255, 255), 9))
    for rand in (6, 0):
        for pts, kl, br in lijnen:
            d.line([p(q) for q in pts], fill=(0, 0, 0) if rand else kl, width=(br + rand) * k, joint="curve")
    for x in (vlak, laag):
        im.alpha_composite(x.resize((1920, 1080), Image.LANCZOS))
    d = ImageDraw.Draw(im)
    x, y = (c[i] + (b["grens_eind"][i] - c[i]) * 1.42 for i in (0, 1))
    d.text((x - 20, y), "20°", font=I(60, 800), fill=CREME, anchor="rm", stroke_width=6, stroke_fill=(0, 0, 0))
    if b["voorbij"]:
        s, f = extra
        d.text((1864, 972), s, font=f, fill=ROOD, anchor="rs", stroke_width=6, stroke_fill=(0, 0, 0))


def kop(im, ja, r1, r2, kleur, sub, voet):
    d = ImageDraw.Draw(im)
    ic = bron("ontwerp/gratis-extensions/beelden/gratis-preview-2-bends-r2-1920x1080.jpg").crop((96, 70, 160, 134))
    m = Image.new("L", (256, 256), 0)
    ImageDraw.Draw(m).rounded_rectangle((3, 3, 252, 252), 56, fill=255)
    im.paste(ic, (90, 54), m.resize((64, 64), Image.LANCZOS))
    f = L(42, 700)
    d.text((170, 86), "Click Joints", font=f, fill=CREME, anchor="lm")
    x, fp = 170 + d.textlength("Click Joints", font=f) + 20, J(27, 800) if ja else I(27, 800)
    s = "無料" if ja else "FREE"
    w = d.textlength(s, font=fp) + 32
    d.rounded_rectangle((x, 63, x + w, 109), 23, fill=GOUD)
    d.text((x + w / 2, 87), s, font=fp, fill=PRUIM, anchor="mm")
    fk = J(106, 850) if ja else L(122)
    d.text((86 if ja else 84, 246), r1, font=fk, fill=CREME, anchor="ls")
    d.text((86 if ja else 84, 368), r2, font=fk, fill=kleur, anchor="ls")
    d.text((90, 440), sub, font=J(44, 600) if ja else I(44), fill=ZACHT, anchor="ls")
    d.text((90, 1040), voet, font=J(32, 600) if ja else I(32), fill=ZACHT, anchor="ls")
    return d


VOET = {"ja": "レンダー画像。角度はこのサンプルの例で、モデルによって違います。", "en": "Render. Angles are for this sample and vary by model."}

for taal in ("ja", "en"):
    ja = taal == "ja"
    im = render("boog")
    boog(im, M["boog"]["boog_dij"], None)
    d = kop(im, ja, *(("どこまで曲がるか、", "角度でわかる") if ja else ("See how far", "it bends")), GOUD,
            "プリント前に、自分のモデルで計測" if ja else "Measured on your model, before you print.", VOET[taal])
    d.rounded_rectangle((90, 520, 730, 880), 40, fill=VAK, outline=GOUD, width=5)
    d.text((410, 600), "このボールジョイントの可動域" if ja else "This ball joint bends", font=J(41, 700) if ja else I(48, 700), fill=CREME, anchor="mm")
    d.text((420, 752), "±20°", font=L(190), fill=GOUD, anchor="mm")
    bewaar(im, f"gratis-buigen-{taal}-1920x1080.jpg")

    im = render("rood")
    boog(im, M["rood"]["boog_dij"], ("15°オーバー", J(54, 800)) if ja else ("+15° past limit", I(52, 800)))
    d = kop(im, ja, *(("曲げすぎると", "赤くなる") if ja else ("Too far?", "It turns red.")), ROOD,
            "何度オーバーしたかも表示" if ja else "And you see by how much.", VOET[taal])
    D, x, y = 470, 90, 500
    rp = np.array(M["rood"]["rood_px"]).mean(0)
    d.line((x + D - 16, y + D * .36, rp[0] - 24, rp[1]), fill=CREME, width=4)
    d.ellipse((rp[0] - 24, rp[1] - 24, rp[0] + 24, rp[1] + 24), outline=CREME, width=5)
    z = render("zoom").crop((720, 340, 1170, 790)).resize((D, D), Image.LANCZOS)
    m = Image.new("L", (D * 4, D * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, D * 4 - 1, D * 4 - 1), fill=255)
    im.paste(z, (x, y), m.resize((D, D), Image.LANCZOS))
    d.ellipse((x - 4, y - 4, x + D + 4, y + D + 4), outline=CREME, width=7)
    for i, s in enumerate(("分解表示（Exploded view）", "ぶつかる部分を", "赤で表示") if ja else ("Exploded view:", "red marks where", "the parts collide")):
        d.text((x + D + 44, 790 + 54 * i), s, font=(J(40, 800 if i == 0 else 500) if ja else I(42, 800 if i == 0 else 500)), fill=ZACHT if i else CREME, anchor="ls")
    bewaar(im, f"gratis-rood-{taal}-1920x1080.jpg")
