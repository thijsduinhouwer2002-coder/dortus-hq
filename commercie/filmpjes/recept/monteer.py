"""Montage van de recept-proef: beelden p0000..p0149.png (1080x1920, 30 bps) naar mp4 met ondertitels, label Render en
een zoompunch op de wissel. Alleen Pillow, numpy en ffmpeg: werkt headless op Windows en Linux, geen licentiekosten.
python monteer.py <beeldenmap> <uit.mp4> [muziek.wav]
Regels (RECEPT.md): tekst 2 tot 4 woorden, Poppins ExtraBold 78 px (OFL), wit met zwarte rand, binnen de veilige zone
(boven 240 px vrij, onder 660 px vrij, links 120, rechts 160), label Render altijd zichtbaar."""
import os, sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BRON, UIT = sys.argv[1], sys.argv[2]
MUZIEK = sys.argv[3] if len(sys.argv) > 3 else None
HIER = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HIER, "..", "regisseur-31", "fonts", "Poppins-ExtraBold.ttf")
W, H, FPS = 1080, 1920, 30
VEILIG = (120, 240, W - 160, H - 660)          # links, boven, rechts, onder
# (van, tot, tekst) in seconden; de wissel van de pose valt op 2,3 tot 2,9 s
SPEC = os.environ.get("SPEC", "")
if SPEC == "A":   # spec A "Pose voor pose": tekst ±90 px midden-boven, label Render rechtsboven minstens 40 px
    TEKST = [(0.0, 2.5, "Your VRoid avatar."), (2.5, 5.0, "Pose for pose.")]
    PUNCH = (2.5, 0.2, 0.04)
else:
    TEKST = [(0.0, 2.3, "Your avatar.\nOn your desk."), (2.5, 5.0, "Now it can\nwave back.")]
    PUNCH = (2.3, 0.25, 0.05)                      # start, duur, extra zoom

f_groot = ImageFont.truetype(FONT, 88 if SPEC == "A" else 78)
f_label = ImageFont.truetype(FONT, 44 if SPEC == "A" else 26)

def tekstlaag(t):
    laag = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(laag)
    for a, b, s in TEKST:
        if not (a <= t < b): continue
        y = VEILIG[1] + (80 if SPEC == "A" else 40)
        for regel in s.split("\n"):
            l, tp, r, bt = d.textbbox((0, 0), regel, font=f_groot, stroke_width=8)
            x = (W - (r - l)) // 2 - l
            assert x >= VEILIG[0] - 2 and x + (r - l) <= VEILIG[2] + 40, f"tekst buiten veilige zone: {regel}"
            d.text((x, y - tp), regel, font=f_groot, fill=(255, 255, 255), stroke_width=8, stroke_fill=(0, 0, 0))
            y += (bt - tp) + 14
    # label Render: klein, linksonder boven de onderste band, altijd
    l, tp, r, bt = d.textbbox((0, 0), "Render", font=f_label)
    x0, y0 = (VEILIG[2] - (r - l), VEILIG[1]) if SPEC == "A" else (VEILIG[0], VEILIG[3] - 60)
    d.rounded_rectangle((x0 - 12, y0 - 8, x0 + (r - l) + 12, y0 + (bt - tp) + 10), 10, fill=(0, 0, 0, 120))
    d.text((x0 - l, y0 - tp), "Render", font=f_label, fill=(255, 255, 255, 235))
    return laag

def zoom(t):
    s, duur, extra = PUNCH
    if t < s: return 1.0
    u = (t - s) / duur
    return 1.0 + extra * (math.sin(min(u, 1) * math.pi / 2) if u < 1 else max(0.0, 1 - (u - 1) * 0.6))  # snel in, traag uit

proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                         "-i", "-"] + (["-i", MUZIEK, "-shortest", "-c:a", "aac", "-b:a", "192k"] if MUZIEK else []) +
                        ["-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-movflags", "+faststart", UIT],
                        stdin=subprocess.PIPE)
namen = sorted(n for n in os.listdir(BRON) if n.startswith("p") and n.endswith(".png"))
for i, n in enumerate(namen):
    t = i / FPS
    im = Image.open(os.path.join(BRON, n)).convert("RGB")
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
    z = zoom(t)
    if z > 1.0001:
        w2, h2 = int(W * z), int(H * z); im = im.resize((w2, h2), Image.LANCZOS)
        im = im.crop(((w2 - W) // 2, (h2 - H) // 2, (w2 - W) // 2 + W, (h2 - H) // 2 + H))
    im = Image.alpha_composite(im.convert("RGBA"), tekstlaag(t)).convert("RGB")
    proc.stdin.write(im.tobytes())
proc.stdin.close(); proc.wait()
print("KLAAR", UIT, len(namen), "beelden")
