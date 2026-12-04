"""Opmaak lus knie tot de stop (#841, Beeldmaker 4 dec 2026): de renders van lus_render.py (doorzichtig, één camera)
op de pruimkleurige studio van het bewijsbeeld, met titel, één regel wat het doet en de gradenboog van de add-on die
meeloopt. Alle getallen komen uit de json van elk beeldje (wat de add-on meldde), niet verzonnen.

    python3 lus_opmaak.py <map met kNNNN-heel.png/json> <fontmap met Bricolage.ttf en Inter.ttf> <icoon.svg> <uitmap>

Maakt <uitmap>/knie-lus.mp4 (1920x1080), knie-lus.gif (960x540), knie-stop-1920x1080.jpg en knie-voorbij-1920x1080.jpg
(stilstaande beelden voor de blinde test) en knie-lus.json (per beeldje de hoek van de add-on).
"""
import glob
import json
import os
import shutil
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BRON, FONTS, ICOON, UIT = sys.argv[1:5]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT, PRUIM, ROOD = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58), (255, 92, 92)
W, H = 1920, 1080


def font(naam, maat, gewicht="Regular"):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def tekst(maat, g="Regular"):
    return font("Inter.ttf", maat, g)


def titel(maat):
    return font("Bricolage.ttf", maat, "Bold")


def achtergrond():
    bg = Image.new("RGB", (W, H), (29, 20, 38))
    gl = Image.new("L", (W, H), 0)
    ImageDraw.Draw(gl).ellipse([int(W * 0.38), int(H * 0.02), int(W * 1.1), int(H * 1.2)], fill=255)
    gl = gl.filter(ImageFilter.GaussianBlur(W * 0.11))
    bg = Image.composite(Image.new("RGB", (W, H), (78, 50, 96)), bg, gl)
    vl = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vl).rectangle([0, int(H * 0.86), W, H], fill=150)
    vl = vl.filter(ImageFilter.GaussianBlur(H * 0.05))
    return Image.composite(Image.new("RGB", (W, H), (22, 15, 29)), bg, vl).convert("RGBA")


def tekst_rond(d, xy, s, f, fill, anker="mm", schaduw=True):
    if schaduw:
        d.text((xy[0] + 2, xy[1] + 3), s, font=f, fill=(10, 6, 14, 200), anchor=anker)
    d.text(xy, s, font=f, fill=fill, anchor=anker)


def pil(d, x, y, s, f, kleur=GOUD, tekstkleur=PRUIM):
    bx = d.textbbox((0, 0), s, font=f)
    w, h = bx[2] - bx[0], bx[3] - bx[1]
    px, py = int(f.size * 0.55), int(f.size * 0.38)
    d.rounded_rectangle([x, y, x + w + 2 * px, y + h + 2 * py], radius=(h + 2 * py) // 2, fill=kleur)
    d.text((x + px - bx[0], y + py - bx[1]), s, font=f, fill=tekstkleur)


# ---- beeldjes inlezen
beeldjes = []
for pj in sorted(glob.glob(os.path.join(BRON, "k*-heel.json"))):
    j = json.load(open(pj, encoding="utf-8"))
    pose, stop = j["pose"]["Left knee"]
    beeldjes.append({"png": pj.replace(".json", ".png"), "j": j, "pose": pose, "stop": stop})
beeldjes.sort(key=lambda b: b["pose"])
STOP = round(beeldjes[0]["stop"])
assert all(round(b["stop"]) == STOP for b in beeldjes), "stop verschilt per beeldje"
DELEN, GEW = beeldjes[0]["j"]["delen"], beeldjes[0]["j"]["aantal_gewrichten"]
ref = min(beeldjes, key=lambda b: abs(b["pose"] - STOP))   # het camerabeeldje (120,0°)
# beeldje op de stop: de render net onder de stop (de add-on kleurt 120,0° al rood bij een stop van 119,96°)
stopb = min((b for b in beeldjes if STOP - 0.5 <= b["pose"] <= b["stop"]), key=lambda b: -b["pose"], default=ref)

# vaste maat en plek voor alle beeldjes: die van het beeldje op de stop
im0 = Image.open(ref["png"]).convert("RGBA")
box = im0.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox()
K = 1000 / im0.height
CX, ONDER = 1290, 930
X0 = round(CX - (box[0] + box[2]) / 2 * K)
Y0 = round(ONDER - box[3] * K)
FW, FH = round(im0.width * K), round(im0.height * K)


def p(f, S=1):
    return ((X0 + f[0] * FW) * S, (Y0 + f[1] * FH) * S)


def schaduw(bg, fig):
    a = fig.getchannel("A")
    ond = a.crop((0, round(box[3] * K - (box[3] - box[1]) * K * 0.06), fig.width, round(box[3] * K))).getbbox()
    if not ond:
        return
    cx = X0 + (ond[0] + ond[2]) / 2
    bw = max((box[2] - box[0]) * K * 0.42, (ond[2] - ond[0]) * 1.6)
    sch = Image.new("L", bg.size, 0)
    ImageDraw.Draw(sch).ellipse([cx - bw / 2, ONDER - bw * 0.07, cx + bw / 2, ONDER + bw * 0.07], fill=170)
    sch = sch.filter(ImageFilter.GaussianBlur(bw * 0.06))
    bg.alpha_composite(Image.composite(Image.new("RGBA", bg.size, (8, 4, 12, 255)), Image.new("RGBA", bg.size, (0, 0, 0, 0)), sch))


def boog(bg, b):
    bl = b["j"]["boog_lijnen"]
    S = 3
    laag = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    dl = ImageDraw.Draw(laag)
    vlak = bl["vlak"]   # middelpunt plus punten om de 0,5° van 0 tot de pose
    n_stop = min(len(vlak) - 1, STOP * 2 + 1)
    goud = vlak[: n_stop + 1]
    if len(goud) >= 3:
        dl.polygon([p(f, S) for f in goud], fill=(255, 205, 96, 165))
    if len(vlak) - 1 > n_stop:
        dl.polygon([p(vlak[0], S)] + [p(f, S) for f in vlak[n_stop:]], fill=(255, 92, 92, 150))
    dl.line([p(f, S) for f in bl["boog"]], fill=CREME + (255,), width=4 * S, joint="curve")
    for _g, a, c in bl["streepjes"]:
        dl.line([p(a, S), p(c, S)], fill=CREME + (255,), width=3 * S)
    dl.line([p(f, S) for f in bl["nul"]], fill=CREME + (200,), width=3 * S)
    dl.line([p(f, S) for f in bl["stop"]], fill=CREME + (255,), width=5 * S)
    voorbij = b["pose"] > STOP + 0.5
    dl.line([p(f, S) for f in bl["pose"]], fill=(ROOD if voorbij else GOUD) + (255,), width=7 * S)
    kx, ky = p(bl["nul"][0], S)
    rr = 7 * S
    dl.ellipse([kx - rr, ky - rr, kx + rr, ky + rr], fill=GOUD + (255,))
    bg.alpha_composite(laag.resize(bg.size, Image.LANCZOS))


ICO = os.path.join(UIT, "_icoon64.png")
subprocess.run(["rsvg-convert", "-w", "64", "-h", "64", ICOON, "-o", ICO], check=True)


def vast(bg):
    d = ImageDraw.Draw(bg)
    bg.alpha_composite(Image.open(ICO).convert("RGBA"), (90, 84))
    d.text((172, 116), "Click Joints Pro  ·  Add-on for Blender", font=tekst(28, "SemiBold"), fill=ZACHT, anchor="lm")
    d.text((86, 210), "Every hinge", font=titel(86), fill=CREME)
    d.text((86, 308), "knows its stop.", font=titel(86), fill=GOUD)
    d.multiline_text((90, 460), "Figure from rig measures how far\neach knee and elbow can bend.\n"
                     "Bend past the stop and the add-on\nturns the part red, before you print.", font=tekst(32), fill=ZACHT, spacing=14)
    pil(d, 90, 700, f"Knee: bends 0° to {STOP}°", tekst(26, "SemiBold"))
    d.text((90, 1000), "Rendered in Blender with the add-on's own joints.", font=tekst(22), fill=(150, 136, 168))
    if KNIE:
        knie_venster(bg, d)


# Ronde 2 (blinde test 4 dec, Gemini in de eerlijke set: "show the actual joint mechanism and cutouts"): rond venster
# met het kniescharnier zoals de add-on het snijdt, uit elkaar getrokken (shot knie van pro-bewijsbeeld/bron/bewijs_render.py,
# camera 20°, 0,6 keer de Exploded view van de add-on). Zelfde figuur, zelfde add-on.
KNIE = os.environ.get("LUS_KNIE")
KM, KR = (1700, 455), 175


def knie_venster(bg, d):
    im = Image.open(KNIE).convert("RGBA")
    zij = round(min(im.size) * 0.80)
    cx, cy = round(im.width * 0.53), round(im.height * 0.50)
    im = im.crop((cx - zij // 2, cy - zij // 2, cx + zij // 2, cy + zij // 2)).resize((2 * KR, 2 * KR), Image.LANCZOS)
    vak = Image.new("RGBA", im.size, (36, 24, 46, 255))
    vak.alpha_composite(im)
    m = Image.new("L", (8 * KR, 8 * KR), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 8 * KR - 1, 8 * KR - 1], fill=255)
    vak.putalpha(m.resize(im.size, Image.LANCZOS))
    bg.alpha_composite(vak, (KM[0] - KR, KM[1] - KR))
    d.ellipse([KM[0] - KR - 3, KM[1] - KR - 3, KM[0] + KR + 3, KM[1] + KR + 3], outline=GOUD, width=5)
    d.text((KM[0], KM[1] + KR + 40), "KNEE HINGE", font=tekst(30, "Bold"), fill=GOUD, anchor="mm")
    d.text((KM[0], KM[1] + KR + 80), "as the add-on cuts it,", font=tekst(26), fill=ZACHT, anchor="mm")
    d.text((KM[0], KM[1] + KR + 114), "pulled apart", font=tekst(26), fill=ZACHT, anchor="mm")


def beeld(b):
    bg = achtergrond()
    vast(bg)
    fig = Image.open(b["png"]).convert("RGBA").resize((FW, FH), Image.LANCZOS)
    boog(bg, b)
    schaduw(bg, fig)
    bg.alpha_composite(fig, (X0, Y0))
    d = ImageDraw.Draw(bg)
    bl = b["j"]["boog_lijnen"]
    g = b["pose"]
    tekst_rond(d, p(bl["lbl_0"]), "0°", tekst(24, "SemiBold"), CREME)
    tekst_rond(d, p(bl["lbl_stop"]), f"stop {STOP}°", tekst(24, "SemiBold"), CREME)
    if g > STOP + 0.5:
        kop, regel, kl = f"+{g - STOP:.0f}° past the stop", "The add-on turns the part red.", ROOD
    elif g >= STOP - 0.5:
        kop, regel, kl = f"Knee at its {STOP}° stop", "As far as this joint bends.", GOUD
    else:
        kop, regel, kl = f"Knee at {g:.0f}°", "Bend slider of the add-on.", CREME
    if g >= 15:
        # donkere rand om het getal (Daan #843 kan 4): rood op de tan boog leest anders slecht
        d.text(p(bl["lbl_pose"]), f"{g:.0f}°", font=tekst(44, "Bold"), fill=ROOD if g > STOP + 0.5 else GOUD,
               anchor="mm", stroke_width=4, stroke_fill=(24, 14, 30))
    d.text((90, 800), kop, font=tekst(40, "Bold"), fill=kl)
    d.text((90, 856), regel, font=tekst(28), fill=ZACHT)
    return bg.convert("RGB")


# ---- volgorde: omhoog, wachten op de stop, voorbij (rood), terug, omlaag, wachten
# stop en 135° elk ±1,4 s stil (Daan #843 kan 2: dat is de boodschap)
onder = [b for b in beeldjes if b["pose"] < STOP - 0.5]
voorbij = [b for b in beeldjes if b["pose"] > STOP + 0.5]
assert stopb is not ref or not os.environ.get("LUS_STRENG"), "geen beeldje net onder de stop"
volg = onder + [stopb] * 17 + voorbij[:-1] + [voorbij[-1]] * 17 + voorbij[-2::-1] + [stopb] * 5 + onder[::-1] + [onder[0]] * 8 \
    if voorbij else onder + [stopb] * 14 + onder[::-1] + [onder[0]] * 8
tmp = os.path.join(UIT, "_frames")
shutil.rmtree(tmp, ignore_errors=True)
os.makedirs(tmp)
cache = {}
for i, b in enumerate(volg):
    if b["png"] not in cache:
        cache[b["png"]] = beeld(b)
    cache[b["png"]].save(os.path.join(tmp, f"{i:04d}.png"))
cache[stopb["png"]].save(os.path.join(UIT, "knie-stop-1920x1080.jpg"), quality=92)
if voorbij:
    cache[voorbij[-1]["png"]].save(os.path.join(UIT, "knie-voorbij-1920x1080.jpg"), quality=92)
FPS = 12
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "%04d.png"),
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                os.path.join(UIT, "knie-lus.mp4")], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "%04d.png"),
                "-vf", "scale=960:540:flags=lanczos,split[a][b];[a]palettegen=max_colors=192:stats_mode=diff[p];"
                       "[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle", "-loop", "0",
                os.path.join(UIT, "knie-lus.gif")], check=True)
json.dump({"fps": FPS, "beeldjes": len(volg), "seconden": round(len(volg) / FPS, 2), "stop_graden": STOP,
           "delen": DELEN, "gewrichten": GEW,
           "hoeken_add_on": [b["pose"] for b in beeldjes],
           "bron": "release pro-lus-knie-1 (kNNNN-heel.json: pose Left knee zoals de add-on hem meldde)"},
          open(os.path.join(UIT, "knie-lus.json"), "w"), indent=1)
shutil.rmtree(tmp)
os.remove(ICO)
print("klaar", len(volg), "beeldjes", round(len(volg) / FPS, 2), "s")
