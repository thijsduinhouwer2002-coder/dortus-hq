"""Tekstlagen (1080x1920 PNG, doorzichtig) en een zelfgemaakt muziekje (wav) voor de droomvideo."""
import os, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
UIT = os.path.join(D, "lagen"); os.makedirs(UIT, exist_ok=True)
W, H = 1080, 1920
BOLD = "C:/Windows/Fonts/segoeuib.ttf"
REG = "C:/Windows/Fonts/segoeui.ttf"

def kader(dr, xy, tekst, font, pad=(34, 18), kleur=(255, 255, 255), bg=(18, 18, 24, 215), r=22):
    x, y = xy
    l, t, rr, b = dr.textbbox((0, 0), tekst, font=font)
    w, h = rr - l, b - t
    box = (x - w / 2 - pad[0], y - pad[1], x + w / 2 + pad[0], y + h + pad[1] * 1.6)
    dr.rounded_rectangle(box, radius=r, fill=bg)
    dr.text((x - w / 2 - l, y - t + pad[1] * 0.3), tekst, font=font, fill=kleur)
    return box[3]

def laag(naam, regels, y=262):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    for tekst, size in regels:
        y = kader(dr, (W / 2, y), tekst, ImageFont.truetype(BOLD, size)) + 22
    im.save(os.path.join(UIT, naam + ".png"))

laag("t1", [("Your VRoid avatar.", 92)])
laag("t2", [("Made posable.", 92)])
laag("t3", [("9 joints", 110)])
laag("t4", [("Back together.", 92)])
laag("t5", [("Arm up.", 92)])
laag("t6", [("Take a step.", 92)])
laag("t7", [("Tilt the head.", 92)])

# Render-merk, de hele video, linksboven onder de TikTok-kop
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
kader(dr, (112, 1400), "Render", ImageFont.truetype(BOLD, 38), pad=(20, 10), bg=(18, 18, 24, 170), r=14)
im.save(os.path.join(UIT, "render.png"))

# Eindkaart
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
dr.rectangle((0, 0, W, H), fill=(14, 12, 10, 70))
y = 1020
f1 = ImageFont.truetype(BOLD, 112)
l, t, r, b = dr.textbbox((0, 0), "Click Joints Pro", font=f1)
dr.rounded_rectangle((W / 2 - (r - l) / 2 - 40, y - 20, W / 2 + (r - l) / 2 + 40, y + (b - t) + 45), radius=26, fill=(250, 246, 238, 245))
dr.text((W / 2 - (r - l) / 2 - l, y - t + 6), "Click Joints Pro", font=f1, fill=(24, 22, 30))
y += (b - t) + 80
y = kader(dr, (W / 2, y), "Blender add-on", ImageFont.truetype(BOLD, 64)) + 24
y = kader(dr, (W / 2, y), "No Blender experience needed", ImageFont.truetype(BOLD, 56)) + 24
kader(dr, (W / 2, y), "link in bio", ImageFont.truetype(BOLD, 64), bg=(242, 179, 61, 240), kleur=(24, 22, 30))
im.save(os.path.join(UIT, "eind.png"))

# Muziek: zacht, zelfgemaakt (rechtenvrij, eigen werk). 84 bpm, Cmaj7 Am7 Fmaj7 G6, pad + tokkel.
SR = 44100; DUUR = 16.0
t = np.arange(int(SR * DUUR)) / SR
def f(n): return 440 * 2 ** ((n - 69) / 12)
akk = [[48, 55, 59, 64], [45, 52, 55, 60], [41, 48, 52, 57], [43, 50, 52, 59]]
slag = 60 / 84; maat = slag * 4
y = np.zeros_like(t)
for i in range(int(DUUR / maat) + 1):
    a = akk[i % 4]; t0 = i * maat
    m = (t >= t0) & (t < t0 + maat + 0.6)
    tt = t[m] - t0
    env = np.minimum(1, tt / 0.6) * np.exp(-np.maximum(0, tt - maat) * 4)
    for n in a:
        y[m] += 0.05 * env * (np.sin(2 * np.pi * f(n) * tt) + 0.3 * np.sin(2 * np.pi * f(n) * 2.003 * tt))
    for k in range(8):  # tokkel in achtsten
        n = a[[0, 2, 3, 2, 1, 3, 2, 3][k]] + 12
        s0 = t0 + k * slag / 2
        mm = (t >= s0) & (t < s0 + 1.2)
        ts = t[mm] - s0
        y[mm] += 0.06 * np.exp(-ts * 5) * np.sin(2 * np.pi * f(n) * ts) * (1 - np.exp(-ts * 300))
y *= np.minimum(1, t / 0.4) * np.minimum(1, (DUUR - t) / 1.5)
y = y / np.max(np.abs(y)) * 0.6
st = np.stack([y, np.roll(y, 300)], 1)
with wave.open(os.path.join(D, "muziek.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print("klaar")
