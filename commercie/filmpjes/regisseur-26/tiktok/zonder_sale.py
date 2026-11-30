"""TikTok-versie van een sale-Short zonder sale (Regisseur, 30 nov 2026, issue #696).
De sale (CYBER25) loopt af op di 1 dec 23:59. Voor TikTok vanaf 2 dec:
1. eerste beeld zonder het gele plaatje "25% OFF THIS WEEK": onder het plaatje stond de studio-render, die zetten we terug
   (zelfde render, zelfde verschuiving, gevonden door vergelijken: verschil < 1,1 grijswaarde buiten het plaatje);
2. de film stopt vóór de slotzin over de korting (scène van zin 9, uit sale-*-synchroon.md).
Het schermdeel (echte opname) blijft beeld voor beeld gelijk.
Gebruik: python3 zonder_sale.py <sale.mp4> <eerste-beeld.jpg> <render.png> <verschuiving> <n_eerste> <stop_s> <uit.mp4>"""
import subprocess, sys
import numpy as np
from PIL import Image

W, H = 1080, 1920


def schoon_beeld(eb, render, s):
    e = Image.open(eb).convert("RGB").resize((W, H))
    r = Image.open(render).convert("RGB").resize((W, H))
    y0, y1 = 1765, 1895
    e.paste(r.crop((0, y0 - s, W, y1 - s)), (0, y0))
    return e


def zoom_beelden(im, n, zoom=0.04):  # zelfde als frames_uit_beeld in montage3.py
    uit = []
    for i in range(n):
        z = 1.0 + zoom * i / max(1, n - 1)
        b, h = W / z, H / z
        x0, y0 = (W - b) / 2, (H - h) / 2
        uit.append(im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + b, y0 + h)).tobytes())
    return uit


def main():
    src, eb, render, s, n, stop, uit = sys.argv[1:8]
    s, n, stop = int(s), int(n), float(stop)
    schoon = schoon_beeld(eb, render, s)
    schoon.save(uit.replace(".mp4", "-eerste-beeld.jpg"), quality=92)
    nieuw = zoom_beelden(schoon, n)
    m = int(round(stop * 30))
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", "30", "-i", "-", "-ss", "0", "-t", f"{m / 30:.4f}", "-i", src,
                            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                            "-af", f"afade=t=out:st={m / 30 - 0.15:.3f}:d=0.15", "-shortest",
                            "-movflags", "+faststart", uit], stdin=subprocess.PIPE)
    k = W * H * 3
    for i in range(m):
        buf = dec.stdout.read(k)
        if len(buf) < k:
            raise SystemExit(f"FOUT: film korter dan {m} beelden")
        enc.stdin.write(nieuw[i] if i < n else buf)
    dec.kill()
    enc.stdin.close()
    enc.wait()
    print(f"{uit}: {m} beelden, eerste {n} vervangen")


if __name__ == "__main__":
    main()
