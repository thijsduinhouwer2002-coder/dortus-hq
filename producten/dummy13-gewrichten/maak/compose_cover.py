import json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out = sys.argv[1], sys.argv[2]
CALLOUTS = "--zonder-labels" not in sys.argv
P = json.load(open(src + ".json"))
im = Image.open(src).convert("RGB").resize((1920, 1440), Image.LANCZOS); W, H = im.size
F = "/usr/share/fonts/opentype/inter/"
font = lambda n, s: ImageFont.truetype(F + n, s)
ORANGE = (255, 122, 40); WHITE = (255, 255, 255); SOFT = (214, 224, 240)
ov = Image.new("L", (W, H), 0); d = ImageDraw.Draw(ov)
for y in range(0, 440): d.line([(0, y), (W, y)], fill=int(150 * (1 - y / 440) ** 1.6))
im = Image.composite(Image.new("RGB", (W, H), (10, 16, 30)), im, ov)
def text(x, y, s, f, fill, anchor="mt", shadow=True):
    global im
    if shadow:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x, y + 4), s, font=f, fill=(0, 0, 0, 170), anchor=anchor)
        sh = sh.filter(ImageFilter.GaussianBlur(6)); im.paste(sh, (0, 0), sh)
    ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)
text(W // 2, 46, "DUMMY 13 GRIP JOINTS", font("InterDisplay-Black.otf", 124), WHITE)
text(W // 2, 196, "Firmer knees, elbows, hips and ankles", font("Inter-Bold.otf", 56), ORANGE)
text(W // 2, 276, "3 GRIP LEVELS:  0.15  ·  0.20  ·  0.25 MM", font("InterDisplay-ExtraBold.otf", 46), WHITE)
px = lambda k: (int(P[k][0] * W), int(P[k][1] * H))
def callout(x, y, head, sub, anchor="la"):
    text(x, y, head, font("InterDisplay-ExtraBold.otf", 50), WHITE, anchor=anchor)
    if sub: text(x, y + 60, sub, font("Inter-SemiBold.otf", 34), SOFT, anchor=anchor)
if CALLOUTS:
    kx, ky = px("knee"); callout(kx, ky - 150, "KNEE + ELBOW", "", anchor="mt")
    hx, hy = px("hip"); callout(max(60, hx - 160), hy - 150, "HIP + SHOULDER", "")
    ax, ay = px("ankle"); callout(min(W - 60, ax + 120), ay - 150, "ANKLE", "", anchor="ra")
fb = font("Inter-Bold.otf", 38); d = ImageDraw.Draw(im); y = H - 70
for s in reversed(["Free", "Drop-in for v1.0", "No inserts, no glue"]):
    tw = d.textlength(s, font=fb); x0, y0, x1, y1 = 48, y - 34, 48 + tw + 64, y + 34
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 5, x1, y1 + 5), 34, fill=(0, 0, 0, 140))
    sh = sh.filter(ImageFilter.GaussianBlur(6)); im.paste(sh, (0, 0), sh)
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((x0, y0, x1, y1), 34, fill=(0, 174, 66), outline=(255, 255, 255), width=4)
    dd.text(((x0 + x1) // 2, y), s, font=fb, fill=WHITE, anchor="mm"); y -= 86
text(W - 48, H - 60, "Remix of Dummy 13 by soozafone (Lucky 13 Toys), CC BY 4.0", font("Inter-SemiBold.otf", 30), SOFT, anchor="rm")
im.save(out, optimize=True); print(out, im.size)
