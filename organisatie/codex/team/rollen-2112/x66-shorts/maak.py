"""Drie staande Shorts (1080x1920) uit de lange film. python maak.py <werkmap> <film.mp4> [1 2 3]
Per shot: welke zinnen, en vakken (van, tot, [x, y, b, h] in de film, y in de Short, hoogte). Tijd van het vak wordt opgerekt naar de zin.
Bordjes van de lange film vallen buiten de uitsnede. Tekst en vlakken via Pillow (drawtext werkt hier niet)."""
import json, os, subprocess, sys, wave
from PIL import Image, ImageDraw, ImageFont
W, FILM = sys.argv[1:3]; WELKE = [int(x) for x in sys.argv[3:]] or [1, 2, 3]
os.makedirs(f"{W}/t", exist_ok=True); FPS = 30; PAUZE = .16; START = .05
BG = (38, 38, 38); LET = "C:/Windows/Fonts/seguisb.ttf"; VET = "C:/Windows/Fonts/segoeuib.ttf"
V = 1340                                      # hoogte beeldvak; daaronder ondertitel (tot 1540) en vrije ruimte voor de knoppen
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots.py"), encoding="utf-8").read())


def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", "-threads", "2", "-filter_threads", "1", *map(str, a)], check=True)
def duur(f):
    with wave.open(f) as w: return w.getnframes() / w.getframerate()


def laag(pad, tekst=None, label=None, toets=None, ly=130):
    im = Image.new("RGBA", (1080, 1920)); d = ImageDraw.Draw(im)
    if tekst:
        f = ImageFont.truetype(VET, 68); r = tekst.split("|"); y = 1352 + (2 - len(r)) * 42
        for x in r:
            assert f.getlength(x) <= 960, (x, f.getlength(x))
            d.text((540, y), x, font=f, fill="white", anchor="ma", stroke_width=5, stroke_fill=(20, 20, 20)); y += 86
    if label:
        f = ImageFont.truetype(LET, 40); b = f.getlength(label)
        d.rounded_rectangle((36, ly, 36 + b + 36, ly + 64), 10, fill=(20, 20, 20, 205)); d.text((54, ly + 32), label, font=f, fill="white", anchor="lm")
    if toets:
        t, x, y = toets; f = ImageFont.truetype(VET, 60); b = max(110, f.getlength(t) + 56)
        d.rounded_rectangle((x, y + 8, x + b, y + 118), 18, fill=(150, 150, 150, 255)); d.rounded_rectangle((x, y, x + b, y + 108), 18, fill=(245, 245, 245, 255))
        d.text((x + b / 2, y + 52), t, font=f, fill=(25, 25, 25), anchor="mm")
    im.save(pad)


def hernoem(pad, dur):
    """Tekening: de bestandsnaam waarvan het einde verandert."""
    n = round(dur * FPS); fr = f"{W}/t/her"; os.makedirs(fr, exist_ok=True)
    [os.remove(f"{fr}/{x}") for x in os.listdir(fr)]
    ff("-ss", 36, "-i", FILM, "-frames:v", 1, "-vf", "crop=544:670:750:185", f"{W}/t/duim.png"); du = Image.open(f"{W}/t/duim.png").convert("RGB").resize((520, 640), Image.LANCZOS)
    f = ImageFont.truetype(LET, 104)
    for i in range(n):
        p = i / n; im = Image.new("RGB", (1080, 1920), BG); d = ImageDraw.Draw(im)
        d.rounded_rectangle((250, 170, 830, 870), 20, fill=(232, 232, 236)); im.paste(du, (280, 200))
        eind = "vrm"
        if p > .50: eind = "vrm"[:max(0, 3 - int((p - .50) / .045))]
        if p > .66: eind = "glb"[:min(3, 1 + int((p - .66) / .055))]
        nieuw = p > .50; t = "avatar."; bt = f.getlength(t); tot = bt + f.getlength("vrm"); x = 540 - tot / 2
        d.rounded_rectangle((x - 40, 950, x + tot + 60, 1110), 12, fill=(24, 24, 24), outline=(84, 130, 200) if p > .3 else (24, 24, 24), width=5)
        if .32 < p <= .50: d.rectangle((x + bt - 4, 972, x + tot + 4, 1088), fill=(60, 100, 170))
        d.text((x, 1030), t, font=f, fill="white", anchor="lm"); d.text((x + bt, 1030), eind, font=f, fill=(255, 208, 90) if nieuw else "white", anchor="lm")
        if p > .50 and (i // 10) % 2 == 0: xx = x + bt + f.getlength(eind) + 6; d.rectangle((xx, 980, xx + 5, 1080), fill="white")
        im.save(f"{fr}/{i:04d}.png", compress_level=1)
    ff("-framerate", FPS, "-i", f"{fr}/%04d.png", "-c:v", "libx264", "-preset", "veryfast", "-crf", 10, "-pix_fmt", "yuv420p", pad)


for n in WELKE:
    S = SHORTS[n]; tijd = []; t = START
    for i in range(len(S["tekst"])):
        d = duur(f"{W}/s{n}-{i}.wav"); tijd.append((t, t + d)); t += d + PAUZE
    eind = t - PAUZE + S.get("na", .5); stuk = []; zin = lambda q: tijd[int(q)][0] + (q % 1) * (tijd[int(q)][1] - tijd[int(q)][0])
    for j, s in enumerate(S["shots"]):
        a = 0 if j == 0 else round(zin(s["vanaf"]) * FPS) / FPS
        b = eind if j == len(S["shots"]) - 1 else round(zin(S["shots"][j + 1]["vanaf"]) * FPS) / FPS
        D, pad = b - a, f"{W}/t/{n}-{j}.mp4"; stuk.append(pad); print(n, j, round(a, 2), round(D, 2))
        if s.get("hernoem"): hernoem(pad, D); continue
        inn, fl = [], [f"color=c=0x{'%02x%02x%02x' % BG}:s=1080x1920:r={FPS}:d={D:.3f}[v0]"]
        for q, (t0, t1, (x, y, bb, hh), yy, h) in enumerate(s["vak"]):
            inn += ["-ss", t0, "-t", round(t1 - t0, 3), "-i", FILM]; bw = round(bb * h / hh / 2) * 2
            fl.append(f"[{q}:v]crop={bb}:{hh}:{x}:{y},setpts=(PTS-STARTPTS)*{D / (t1 - t0):.5f},fps={FPS},scale={bw}:{h}:flags=lanczos,unsharp=5:5:{s.get('scherp', .5)}:5:5:0,tpad=stop_mode=clone:stop_duration=2[p{q}]")
            fl.append(f"[v{q}][p{q}]overlay=(W-w)/2:{yy}:shortest=0[v{q + 1}]")
        ff(*inn, "-filter_complex", ";".join(fl), "-map", f"[v{len(s['vak'])}]", "-t", f"{D:.3f}", "-r", FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", 12, "-pix_fmt", "yuv420p", pad)
    open(f"{W}/t/{n}.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in stuk))
    ff("-f", "concat", "-i", f"{W}/t/{n}.txt", "-c", "copy", f"{W}/t/{n}-kaal.mp4")
    lagen = []
    for i, z in enumerate(S["tekst"]):
        st = z if isinstance(z, list) else [z]; tot = sum(len(x) for x in st); a, b = tijd[i]; k = [0]
        for x in st: k.append(k[-1] + len(x) / tot)
        if i in S.get('knip', {}): k = [0, *S['knip'][i], 1]
        for q, x in enumerate(st): lagen.append((a + (b - a) * k[q], b + PAUZE if q == len(st) - 1 else a + (b - a) * k[q + 1], dict(tekst=x)))
    lagen[-1] = (lagen[-1][0], eind, lagen[-1][2])
    lagen[0] = (0, *lagen[0][1:])
    for a, b, kw in S["extra"]: lagen.append((0 if a == 0 else zin(a), eind if b == 99 else zin(b), kw))
    inn, fl, v = ["-reinit_filter", 0, "-i", f"{W}/t/{n}-kaal.mp4"], [], "0:v"
    for q, (a, b, kw) in enumerate(lagen):
        laag(f"{W}/t/{n}-l{q}.png", **kw); inn += ["-i", f"{W}/t/{n}-l{q}.png"]
        fl.append(f"[{v}][{q + 1}:v]overlay=enable='gte(t,{a:.3f})*lt(t,{b:.3f})'[o{q}]"); v = f"o{q}"
    k = len(lagen) + 1
    for i in range(len(tijd)):
        inn += ["-i", f"{W}/s{n}-{i}.wav"]; fl.append(f"[{k + i}:a]aresample=48000,adelay={round(tijd[i][0] * 1000)}[a{i}]")
    fl.append("".join(f"[a{i}]" for i in range(len(tijd))) + f"amix={len(tijd)}:normalize=0,apad,acompressor=threshold=-22dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000,aformat=channel_layouts=stereo[a]")
    ff(*inn, "-filter_complex", ";".join(fl), "-map", f"[{v}]", "-map", "[a]", "-t", f"{eind:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", 17, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{W}/short-{n}.mp4")
    ff("-i", f"{W}/short-{n}.mp4", "-vf", "fps=2,scale=300:-1,tile=10x6", "-frames:v", 1, "-update", 1, "-q:v", 4, f"{W}/blad-{n}.jpg")
    print(n, "klaar", round(eind, 2))
