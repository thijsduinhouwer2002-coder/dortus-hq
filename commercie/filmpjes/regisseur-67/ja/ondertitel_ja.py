#!/usr/bin/env python3
"""Avatar-Short r6 met Japanse ondertitels (#954, za 5 dec 2026).
Neemt de gekeurde film (zelfde beeld, zelfde stem van Max) en legt per ondertitel uit plan67t.json de Japanse regels
uit ja.json precies over de Engelse: met band een dichte band, zonder band wordt de Engelse tekst eerst bedekt met de
kleur van de Blender-achtergrond eromheen. Elk beeld blijft op zijn plek (30/1, zelfde aantal); geluid wordt gekopieerd.
    python3 ondertitel_ja.py <film.mp4> <uit.mp4>"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HIER = Path(__file__).parent
sys.path.insert(0, str(HIER.parent))
from montage67 import FPS, H, W, font  # noqa: E402

JA_FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"   # index 0 = Noto Sans CJK JP


def ja_font(g):
    return ImageFont.truetype(JA_FONT, g, index=0)


def en_rect(regels, g, y_mid, band):
    """Het vak dat de Engelse ondertitel (montage67.tekst_laag) inneemt, met marge."""
    f = font(g)
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    lh = int(g * 1.18)
    y = y_mid - lh * len(regels) / 2
    bw = max(d.textlength(r, font=f) for r in regels)
    if band:
        bw += 2 * 48
        return (W / 2 - bw / 2 - 4, y - 34, W / 2 + bw / 2 + 4, y + lh * len(regels) + 30)
    return (W / 2 - bw / 2 - 16, y - 16, W / 2 + bw / 2 + 20, y + lh * len(regels) + 14)


def laag(sub_en, sub_ja):
    g_en, y_mid, band = sub_en.get("g", 76), sub_en.get("y", 230), sub_en.get("band", True)
    rect = en_rect(sub_en["regels"], g_en, y_mid, band)
    g = sub_ja["g"]
    f = ja_font(g)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lh = int(g * 1.32)
    regels = sub_ja["ja"]
    y = y_mid - lh * len(regels) / 2 - g * 0.12
    if band:
        bw = max(d.textlength(r, font=f) for r in regels) + 2 * 48
        x0, x1 = min(rect[0], W / 2 - bw / 2), max(rect[2], W / 2 + bw / 2)
        y0, y1 = min(rect[1], y - 26), max(rect[3], y + lh * len(regels) + 22)
        d.rounded_rectangle((x0, y0, x1, y1), radius=28, fill=(14, 14, 16, 255))
    for i, r in enumerate(regels):
        x = W / 2 - d.textlength(r, font=f) / 2
        kleur = (255, 214, 64) if i in sub_ja["geel"] else (255, 255, 255)
        d.text((x + 4, y + 5), r, font=f, fill=(0, 0, 0, 150))
        d.text((x, y), r, font=f, fill=kleur, stroke_width=6, stroke_fill=(12, 12, 12))
        y += lh
    return im, (None if band else tuple(int(v) for v in rect))


def bedek(a, rect):
    """Vul het vak met de mediaan van een rand van 10 px eromheen (de egale Blender-achtergrond)."""
    x0, y0, x1, y1 = rect
    rand = np.concatenate([a[y0 - 10:y0, x0:x1].reshape(-1, 3), a[y1:y1 + 10, x0:x1].reshape(-1, 3),
                           a[y0:y1, x0 - 10:x0].reshape(-1, 3), a[y0:y1, x1:x1 + 10].reshape(-1, 3)])
    a[y0:y1, x0:x1] = np.median(rand, axis=0).astype(np.uint8)


def main():
    film, uit = Path(sys.argv[1]), Path(sys.argv[2])
    plan = json.loads((HIER.parent / "plan67t.json").read_text())
    ja = json.loads((HIER / "ja.json").read_text())["ondertitels"]
    assert len(ja) == len(plan["ondertitels"])
    subs = []
    for s_en, s_ja in zip(plan["ondertitels"], ja):
        assert s_en["regels"] == s_ja["en"], s_en["regels"]
        im, rect = laag(s_en, s_ja)
        subs.append((s_en["van"], s_en["tot"], im, rect))
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(film), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    beeld = uit.with_suffix(".beeld.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-pix_fmt", "yuv420p", str(beeld)], stdin=subprocess.PIPE)
    k, n = W * H * 3, 0
    while True:
        b = dec.stdout.read(k)
        if len(b) < k:
            break
        tf = n / FPS
        actief = [s for s in subs if s[0] <= tf < s[1]]
        if actief:
            a = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
            for _, _, im, rect in actief:
                if rect:
                    bedek(a, rect)
            p = Image.fromarray(a)
            for _, _, im, _ in actief:
                p.paste(im, (0, 0), im)
            b = p.tobytes()
        enc.stdin.write(b)
        n += 1
    enc.stdin.close()
    enc.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(beeld), "-i", str(film), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "copy", "-r", str(FPS), "-movflags", "+faststart", str(uit)], check=True)
    beeld.unlink()
    print(f"{n} beelden -> {uit}")


if __name__ == "__main__":
    main()
