#!/bin/bash
# Short N: de menselijke montage van short_m_montage.sh, voor elk figuur uit de filmfabriek. 1080 x 1920, 30 beelden per seconde, tempo altijd 1.
#   PROEF=1 bash ontwerp/winkelset/short_n_montage.sh <figuur> [knippen.json]     alleen controles en losse beelden (telefoonmaat), geen film
#   bash ontwerp/winkelset/short_n_montage.sh <figuur> [knippen.json]             film zonder geluid; zonder knippen.json leest hij short_n_<figuur>.json
#   RENDER=0 of RENDER=2.4   ander renderslot dan in de lijst (0 = geen podium)   ZIN=<naam>   andere zinnen uit 'varianten'
#   MUZIEK=nummer.mp3 MUZIEK_BRON="<letterlijke naamsregel van de licentie>" MUZIEK_VAN=12    die regel komt vanzelf onder de beschrijving
#   KLIK=klik.wav KLIK_BRON="zelf opgenomen, datum"
#   STIL=<map>/stil.mp4 MUZIEK=...   alleen ander geluid onder een al gemaakte film       FABRIEK=<map>  UIT=<nieuwe map>  DRADEN=1
# Zo maak je een lijst voor een nieuw figuur: short_n_sjabloon.json. Met "map" in de lijst mogen de opnames ook in een andere map van winkelset-2212 staan.
# Stopt bij alles waar short_m bij stopt (bronstuk ontbreekt of te kort, knip over een sprong, tekst buiten het veilige vak of te kort in beeld, wachttijd
# die niet klopt met de opname, geluid zonder bron, muziek_hol.ogg), en ook bij: tekst over figuur of paneel, een overgeslagen gewricht dat de lijst niet
# noemt, wachttijd die nergens in beeld staat, een getal in beeld zonder bewijs in 'feiten', makersnaam die ontbreekt in de beschrijving, opbouw die te veel op een andere lijst lijkt.
# Leest de fabriek alleen. Overschrijft niets. Gebruikt geen Blender.
set -e
HIER="$(cd "$(dirname "$0")" && pwd -W)"
[ -n "$1" ] || { echo "gebruik: [PROEF=1] bash short_n_montage.sh <figuur> [knippen.json]"; exit 2; }
export HIER FIGUUR="$1" KNIPPEN="${2:-$HIER/short_n_$1.json}" FABRIEK=${FABRIEK:-C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/fabriek}
export UIT=${UIT:-C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/short-n/$1-$([ -n "$PROEF" ] && echo proef || echo film)-$(date +%d%m-%H%M%S)}
export PROEF RENDER ZIN MUZIEK MUZIEK_BRON MUZIEK_VAN KLIK KLIK_BRON STIL DRADEN HOL="$HIER/../../producten/steam-hol/godot/geluid/muziek_hol.ogg"
PYTHONUTF8=1 python - <<'PY'
import difflib, glob, hashlib, json, os, re, shutil, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageStat
E = lambda n, s="": (os.environ.get(n) or s).strip()
B, H, VEILIG = 1080, 1920, (48, 150, 960, 1545)        # links, boven, rechts, onder: daarbuiten liggen de knoppen en de titel van Shorts (GOK, ruim genomen)
KLEUR = ["-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
def stop(t): sys.exit(f"[short-n] STOP: {t}")
def let(t): print(f"[short-n] LET OP: {t}")
if not os.path.isfile(E("KNIPPEN")): stop(f"{E('KNIPPEN')} bestaat niet; begin met short_n_sjabloon.json")
K = json.load(open(E("KNIPPEN"), encoding="utf-8")); FPS, uit, fout, MAP, DR = K["fps"], E("UIT"), [], f"{E('FABRIEK')}/{E('FIGUUR')}", E("DRADEN", "2")
if K.get("map"): MAP = f"{os.path.dirname(E('FABRIEK').rstrip('/'))}/{K['map']}"
if not os.path.isdir(MAP): stop(f"{MAP} bestaat niet")
if K.get("figuur") not in (None, E("FIGUUR")): stop(f"deze lijst is voor {K['figuur']}, niet voor {E('FIGUUR')}")
if os.path.isfile(f"{MAP}/.afgevallen"): stop(f"{E('FIGUUR')} viel af in de fabriek: {open(f'{MAP}/.afgevallen', encoding='utf-8').read().strip()}")
def ff(*a, dr=None): subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", "-threads", dr or DR, "-filter_threads", dr or DR, *a], check=True)
def probe(pad, *w): return json.loads(subprocess.run(["ffprobe", "-v", "error", *w, "-of", "json", pad], capture_output=True, text=True, check=True).stdout)
def beelden(pad):
    s = probe(pad, "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets")["streams"][0]
    a, b = map(int, s["r_frame_rate"].split("/")); return s["width"], s["height"], a / b, int(s["nb_read_packets"])
def bron(naam):                                        # nieuwste opname met mp4 en een json die 'klaar' zegt; een lopende of mislukte opname telt niet
    for m in sorted(glob.glob(f"{glob.escape(MAP)}/{naam}-*/{naam}.mp4"), key=os.path.getmtime, reverse=True):
        if os.path.isfile(js := m[:-4] + ".json") and (j := json.load(open(js, encoding="utf-8"))).get("klaar") and j["fps"] >= FPS: return m.replace("\\", "/"), beelden(m), j
    return None

# ---- 1. knippen, alles in hele beelden
nodig = {k["bron"] for k in K["knippen"]} | ({"knop"} if not K.get("map") else set()); bronnen = {b: bron(b) for b in sorted(nodig)}
if weg := [b for b, v in bronnen.items() if not v]: stop(f"opname nog niet klaar in {MAP}: {', '.join(weg)}")
knop = bronnen["knop"][2] if "knop" in bronnen else None; plan, tot, klikken = [], 0, []
for nr, k in enumerate(K["knippen"], 1):
    pad, (b, h, fps, n), j = bronnen[k["bron"]]
    if fps % FPS: stop(f"{pad} heeft {fps} beelden per seconde, dat is geen veelvoud van {FPS}")
    st = int(fps // FPS)                               # opname van 60 beelden per seconde: elk tweede beeld, tempo blijft 1
    if k["deel"] not in j["delen"]: fout.append(f"knip {nr}: deel {k['deel']} staat niet in {k['bron']} (wel: {', '.join(j['delen'])})"); continue
    s = j["delen"][k["deel"]] + round(k["van"] * fps); lang = round(k["duur"] * FPS); echt = lang - round(k.get("houd", 0) * FPS); e = s + (echt - 1) * st + 1
    if s < 0 or echt < 1 or e > n: fout.append(f"knip {nr}: vraagt beeld {s} tot {e}, {k['bron']} heeft er {n}"); continue
    over = [q for q in j["sprongen"] if s < q < e]
    if over and not k.get("sprong_ok"): fout.append(f"knip {nr}: loopt over een sprong op beeld {over[0]} (nog {over[0] - s} beelden vanaf het begin)")
    if k["bron"] == "knop" and s < 3: fout.append(f"knip {nr}: de eerste beelden van knop kunnen een wit figuur zonder kleur tonen, begin op 0.1 of later")
    if k.get("houd", 0) > 1.2: fout.append(f"knip {nr}: {k['houd']} s stilstaand beeld is te lang (hooguit 1.2)")
    x, y, br = k.get("vak") or (0, 0, b); ho = min(h, round(br * 16 / 9)) // 2 * 2
    if x < 0 or y < 0 or x + br > b or y + ho > h: fout.append(f"knip {nr}: vak valt buiten het beeld")
    if abs(ho / br - 16 / 9) > 0.01: fout.append(f"knip {nr}: vak is niet 9:16")
    if k.get("klik"):
        q = j["delen"][k["klik"]]
        if s <= q < e: klikken.append((tot + (q - s) / st) / FPS)
        else: fout.append(f"knip {nr}: de klik (beeld {q}) valt niet in de knip")
    plan.append((pad, s, echt, lang, x, y, br, ho, st)); tot += lang
if fout: stop("\n  " + "\n  ".join(fout))
d = [p[3] for p in plan]
if any(d[i] == d[i + 1] == d[i + 2] for i in range(len(d) - 2)): fout.append("drie knippen achter elkaar even lang")
if len(d) > 3 and max(p[2] for p in plan) < 2 * FPS: fout.append("geen enkel stuk loopt 2 s of langer door")
rij = [(k["bron"], k["deel"]) for k in K["knippen"]]     # opbouw: niet elke film dezelfde volgorde
for a in sorted(glob.glob(f"{glob.escape(E('HIER'))}/short_n_*.json")) + [f"{E('HIER')}/short_m_knippen.json"]:
    if "sjabloon" in a or os.path.abspath(a) == os.path.abspath(E("KNIPPEN")) or not os.path.isfile(a): continue
    ander = [(k["bron"], k["deel"]) for k in json.load(open(a, encoding="utf-8"))["knippen"]]; gelijk = difflib.SequenceMatcher(None, rij, ander, autojunk=False).ratio()
    if gelijk > 0.7: fout.append(f"opbouw lijkt voor {gelijk:.0%} op {os.path.basename(a)}, kies een andere volgorde")
    elif rij[0] == ander[0]: let(f"opent met hetzelfde stuk als {os.path.basename(a)}")

# ---- 2. feiten uit de opname, het renderslot en de tekst
wacht = knop.get("rekentijd_s") if knop else 0
if knop and not wacht: stop("de opname noemt geen rekentijd")
knop = knop or {"onderdelen": []}
w5 = max(5, 5 * round(wacht / 5)); WACHT = f"{w5} s" if w5 < 60 else f"{w5 // 60} min" + (f" {w5 % 60}" if w5 % 60 else "")
echt_over = set(re.findall(r"(?:^|; )([A-Z][A-Za-z ]+?) \(", knop.get("overgeslagen") or ""))
if knop.get("overgeslagen") and not echt_over: fout.append(f"kan niet lezen wat er is overgeslagen: {knop['overgeslagen']}")
if echt_over != set(K.get("overgeslagen", [])): fout.append(f"overgeslagen in de opname: {sorted(echt_over) or 'niets'}; de lijst zegt {sorted(K.get('overgeslagen', [])) or 'niets'}")
plank_s = float(E("RENDER", str(K.get("plank_s", 0)))); pn, p0, plank = round(plank_s * FPS), round(K.get("plank_van", 0) * FPS), f"{MAP}/plank"
if 0 < plank_s < 1.2: fout.append("render korter dan 1.2 s: het label '3D render' is dan niet te lezen; neem 0 of 1.2 en meer")
if plank_s > 3: let(f"render van {plank_s:g} s: langer dan 3 s oogt als reclame")
if mist := [i for i in range(p0 + 1, p0 + pn + 1) if not os.path.isfile(f"{plank}/plank_{i:04d}.png")]: fout.append(f"{len(mist)} van de {pn} renderbeelden ontbreken in {plank}, de eerste is {mist[0]:04d}")
totaal = tot + pn; V = K.get("varianten") or {}; zin = E("ZIN", next(iter(V), ""))
if V and zin not in V: stop(f"ZIN={zin} bestaat niet; kies uit {', '.join(V)}")
vul = lambda t: t.replace("{wacht}", WACHT).replace("{delen}", str(len(knop["onderdelen"])))
T = [dict(t) for t in K["teksten"] if t["zin"] != "3D render"]
if pn: T.append({"zin": "3D render", "van": tot / FPS, "tot": totaal / FPS, **(K.get("label") or {"x": 64, "y": 185})})
F = ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", K["maat"]); teksten, eind = [], 0
def kader(t): return ImageDraw.Draw(Image.new("L", (B, H))).multiline_textbbox((t["x"], t["y"]), t["zin"], font=F, spacing=10)
for t in T:
    if t["zin"].startswith("@"): t["zin"] = V[zin][t["zin"][1:]]
    t["zin"] = vul(t["zin"]); kort = t["zin"].replace("\n", " "); q = kader(t); lees = max(1.2, 0.3 * len(kort.split())); a, z = round(t["van"] * FPS), round(t["tot"] * FPS)
    if q[0] < VEILIG[0] or q[1] < VEILIG[1] or q[2] > VEILIG[2] or q[3] > VEILIG[3]: fout.append(f"tekst '{kort}' staat op {tuple(map(round, q))}, het veilige vak is {VEILIG}")
    if (z - a) / FPS < lees - 0.01: fout.append(f"tekst '{kort}' staat {(z - a) / FPS:.1f} s, lezen vraagt {lees:.1f} s")
    if a < eind or z > (totaal if kort == "3D render" else tot): fout.append(f"tekst '{kort}' overlapt de vorige of loopt door in de render of buiten de film")
    if "click joints" in kort.lower(): fout.append(f"merknaam in tekst '{kort}'")
    if any(m != WACHT for m in re.findall(r"\d+ min(?: \d+)?", kort)): fout.append(f"tekst '{kort}' noemt een andere wachttijd dan de opname ({WACHT}); schrijf {{wacht}}")
    eind = z; teksten.append((t, kort, a, z, q))
na = lambda b, dl: b == "buigen" or b == "knop" and dl not in ("voor_klik", "klik_rig")
if not wacht and any("{wacht}" in t["zin"] or "{delen}" in t["zin"] for t in K["teksten"]): fout.append("{wacht} en {delen} kunnen alleen als er een opname 'knop' is")
if not wacht and "waiting" not in json.dumps((K.get("plaats") or {}).get("beschrijving", "")): fout.append("geen gemeten wachttijd: zeg in de beschrijving dat er wachten is weggeknipt")
for f in K.get("feiten", []):                          # elk getal in beeld heeft een regel in een logboek of json van de opname
    b = f"{MAP}/{f['bestand']}"
    if not os.path.isfile(b) or not re.search(f["zoek"], open(b, encoding="utf-8", errors="replace").read()): fout.append(f"feit '{f['zin']}': '{f['zoek']}' staat niet in {b}")
for _, kort, *_ in teksten:
    for g in re.findall(r"\d[\d.,]*\d|\d", kort.replace(WACHT, "").replace("3D render", "")):
        if not any(g in f["zin"] for f in K.get("feiten", [])): fout.append(f"getal {g} in '{kort}' heeft geen bewijs: zet het in 'feiten'")
if wacht and any(na(*r) for r in rij) and any(not na(*r) for r in rij) and not any(WACHT in x[1] for x in teksten): fout.append(f"voor en na de klik in beeld, maar de weggeknipte wachttijd ({WACHT}) staat nergens: gebruik {{wacht}}")
P = K.get("plaats")
if P:                                                  # concept voor de plaatser, met dezelfde feiten
    P = {n: vul("\n".join(v) if isinstance(v, list) else v).replace("{render}", f" The last {plank_s:g} seconds are a 3D render." if pn else "") for n, v in P.items()}
    fj = json.load(open(f"{MAP}/figuur.json", encoding="utf-8")) if os.path.isfile(f"{MAP}/figuur.json") else {}
    if not fj and "Model:" not in P["beschrijving"]: fout.append("de beschrijving noemt het model en de licentie niet (Model: ...)")
    if fj and fj.get("soort") != "eigen" and fj.get("credit", "") not in P["beschrijving"]: fout.append(f"de makersnaam ontbreekt in de beschrijving: {fj['credit']}")
    if echt_over and "skip" not in P["beschrijving"]: fout.append("de beschrijving noemt niet dat er gewrichten zijn overgeslagen")
    if pn and "3D render" not in P["beschrijving"]: fout.append("de beschrijving noemt de render niet: gebruik {render}")
else: let("geen 'plaats' in de lijst, dus geen titel en beschrijving")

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
if klik and not klikken: fout.append("KLIK is gezet, maar er zit geen klik in deze film")
if muziek and float(probe(muziek, "-show_entries", "format=duration")["format"]["duration"]) - mv < totaal / FPS: fout.append("het nummer is korter dan de film")
if E("STIL") and not os.path.isfile(E("STIL")): fout.append(f"STIL: {E('STIL')} bestaat niet")
if fout: stop("\n  " + "\n  ".join(fout))
if os.path.exists(uit) and os.listdir(uit): stop(f"{uit} is niet leeg")
os.makedirs(uit, exist_ok=True)
print(f"[short-n] {E('FIGUUR')}: {len(plan)} knippen {[round(v / FPS, 1) for v in d]} + render {plank_s:g} s = {totaal / FPS:.1f} s; klikken op {[round(k, 2) for k in klikken]} s; wachttijd {f'{wacht} s = {WACHT}' if wacht else 'niet gemeten'}; overgeslagen: {', '.join(sorted(echt_over)) or 'niets'}", flush=True)

def tekstlaag(t):                                      # wit, geen kader, zachte schaduw
    s = Image.new("L", (B, H), 0); ImageDraw.Draw(s).multiline_text((t["x"], t["y"] + 2), t["zin"], font=F, fill=255, spacing=10, stroke_width=4)
    im = Image.new("RGBA", (B, H), (0, 0, 0, 0)); im.putalpha(s.filter(ImageFilter.GaussianBlur(7)).point(lambda v: min(200, int(v * 1.3))))
    w = Image.new("RGBA", (B, H), (255, 255, 255, 0)); ImageDraw.Draw(w).multiline_text((t["x"], t["y"]), t["zin"], font=F, fill=(255, 255, 255, 255), spacing=10)
    return Image.alpha_composite(im, w)
los_map, klaar_los = f"{uit}/los", {}
def haal(fs):                                          # losse beelden van de film zonder tekst, per knip in een keer opgehaald
    begin = 0; os.makedirs(los_map, exist_ok=True)
    for nr, (pad, s, echt, lang, x, y, br, ho, st) in enumerate(plan):
        hier = {f: min(f - begin, echt - 1) * st for f in fs if begin <= f < begin + lang and f not in klaar_los}; begin += lang
        if not hier: continue
        uniek = sorted(set(hier.values()))
        ff("-ss", f"{max(0, (s - 0.25) / (FPS * st)):.5f}", "-i", pad, "-vf", f"select='{'+'.join(f'eq(n,{v})' for v in uniek)}',crop={br}:{ho}:{x}:{y},scale={B}:{H}:flags=lanczos",
           "-fps_mode", "vfr", "-frames:v", str(len(uniek)), f"{los_map}/{nr:02d}-%03d.png", dr="1")
        for f, v in hier.items(): klaar_los[f] = f"{los_map}/{nr:02d}-{uniek.index(v) + 1:03d}.png"
def los(f):
    pad = f"{plank}/plank_{p0 + f - tot + 1:04d}.png" if f >= tot else klaar_los[f]
    return Image.open(pad).convert("RGB").resize((B, H), Image.LANCZOS)
def bedekt(im, q):                                     # deel van de ondergrond (met 12 beeldpunten rand) dat geen lege Blender-achtergrond is
    c = im.crop((max(0, round(q[0]) - 12), max(0, round(q[1]) - 12), round(q[2]) + 12, round(q[3]) + 12)); leeg = K.get("achtergrond", [62, 62, 62])
    m = ImageChops.difference(c, Image.new("RGB", c.size, tuple(leeg))); r, g, b = m.split(); h = ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()
    return sum(h[11:]) / (c.width * c.height)
def blad(ims, naar, per):
    b, h = ims[0].size; o = Image.new("RGB", (b * per, h * -(-len(ims) // per)))
    for i, m in enumerate(ims): o.paste(m, (b * (i % per), h * (i // per)))
    o.save(naar, quality=92)

# ---- 4. ligt de tekst op lege grond? Elke 0,4 s nagemeten, ook vlak voor en na elke knip
tel, zet, grenzen, som = [], [], set(), 0
for v in d: grenzen |= {som, som + v - 1}; som += v
meet = {i: sorted({*range(a, z, 12), z - 1, (a + z) // 2, *(g for g in grenzen if a <= g < z)}) for i, (t, kort, a, z, q) in enumerate(teksten, 1)}
if not E("STIL"):
    haal({f for v in meet.values() for f in v if f < tot} | (grenzen if E("PROEF") else set()))
    for i, (t, kort, a, z, q) in enumerate(teksten, 1):
        laag, erg, waar = tekstlaag(t), 0, a
        for f in meet[i]:
            im = los(f)
            v = bedekt(im, q) if f < tot else ImageStat.Stat(im.crop(tuple(map(round, q))).convert("L").point(lambda p: 255 if p > 150 else 0)).mean[0] / 255
            if v > erg: erg, waar = v, f
            if E("PROEF") and f in (a, (a + z) // 2, z - 1): im.paste(laag, (0, 0), laag); tel.append(im.resize((390, 693), Image.LANCZOS))
        print(f"[short-n] tekst '{kort}': hooguit {erg:.1%} van de grond {'niet leeg' if a < tot else 'licht'} (op {waar / FPS:.1f} s)", flush=True)
        if erg > (0.06 if a < tot else 0.10) and not t.get("grond_ok"): fout.append(f"tekst '{kort}' bedekt iets op {waar / FPS:.1f} s ({erg:.0%})")
    zet = [los(f).resize((270, 480), Image.LANCZOS) for f in sorted(grenzen | ({tot, totaal - 1} if pn else set()))] if E("PROEF") else []
    shutil.rmtree(los_map, ignore_errors=True)         # alleen de hulpbeelden van deze run
if P and muziek: P["beschrijving"] += "\n\n" + E("MUZIEK_BRON")
if P: open(f"{uit}/plaatstekst.txt", "w", encoding="utf-8").write(f"CONCEPT, nog keuren\n\nTITEL\n{P['titel']}\n\nBESCHRIJVING\n{P['beschrijving']}\n\nVASTE REACTIE\n{P['reactie']}\n")
if E("PROEF"):
    if tel: blad(tel, f"{uit}/telefoon.jpg", 6)
    if zet: blad(zet, f"{uit}/knippen.jpg", 8)
    print(f"[short-n] PROEF: {uit}/telefoon.jpg (tekst: begin, midden, eind) en {uit}/knippen.jpg (eerste en laatste beeld per knip)")
    if fout: stop("; ".join(fout))
    sys.exit()
if fout: stop("\n  " + "\n  ".join(fout))

# ---- 5. beeld
stil = E("STIL")
if stil:
    if beelden(stil) != (B, H, FPS, totaal): stop(f"{stil} past niet bij deze knippenlijst")
else:
    stil = f"{uit}/stil.mp4"; os.makedirs(f"{uit}/stukken")
    for i, (pad, s, echt, lang, x, y, br, ho, st) in enumerate(plan, 1):
        p = f"{uit}/stukken/{i:02d}.mp4"
        ff("-ss", f"{max(0, (s - 0.25) / (FPS * st)):.5f}", "-i", pad, "-an", "-vf", f"trim=end_frame={(echt - 1) * st + 1},select='not(mod(n,{st}))',setpts=N/{FPS}/TB,crop={br}:{ho}:{x}:{y},scale={B}:{H}:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop={lang - echt}",
           "-frames:v", str(lang), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", *KLEUR, "-video_track_timescale", "15360", p)
        if beelden(p)[3] != lang: stop(f"stuk {i} heeft {beelden(p)[3]} beelden in plaats van {lang}")
    open(f"{uit}/stukken.txt", "w").write("".join(f"file 'stukken/{i:02d}.mp4'\n" for i in range(1, len(plan) + 1)))
    inv, lagen = ["-f", "concat", "-safe", "0", "-i", f"{uit}/stukken.txt"], "[0:v]setsar=1,format=yuv420p[v0];"
    if pn:
        inv += ["-framerate", str(FPS), "-start_number", str(p0 + 1), "-i", f"{plank}/plank_%04d.png"]
        lagen = (f"[0:v]setsar=1,format=yuv420p[a];[1:v]trim=end_frame={pn},setpts=PTS-STARTPTS,scale={B}:{H}:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[b];"
                 "[a][b]concat=n=2:v=1[v0];")
    for i, (t, kort, a, z, q) in enumerate(teksten):
        tekstlaag(t).save(f"{uit}/tekst{i + 1}.png"); inv += ["-i", f"{uit}/tekst{i + 1}.png"]; lagen += f"[v{i}][{i + (2 if pn else 1)}:v]overlay=0:0:enable='between(n,{a},{z - 1})'[v{i + 1}];"
    ff(*inv, "-filter_complex", f"{lagen}[v{len(teksten)}]format=yuv420p[v]", "-map", "[v]", "-an", "-r", str(FPS), "-frames:v", str(totaal), "-c:v", "libx264", "-preset", "medium", "-crf", "17", *KLEUR, "-movflags", "+faststart", stil)
    if beelden(stil) != (B, H, FPS, totaal): stop(f"film klopt niet: {beelden(stil)}, verwacht {totaal} beelden")
klaar, sec = stil, totaal / FPS

# ---- 6. geluid erbij, het beeld wordt niet opnieuw gemaakt
if muziek or klik:
    klaar, inv, fl, uitk = f"{uit}/short-n-{E('FIGUUR')}.mp4", ["-i", stil], "", []
    if muziek: inv += ["-ss", str(mv), "-i", muziek]; fl += f"[1:a]atrim=0:{sec},asetpts=PTS-STARTPTS,loudnorm=I=-19:TP=-2,aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st={sec - 0.5}:d=0.5[m];"; uitk.append("[m]")
    if klik:
        inv += ["-i", klik]; ki = 2 if muziek else 1; fl += f"[{ki}:a]aresample=48000,aformat=channel_layouts=stereo,asplit={len(klikken)}" + "".join(f"[r{i}]" for i in range(len(klikken))) + ";"
        for i, t in enumerate(klikken): fl += f"[r{i}]adelay={round(t * 1000)}:all=1[k{i}];"; uitk.append(f"[k{i}]")
    fl += "".join(uitk) + f"amix=inputs={len(uitk)}:duration=longest:normalize=0,alimiter=limit=0.8:level=false,apad,atrim=0:{sec}[a]"
    ff(*inv, "-filter_complex", fl, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", klaar)
    open(f"{uit}/geluid.txt", "w", encoding="utf-8").write(f"muziek: {muziek or 'geen'} | {E('MUZIEK_BRON')} | vanaf {mv} s\nklik: {klik or 'geen'} | {E('KLIK_BRON')} | op {klikken}\n")
print(f"[short-n] KLAAR {klaar}: {sec:.1f} s, {'met geluid' if klaar != stil else 'zonder geluid'}")
PY
