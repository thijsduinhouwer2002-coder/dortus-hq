"""Clips-week 15 tot 21 dec 2026 (Roep): korte 9:16-clips uit bestaande echte schermopnames.
  python3 maak_clips.py <bronmap> <uitmap>
Bronnen in <bronmap>:
  demo-pro-9x16.mp4  release demo-pro-1 (37,0 s, Pro 1.2.25, AvatarSample_D, CC0); het vierkant y 520..1600 is de
                     kale opname zonder titels (titels staan erboven)
  vrchat.mp4         commercie/verspreiden/reddit-vrchat-avatar-zonder-stem.mp4 (gekeurd, Lotte #918, Daan #928);
                     de band y 380..1460 valt tussen de ingebrande teksten boven en onder
Opmaak (afgekeken, zie kaart): het resultaat in de eerste seconde, 2 regels grote tekst boven, één moment, 10 tot 15 s,
geen eindkaart (loopt rond)."""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HIER = Path(__file__).resolve().parent
FONT = HIER.parent / "regisseur-31" / "fonts" / "Poppins-ExtraBold.ttf"   # OFL 1.1
W, H, FPS = 1080, 1920, 30
VY = 640            # bovenkant van het beeldvenster (1080x1080)
GEEL, WIT, GRIJS, BG = (255, 205, 60), (255, 255, 255), (170, 174, 182), (23, 25, 29)
D = ("demo", 0, 520, 1080, 1080)
V = ("vrchat", 0, 380, 1080, 1080)

# per clip: delen (bron, van, tot) en teksten (van, tot, regel1, regel2, kleine regel); tijden in de uitvoer
CLIPS = {
    "1-avatar-one-click": ([(D, 0.0, 3.55), (D, 3.7, 6.8), (D, 9.0, 12.6)],
        [(0, 3.55, "Your VRoid avatar", "in Blender", None),
         (3.55, 99, "One click:", "a figure with joints", "processing time cut")]),
    "2-knee-stop": ([(D, 16.6, 27.0)],
        [(0, 99, "The knee stops", "at 135°", None)]),
    "3-red-past-limit": ([(V, 25.0, 35.1)],
        [(0, 1.8, "Push the knee", "past its stop", None),
         (1.8, 6.6, "Too far?", "it turns red", None),
         (6.6, 99, "Check it in Blender,", "before you print", None)]),
    "4-stl-per-part": ([(D, 26.3, 36.3)],
        [(0, 4.6, "Export STL:", "one file per part", None),
         (4.6, 99, "10 parts,", "10 STL files", None)]),
    "5-joints-from-skeleton": ([(V, 12.6, 22.8)],
        [(0, 3.4, "9 parts", "from her skeleton", None),
         (3.4, 99, "8 joints,", "one click", None)]),
    "7-avatar-to-stl": ([(D, 0.5, 3.55), (D, 3.7, 6.6), (D, 19.0, 23.6), (D, 31.4, 35.6)],
        [(0, 3.05, "VRoid avatar in", None, None),
         (3.05, 5.95, "One click:", "figure with joints", "processing time cut"),
         (5.95, 10.55, "Knee stops", "at 135°", None),
         (10.55, 99, "One STL", "per part", None)]),
}


def f(k):
    return ImageFont.truetype(str(FONT), k)


def laag(r1, r2, klein, uit):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((W // 2, 250), "CLICK JOINTS PRO", font=f(40), fill=GEEL, anchor="mm")
    groot = f(104)
    for i, r in enumerate([r1, r2]):
        if r:
            k = 104 if groot.getlength(r) <= W - 80 else 88
            d.text((W // 2, 360 + i * 125), r, font=f(k), fill=WIT if i == 0 else GEEL, anchor="mm")
    if klein:
        d.text((W // 2, VY - 42), klein, font=f(38), fill=WIT, anchor="mm")
    d.text((W // 2, VY + 1080 + 60), "Real screen recording in Blender", font=f(34), fill=GRIJS, anchor="mm")
    im.save(uit)


def maak(naam, delen, teksten, bron, uitmap):
    tmp = uitmap / f"_{naam}"
    tmp.mkdir(exist_ok=True)
    ins, fc, labels = [], [], []
    for i, ((src, x, y, w, h), a, b) in enumerate(delen):
        ins += ["-ss", f"{a}", "-t", f"{b - a:.3f}", "-i", str(bron / f"{src}.mp4")]
        fc.append(f"[{i}:v]crop={w}:{h}:{x}:{y},scale=1080:1080,fps={FPS},setsar=1,setpts=PTS-STARTPTS[s{i}]")
        labels.append(f"[s{i}]")
    duur = sum(b - a for _, a, b in delen)
    fc.append("".join(labels) + f"concat=n={len(delen)}:v=1:a=0[film]")
    fc.append(f"color=c=0x{BG[0]:02x}{BG[1]:02x}{BG[2]:02x}:s={W}x{H}:r={FPS}:d={duur:.3f}[bg]")
    fc.append(f"[bg][film]overlay=0:{VY}:shortest=1[v0]")
    n = len(delen)
    for j, (a, b, r1, r2, kl) in enumerate(teksten):
        p = tmp / f"t{j}.png"
        laag(r1, r2, kl, p)
        ins += ["-loop", "1", "-t", f"{duur:.3f}", "-i", str(p)]
        b = min(b, duur + 1)
        fc.append(f"[v{j}][{n + j}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[v{j + 1}]")
    uit = uitmap / f"clip-{naam}.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", f"[v{len(teksten)}]",
           "-t", f"{duur:.3f}", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", "-an", str(uit)]
    subprocess.run(cmd, check=True)
    print(naam, f"{duur:.2f} s", uit)


if __name__ == "__main__":
    bron, uitmap = Path(sys.argv[1]), Path(sys.argv[2])
    uitmap.mkdir(parents=True, exist_ok=True)
    kies = sys.argv[3:] or list(CLIPS)
    for naam in kies:
        maak(naam, *CLIPS[naam], bron, uitmap)
