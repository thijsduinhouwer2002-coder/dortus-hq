"""Zet de losse renders om in de beelden voor site, BOOTH en YouTube. Draait zonder Blender (Pillow).
  python3 samenstellen.py proef <rendermap> <uitmap>          contactbladen: 3 achtergronden naast elkaar, 2 uitsneden onder elkaar
  python3 samenstellen.py proef2 <rendermap> <uitmap>         alleen de sfeerbeelden, twee belichtingen naast elkaar, met gemeten overbelichting
  python3 samenstellen.py groot <rendermap> <uitmap>          de echte bestanden, met naam en maat zoals op de pagina's
Lettertypen: INTER (map met Inter-*.otf of ttf) en CJK (Noto Sans CJK Bold)."""
import os, sys
import numpy as np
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


def rond(b, im, mid, r, kl, dx=0.):
    q = im.width * .13; im = im.crop((round(q + dx * im.width), round(q), round(im.width - q + dx * im.width), round(im.height - q)))      # handen groter in het rondje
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
    """De vingers groot in beeld; links in het rondje de nagemaakte stand met ruimte ertussen."""
    b = I["mini"].resize((1280, 720), L); d = ImageDraw.Draw(b); rond(b, I["zweven"], (222, 372), 176, (255, 104, 92), .12)
    for x, y, t, g, kl in ((222, 128, "FLOATING", 64, (255, 160, 148)), (860, 92, "TOUCHING", 104, (156, 255, 190)), (222, 596, "recreated", 30, (255, 255, 255)), (1205, 696, "3D render", 24, (255, 255, 255))): woord(d, (x, y), t, "en", g, kl, 700, stroke_width=max(2, g // 9), stroke_fill=(10, 16, 30))
    return b


def booth(I, kop):
    b = I["hf-vierkant"].resize((1200, 1200), L)
    if kop:
        d = ImageDraw.Draw(b); woord(d, (600, 78), "うちの子2人の手が、", "ja", 76, CREME, 1120, stroke_width=6, stroke_fill=INKT); woord(d, (600, 180), "ちゃんと触れる", "ja", 100, CREME, 1120, stroke_width=7, stroke_fill=INKT)
        woord(d, (600, 1140), "無料のBlenderアドオン", "ja", 50, CREME, 1000, stroke_width=5, stroke_fill=INKT); woord(d, (1184, 1186), "3Dレンダー", "ja", 22, CREME, 300, "rb", stroke_width=2, stroke_fill=INKT)
    return b


def vierkant(b, kop):
    """Liggend beeld op een vierkant doek met een Japanse kop, voor BOOTH."""
    v = Image.new("RGB", (1200, 1200), CREME); h = round(1200 * b.height / b.width); y = 150 + (1200 - 150 - 50 - h) // 2; v.paste(b.resize((1200, h), L), (0, y)); d = ImageDraw.Draw(v); woord(d, (600, 78), kop, "ja", 64, INKT, 1120); woord(d, (1184, 1186), "3Dレンダー", "ja", 22, INKT, 300, "rb"); return v


def vijf(I): return I["highfive"].resize((1200, 630), L)


SETS = {"high-five": vijf, "high-five-breed": lambda I: I["hf-breed"], "booth-hoofd": lambda I: booth(I, True), "handen-vast": lambda I: held(I, True), "miniatuur": mini, "start-na": lambda I: start(I, "en"), "zweven-raken": lambda I: zweef(I, "en"), "zes-houdingen": lambda I: vakken(I, "en")}


class Lader(dict):
    """Laadt een render pas als een beeld hem nodig heeft. naam -> bestandsnaam."""
    def __init__(s, map_, naam): s.map, s.naam = map_, naam
    def __missing__(s, n): s[n] = laad(s.map, n, s.naam(n)); return s[n]


def meet(i):
    """Procent van het figuur boven 250: in minstens een kleur, en in alle drie. Figuur = alles wat niet blauwgroen is; het donkere haar van D valt deels weg, dus het getal is eerder te hoog dan te laag."""
    a = np.asarray(i.convert("RGB")).astype(int); f = ~((a[..., 1] > a[..., 0] * 1.18) & (a[..., 2] > a[..., 0] * 1.18) & (abs(a[..., 1] - a[..., 2]) < 40)); n = max(1, f.sum())
    return 100 * ((a.max(2) > 250) & f).sum() / n, 100 * ((a.min(2) > 250) & f).sum() / n


def laad(pad, naam, bestand):
    p = f"{pad}/{bestand}"
    if not os.path.exists(p): raise SystemExit(f"FOUT: {p} ontbreekt")
    i = Image.open(p).convert("RGB"); w, h = plan.BEELD[naam]["px"]
    if abs(i.width / i.height - w / h) > .02: raise SystemExit(f"FOUT: {p} heeft verhouding {i.size}, verwacht {w}x{h}")
    return i


def blad(naam, T, per, U, w):
    h = round(w * T[0][1].height / T[0][1].width); b = Image.new("RGB", (per * (w + 10) - 10, -(-len(T) // per) * (h + 34)), (30, 30, 34)); d = ImageDraw.Draw(b)
    for k, (t, i) in enumerate(T): x, y = k % per * (w + 10), k // per * (h + 34); d.text((x + 6, y + 17), f"{naam}: {t}", font=F("en", 18), fill="white", anchor="lm"); b.paste(i.resize((w, h), L), (x, y + 34))
    b.save(f"{U}/blad-{naam}.jpg", quality=90); print("[blad]", naam, b.size, flush=True)


def proef(R, U):
    l = plan.keus("")[1]; best = lambda a, u: Lader(R, lambda n: plan.bestand(n, "proef", (a, u if plan.BEELD[n]["wijd"] != plan.BEELD[n]["dicht"] else "wijd", l)))
    for naam, maak in SETS.items(): blad(naam, [(f"{a}, {u}", maak(best(a, u))) for u in plan.UITSNEDE for a in plan.ACHTER], 3, U, 620)


def proef2(R, U, keus):
    a, _, u = plan.keus(keus); V = {l: Lader(R, lambda n, l=l: plan.bestand(n, "proef2", (a, u[n], l))) for l in plan.LICHT}; regels = []
    for l, I in V.items():
        for n in plan.PROEF2: m = meet(I[n]); regels.append(f"{n:12} {l:8} boven 250: {m[0]:.2f}% in een kleur, {m[1]:.2f}% helemaal wit" + ("" if m[0] <= 1 else "   TE LICHT"))
    print("\n".join(regels)); open(f"{U}/meting.txt", "w").write("\n".join(regels) + "\n")
    for naam in ("high-five", "high-five-breed", "booth-hoofd", "handen-vast", "miniatuur"): blad(naam, [(l, SETS[naam](I)) for l, I in V.items()], 2, U, 900)


def groot(R, U):
    I = Lader(R, lambda n: plan.bestand(n, "groot", None)); uit = {
        "site/touch/high-five.jpg": vijf(I), "site/touch/holding-hands.jpg": held(I, True), "site/touch/help/start-and-result-og.jpg": start(I, "en").resize((1200, 630), L),
        "booth/1-hoofdbeeld.jpg": booth(I, True), "booth/2-start-en-resultaat.jpg": vierkant(start(I, "ja"), "ボタンを1回押すだけ"), "booth/3-zweven-en-raken.jpg": vierkant(zweef(I, "ja"), "浮いていた手が、触れる"), "booth/4-handen-vast.jpg": vierkant(held(I, True), "手をつなぐポーズも"), "booth/5-zes-houdingen.jpg": vierkant(vakken(I, "ja"), "6つのポーズと、テストの結果"),
        "youtube/miniatuur.jpg": mini(I), "keuze/high-five-1280x720.jpg": I["hf-breed"].resize((1280, 720), L), "keuze/high-five-1200x1200.jpg": booth(I, False), "keuze/handen-vast-zonder-rondje.jpg": held(I, False)}
    for t, q in (("en", ""), ("ja", "-ja")): uit |= {f"site/touch/start-and-result{q}.jpg": start(I, t), f"site/touch/floating-and-touching{q}.jpg": zweef(I, t), f"site/touch/six-poses{q}.jpg": vakken(I, t)}
    for n, b in uit.items():
        os.makedirs(os.path.dirname(f"{U}/{n}"), exist_ok=True); b.save(f"{U}/{n}", quality=88, optimize=True, progressive=True); print("[uit]", n, b.size, os.path.getsize(f"{U}/{n}") // 1024, "kB")
    regels = [f"{n:12} boven 250: {m[0]:.2f}% in een kleur, {m[1]:.2f}% helemaal wit" + ("" if m[0] <= 1 else "   TE LICHT") for n in plan.BEELD for m in [meet(I[n])]]; print("\n".join(regels)); open(f"{U}/meting.txt", "w").write("\n".join(regels) + "\n")


if __name__ == "__main__":
    soort, R, U = sys.argv[1:4]; os.makedirs(U, exist_ok=True); {"proef": proef, "proef2": lambda R, U: proef2(R, U, sys.argv[4] if len(sys.argv) > 4 else ""), "groot": groot}[soort](R, U)
