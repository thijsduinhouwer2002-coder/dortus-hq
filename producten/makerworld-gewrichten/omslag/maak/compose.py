import json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

src, out = sys.argv[1], sys.argv[2]
CALLOUTS = "--zonder-labels" not in sys.argv
P = json.load(open(src + ".json"))
im = Image.open(src).convert("RGB").resize((1920, 1440), Image.LANCZOS)
W, H = im.size

F = "/usr/share/fonts/opentype/inter/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

ORANGE = (255, 122, 40)
WHITE = (255, 255, 255)
SOFT = (214, 224, 240)

# darken the top for the title, and a light vignette
ov = Image.new("L", (W, H), 0)
d = ImageDraw.Draw(ov)
for y in range(0, 420):
    d.line([(0, y), (W, y)], fill=int(150 * (1 - y / 420) ** 1.6))
im = Image.composite(Image.new("RGB", (W, H), (10, 16, 30)), im, ov)

d = ImageDraw.Draw(im)

def text_c(y, s, f, fill, x=None, shadow=True, anchor="mt"):
    x = W // 2 if x is None else x
    if shadow:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x, y + 4), s, font=f, fill=(0, 0, 0, 170), anchor=anchor)
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        im.paste(sh, (0, 0), sh)
    ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)

text_c(46, "FIGURE JOINT GENERATOR", font("InterDisplay-Black.otf", 124), WHITE)
text_c(196, "Hinges with end stop  ·  Ball joints  ·  Clearance test strip", font("Inter-Bold.otf", 52), ORANGE)

def px(key):
    x, y = P[key]
    return int(x * W), int(y * H)

def callout(x, y, head, sub, anchor="la"):
    fh = font("InterDisplay-ExtraBold.otf", 50)
    fs = font("Inter-SemiBold.otf", 34)
    text_c(y, head, fh, WHITE, x=x, anchor=anchor)
    text_c(y + 60, sub, fs, SOFT, x=x, anchor=anchor)

if CALLOUTS:
  # end stop: next to the start of the arc
  ax, ay = px("arc_start")
  callout(ax + 40, ay - 70, "END STOP", "set it from 30 to 150°")
  # ball joint: above the upright ball joint
  bx, by = px("ball2")
  callout(W - 56, 560, "BALL JOINT", "tilts ~35°, spins 360°", anchor="ra")
  # strip: above the strip
  sx, sy = px("strip_c")
  text_c(338, "TEST STRIP: 0.10 TO 0.30 MM", font("InterDisplay-ExtraBold.otf", 44), WHITE, x=sx + 10)

# badges bottom left
fb = font("Inter-Bold.otf", 38)
y = H - 70
for s in reversed(["Customizable", "Print-in-Place", "No Supports"]):
    tw = d.textlength(s, font=fb)
    x0, y0, x1, y1 = 48, y - 34, 48 + tw + 64, y + 34
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 5, x1, y1 + 5), 34, fill=(0, 0, 0, 140))
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    im.paste(sh, (0, 0), sh)
    dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((x0, y0, x1, y1), 34, fill=(0, 174, 66), outline=(255, 255, 255), width=4)
    dd.text(((x0 + x1) // 2, y), s, font=fb, fill=WHITE, anchor="mm")
    y -= 86

im.save(out, optimize=True)
print(out, im.size)
