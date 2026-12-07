"""Voor/na-beeld 'Clean parts, no loose bits' (#1090).
Zet echte Blender-renders uit proeven/1071-zoom (AvatarSample_E, CC0) op een vlak met kop.
Pixels van Blender worden alleen bijgesneden en geschaald, nooit bewerkt.
    python3 maak.py <repo> <uitmap> <kopfont.ttf> <inter-map>
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

repo, uit, kopfont, imap = sys.argv[1:5]
P = os.path.join(repo, "producten/blender-gewrichten/proeven/1071-zoom")
zoom = Image.open(os.path.join(P, "avatarsample_e_zoom_dichtbij.jpg")).convert("RGB")  # 1200x600: links voor, rechts na
vn = Image.open(os.path.join(P, "avatarsample_e_voor_na.jpg")).convert("RGB")  # 1600x800: links voor, rechts na
z_voor, z_na = zoom.crop((0, 0, 600, 600)), zoom.crop((600, 0, 1200, 600))
heel_na = vn.crop((960, 30, 1540, 770))  # hele figuur na (rechterhelft), voor het kleine vak

BG1, BG2 = (29, 22, 38), (74, 48, 96)
GEEL, WIT, GRIJS = (255, 204, 92), (255, 248, 238), (190, 180, 205)
ROOD, GROEN = (238, 104, 96), (120, 214, 140)


def f(naam, px):
    return ImageFont.truetype(naam if naam.endswith("ttf") else os.path.join(imap, naam), px)


def achtergrond(W, H):
    bg = Image.new("RGB", (W, H))
    px = bg.load()
    for y in range(H):
        for x in range(W):
            t = min(1.0, max(0.0, (x / W) * 0.65 + (y / H) * 0.35))
            px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
    return bg


def kaart(bg, img, box, rand, straal=20, label=None, kleur=None, lf=None):
    x0, y0, x1, y1 = box
    s = min((x1 - x0) / img.width, (y1 - y0) / img.height)
    img = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
    x = x0 + (x1 - x0 - img.width) // 2
    y = y0 + (y1 - y0 - img.height) // 2
    W, H = bg.size
    sch = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sch).rounded_rectangle([x + 6, y + 12, x + img.width + 6, y + img.height + 12], straal, fill=150)
    bg.paste((10, 6, 16), (0, 0), sch.filter(ImageFilter.GaussianBlur(16)))
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.width - 1, img.height - 1], straal, fill=255)
    bg.paste(img, (x, y), m)
    dr = ImageDraw.Draw(bg)
    dr.rounded_rectangle([x, y, x + img.width - 1, y + img.height - 1], straal, outline=rand, width=3)
    if label:
        tw = dr.textlength(label, font=lf)
        ph = lf.size + 18
        dr.rounded_rectangle([x + 16, y + 16, x + 16 + tw + 28, y + 16 + ph], ph // 2, fill=kleur)
        dr.text((x + 30, y + 16 + 8), label, font=lf, fill=(24, 16, 30))
    return (x, y, x + img.width, y + img.height)


REGEL = "Thin skirt and dress hems used to come out torn into strips. Now the hem comes out smooth and solid."
BRON = ("Real Blender renders of Click Joints Pro output. Free VRoid sample avatar E from opengameart (CC0), "
        "300 mm. Not a photo of a print.")


def breed():
    W, H = 1920, 1080
    bg = achtergrond(W, H)
    dr = ImageDraw.Draw(bg)
    dr.text((84, 56), "CLICK JOINTS PRO  ·  AVATAR TO PRINT PARTS", font=f("Inter-SemiBold.otf", 26), fill=GRIJS)
    k = f(kopfont, 96)
    dr.text((80, 92), "Clean parts, ", font=k, fill=WIT)
    tw = dr.textlength("Clean parts, ", font=k)
    dr.text((80 + tw, 92), "no loose bits.", font=k, fill=GEEL)
    dr.text((84, 222), REGEL, font=f("Inter-Regular.otf", 32), fill=WIT)
    lf = f("Inter-SemiBold.otf", 30)
    kaart(bg, z_voor, (500, 300, 1180, 980), ROOD, 22, "BEFORE", ROOD, lf)
    kaart(bg, z_na, (1200, 300, 1880, 980), GROEN, 22, "AFTER", GROEN, lf)
    # links: de hele figuur na, zodat je ziet dat het een hele avatar is
    kaart(bg, heel_na, (84, 300, 460, 800), (120, 95, 140), 18)
    dr.text((84, 830), "Same avatar after:", font=f("Inter-Medium.otf", 28), fill=GRIJS)
    dr.text((84, 868), "9 parts,", font=f(kopfont, 52), fill=WIT)
    dr.text((84, 926), "all closed.", font=f(kopfont, 52), fill=WIT)
    dr.text((84, 1026), BRON, font=f("Inter-Regular.otf", 21), fill=GRIJS)
    return bg


def vierkant():
    W, H = 1200, 1200
    bg = achtergrond(W, H)
    dr = ImageDraw.Draw(bg)
    dr.text((64, 52), "CLICK JOINTS PRO  ·  AVATAR TO PRINT PARTS", font=f("Inter-SemiBold.otf", 22), fill=GRIJS)
    k = f(kopfont, 80)
    dr.text((60, 86), "Clean parts, ", font=k, fill=WIT)
    tw = dr.textlength("Clean parts, ", font=k)
    dr.text((60 + tw, 86), "no loose bits.", font=k, fill=GEEL)
    dr.text((64, 196), "Thin skirt and dress hems used to come out torn into strips.\nNow the hem comes out smooth and solid.",
            font=f("Inter-Regular.otf", 27), fill=WIT, spacing=8)
    lf = f("Inter-SemiBold.otf", 26)
    kaart(bg, z_voor, (40, 300, 595, 855), ROOD, 20, "BEFORE", ROOD, lf)
    kaart(bg, z_na, (605, 300, 1160, 855), GROEN, 20, "AFTER", GROEN, lf)
    # onder: de hele figuur na, smal en liggend
    strook = heel_na.crop((0, 0, heel_na.width, heel_na.height))
    kaart(bg, strook, (64, 890, 330, 1130), (120, 95, 140), 14)
    dr.text((360, 930), "Same avatar after:", font=f("Inter-Medium.otf", 30), fill=GRIJS)
    dr.text((360, 972), "9 parts, all closed.", font=f(kopfont, 52), fill=WIT)
    dr.text((360, 1050), "Real Blender renders of Click Joints Pro output.\nFree VRoid sample avatar E from opengameart (CC0),\n300 mm. Not a photo of a print.",
            font=f("Inter-Regular.otf", 20), fill=GRIJS, spacing=6)
    return bg


os.makedirs(uit, exist_ok=True)
b = breed()
b.save(os.path.join(uit, "pro-voor-na-zoom-1920x1080.png"))
b.resize((1280, 720), Image.LANCZOS).save(os.path.join(uit, "pro-voor-na-zoom-1280x720.png"))
vierkant().save(os.path.join(uit, "pro-voor-na-zoom-1200x1200.png"))
print("klaar", uit)
