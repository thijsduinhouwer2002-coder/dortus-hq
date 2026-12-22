"""Schaal R3 in het Japans: zet de Japanse tekst en stem op de schone montage (zonder Engelse tekst).

    python maak.py film  <schaal-r3-schoon.mp4> <stem.wav> <NotoSansJP.ttf> <uit.mp4>
    python maak.py proef <schaal-r3.mp4>                   <NotoSansJP.ttf> <proefblad.jpg>   (alleen tekst, op een egale achtergrond, naast R3)

Tijden en teller zijn per beeld van schaal-r3.mp4 afgelezen (30 fps, 512 beelden, wissels op beeld 24, 108, 308 en 391).
Lettertypen: Noto Sans JP en Bricolage Grotesque (OFL). Tekst staat op dezelfde plek als in R3, midden op x = 515.
"""
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
LATIJN = os.path.join(HIER, "../../../../../dortus-site/assets/fonts/bricolage-grotesque-latin-wght-normal.woff2")
W, H, FPS, N, MX = 1080, 1920, 30, 512, 515
CREME, GEEL, GROEN, LILA = (255, 244, 226), (255, 208, 82), (92, 240, 208), (206, 194, 226)
# afgelezen schaal in procent, beeld 215 tot en met 248; ervoor 100, erna 50
TEL = [99, 99, 98, 97, 96, 95, 94, 92, 91, 89, 87, 86, 84, 82, 80, 78, 76, 74, 72, 71, 69, 67, 65, 63, 62, 60, 58, 57, 56, 54, 53, 52, 52, 51]


def procent(n):
    return 100 if n < 215 else TEL[n - 215] if n - 215 < len(TEL) else 50


def staat(n):
    """(kop 1, kop 2, regel groot, regel klein, adres) voor beeld n."""
    if n < 108:
        return "半分に縮めてプリント", "関節のすき間は？", None, None if n < 24 else "肩の関節" if n < 61 else "ボールと受け", None
    if n < 308:
        p = procent(n)
        return "肩関節のすき間", f"大きさ {p}%", f"{p * .2 / 100 + 1e-9:.2f} mm", "断面" if n < 252 else "プリントできる？", None
    if n < 391:
        return "大きさを決めて、", "それから関節", None, "すき間は設定どおり", None
    return "Click Joints Pro", "Blenderアドオン", None, "結果はモデルによって違います", "dortus.com/ja/avatar"


def letters(font):
    def J(px, dik=800):
        f = ImageFont.truetype(font, px)
        f.set_variation_by_axes([dik])
        return f

    def L(px, dik=800):
        f = ImageFont.truetype(LATIJN, px)
        f.set_variation_by_axes([dik])
        return f
    return J, L


def laag(s, J, L):
    k1, k2, groot, klein, adres = s
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)
    d.line((98, 200, 214, 200), fill=GEEL, width=5)
    d.text((241, 200), "VRoid D  /  3Dレンダー", font=J(38, 700), fill=LILA, anchor="lm")

    def rij(y, t, f, kl):
        rand = max(4, f.size // 14)
        d.text((MX, y), t, font=f, fill=kl, anchor="ms", stroke_width=rand, stroke_fill=(24, 14, 34, 150))
        d.text((MX, y), t, font=f, fill=kl, anchor="ms")
    past = lambda t, px, dik=850: J(min(px, int(900 / J(100, dik).getlength(t) * 100)), dik)  # noqa: E731  hooguit 900 px breed
    rij(338, k1, L(104) if k1.isascii() else past(k1, 100), CREME)
    rij(446, k2, past(k2, 100), GEEL)
    if groot:
        rij(1300, groot, L(116), CREME)
        rij(1384, klein, past(klein, 60, 700), GROEN)
    elif adres:
        rij(1262, klein, J(44, 600), LILA)
        rij(1360, adres, L(70), GEEL)
        w = L(70).getlength(adres) / 2
        d.line((MX - w, 1392, MX + w, 1392), fill=GEEL, width=5)
    elif klein:
        rij(1332, klein, past(klein, 66, 750), CREME)
    return im


def film(schoon, stem, font, uit):
    J, L = letters(font)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-threads", "2", "-i", schoon, "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", stem, "-filter_complex_threads", "2",
                          "-filter_complex", "[0:v][1:v]overlay=format=auto,format=yuv420p[v];[2:a]loudnorm=I=-17:TP=-2:LRA=7,aresample=48000[a]",
                          "-map", "[v]", "-map", "[a]", "-frames:v", str(N), "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "2",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", uit], stdin=subprocess.PIPE)
    vorig = data = None
    for n in range(N):
        s = staat(n)
        if s != vorig:
            data, vorig = laag(s, J, L).tobytes(), s
        p.stdin.write(data)
    p.stdin.close()
    assert p.wait() == 0
    print("klaar", uit)


def proef(r3, font, uit):
    J, L = letters(font)
    ts = [10, 40, 80, 150, 231, 280, 340, 450]
    b, h = 270, 480
    blad = Image.new("RGB", (len(ts) * (b + 6), 2 * h + 34), "white")
    d = ImageDraw.Draw(blad)
    for i, n in enumerate(ts):
        q = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{n / FPS:.3f}", "-i", r3, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           capture_output=True, check=True).stdout
        eng = Image.frombytes("RGB", (W, H), q)
        ja = Image.new("RGBA", (W, H), (46, 30, 62, 255))
        ja.alpha_composite(laag(staat(n), J, L))
        d.text((i * (b + 6) + 4, 4), f"{n / FPS:.1f} s", fill="black", font=L(20))
        blad.paste(eng.resize((b, h), Image.LANCZOS), (i * (b + 6), 30))
        blad.paste(ja.convert("RGB").resize((b, h), Image.LANCZOS), (i * (b + 6), 34 + h))
    blad.save(uit, quality=92)
    print("klaar", uit, blad.size)


if __name__ == "__main__":
    {"film": film, "proef": proef}[sys.argv[1]](*sys.argv[2:])
