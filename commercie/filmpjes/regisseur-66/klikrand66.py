"""Regisseur 66 r2 (moet 1 Daan #857): de gele klikrand stond op 'More bones (ankles too)'.
Haalt die rand uit beelden 57-63 (pixels uit het schone beeld 55 van dezelfde opname, de muis blijft)
en zet de rand op 'Figure from rig' in beelden 58-64, waar de echte muis die knop raakt (klik tussen 64 en 66).
Gebruik: python3 klikrand66.py in.mp4 uit.mp4"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_dilation

W, H = 1080, 1920
src, dst = sys.argv[1], sys.argv[2]
OUD = range(57, 64)
NIEUW = range(58, 65)
RAND = (368, 306, 977, 400)          # bron [711,158,1027,207] in de zoom van dit stuk, zelfde maat als de oude rand
lees = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
schrijf = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30",
                            "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
schoon = None
n = 0
while True:
    b = lees.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    a = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
    if n == 55:
        schoon = a.copy()
    if n in OUD or n in NIEUW:
        ai = a.astype(int); si = schoon.astype(int)
        geel = (ai[..., 0] > 150) & (ai[..., 1] > 120) & (ai[..., 2] < 140) & (ai[..., 0] - ai[..., 2] > 60)
        vak = np.zeros((H, W), bool); vak[395:490, 355:990] = True
        geel &= vak
        diff = np.abs(ai - si).sum(-1)
        muis = (diff > 60) & ~binary_dilation(geel, iterations=3) & (np.ptp(ai, axis=-1) < 40)
        muis[:250] = False; muis[620:] = False
        if n in OUD:
            weg = binary_dilation(geel, iterations=3) & ~muis
            a[weg] = schoon[weg]
        if n in NIEUW:
            im = Image.fromarray(a)
            ImageDraw.Draw(im).rounded_rectangle(RAND, radius=9, outline=(255, 214, 64), width=8)
            b2 = np.asarray(im).copy()
            b2[muis] = a[muis]                     # echte muispijl blijft boven de rand
            a = b2
    schrijf.stdin.write(a.tobytes())
    n += 1
schrijf.stdin.close(); schrijf.wait()
print("beelden", n)
