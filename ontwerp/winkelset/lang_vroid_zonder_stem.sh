#!/bin/bash
# Lange VRoid-film (release yt-lang-1, 5:59) zonder stem: haalt het geluid eruit, knipt stille stukken weg, houdt het
# beeld even vast waar een klik te snel ging, en legt nieuwe tekst over zinnen die niet meer kloppen.
#   bash ontwerp/winkelset/lang_vroid_zonder_stem.sh proef [map]   plan, hoofdstukken, .srt en tekstlagen; geen ffmpeg
#   bash ontwerp/winkelset/lang_vroid_zonder_stem.sh maak          de film (rekent op 2 draden, stuk voor stuk)
# Uitvoer: commercie/filmpjes/yt-lang/zonderstem/. Bestaat de film al, dan stopt het script. Afgebroken? Gewoon opnieuw.
# Oordeel en teksten: organisatie/codex/team/rollen-2112/m60-langvroid-2312.md
set -eu
HIER="$(cd "$(dirname "$0")" && pwd -W)"; HQ="$(cd "$HIER/../.." && pwd -W)"
MODE=${1:-}; case $MODE in proef|maak) ;; *) sed -n '2,8p' "$0"; exit 2;; esac
UIT=$HQ/commercie/filmpjes/yt-lang/zonderstem; [ "$MODE" = proef ] && UIT=${2:-$(cygpath -m "$(mktemp -d)")}
BRON=${BRON:-$UIT/bron}; REL=https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/yt-lang-1
mkdir -p "$UIT" "$BRON"
haal() { # $1 bestand, $2 sha256
  [ -f "$BRON/$1" ] || curl -fsSL -o "$BRON/$1" "$REL/$1"
  [ "$(sha256sum < "$BRON/$1" | cut -d' ' -f1)" = "$2" ] || { echo "ander bestand dan nagekeken: $BRON/$1"; exit 3; }; }
haal tijden.json 62abb9e7046dbbdee5ca409bf8789e89d7cf22222530e4024b5965dc34e55f51
[ "$MODE" = maak ] && haal yt-lang.mp4 a908a7b1dce696a8fa8b199b27de1d014ca02e9bcd6f316314659522d421a718
export PYTHONUTF8=1
python - "$MODE" "$HQ" "$BRON" "$UIT" <<'PY'
import json, subprocess, sys
from pathlib import Path
mode, hq, bron, uit = sys.argv[1], *map(Path, sys.argv[2:])
sys.path.insert(0, str(hq / "commercie/filmpjes/yt-lang"))
import monteer_lang as m                      # zelfde letter, maat en regelafbreking als in de film
from PIL import Image, ImageDraw
FPS = 30
# begin, eind (tijd in de oude film), seconden vasthouden op het laatste beeld, nieuwe tekst ("" = tekst in de film blijft), hoofdstuk
P = [
 (0.0, 6.9, 0, "", "Your avatar as a poseable figure"),
 (7.1, 16.5, 0, "", ""),
 (25.6, 31.2, 0, "First the free add-on: one ball joint. Then Click Joints Pro, which adds the joints from the rig.", ""),
 (31.2, 35.0, 0, "The avatar is a free VRoid sample, licensed CC0.", ""),
 (38.97, 63.85, 1.3, "", "Free add-on: your first ball joint"),
 (63.85, 76.6, 0, "", ""),
 (76.9, 82.6, 0, "The color shows the fit: green good, yellow tight, red too thin.", ""),
 (82.86, 87.2, 0, "", ""),
 (87.85, 93.4, 0, "Click Joints Pro reads your character's rig and adds the joints in one click. Results vary by model.", "Import your VRoid avatar (VRM)"),
 (95.1, 101.3, 0, "Install Pro first: Edit, Preferences, Get Extensions, Install from Disk. Keep the zip zipped.", ""),
 (103.2, 109.2, 0, "Rename your file from .vrm to .glb. The import window only shows .glb and .gltf files.", ""),
 (113.2, 129.85, 1.6, "", ""),
 (129.85, 130.25, 0, "", ""),
 (130.92, 158.35, 0, "", "Scale to about 30 cm"),
 (158.98, 185.6, 4.5, "", "Fit test for your printer"),
 (185.6, 189.2, 0, "Then hide the strip with the eye icon.", ""),
 (195.45, 205.1, 2.5, "", "Make it watertight"),
 (205.1, 226.9, 0, "", ""),
 (227.56, 228.6, 1.6, "", "Figure from rig"),
 (228.6, 230.1, 0, "", ""),
 (230.4, 236.0, 0, "Processing time cut. A full figure takes a few minutes, a detailed one 10 minutes or more.", ""),
 (236.0, 241.8, 0, "On this avatar: hinges at the elbows, knees and hips, ball joints at the shoulders.", ""),
 (241.8, 247.5, 0, "The neck was skipped here. Check every joint before you print, even if you see no warning.", ""),
 (247.7, 257.4, 1.5, "", ""),
 (264.33, 272.0, 0, "Click a part to see its joint. This is the left knee, a hinge. The arc shows how far it bends.", "How far each joint bends"),
 (272.2, 279.2, 2.5, "", ""),
 (279.2, 282.7, 0, "", ""),
 (287.9, 293.7, 0, "Elbows bend like the knees. The shoulders tilt about 20 degrees.", ""),
 (293.97, 294.3, 4.9, "Exploded view is on from the start: it pulls the parts a little apart, so you can see every joint.", ""),
 (294.3, 296.2, 1.2, "Click it off to see the figure closed.", ""),
 (296.2, 298.6, 0, "Click it again to see the joints.", ""),
 (304.9, 307.65, 0, "", "Export STL, free and Pro download"),
 (307.9, 312.6, 0, "Every part becomes its own STL file, in millimeters.", ""),
 (316.34, 322.0, 0, "", ""),
 (322.2, 327.6, 0, "Click Joints Pro: Personal for your own figures, Studio if you want to sell them.", ""),
 (327.6, 331.6, 0, "For Pro we recommend Blender 4.5 or newer.", ""),
 (333.8, 340.0, 0, "", ""),
 (340.3, 345.8, 0, "Every character is different, so check every joint before you print. Links are in the description.", ""),
 (347.7, 359.7, 0, "", ""),
]
z = json.loads((bron / "tijden.json").read_text(encoding="utf-8"))
oud = [dict(s) for q in z["zinnen"] for s in m.ondertitel_stukken(q)]
oud[0]["begin"] = 0.0
lagen = uit / "lagen"; lagen.mkdir(exist_ok=True)
meet = ImageDraw.Draw(Image.new("L", (1, 1))); f = m.font(m.GROOT); lh = int(m.GROOT * 1.22)

def vak(rs):                                  # zelfde vak als tekst_png in monteer_lang.py
    b, h = max(meet.textlength(r, font=f) for r in rs), lh * len(rs)
    return (m.W - b) / 2 - 30, m.ONDER_Y - h - 16, (m.W + b) / 2 + 30, m.ONDER_Y + 10

def laag(tekst, onder, pad):
    rs = m.regels(tekst, f, m.BREED_MAX)
    if len(rs) > 2: sys.exit(f"meer dan twee regels: {tekst}")
    v = [vak(rs)] + [vak(s["regels"]) for s in onder]
    v = [min(q[0] for q in v) - 3, min(q[1] for q in v) - 3, max(q[2] for q in v) + 3, max(q[3] for q in v) + 3]
    im = Image.new("RGBA", (m.W, m.H)); d = ImageDraw.Draw(im)
    d.rounded_rectangle(v, radius=18, fill=(12, 12, 14, 255))
    y = (v[1] + v[3] - lh * len(rs)) / 2 - 3  # midden in het vak
    for r in rs:
        d.text(((m.W - d.textlength(r, font=f)) / 2, y), r, font=f, fill="white", stroke_width=3, stroke_fill="black"); y += lh
    im.save(pad); return rs

t, srt, hs, stuk, fout = 0.0, [], [], [], []
for i, (a, b, vast, tekst, hoofd) in enumerate(P):
    ka, n = round(a * FPS), round(b * FPS) - round(a * FPS); a, b = ka / FPS, (ka + n) / FPS
    tot = n + round(vast * FPS); d = tot / FPS
    onder = [s for s in oud if s["begin"] < b and s["eind"] + 0.12 > a]
    if i and P[i - 1][1] > P[i][0]: fout.append(f"stuk {i} overlapt")
    if hoofd: hs.append((t, hoofd))
    png = None
    if tekst:
        png = lagen / f"{i:02d}.png"; rs = laag(tekst, onder, png); srt.append([t, t + d, rs])
    else:
        for s in onder:
            x, y = max(a, s["begin"]) - a + t, (min(b, s["eind"]) - a + t if s["eind"] < b - 0.05 else t + d)
            if srt and srt[-1][2] == s["regels"] and x - srt[-1][1] < 0.2: srt[-1][1] = y
            else: srt.append([x, y, s["regels"]])
    stuk.append((ka, n, tot, png)); t += d
for x, y, rs in srt:                          # leestijd: hooguit 20 tekens per seconde, minstens 1,5 s
    c = sum(map(len, rs)); nodig = max(1.5, c / 20)
    if y - x < nodig: fout.append(f"te kort ({y-x:.1f} s, nodig {nodig:.1f}) op {x:.1f}: {' '.join(rs)}")
kop = "\n".join(f"{int(x)//60}:{int(x)%60:02d} {n}" for x, n in hs)
(uit / "hoofdstukken.txt").write_text(kop + "\n", encoding="utf-8")
(uit / "vroid-zonderstem.srt").write_text("\n".join(f"{k}\n{m.srt_tijd(x)} --> {m.srt_tijd(y)}\n" + "\n".join(rs) + "\n" for k, (x, y, rs) in enumerate(srt, 1)), encoding="utf-8")
print(kop); print(f"lengte {int(t)//60}:{t%60:04.1f}, {len(stuk)} stukken, {sum(1 for s in stuk if s[3])} met nieuwe tekst"); print("LET OP: " + "\nLET OP: ".join(fout) if fout else "leestijd en volgorde goed")
if mode == "proef": print("map:", uit); sys.exit(0)

doel = uit / "vroid-zonderstem.mp4"
if doel.exists(): sys.exit(f"bestaat al, niets gedaan: {doel}")
def tel(p): return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True).stdout.strip().strip(","))
delen = uit / "delen"; delen.mkdir(exist_ok=True); lijst = []
for i, (ka, n, tot, png) in enumerate(stuk):
    p = delen / f"{i:02d}-{ka}-{tot}.mp4"; lijst.append(p)
    if p.exists(): continue
    tmp = delen / "bezig.mp4"
    keten = f"[0:v]setpts=PTS-STARTPTS,fps={FPS},trim=end_frame={n},tpad=stop_mode=clone:stop={tot - n}[a]"
    keten += ";[a][1:v]overlay=format=auto:eof_action=repeat,format=yuv420p[v]" if png else ";[a]format=yuv420p[v]"
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-threads", "2", "-ss", f"{max(0, ka / FPS - 0.01):.4f}", "-t", f"{n / FPS + 0.5:.3f}", "-i", str(bron / "yt-lang.mp4")]
        + (["-i", str(png)] if png else []) + ["-filter_complex_threads", "2", "-filter_complex", keten, "-map", "[v]", "-an", "-frames:v", str(tot),
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "2", "-r", str(FPS), "-video_track_timescale", "15360", str(tmp)], check=True)
    if tel(tmp) != tot: sys.exit(f"FOUT: stuk {i} heeft {tel(tmp)} beelden, verwacht {tot}")
    tmp.replace(p); print(f"stuk {i + 1}/{len(stuk)} klaar", flush=True)
(delen / "lijst.txt").write_text("".join(f"file '{p.name}'\n" for p in lijst), encoding="utf-8")
tmp = uit / "bezig.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "concat", "-safe", "0", "-i", str(delen / "lijst.txt"), "-map", "0:v:0", "-c", "copy", "-an", "-movflags", "+faststart", str(tmp)], check=True)
if tel(tmp) != sum(s[2] for s in stuk): sys.exit("FOUT: aantal beelden klopt niet, bekijk bezig.mp4")
if subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(tmp)], capture_output=True, text=True).stdout.strip(): sys.exit("FOUT: er zit nog geluid in")
tmp.replace(doel); print("KLAAR", doel)
PY
