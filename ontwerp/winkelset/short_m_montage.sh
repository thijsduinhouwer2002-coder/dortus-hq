#!/bin/bash
# Short M ("hide it or leave it?", robot): ongelijke knippen, zinnen met eigen tijden, geen kader, geen merknaam. 1080 x 1920, 30 beelden per seconde.
#   PROEF=1 bash ontwerp/winkelset/short_m_montage.sh                alleen controles en losse beelden (telefoonmaat), geen film
#   bash ontwerp/winkelset/short_m_montage.sh                        film zonder geluid
#   MUZIEK=nummer.mp3 MUZIEK_BRON="titel, artiest, licentie" bash ...  met muziek; MUZIEK_VAN=12 begint op 12 s in het nummer
#   KLIK=klik.wav KLIK_BRON="zelf opgenomen, datum" bash ...          klikgeluid op de echte klikken; zonder KLIK komt er geen
#   STIL=<map>/stil.mp4 MUZIEK=... bash ...                           alleen ander geluid onder een al gemaakte film (beeld blijft gelijk)
#   ZIN=hide|trade|ugly  ROBOT=<map>  KNIPPEN=<json>  UIT=<nieuwe map>
# Stopt bij: ontbrekend of te kort bronstuk, een knip over een sprong, tekst buiten het veilige vak, tekst die te kort staat, een wachttijd die niet
# klopt met de opname, geluid zonder bron. Overschrijft niets. Gebruikt geen Blender.
set -e
HIER="$(cd "$(dirname "$0")" && pwd -W)"
export ROBOT=${ROBOT:-C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/fabriek/robot} KNIPPEN=${KNIPPEN:-$HIER/short_m_knippen.json} ZIN=${ZIN:-hide}
export UIT=${UIT:-C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/short-m/$([ -n "$PROEF" ] && echo proef || echo film)-$(date +%d%m-%H%M%S)}
export PROEF MUZIEK MUZIEK_BRON MUZIEK_VAN KLIK KLIK_BRON STIL HOL="$HIER/../../producten/steam-hol/godot/geluid/muziek_hol.ogg"
PYTHONUTF8=1 python - <<'PY'
import glob, hashlib, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageStat
E = lambda n, s="": (os.environ.get(n) or s).strip()
B, H, VEILIG = 1080, 1920, (48, 150, 960, 1545)        # links, boven, rechts, onder: daarbuiten liggen de knoppen en de titel van Shorts (GOK, ruim genomen)
K = json.load(open(E("KNIPPEN"), encoding="utf-8")); FPS, uit, fout = K["fps"], E("UIT"), []
KLEUR = ["-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
def stop(t): sys.exit(f"[short-m] STOP: {t}")
def ff(*a, dr="2"): subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", "-threads", dr, "-filter_threads", dr, *a], check=True)
def probe(pad, *w): return json.loads(subprocess.run(["ffprobe", "-v", "error", *w, "-of", "json", pad], capture_output=True, text=True, check=True).stdout)
def beelden(pad):
    s = probe(pad, "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets")["streams"][0]
    a, b = map(int, s["r_frame_rate"].split("/")); return s["width"], s["height"], a / b, int(s["nb_read_packets"])
def bron(naam):                                        # nieuwste opname waar mp4 en json allebei van zijn
    m = sorted(glob.glob(f"{glob.escape(E('ROBOT'))}/{naam}-*/{naam}.mp4"), key=os.path.getmtime)
    if not m: stop(f"opname '{naam}' ontbreekt in {E('ROBOT')}")
    if not os.path.isfile(js := m[-1][:-4] + ".json"): stop(f"{js} ontbreekt")
    j = json.load(open(js, encoding="utf-8"))
    if not j.get("klaar"): stop(f"{js} zegt niet 'klaar'")
    return m[-1].replace("\\", "/"), beelden(m[-1]), j

# ---- 1. knippen, alles in hele beelden
bronnen, plan, tot, klikken = {}, [], 0, []
for nr, k in enumerate(K["knippen"], 1):
    pad, (b, h, fps, n), j = bronnen.setdefault(k["bron"], None) or bronnen.update({k["bron"]: bron(k["bron"])}) or bronnen[k["bron"]]
    if fps != FPS: stop(f"{pad} heeft {fps} beelden per seconde, niet {FPS}")
    if k["deel"] not in j["delen"]: fout.append(f"knip {nr}: deel {k['deel']} staat niet in {k['bron']}"); continue
    s = j["delen"][k["deel"]] + round(k["van"] * FPS); lang = round(k["duur"] * FPS); echt = lang - round(k.get("houd", 0) * FPS); e = s + echt
    if s < 0 or echt < 1 or e > n: fout.append(f"knip {nr}: vraagt beeld {s} tot {e}, {k['bron']} heeft er {n}"); continue
    over = [q for q in j["sprongen"] if s < q < e]
    if over and not k.get("sprong_ok"): fout.append(f"knip {nr}: loopt over een sprong op beeld {over[0]} (nog {over[0] - s} beelden vanaf het begin)")
    x, y, br = k.get("vak") or (0, 0, b); ho = min(h, round(br * 16 / 9)) // 2 * 2
    if x < 0 or y < 0 or x + br > b or y + ho > h: fout.append(f"knip {nr}: vak valt buiten het beeld")
    if abs(ho / br - 16 / 9) > 0.01: fout.append(f"knip {nr}: vak is niet 9:16")
    if k.get("klik"):
        q = j["delen"][k["klik"]]
        if s <= q < e: klikken.append((tot + q - s) / FPS)
        else: fout.append(f"knip {nr}: de klik (beeld {q}) valt niet in de knip")
    plan.append((pad, s, echt, lang, x, y, br, ho)); tot += lang
d = [p[3] for p in plan]
if any(d[i] == d[i + 1] == d[i + 2] for i in range(len(d) - 2)): fout.append("drie knippen achter elkaar even lang")
wacht = bronnen["knop"][2].get("rekentijd_s") if "knop" in bronnen else None
if wacht is None or abs(wacht - K["wacht_s"]) > 2: fout.append(f"de tekst noemt {K['wacht_s']} s wachten, de opname mat {wacht}")
pn = round(K["plank_s"] * FPS); plank = f"{E('ROBOT')}/plank"
mist = [i for i in range(1, pn + 1) if not os.path.isfile(f"{plank}/plank_{i:04d}.png")]
if mist: fout.append(f"{len(mist)} van de {pn} renderbeelden ontbreken in {plank}, de eerste is {mist[0]:04d}")
totaal = tot + pn

# ---- 2. tekst: past hij, staat hij lang genoeg
if E("ZIN") not in K["varianten"]: stop(f"ZIN={E('ZIN')} bestaat niet; kies uit {', '.join(K['varianten'])}")
F = ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", K["maat"]); teksten, eind = [], 0
def kader(t): return ImageDraw.Draw(Image.new("L", (B, H))).multiline_textbbox((t["x"], t["y"]), t["zin"], font=F, spacing=10)
for t in K["teksten"]:
    if t["zin"].startswith("@"): t["zin"] = K["varianten"][E("ZIN")][t["zin"][1:]]
    kort = t["zin"].replace("\n", " "); q = kader(t); nodig = max(1.2, 0.3 * len(kort.split())); a, z = round(t["van"] * FPS), round(t["tot"] * FPS)
    if q[0] < VEILIG[0] or q[1] < VEILIG[1] or q[2] > VEILIG[2] or q[3] > VEILIG[3]: fout.append(f"tekst '{kort}' staat op {tuple(map(round, q))}, het veilige vak is {VEILIG}")
    if (z - a) / FPS < nodig - 0.01: fout.append(f"tekst '{kort}' staat {(z - a) / FPS:.1f} s, lezen vraagt {nodig:.1f} s")
    if a < eind or z > totaal: fout.append(f"tekst '{kort}' overlapt de vorige of loopt buiten de film")
    if "click joints" in kort.lower(): fout.append(f"merknaam in tekst '{kort}'")
    eind = z; teksten.append((t, kort, a, z, q))
lab = [x for x in teksten if x[1] == "3D render"]
if not lab or lab[0][2] > tot or lab[0][3] < totaal: fout.append("'3D render' staat niet over de hele render")

# ---- 3. geluid
def geluid(naam):
    pad = E(naam)
    if not pad or pad.lower() == "stil": return None
    if not os.path.isfile(pad): fout.append(f"{naam}: {pad} bestaat niet"); return None
    if not E(naam + "_BRON"): fout.append(f'{naam}_BRON ontbreekt: zet erin waar het geluid vandaan komt en welke licentie')
    md = lambda p: hashlib.md5(open(p, "rb").read()).hexdigest()
    if "muziek_hol" in os.path.basename(pad).lower() or (os.path.isfile(E("HOL")) and md(pad) == md(E("HOL"))): fout.append("muziek_hol.ogg mag hier niet onder")
    return pad
muziek, klik = geluid("MUZIEK"), geluid("KLIK"); mv = float(E("MUZIEK_VAN", "0"))
if muziek and float(probe(muziek, "-show_entries", "format=duration")["format"]["duration"]) - mv < totaal / FPS: fout.append("het nummer is korter dan de film")
if E("STIL") and not os.path.isfile(E("STIL")): fout.append(f"STIL: {E('STIL')} bestaat niet")
if fout: stop("\n  " + "\n  ".join(fout))
if os.path.exists(uit) and os.listdir(uit): stop(f"{uit} is niet leeg")
os.makedirs(uit, exist_ok=True)
print(f"[short-m] controles goed: {len(plan)} knippen {[round(v / FPS, 1) for v in d]} + render {K['plank_s']} s = {totaal / FPS:.1f} s; klikken op {[round(k, 2) for k in klikken]} s; wachttijd gemeten {wacht} s")

def tekstlaag(t):                                      # wit, geen kader, zachte schaduw
    s = Image.new("L", (B, H), 0); ImageDraw.Draw(s).multiline_text((t["x"], t["y"] + 2), t["zin"], font=F, fill=255, spacing=10, stroke_width=4)
    im = Image.new("RGBA", (B, H), (0, 0, 0, 0)); im.putalpha(s.filter(ImageFilter.GaussianBlur(7)).point(lambda v: min(200, int(v * 1.3))))
    w = Image.new("RGBA", (B, H), (255, 255, 255, 0)); ImageDraw.Draw(w).multiline_text((t["x"], t["y"]), t["zin"], font=F, fill=(255, 255, 255, 255), spacing=10)
    return Image.alpha_composite(im, w)
def los(f, naar):                                      # een los beeld van de film, zonder tekst
    if f >= tot: Image.open(f"{plank}/plank_{f - tot + 1:04d}.png").convert("RGB").resize((B, H), Image.LANCZOS).save(naar); return
    for pad, s, echt, lang, x, y, br, ho in plan:
        if f < lang: break
        f -= lang
    ff("-ss", f"{(s + min(f, echt - 1) - 0.25) / FPS:.5f}" if s + f else "0", "-i", pad, "-frames:v", "1", "-vf", f"crop={br}:{ho}:{x}:{y},scale={B}:{H}:flags=lanczos", naar, dr="1")
def blad(ims, naar, per):
    b, h = ims[0].size; o = Image.new("RGB", (b * per, h * -(-len(ims) // per)))
    for i, m in enumerate(ims): o.paste(m, (b * (i % per), h * (i // per)))
    o.save(naar, quality=92)
if E("PROEF"):
    tel, rij, som = [], [], 0
    for i, (t, kort, a, z, q) in enumerate(teksten, 1):
        laag = tekstlaag(t)
        for w, f in (("begin", a), ("midden", (a + z) // 2), ("eind", z - 1)):
            los(f, p := f"{uit}/tekst{i}-{w}-zonder.png"); im = Image.open(p).convert("RGB")
            donker = Image.composite(Image.new("RGB", im.size), im, laag.getchannel("A").point(lambda v: v if v <= 200 else 200)).convert("L").crop(tuple(map(round, q)))
            fel = sum(donker.histogram()[150:]) / (donker.width * donker.height)
            if fel > 0.10: print(f"[short-m] LET OP '{kort}' ({w}): {fel:.0%} van de ondergrond is licht, zelf bekijken")
            im.paste(laag, (0, 0), laag); im = im.resize((390, 693), Image.LANCZOS); im.save(f"{uit}/tekst{i}-{w}.png"); tel.append(im)
            os.remove(p)
    for p in [*[x[3] for x in plan], pn]:
        for f in (som, som + p - 1): los(f, q := f"{uit}/k{f}.png"); rij.append(Image.open(q).convert("RGB").resize((270, 480), Image.LANCZOS)); os.remove(q)
        som += p
    blad(tel, f"{uit}/telefoon.jpg", 6); blad(rij, f"{uit}/knippen.jpg", 8); print(f"[short-m] PROEF klaar: {uit}/telefoon.jpg (tekst: begin, midden, eind) en {uit}/knippen.jpg (eerste en laatste beeld per knip)"); sys.exit()

# ---- 4. beeld
stil = E("STIL")
if stil:
    if beelden(stil) != (B, H, FPS, totaal): stop(f"{stil} past niet bij deze knippenlijst")
else:
    stil = f"{uit}/stil.mp4"; os.makedirs(f"{uit}/stukken")
    for i, (pad, s, echt, lang, x, y, br, ho) in enumerate(plan, 1):
        p = f"{uit}/stukken/{i:02d}.mp4"
        ff("-ss", f"{max(0, (s - 0.25) / FPS):.5f}", "-i", pad, "-an", "-vf", f"trim=end_frame={echt},setpts=N/{FPS}/TB,crop={br}:{ho}:{x}:{y},scale={B}:{H}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop={lang - echt}",
           "-frames:v", str(lang), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", *KLEUR, "-video_track_timescale", "15360", p)
        if beelden(p)[3] != lang: stop(f"stuk {i} heeft {beelden(p)[3]} beelden in plaats van {lang}")
    open(f"{uit}/stukken.txt", "w").write("".join(f"file 'stukken/{i:02d}.mp4'\n" for i in range(1, len(plan) + 1)))
    lagen, inv = "", []
    for i, (t, kort, a, z, q) in enumerate(teksten):
        tekstlaag(t).save(f"{uit}/tekst{i + 1}.png"); inv += ["-i", f"{uit}/tekst{i + 1}.png"]; lagen += f"[v{i}][{i + 2}:v]overlay=0:0:enable='between(n,{a},{z - 1})'[v{i + 1}];"
    ff("-f", "concat", "-safe", "0", "-i", f"{uit}/stukken.txt", "-framerate", str(FPS), "-start_number", "1", "-i", f"{plank}/plank_%04d.png", *inv, "-filter_complex",
       f"[0:v]setsar=1,format=yuv420p[a];[1:v]trim=end_frame={pn},setpts=PTS-STARTPTS,scale={B}:{H}:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[b];"
       f"[a][b]concat=n=2:v=1[v0];{lagen}[v{len(teksten)}]format=yuv420p[v]", "-map", "[v]", "-an", "-r", str(FPS), "-frames:v", str(totaal), "-c:v", "libx264", "-preset", "medium", "-crf", "17", *KLEUR, "-movflags", "+faststart", stil)
    if beelden(stil) != (B, H, FPS, totaal): stop(f"film klopt niet: {beelden(stil)}, verwacht {totaal} beelden")
klaar, sec = stil, totaal / FPS

# ---- 5. geluid erbij, het beeld wordt niet opnieuw gemaakt
if muziek or klik:
    klaar, inv, fl, uitk = f"{uit}/short-m.mp4", ["-i", stil], "", []
    if muziek: inv += ["-ss", str(mv), "-i", muziek]; fl += f"[1:a]atrim=0:{sec},asetpts=PTS-STARTPTS,loudnorm=I=-19:TP=-2,aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st={sec - 0.5}:d=0.5[m];"; uitk.append("[m]")
    if klik:
        inv += ["-i", klik]; ki = 2 if muziek else 1; fl += f"[{ki}:a]aresample=48000,aformat=channel_layouts=stereo,asplit={len(klikken)}" + "".join(f"[r{i}]" for i in range(len(klikken))) + ";"
        for i, t in enumerate(klikken): fl += f"[r{i}]adelay={round(t * 1000)}:all=1[k{i}];"; uitk.append(f"[k{i}]")
    fl += "".join(uitk) + f"amix=inputs={len(uitk)}:duration=longest:normalize=0,alimiter=limit=0.8:level=false,apad,atrim=0:{sec}[a]"
    ff(*inv, "-filter_complex", fl, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", klaar)
    open(f"{uit}/geluid.txt", "w", encoding="utf-8").write(f"muziek: {muziek or 'geen'} | {E('MUZIEK_BRON')} | vanaf {mv} s\nklik: {klik or 'geen'} | {E('KLIK_BRON')} | op {klikken}\n")
print(f"[short-m] KLAAR {klaar}: {sec:.1f} s, {'met geluid' if klaar != stil else 'zonder geluid'}")
PY
