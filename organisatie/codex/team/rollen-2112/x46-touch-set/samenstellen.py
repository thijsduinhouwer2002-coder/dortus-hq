"""Zet de losse renders om in de beelden voor site, BOOTH en YouTube. Draait zonder Blender (Pillow).
  python3 samenstellen.py proef <rendermap> <uitmap>          contactbladen: 3 achtergronden naast elkaar, 2 uitsneden onder elkaar
  python3 samenstellen.py groot <rendermap> <uitmap>          de echte bestanden, met naam en maat zoals op de pagina's
Lettertypen: INTER (map met Inter-*.otf of ttf) en CJK (Noto Sans CJK Bold)."""
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont
import plan
INTER = os.environ.get("INTER", "/usr/share/fonts/opentype/inter/Inter-Bold.otf"); CJK = os.environ.get("CJK", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc")
CREME, INKT, ROOD, GROEN = (255, 248, 238), (24, 33, 52), (178, 52, 42), (22, 110, 66); L = Image.LANCZOS
TEKST = {
    "en": dict(start="As imported", na="After one press", zweef="Floating (recreated)", raak="Touching", vak=dict(handhold="Holding hands", handshake="Handshake", highfive="High five", punch="Caught punch", hug="Hug (hit and miss)", shoulder="Arm on shoulder: goes wrong")),
    "ja": dict(start="読み込んだまま", na="ボタンを1回押したあと", zweef="浮いている手（再現）", raak="触れている手", vak=dict(handhold="手をつなぐ", handshake="握手", highfive="ハイタッチ", punch="パンチを受け止める", hug="ハグ（失敗することも）", shoulder="肩に腕を回す：失敗例")),
}
F = lambda taal, g: ImageFont.truetype(CJK if taal == "ja" else INTER, max(8, round(g)))


def woord(d, xy, t, taal, g, kl, breed, an="mm", **k):
    while g > 8 and d.textlength(t, font=F(taal, g)) > breed: g -= 1
    d.text(xy, t, font=F(taal, g), fill=kl, anchor=an, **k)


def rij(beelden, woorden, kleuren, taal, breed, hoogte, strook):
    """Beelden naast elkaar op gelijke hoogte, woorden eronder; altijd precies breed x hoogte."""
    h = hoogte - strook; g = max(3, breed // 200); s = (breed - g * (len(beelden) - 1)) / sum(i.width / i.height for i in beelden); b = Image.new("RGB", (breed, hoogte), CREME); d = ImageDraw.Draw(b); x = 0.
    for k, (i, t, kl) in enumerate(zip(beelden, woorden, kleuren)):
        w = round(s * i.width / i.height); w = breed - round(x) if k == len(beelden) - 1 else w; q = max(w / i.width, h / i.height); bw, bh = w / q, h / q
        b.paste(i.resize((w, h), L, box=((i.width - bw) / 2, (i.height - bh) / 2, (i.width + bw) / 2, (i.height + bh) / 2)), (round(x), 0)); woord(d, (x + w / 2, h + strook / 2), t, taal, strook * .5, kl, w * .92); x += w + g
    return b


def rond(b, im, mid, r, kl):
    q = im.width * .13; im = im.crop((round(q), round(q), round(im.width - q), round(im.height - q)))      # handen groter in het rondje
    z = 3; m = Image.new("L", (2 * r * z,) * 2); ImageDraw.Draw(m).ellipse((0, 0, 2 * r * z - 1, 2 * r * z - 1), fill=255); m = m.resize((2 * r, 2 * r), L); q = max(4, r // 18); R = r + q
    n = Image.new("L", (2 * R * z,) * 2); ImageDraw.Draw(n).ellipse((0, 0, 2 * R * z - 1, 2 * R * z - 1), fill=255); b.paste(kl, (mid[0] - R, mid[1] - R), n.resize((2 * R, 2 * R), L)); b.paste(im.resize((2 * r, 2 * r), L), (mid[0] - r, mid[1] - r), m)


def held(I, lens):
    b = I["held"].resize((1200, 630), L)
    if lens: rond(b, I["raken"], (1040, 410), 140, CREME)
    return b


def vakken(I, taal, breed=1800):
    c = breed // 3; s = c // 8; b = Image.new("RGB", (breed, 2 * (c + s)), CREME); d = ImageDraw.Draw(b)
    for k, (p, t) in enumerate(TEKST[taal]["vak"].items()):
        x, y = k % 3 * c, k // 3 * (c + s); b.paste(I["vak-" + p].resize((c - 6, c - 6), L), (x + 3, y + 3)); woord(d, (x + c / 2, y + c + s / 2 - 2), t, taal, s * .5, ROOD if p == "shoulder" else INKT, c * .94)
    return b


def start(I, taal, breed=1600, hoogte=840): w = TEKST[taal]; return rij([I["start"], I["resultaat"]], [w["start"], w["na"]], [INKT, GROEN], taal, breed, hoogte, hoogte // 12)
def zweef(I, taal, breed=1600): w = TEKST[taal]; return rij([I["zweven"], I["raken"]], [w["zweef"], w["raak"]], [ROOD, GROEN], taal, breed, round(breed * .56), round(breed * .06))


def mini(I):
    b = I["mini"].resize((1280, 720), L); d = ImageDraw.Draw(b)
    rond(b, I["zweven"], (180, 360), 150, (255, 104, 92)); rond(b, I["raken"], (1085, 380), 178, (84, 222, 136))
    for x, y, t, g, kl in ((180, 150, "FLOATING", 56, (255, 160, 148)), (1085, 136, "TOUCHING", 66, (156, 255, 190)), (180, 556, "recreated", 28, (255, 255, 255)), (1205, 696, "3D render", 24, (255, 255, 255))): woord(d, (x, y), t, "en", g, kl, 400, stroke_width=max(2, g // 9), stroke_fill=(10, 16, 30))
    return b


def booth(I, kop):
    b = I["vierkant"].resize((1200, 1200), L)
    if kop:
        d = ImageDraw.Draw(b); woord(d, (600, 92), "うちの子2人の手が、", "ja", 84, CREME, 1120, stroke_width=6, stroke_fill=INKT); woord(d, (600, 200), "ちゃんと触れる", "ja", 104, CREME, 1120, stroke_width=7, stroke_fill=INKT)
        woord(d, (600, 1150), "無料のBlenderアドオン", "ja", 46, CREME, 1000, stroke_width=4, stroke_fill=INKT); woord(d, (1184, 1186), "3Dレンダー", "ja", 22, CREME, 300, "rb", stroke_width=2, stroke_fill=INKT)
    return b


def vierkant(b, kop):
    """Liggend beeld op een vierkant doek met een Japanse kop, voor BOOTH."""
    v = Image.new("RGB", (1200, 1200), CREME); h = round(1200 * b.height / b.width); y = 150 + (1200 - 150 - 50 - h) // 2; v.paste(b.resize((1200, h), L), (0, y)); d = ImageDraw.Draw(v); woord(d, (600, 78), kop, "ja", 64, INKT, 1120); woord(d, (1184, 1186), "3Dレンダー", "ja", 22, INKT, 300, "rb"); return v


SETS = {"held": lambda I: held(I, False), "held-rondje": lambda I: held(I, True), "booth-hoofd": lambda I: booth(I, True), "miniatuur": mini, "start-na": lambda I: start(I, "en"), "zweven-raken": lambda I: zweef(I, "en"), "high-five": lambda I: I["highfive"], "zes-houdingen": lambda I: vakken(I, "en")}


def laad(pad, naam):
    p = f"{pad}/{naam}.jpg"
    if not os.path.exists(p): raise SystemExit(f"FOUT: {p} ontbreekt")
    i = Image.open(p).convert("RGB"); w, h = plan.BEELD[naam.split("__")[0]]["px"]
    if abs(i.width / i.height - w / h) > .02: raise SystemExit(f"FOUT: {p} heeft verhouding {i.size}, verwacht {w}x{h}")
    return i


def proef(R, U):
    for naam, maak in SETS.items():
        T = []
        for u in plan.UITSNEDE:
            for a in plan.ACHTER: T.append((f"{a}, {u}", maak({n: laad(R, f"{n}__{a}__{u}" if w["wijd"] != w["dicht"] else f"{n}__{a}__wijd") for n, w in plan.BEELD.items()})))
        w = 620; h = round(w * T[0][1].height / T[0][1].width); b = Image.new("RGB", (3 * w + 20, 2 * (h + 34)), (30, 30, 34)); d = ImageDraw.Draw(b)
        for k, (t, i) in enumerate(T): x, y = k % 3 * (w + 10), k // 3 * (h + 34); d.text((x + 6, y + 17), f"{naam}: {t}", font=F("en", 18), fill="white", anchor="lm"); b.paste(i.resize((w, h), L), (x, y + 34))
        b.save(f"{U}/blad-{naam}.jpg", quality=88); print("[blad]", naam, b.size)


def groot(R, U):
    I = {n: laad(R, n) for n in plan.BEELD}; uit = {
        "site/touch/holding-hands.jpg": held(I, True), "site/touch/high-five.jpg": I["highfive"].resize((1200, 800), L), "site/touch/help/start-and-result-og.jpg": start(I, "en").resize((1200, 630), L),
        "booth/1-hoofdbeeld.jpg": booth(I, True), "booth/2-start-en-resultaat.jpg": vierkant(start(I, "ja"), "ボタンを1回押すだけ"), "booth/3-zweven-en-raken.jpg": vierkant(zweef(I, "ja"), "浮いていた手が、触れる"), "booth/4-high-five.jpg": vierkant(I["highfive"], "ハイタッチも"), "booth/5-zes-houdingen.jpg": vierkant(vakken(I, "ja"), "6つのポーズと、テストの結果"),
        "youtube/miniatuur.jpg": mini(I), "keuze/held-zonder-rondje.jpg": held(I, False), "keuze/booth-zonder-tekst.jpg": booth(I, False)}
    for t, q in (("en", ""), ("ja", "-ja")): uit |= {f"site/touch/start-and-result{q}.jpg": start(I, t), f"site/touch/floating-and-touching{q}.jpg": zweef(I, t), f"site/touch/six-poses{q}.jpg": vakken(I, t)}
    for n, b in uit.items():
        os.makedirs(os.path.dirname(f"{U}/{n}"), exist_ok=True); b.save(f"{U}/{n}", quality=86, optimize=True, progressive=True); print("[uit]", n, b.size, os.path.getsize(f"{U}/{n}") // 1024, "kB")


if __name__ == "__main__":
    soort, R, U = sys.argv[1:4]; os.makedirs(U, exist_ok=True); {"proef": proef, "groot": groot}[soort](R, U)
