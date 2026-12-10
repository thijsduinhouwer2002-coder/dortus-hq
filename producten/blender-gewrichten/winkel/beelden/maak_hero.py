# Hero-loop Click Joints Pro: links tekst met stappen, rechts echte Blender-opname (regisseur-67, AvatarSample_D CC0).
# python maak_hero.py <bron.mp4> <uitmap> <taal en|ja>
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont

BRON, UIT, TAAL = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(UIT, exist_ok=True)
W, H, PW = 1280, 720, 600  # canvas, breedte filmvak rechts
LW = W - PW
BG, GEEL, WIT, GRIJS = (30, 31, 35), (255, 205, 60), (245, 245, 245), (120, 122, 130)
F = "C:/Windows/Fonts/"
if TAAL == "ja":
    fb = lambda s: ImageFont.truetype(F + "YuGothB.ttc", s)
    fr = lambda s: ImageFont.truetype(F + "YuGothM.ttc", s)
    KOP = ["自分のキャラクターを", "動かせるフィギュアに"]
    STAP = ["キャラクターを読み込む", "Figure from rig をクリック", "関節ができて、曲がり具合を確認", "STLで書き出す"]
    ONDER = "VRoid (.vrm)・リグ付きモデル・Meshy / Tripoのモデル"
    kop_s, stap_s = 50, 30
else:
    fb = lambda s: ImageFont.truetype(F + "segoeuib.ttf", s)
    fr = lambda s: ImageFont.truetype(F + "segoeui.ttf", s)
    KOP = ["Your character", "as a poseable figure"]
    STAP = ["Import your character", "Click Figure from rig", "Joints placed, bends checked", "Export STL"]
    ONDER = "VRoid (.vrm) · Blender rigs · Meshy / Tripo models"
    kop_s, stap_s = 56, 32

def paneel(actief, pad):
    im = Image.new("RGB", (LW, H), BG)
    d = ImageDraw.Draw(im)
    x = 56
    d.text((x, 70), "CLICK JOINTS PRO  for Blender", font=fb(24), fill=GEEL)
    y = 118
    for r in KOP:
        d.text((x, y), r, font=fb(kop_s), fill=WIT)
        y += kop_s + 16
    y += 40
    for i, t in enumerate(STAP):
        aan = (i + 1) == actief
        kleur = GEEL if aan else GRIJS
        if aan:
            d.rounded_rectangle((x - 18, y - 10, LW - 30, y + stap_s + 18), radius=12, fill=(48, 49, 56))
        d.ellipse((x, y, x + stap_s + 6, y + stap_s + 6), outline=kleur, width=3, fill=(GEEL if aan else None))
        d.text((x + (stap_s + 6) / 2, y + (stap_s + 6) / 2), str(i + 1), font=fb(stap_s - 8),
               fill=(BG if aan else GRIJS), anchor="mm")
        d.text((x + stap_s + 26, y + 1), t, font=(fb if aan else fr)(stap_s), fill=(WIT if aan else GRIJS))
        y += stap_s + 40
    d.text((x, H - 70), ONDER, font=fr(22), fill=GRIJS)
    im.save(pad)

# stukken: (begin, duur, crop w, h, x, y, stap, stilstand aan het eind)  vak 600x720; ondertitels van de Short vallen buiten de uitsnede
STUK = [(11.6, 1.5, 1000, 1200, 40, 330, 0, 0),    # gekleurde delen met groene boog heup (sterkste beeld eerst)
        (5.0, 1.6, 780, 936, 0, 620, 1, 0),        # avatar met rig in Blender, zonder paneel
        (8.5, 0.65, 540, 648, 480, 230, 2, 0.85),     # alleen de knop Figure from rig, gele rand bij de klik
        (25.0, 1.9, 1080, 1296, 0, 360, 3, 0),     # knie: groene boog, dan rood voorbij de stop
        (13.6, 1.4, 1080, 1296, 0, 360, 4, 1.5)]   # uitgeklapte delen, 1,5 s stil
ins, flt = [], []
for i, (b, du, cw, ch, cx, cy, st, stil) in enumerate(STUK):
    p = os.path.join(UIT, f"p{st}.png")
    if not os.path.exists(p):
        paneel(st, p)
    ins += ["-ss", str(b), "-t", str(du), "-i", BRON, "-loop", "1", "-t", str(du + stil), "-i", p]
    pad = f",tpad=stop_mode=clone:stop_duration={stil}" if stil else ""
    flt.append(f"[{2*i}:v]fps=30,crop={cw}:{ch}:{cx}:{cy},scale={PW}:{H}:flags=lanczos,setsar=1{pad}[v{i}];"
               f"[{2*i+1}:v]fps=30,format=yuv420p,setsar=1[l{i}];[l{i}][v{i}]hstack=2:shortest=1,format=yuv420p[s{i}]")
fc = ";".join(flt) + ";" + "".join(f"[s{i}]" for i in range(len(STUK))) + f"concat=n={len(STUK)}:v=1:a=0[out]"
mp4 = os.path.join(UIT, f"click-joints-pro-hero-{TAAL}.mp4")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", fc, "-map", "[out]", "-an",
                "-c:v", "libx264", "-crf", "24", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4], check=True)
gif = os.path.join(UIT, f"click-joints-pro-hero-{TAAL}.gif")
w = int(sys.argv[4]) if len(sys.argv) > 4 else 960
fps = sys.argv[5] if len(sys.argv) > 5 else "12"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp4, "-vf",
                f"fps={fps},scale={w}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle",
                "-loop", "0", gif], check=True)
for f in (mp4, gif):
    print(f, os.path.getsize(f) // 1024, "KB")
