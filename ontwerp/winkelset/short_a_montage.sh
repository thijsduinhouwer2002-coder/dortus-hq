#!/bin/bash
# Short A: montage van 28 s (18 s knippen op een tel van 0,6 s, daarna 10 s plank), 1080 x 1920, 30 beelden per seconde, zonder geluid. Geen Blender nodig.
#   bash ontwerp/winkelset/short_a_montage.sh                 pakt de nieuwste opnames uit winkelset-2212/short-a en de beelden uit short-a/plank, ongeveer 3 min (GEZIEN met proefbeelden)
#   BEGIN=x.mp4 KNOP=y.mp4 BUIGEN=z.mp4 PLANK=<map, mp4 of een los beeld> KNIPPEN=ander.json UIT=<map> bash ...     andere bronnen
# De knippenlijst staat in short_a_knippen.json; naast elke mp4 hoort de json van de opname (short_a.sh zet hem daar neer).
# Stopt als een knip buiten de opname valt. Waarschuwt als een knip over een sprong loopt. Maakt ook blad.jpg: een beeld per knip, om na te kijken.
set -e
HIER="$(cd "$(dirname "$0")" && pwd -W)"; A=C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/short-a
nieuwste() { ls -1dt "$A"/$1-*/$1.mp4 2>/dev/null | head -1 || true; }
BEGIN=${BEGIN:-$(nieuwste begin)}; KNOP=${KNOP:-$(nieuwste knop)}; BUIGEN=${BUIGEN:-$(nieuwste buigen)}
PLANK=${PLANK:-$A/plank}; KNIPPEN=${KNIPPEN:-$HIER/short_a_knippen.json}; UIT=${UIT:-$A/montage-$(date +%d%m-%H%M%S)}
PYTHONUTF8=1 python - "$KNIPPEN" "$PLANK" "$UIT" "$BEGIN" "$KNOP" "$BUIGEN" <<'PY'
import glob, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
lijst, plank, uit = sys.argv[1:4]
K = json.load(open(lijst, encoding="utf-8")); FPS, TEL = K["fps"], K["tel"]
bron = dict(zip(("begin", "knop", "buigen"), sys.argv[4:7])); fout, info = [], {}
KLEUR = ["-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-threads", "2", "-filter_threads", "2", *a], check=True)
def meet(pad):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "json", pad], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)["streams"][0]; a, b = map(int, s["r_frame_rate"].split("/")); return s["width"], s["height"], a / b, int(s["nb_read_packets"])
def lees(naam):
    if naam not in info:
        pad = bron.get(naam, naam)
        if not pad or not os.path.isfile(pad): sys.exit(f"[montage] opname '{naam}' ontbreekt ({pad or 'nog niet gemaakt'})")
        js = os.path.splitext(pad)[0] + ".json"; j = json.load(open(js, encoding="utf-8")) if os.path.exists(js) else {}
        info[naam] = (pad, *meet(pad), j.get("delen", {}), j.get("sprongen", []))
    return info[naam]
plan, tot = [], 0
for nr, k in enumerate(K["knippen"], 1):
    pad, b, h, fps, n, delen, sprong = lees(k["bron"]); tempo, beelden = k.get("tempo", 1.0), round(k["tellen"] * TEL * FPS)
    if k.get("deel") and k["deel"] not in delen: fout.append(f"knip {nr}: deel {k['deel']} staat niet in {k['bron']}; er zijn: {', '.join(delen)}"); continue
    s = (delen[k["deel"]] / fps if k.get("deel") else 0) + k.get("van", 0); e = s + beelden / FPS * tempo
    if s < 0 or e > n / fps + 0.02: fout.append(f"knip {nr} ({k['bron']} {k.get('deel', '')}) vraagt {s:.2f} tot {e:.2f} s, de opname duurt {n / fps:.2f} s"); continue
    over = [q for q in sprong if s * fps + 1 < q < e * fps - 1]
    if over: print(f"[montage] LET OP knip {nr} ({k['bron']} {k.get('deel', '')}): sprong {over[0] / fps - s:.2f} s na het begin, dat is een extra knip in beeld")
    x, y, br = k.get("vak") or (0, 0, b); ho = min(h, round(br * 16 / 9)); br, ho = br // 2 * 2, ho // 2 * 2
    if x + br > b or y + ho > h: fout.append(f"knip {nr}: vak {k['vak']} valt buiten {b}x{h}"); continue
    plan.append((nr, pad, s, tempo, beelden, x, y, br, ho)); tot += beelden
if fout: sys.exit("[montage] FOUT\n  " + "\n  ".join(fout))
if abs(tot / FPS - 18) > 0.01: print(f"[montage] LET OP: de knippen zijn samen {tot / FPS:.1f} s in plaats van 18")
if not 20 <= len(plan) <= 25: print(f"[montage] LET OP: {len(plan)} knippen, bedoeld zijn er 20 tot 25")
if os.path.exists(uit) and os.listdir(uit): sys.exit(f"[montage] {uit} is niet leeg, ik overschrijf niets")
os.makedirs(os.path.join(uit, "stukken"), exist_ok=True)
def tekst(t, naar, dekking):                       # witte letters, geen kader; een heel zachte schaduw zodat ze op een licht figuur leesbaar blijven
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); f = ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", t["maat"]); s = Image.new("L", im.size, 0)
    ImageDraw.Draw(s).text((t["x"], t["y"] + 1), t["zin"], font=f, fill=255, stroke_width=2); s = s.filter(ImageFilter.GaussianBlur(5)).point(lambda v: min(170, int(v * 1.1)))
    im.putalpha(s); boven = Image.new("RGBA", im.size, (255, 255, 255, 0)); ImageDraw.Draw(boven).text((t["x"], t["y"]), t["zin"], font=f, fill=(255, 255, 255, dekking)); Image.alpha_composite(im, boven).save(naar)
tekst(K["tekst"], f"{uit}/zin.png", 255); tekst(K["label"], f"{uit}/label.png", 215)
namen = []
for nr, pad, s, tempo, beelden, x, y, br, ho in plan:   # elke knip een eigen bestandje: weinig geheugen
    naam = f"stukken/{nr:02d}.mp4"
    ff("-ss", f"{s:.4f}", "-i", pad, "-an", "-vf", f"setpts=(PTS-STARTPTS)/{tempo},fps={FPS},crop={br}:{ho}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop=3",
       "-frames:v", str(beelden), "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-threads", "2", *KLEUR, "-video_track_timescale", "15360", f"{uit}/{naam}")
    if (kreeg := meet(f"{uit}/{naam}")[3]) != beelden: sys.exit(f"[montage] knip {nr} heeft {kreeg} beelden in plaats van {beelden}")
    namen.append(naam)
open(f"{uit}/stukken.txt", "w", encoding="utf-8").write("".join(f"file '{n}'\n" for n in namen))
ps = K["plank_s"]; pn = round(ps * FPS); rgb = ",scale=out_color_matrix=bt709:out_range=tv"
if os.path.isdir(plank):
    n = len(glob.glob(os.path.join(glob.escape(plank), "plank_[0-9][0-9][0-9][0-9].png")))
    if n < pn: sys.exit(f"[montage] {n} van de {pn} plankbeelden in {plank}: eerst short_a_plank.py vol afmaken")
    invoer = ["-framerate", str(FPS), "-i", os.path.join(plank, "plank_%04d.png")]
elif plank.lower().endswith((".png", ".jpg", ".jpeg")) and os.path.isfile(plank): invoer = ["-loop", "1", "-framerate", str(FPS), "-i", plank]; print("[montage] LET OP: de plank is een los beeld, alleen als proef")
elif os.path.isfile(plank): invoer, rgb = ["-i", plank], ""
else: sys.exit(f"[montage] plankbeeld niet gevonden: {plank}")
film = f"{uit}/short-a.mp4"
ff("-f", "concat", "-safe", "0", "-i", f"{uit}/stukken.txt", *invoer, "-i", f"{uit}/zin.png", "-i", f"{uit}/label.png", "-filter_complex",
   f"[0:v]setsar=1[a];[a][2:v]overlay=0:0,format=yuv420p,setsar=1[s1];[1:v]fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920{rgb},format=yuv420p,setsar=1[p];"
   f"[p][3:v]overlay=0:0,format=yuv420p,trim=end_frame={pn},setpts=PTS-STARTPTS,setsar=1[s2];[s1][s2]concat=n=2:v=1[v]", "-map", "[v]", "-an", "-r", str(FPS), "-frames:v", str(tot + pn),
   "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "2", *KLEUR, "-movflags", "+faststart", film)
b, h, fps, n = meet(film)
if (b, h, fps, n) != (1080, 1920, FPS, tot + pn): sys.exit(f"[montage] FOUT: film is {b}x{h}, {fps} fps, {n} beelden; verwacht {tot + pn}")
midden, som = [], 0
for p in plan: midden.append(som + p[4] // 2); som += p[4]
midden += [tot + pn * q // 5 for q in range(5)] + [tot + pn - 1]
ff("-i", film, "-vf", "select='" + "+".join(f"eq(n,{m})" for m in midden) + f"',scale=216:-1,tile=10x{-(-len(midden) // 10)}", "-fps_mode", "vfr", "-frames:v", "1", "-update", "1", "-q:v", "3", f"{uit}/blad.jpg")
print(f"[montage] KLAAR {film}: {n / fps:.1f} s, {len(plan)} knippen ({len(plan) - 1} overgangen plus die naar de plank), {os.path.getsize(film) / 1e6:.1f} MB\n[montage] nakijken: {uit}/blad.jpg")
PY
