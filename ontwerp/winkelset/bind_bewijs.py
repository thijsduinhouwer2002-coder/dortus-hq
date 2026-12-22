"""De drie bewijsbeelden van Click Bind in de winkelstijl (1920x1080). Alleen opmaak: de figuren op beeld 4 en 5 zijn uitsneden van de bestaande echte
renders in producten/bind-to-rig/winkel, onbewerkt; beeld 3 gebruikt bind-voor en bind-na uit gumroad_rest.sh. Tekst en cijfers zijn die van 16 dec; beeld 3 noemt geen getal en kijkt in bind-meting.json of "most" en "none" kloppen.
  python3 bind_bewijs.py [uitmap]      zonder bind-voor/bind-na of zonder passende meting slaat het beeld 3 over (uitgang 1)"""
import json, os, sys
from pathlib import Path
import opmaak as O
from PIL import Image, ImageDraw
HIER = Path(__file__).resolve().parent; OUD = HIER.parents[1] / "producten" / "bind-to-rig" / "winkel"; REST = Path(os.environ.get("REST") or HIER.parents[2] / "dortus-uitgaven" / "winkelset-2212" / "gumroad-rest")
UIT = Path(sys.argv[1]) if len(sys.argv) > 1 else REST / "winkel"; UIT.mkdir(parents=True, exist_ok=True)
W, H, M = 1920, 1080, 72; KOP = O.kopletter("en"); B = O.labelletter("a"); ROOD, GROEN = (255, 122, 110), (73, 237, 207)
def begin(kop, goud):
    im = Image.new("RGB", (W, H), O.NACHT); laag = O.Laag(W, H); laag.merk(M, 50, 40); laag.tekst(M + 55, 83, "Click Bind", KOP, 36, O.WIT)
    x, voor, na = M, *kop.split(goud)
    for deel, k in ((voor, O.WIT), (goud, O.GOUD), (na, O.WIT)):
        if deel: laag.tekst(x, 200, deel, KOP, 78, k); x += KOP.breedte(deel, 78)
    if x > W - M: raise SystemExit(f"kop te breed: {kop}")
    return im, laag
def plak(im, bron, vak, x, y, b, h):
    """Uitsnede `vak` van een bestaand beeld, passend in b x h met zijn eigen achtergrond eromheen. Nooit vervormd."""
    s = Image.open(bron).convert("RGB").crop(vak); f = min(b / s.width, h / s.height); grond = Image.new("RGB", (b, h), s.getpixel((3, 3))); s = s.resize((round(s.width * f), round(s.height * f)), Image.LANCZOS)
    grond.paste(s, ((b - s.width) // 2, (h - s.height) // 2)); m = Image.new("L", (b * 4, h * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, b * 4 - 1, h * 4 - 1), 72, fill=255); im.paste(grond, (x, y), m.resize((b, h), Image.LANCZOS))
def regels(laag, x, y, rij, breed=10 ** 6):
    for t, maat, kleur in rij:   # breekt vanzelf af op `breed`
        r = ""
        for w in [*t.split(" "), None]:
            if w is not None and (not r or B.breedte(f"{r} {w}", maat) <= breed): r = f"{r} {w}".strip(); continue
            laag.tekst(x, y, r, B, maat, kleur); y += round(maat * 1.45); r = w
    return y
def klaar(im, laag, naam): im.paste(laag.b, (0, 0), laag.b); im.save(UIT / naam, quality=93, subsampling=0, optimize=True); print("goed", UIT / naam)
def bewijs4():
    im, l = begin("Fingers that follow their bones.", "follow"); plak(im, OUD / "4-handen.jpg", (0, 150, 1920, 907), M, 250, W - 2 * M, 700)
    regels(l, M, 1010, [("AvatarSample_D, Fine hands on, fingers bent in Pose Mode. Check both hands.   3D render", 28, O.STIL)]); klaar(im, l, "bind-4-handen-en-1920x1080.jpg")
def bewijs5():
    im, l = begin("Good to know before you start.", "Good to know"); b = (W - 2 * M - 40) // 2; x2 = M + b + 40; plak(im, OUD / "5-grenzen.jpg", (0, 150, 955, 1070), M, 350, b, 600); plak(im, OUD / "5-grenzen.jpg", (965, 300, 1915, 860), x2, 350, b, 600)
    regels(l, M, 285, [("Limit: shoe and knee deform", 38, ROOD), ("Click Bind, deep knee bend (close-up: the shoe)", 25, O.STIL)]); regels(l, x2, 285, [("Clean mesh: both work", 38, GROEN), ("CesiumMan, vertices without weight: 0 and 0", 25, O.STIL)])
    for i, t in enumerate(("Automatic Weights", "Click Bind")): m = 27; bt = B.breedte(t, m) + 34; cx = x2 + b * (.26 + .47 * i); l.vak(cx - bt / 2, 372, bt, 46, 14, (14, 19, 27, 224)); l.tekst(cx - bt / 2 + 17, 404, t, B, m, O.WIT)
    regels(l, x2, 1000, [("On clean meshes, try Automatic Weights first.", 28, O.WIT), ("CesiumMan by Cesium, CC BY 4.0 (Khronos glTF samples)", 22, O.STIL)]); regels(l, M, 1000, [("AvatarSample_D (VRoid, CC0). 3D render", 25, O.STIL)]); klaar(im, l, "bind-5-grenzen-en-1920x1080.jpg")
def bewijs3():
    p = [REST / "renders" / f"bind-{n}.png" for n in ("voor", "na")]; mp = REST / "figuren" / "bind-meting.json"
    if not all(q.exists() for q in (*p, mp)): print("OVERGESLAGEN beeld 3: draai eerst gumroad_rest.sh vol bind"); return 1
    d = json.loads(mp.read_text(encoding="utf-8")); cijfers = (d["punten"], d["automatic_weights"]["leeg"], d["knop"]["leeg"])
    punten, voor, na = cijfers
    if punten != 25152 or na or voor < .8 * punten: print(f"OVERGESLAGEN beeld 3: meting {cijfers} past niet bij de tekst"); return 1
    im, l = begin("The arm follows the bone.", "follows"); b = 540
    for i, (q, t) in enumerate(zip(p, ("Automatic Weights", "Click Bind"))):
        s = Image.open(q); x = M + i * (b + 24); u, v = s.width * .15, s.height * .125; plak(im, q, tuple(round(z) for z in (u, v, s.width - u, v + (s.width - 2 * u) * 720 / b)), x, 250, b, 720); m = 28; bt = B.breedte(t, m) + 36; l.vak(x + 18, 268, bt, 50, 15, (14, 19, 27, 224)); l.tekst(x + 36, 302, t, B, m, O.WIT)
    x = M + 2 * (b + 24) + 30; br = W - M - x
    regels(l, x, 290, [("Vertices without weight", 34, O.WIT)], br); regels(l, x, 370, [("Automatic Weights", 28, O.STIL)], br); l.tekst(x, 440, "Most of them", KOP, 62, ROOD); regels(l, x, 482, [("Blender: “Bone Heat Weighting: failed to find solution for one or more bones”", 24, ROOD)], br)
    regels(l, x, 600, [("Click Bind", 28, O.STIL)], br); l.tekst(x, 670, "None", KOP, 62, GROEN)
    y = regels(l, x, 740, [("AvatarSample_D (VRoid, CC0), T-pose. Blender 5.3.0, glTF import, bone heuristic TEMPERANCE. Original weights removed, then each method once on the same rig. The gold lines show the arm bones.", 22, O.STIL)], br)
    y = regels(l, x, y + 16, [("A weight on every vertex does not guarantee a good pose.", 24, O.WIT), ("3D render", 22, O.STIL)], br)
    if y > H - 20: raise SystemExit("tekst van beeld 3 loopt van het beeld af")
    klaar(im, l, "bind-3-meting-en-1920x1080.jpg"); return 0
bewijs4(); bewijs5(); sys.exit(bewijs3())
