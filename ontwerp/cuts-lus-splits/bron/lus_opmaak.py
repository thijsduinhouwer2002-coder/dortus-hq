"""Opmaak lus Click Cuts (#853, Beeldmaker 4 dec 2026): de renders van lus_render.py (één vaste camera) met titel,
één regel wat het doet en de cijfers van de add-on. Alle getallen komen uit de json van elk beeldje, niet verzonnen.

    python3 lus_opmaak.py <map met sNNN.png/json> <fontmap met Bricolage.ttf en Inter.ttf> <icoon.svg> <uitmap>

Maakt <uitmap>/splits-lus.mp4 (1920x1080), splits-lus.gif (960x540), splits-heel-1920x1080.jpg en
splits-uit-1920x1080.jpg (stilstaand, blinde test) en splits-lus.json.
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
CREME, GOUD, ZACHT, GROEN = (255, 246, 230), (255, 210, 92), (222, 212, 232), (120, 230, 150)
W, H = 1920, 1080


def font(naam, maat, gewicht="Regular"):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def schaduwtekst(img, xy, s, f, kleur, schaduw=8, anchor="la"):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text(xy, s, font=f, fill=(0, 0, 0, 180), anchor=anchor)
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(schaduw)))
    ImageDraw.Draw(img).text(xy, s, font=f, fill=kleur, anchor=anchor)


def pil(d, x, y, s, f, kleur=GOUD, tekstkleur=(46, 31, 58)):
    bx = d.textbbox((0, 0), s, font=f)
    w, h = bx[2] - bx[0], bx[3] - bx[1]
    px, py = int(f.size * 0.55), int(f.size * 0.38)
    d.rounded_rectangle([x, y, x + w + 2 * px, y + h + 2 * py], radius=(h + 2 * py) // 2, fill=kleur)
    d.text((x + px - bx[0], y + py - bx[1]), s, font=f, fill=tekstkleur)


# ---- beeldjes inlezen
beeldjes = []
for pj in glob.glob(os.path.join(BRON, "s*.json")):
    j = json.load(open(pj, encoding="utf-8"))
    beeldjes.append({"png": pj[:-5] + ".png", "j": j})
heel = [b for b in beeldjes if b["j"]["heel"]]
assert len(heel) == 1, "precies één beeldje van het hele paard nodig"
heel = heel[0]
delen = sorted((b for b in beeldjes if not b["j"]["heel"]), key=lambda b: b["j"]["t"])
assert delen and delen[-1]["j"]["t"] == 1.0, "stand 1 ontbreekt"
uit = delen[-1]
J = uit["j"]
for b in beeldjes:
    for k in ("stukken", "hoogte_mm", "bed_mm"):
        assert b["j"][k] == J[k], f"{k} verschilt per beeldje"
assert J["alle_passen"] and all(s == "groen" for s in J["status"]), "niet alle stukken passen of groen"
N, PEN, HOOG, BED = J["stukken"], J["pennen"], round(J["hoogte_mm"]), round(J["bed_mm"])
GROOT = round(max(J["grootste_stuk_mm"]))

ICO = os.path.join(UIT, "_icoon.png")
subprocess.run(["rsvg-convert", "-w", "64", "-h", "64", ICOON, "-o", ICO], check=True)


def beeld(b):
    j = b["j"]
    img = Image.open(b["png"]).convert("RGBA").resize((W, H), Image.LANCZOS)
    verloop = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(verloop)
    for x in range(900):
        dv.line([(x, 0), (x, H)], fill=int(160 * (1 - x / 900) ** 1.5))
    img = Image.composite(Image.new("RGBA", (W, H), (14, 8, 20, 255)), img, verloop)
    d = ImageDraw.Draw(img)
    img.alpha_composite(Image.open(ICO).convert("RGBA"), (90, 84))
    d.text((172, 116), "Click Cuts  ·  Add-on for Blender", font=font("Inter.ttf", 28, "SemiBold"), fill=ZACHT, anchor="lm")
    schaduwtekst(img, (86, 200), "Too big to print?", font("Bricolage.ttf", 84, "Bold"), CREME)
    schaduwtekst(img, (86, 296), "One click.", font("Bricolage.ttf", 84, "Bold"), GOUD)
    d.multiline_text((90, 440), "Split to fit cuts your model into parts\nthat fit your printer bed, with pins,\n"
                     "holes and part numbers added for you.", font=font("Inter.ttf", 32), fill=ZACHT, spacing=14)
    pil(d, 90, 626, f"Bambu Lab A1  ·  {BED} mm bed", font("Inter.ttf", 26, "SemiBold"))
    if j["heel"]:
        kop, regel, kl = f"{HOOG} mm tall", f"Way too big for a {BED} mm bed.", CREME
    elif j["t"] < 0.99:
        kop, regel, kl = "Split to fit", f"{N} parts, every one checked against the bed.", GOUD
    else:
        kop, regel, kl = f"{N} parts, {PEN} pins", f"Every part fits. Largest: {GROOT} mm.", GROEN
    d.text((90, 790), kop, font=font("Inter.ttf", 44, "Bold"), fill=kl)
    d.text((90, 850), regel, font=font("Inter.ttf", 30), fill=ZACHT)
    d.text((90, 1000), "Rendered in Blender with the add-on's own cuts.", font=font("Inter.ttf", 22), fill=(150, 136, 168))
    # label onder het bouwvolume
    vb = j["vak_bed"]
    schaduwtekst(img, ((vb[0] + vb[1]) / 2 * W, vb[3] * H + 26), f"{BED} mm bed", font("Inter.ttf", 28, "SemiBold"), GOUD,
                 anchor="ma")
    return img.convert("RGB")


# ---- volgorde: begint uit elkaar (eerste beeld = het beeld dat de blinde test haalde, regel 9: het hele paard als
# eerste beeld haalde plek 2,5), dan in elkaar, heel en grijs, klik (kleuren), weer uit elkaar
FPS = 12
heen = delen
volg = [uit] * 26 + heen[-2::-1] + [delen[0]] * 2 + [heel] * 18 + [delen[0]] * 3 + heen[1:-1]
tmp = os.path.join(UIT, "_frames")
shutil.rmtree(tmp, ignore_errors=True)
os.makedirs(tmp)
cache = {}
for i, b in enumerate(volg):
    if b["png"] not in cache:
        cache[b["png"]] = beeld(b)
    cache[b["png"]].save(os.path.join(tmp, f"{i:04d}.png"))
cache[heel["png"]].save(os.path.join(UIT, "splits-heel-1920x1080.jpg"), quality=92)
cache[uit["png"]].save(os.path.join(UIT, "splits-uit-1920x1080.jpg"), quality=92)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "%04d.png"),
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                os.path.join(UIT, "splits-lus.mp4")], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "%04d.png"),
                "-vf", "scale=960:540:flags=lanczos,split[a][b];[a]palettegen=max_colors=192:stats_mode=diff[p];"
                       "[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle", "-loop", "0",
                os.path.join(UIT, "splits-lus.gif")], check=True)
json.dump({"fps": FPS, "beeldjes": len(volg), "seconden": round(len(volg) / FPS, 2),
           "model": J["model"], "hoogte_mm": J["hoogte_mm"], "printer": J["printer"], "bed_mm": J["bed_mm"],
           "stukken": N, "pennen": PEN, "grootste_stuk_mm": J["grootste_stuk_mm"], "status": J["status"],
           "standen": [b["j"]["stand"] for b in [heel] + delen],
           "bron": "release cuts-lus-splits-1 (sNNN.json: wat de add-on meldde per stand)"},
          open(os.path.join(UIT, "splits-lus.json"), "w"), indent=1)
shutil.rmtree(tmp)
os.remove(ICO)
print("klaar", len(volg), "beeldjes", round(len(volg) / FPS, 2), "s")
