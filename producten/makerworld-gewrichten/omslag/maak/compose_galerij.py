# Tekst op de galerijbeelden, in dezelfde stijl als compose.py (omslag).
# Gebruik: python3 compose_galerij.py <eindstop|kogel|strip> <render.png> <uit.png>
import json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

scene, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
P = json.load(open(src + ".json"))
im = Image.open(src).convert("RGB").resize((1920, 1440), Image.LANCZOS)
W, H = im.size

F = "/usr/share/fonts/opentype/inter/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

ORANGE = (255, 122, 40)
WHITE = (255, 255, 255)
SOFT = (214, 224, 240)

ov = Image.new("L", (W, H), 0)
d = ImageDraw.Draw(ov)
for y in range(0, 420):
    d.line([(0, y), (W, y)], fill=int(150 * (1 - y / 420) ** 1.6))
im = Image.composite(Image.new("RGB", (W, H), (10, 16, 30)), im, ov)

def text(x, y, s, f, fill, anchor="mt"):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((x, y + 4), s, font=f, fill=(0, 0, 0, 170), anchor=anchor)
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    im.paste(sh, (0, 0), sh)
    ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)

def px(key):
    x, y = P[key]
    return int(x * W), int(y * H)

def caption(key, head, sub, dy=40):
    x, y = px(key)
    text(x, y + dy, head, font("InterDisplay-ExtraBold.otf", 56), WHITE)
    text(x, y + dy + 68, sub, font("Inter-SemiBold.otf", 36), SOFT)

TITLE = font("InterDisplay-Black.otf", 112)
SUB = font("Inter-Bold.otf", 48)

if scene == "eindstop":
    text(W // 2, 56, "HINGE WITH END STOP", TITLE, WHITE)
    text(W // 2, 196, "Bends from straight to the angle you set (30 to 150°), then stops", SUB, ORANGE)
    caption("l0", "0°", "straight")
    caption("l1", "60°", "bending")
    caption("l2", "120°", "stops here")
elif scene == "kogel":
    text(W // 2, 56, "BALL JOINT, TWO WAYS", TITLE, WHITE)
    text(W // 2, 196, "Print in place in one piece, or as two parts", SUB, ORANGE)
    caption("l0", "TWO PARTS", "press together, the socket has 4 slots")
    caption("l1", "PRINT IN PLACE", "tilts ~35°, spins 360°")
elif scene == "strip":
    text(W // 2, 56, "CLEARANCE TEST STRIP", TITLE, WHITE)
    text(W // 2, 196, "Five hinges from 0.10 to 0.30 mm, each one engraved", SUB, ORANGE)
    x, y = px("bot")
    text(W // 2, y + 70, "Print this first", font("InterDisplay-ExtraBold.otf", 56), WHITE)
    text(W // 2, y + 140, "Pick the clearance that moves freely but still holds a pose", font("Inter-SemiBold.otf", 38), SOFT)
    text(W // 2, y + 192, "Add your own text on the bar, like your printer and filament", font("Inter-SemiBold.otf", 38), SOFT)

im.save(out, optimize=True)
print(out, im.size)
