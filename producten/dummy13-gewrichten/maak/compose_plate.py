import json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out = sys.argv[1], sys.argv[2]
P = json.load(open(src + ".json"))
im = Image.open(src).convert("RGB").resize((1920, 1440), Image.LANCZOS); W, H = im.size
F = "/usr/share/fonts/opentype/inter/"; font = lambda n, s: ImageFont.truetype(F + n, s)
ORANGE = (255, 122, 40); WHITE = (255, 255, 255); SOFT = (214, 224, 240)
ov = Image.new("L", (W, H), 0); d = ImageDraw.Draw(ov)
for y in range(0, 380): d.line([(0, y), (W, y)], fill=int(150 * (1 - y / 380) ** 1.6))
im = Image.composite(Image.new("RGB", (W, H), (10, 16, 30)), im, ov)
def text(x, y, s, f, fill, anchor="mt"):
    global im
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((x, y + 4), s, font=f, fill=(0, 0, 0, 170), anchor=anchor)
    sh = sh.filter(ImageFilter.GaussianBlur(6)); im.paste(sh, (0, 0), sh)
    ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)
text(W // 2, 46, "ONE TEST PLATE, ALL THREE GRIPS", font("InterDisplay-Black.otf", 96), WHITE)
text(W // 2, 170, "Print one test joint first: every printer is different.", font("Inter-Bold.otf", 50), ORANGE)
text(W // 2, 240, "Try each grip on your own Dummy 13, then print the full set in the one you like.", font("Inter-SemiBold.otf", 36), SOFT)
px = lambda k: (int(P[k][0] * W), int(P[k][1] * H))
for k, g, dots in (("c1", "0.15", "1 dot"), ("c2", "0.20", "2 dots"), ("c3", "0.25", "3 dots")):
    x, y = px(k); text(x, y - 110, "GRIP " + g, font("InterDisplay-ExtraBold.otf", 50), WHITE); text(x, y - 50, dots, font("Inter-SemiBold.otf", 34), SOFT)
for k, s, q in (("r1", "Ankle", "2x per figure"), ("r2", "Hip + shoulder", "4x per figure"), ("r3", "Knee + elbow", "4x per figure")):
    x, y = px(k); text(x - 30, y - 34, s, font("InterDisplay-ExtraBold.otf", 46), WHITE, anchor="ra"); text(x - 30, y + 24, q, font("Inter-SemiBold.otf", 32), SOFT, anchor="ra")
text(W - 48, H - 60, "Remix of Dummy 13 by soozafone (Lucky 13 Toys), CC BY 4.0", font("Inter-SemiBold.otf", 30), SOFT, anchor="rm")
im.save(out, optimize=True); print(out)
