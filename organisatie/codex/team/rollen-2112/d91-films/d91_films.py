"""D91: een zin in beeld vervangen in een klare film, zonder de rest opnieuw te rekenen. Aangeroepen door bone-heat.sh en vroid.sh.
Werkwijze: de film wordt op twee sleutelbeelden geknipt, alleen het middenstuk wordt nieuw gemaakt, de rest is een letterlijke kopie.
  python d91_films.py bone|vroid proef <map>         alleen het middenstuk met de stukken ernaast, plus controleblad (ongeveer 20 s film)
  python d91_films.py bone|vroid maak                de hele film, .srt en controleblad, zonder geluid
  python d91_films.py bone|vroid muziek <nummer>     kopie van de nieuwe film met dit nummer eronder (VOLUME=0.3)
Overschrijft nooit iets. DRADEN (standaard 2) is het aantal rekendraden."""
import hashlib, importlib.util, json, os, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

P = Path("C:/Users/thijs/Projects")
HQ, UITG = P / "dortus-hq", P / "dortus-uitgaven"
UIT = UITG / "winkelset-2212/d91-films"
DRADEN = os.environ.get("DRADEN", "2")
FPS, W, H = 30, 1920, 1080
FILMS = {
    # begin, eind: beeldnummers van het middenstuk, allebei een sleutelbeeld. tekst_vanaf: eerste beeld met de oude zin. md5: beeldspoor van de film
    "bone": dict(film=UITG / "winkelset-2212/langbind/vol/bone-heat-2312-181151.mp4", beelden=10950, begin=10151, tekst_vanaf=10176, eind=10380,
                 md5="a9be21767724a60e5d55674e6a85baf8", naam="bone-heat-d91", preset="slow", crf="18", duur_srt="00:05:39,200",
                 kleur=["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"],
                 oud="11 better, 5 about even, 4 worse",
                 nieuw="On 98 characters, Click Bind came closer than fix 3\non 31, about even on 34, further off on 33."),
    "vroid": dict(film=HQ / "commercie/filmpjes/yt-lang/zonderstem/d22/vroid-zonderstem.mp4", beelden=8950, begin=8419, tekst_vanaf=8419, eind=8605,
                  md5="bfd8238cf68eddc97df293dc9f7b9953", naam="vroid-d91", preset="medium", crf="17", duur_srt="00:04:40,683",
                  kleur=["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=range=unknown:color_primaries=unknown:color_trc=unknown:colorspace=unknown"],
                  oud="Email us your model",
                  nieuw="Long coat, or trouser legs that touch? Pro usually skips the knees and hips there."),
}


def stop(t):
    sys.exit("[d91] FOUT " + t)


def ff(*a, **k):
    return subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", *map(str, a)], check=True, **k)


def probe(p, *a):
    return subprocess.run(["ffprobe", "-v", "error", *a, "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True).stdout.strip()


def pakketten(p):
    """Per beeldpakket: tijd en of het een sleutelbeeld is, op volgorde van vertonen."""
    r = [x.split(",") for x in probe(p, "-select_streams", "v:0", "-show_entries", "packet=pts_time,flags").splitlines()]
    return sorted((float(x[0]), "K" in x[1]) for x in r)


def hashes(p):
    """Hash van elk ingepakt beeld, in volgorde van opslag."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(p), "-map", "0:v:0", "-c", "copy", "-bsf:v", "h264_mp4toannexb", "-f", "framemd5", "-"], capture_output=True, text=True, check=True).stdout
    return [x.split(",")[-1].strip() for x in r.splitlines() if x and x[0] != "#"]


def beeldspoor_md5(p):
    return subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(p), "-map", "0:v:0", "-c", "copy", "-bsf:v", "h264_mp4toannexb", "-f", "md5", "-"], capture_output=True, text=True, check=True).stdout.strip().split("=")[-1]


def kop(p):
    return probe(p, "-select_streams", "v:0", "-show_entries", "stream=extradata_hash", "-show_data_hash", "md5")


def lees_beelden(p, van, aantal, tijden):
    """Losse beelden uit een film, vanaf beeld `van`. Zoekt op tijd, een half beeld ervoor."""
    t = max(0, tijden[van] - 0.5 / FPS)
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-ss", f"{t:.4f}", "-i", str(p), "-frames:v", str(aantal), "-fps_mode", "passthrough",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-threads", "1", "-"], stdout=subprocess.PIPE)
    for _ in range(aantal):
        b = pr.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            pr.kill(); stop(f"beeld ontbreekt in {p} rond {t:.2f} s")
        yield Image.frombytes("RGB", (W, H), b)
    pr.stdout.close(); pr.wait()


# ---------- middenstuk

def midden_bone(f):
    """Opnieuw getekend uit de opnamen (geen Blender), met de zin uit lang_bind_knippen.json."""
    sys.path.insert(0, str(HQ / "ontwerp/winkelset"))
    import lang_bind_montage as m
    info = m.laad(str(f["film"].parent))
    m.plan(info)
    m.controle(info)
    zin = [z for a, _, z in m.tijdlijn(info)[0] if round(a * FPS) == f["tekst_vanaf"]]
    if zin != [f["nieuw"]]:
        stop(f"lang_bind_knippen.json heeft op dit punt een andere zin: {zin}")
    bron, vorig, im = m.Bron(info), None, None
    for t, (k, nr, i, zin) in enumerate(m.stroom(info)):
        if t < f["begin"]:
            continue
        if t >= f["eind"]:
            return
        s = (id(k), nr, min(i, 15), zin)
        if s != vorig:
            im, vorig = m.teken(bron, k, nr, i, zin), s
        yield im


def midden_vroid(f):
    """Beelden uit de film zelf; het nieuwe tekstvak is dicht en valt over het oude. Letter, maat en vak zoals in lang_vroid_zonder_stem_d22.sh."""
    sys.path.insert(0, str(HQ / "commercie/filmpjes/yt-lang"))
    import monteer_lang as m
    meet, let, lh = ImageDraw.Draw(Image.new("L", (1, 1))), m.font(m.GROOT), int(m.GROOT * 1.22)

    def vak(rs):
        b, h = max(meet.textlength(r, font=let) for r in rs), lh * len(rs)
        return (m.W - b) / 2 - 30, m.ONDER_Y - h - 16, (m.W + b) / 2 + 30, m.ONDER_Y + 10
    tijden = json.loads((HQ / "commercie/filmpjes/yt-lang/zonderstem/bron/tijden.json").read_text(encoding="utf-8"))
    oud = [s["regels"] for q in tijden["zinnen"] if f["oud"] in q["tekst"] for s in m.ondertitel_stukken(q)]
    rs = m.regels(f["nieuw"], let, m.BREED_MAX)
    if len(rs) > 2 or not oud:
        stop(f"tekst past niet of oude zin niet gevonden: {rs} {oud}")
    v = [vak(r) for r in [rs] + oud]
    v = [min(q[0] for q in v) - 3, min(q[1] for q in v) - 3, max(q[2] for q in v) + 3, max(q[3] for q in v) + 3]
    laag = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(laag)
    d.rounded_rectangle(v, radius=18, fill=(12, 12, 14, 255))
    y = (v[1] + v[3] - lh * len(rs)) / 2 - 3
    for r in rs:
        d.text(((W - d.textlength(r, font=let)) / 2, y), r, font=let, fill="white", stroke_width=3, stroke_fill="black"); y += lh
    bronfilm = HQ / "commercie/filmpjes/yt-lang/zonderstem/bron/yt-lang.mp4"      # eerste versie, dus een keer minder ingepakt
    van = round(333.8 * FPS)
    for im in lees_beelden(bronfilm, van, f["eind"] - f["begin"], [x / FPS for x in range(van + 1)]):
        im.paste(laag, (0, 0), laag)
        yield im


# ---------- controle

def verschil(a, b, vak=None):
    """Gemiddeld verschil per kleurpunt (0 tot 255), eventueel alleen boven de tekst."""
    from PIL import ImageChops, ImageStat
    if vak:
        a, b = a.crop(vak), b.crop(vak)
    return sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 3


def blad(f, nieuw, eerste, pad):
    """Oud links, nieuw rechts: laatste beeld voor de knip, eerste erna, midden, laatste voor en eerste na de tweede knip."""
    a, t, e = f["begin"], f["tekst_vanaf"], f["eind"]
    nrs = sorted({a - 1, a, t - 1, t, (t + e) // 2, e - 1, e, e + 1})
    to, tn = [x[0] for x in pakketten(f["film"])], [x[0] for x in pakketten(nieuw)]
    vel, let = Image.new("RGB", (2 * 800, len(nrs) * 480), (30, 30, 30)), ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", 22)
    d = ImageDraw.Draw(vel); fout = []
    for i, n in enumerate(nrs):
        o, w = next(lees_beelden(f["film"], n, 1, to)), next(lees_beelden(nieuw, n - eerste, 1, tn))
        boven, heel = verschil(o, w, (0, 0, W, 840)), verschil(o, w)
        midden, nieuwe_zin = a <= n < e, t <= n < e
        if boven > 1.5: fout.append(f"beeld {n}: boven de tekst wijkt het beeld af ({boven:.2f})")
        if not midden and heel > 0.05: fout.append(f"beeld {n}: hoort letterlijk gelijk te zijn ({heel:.2f})")
        if nieuwe_zin and verschil(o, w, (200, 860, 1720, 1040)) < 2: fout.append(f"beeld {n}: de tekst is niet veranderd")
        for k, (im, wat) in enumerate(((o, "OUD"), (w, "NIEUW"))):
            vel.paste(im.resize((800, 450), Image.LANCZOS), (k * 800, i * 480 + 30))
            d.text((k * 800 + 8, i * 480), f"{wat}  beeld {n}  {int(n / FPS) // 60}:{n / FPS % 60:05.2f}   {'nieuw stuk' if midden else 'letterlijke kopie'}   verschil boven de tekst {boven:.2f}", font=let, fill="white")
    vel.save(pad, quality=88)
    print(f"[d91] controleblad {pad}")
    return fout


def srt(f, pad):
    bron = f["film"].with_suffix(".srt").read_text(encoding="utf-8").replace("\r\n", "\n").strip().split("\n\n")
    raak = [i for i, b in enumerate(bron) if b.split("\n")[1].startswith(f["duur_srt"])]
    if len(raak) != 1:
        stop(f"ondertitel van {f['duur_srt']} niet gevonden in {f['film'].with_suffix('.srt')}")
    regels = bron[raak[0]].split("\n")[:2]
    zin = f["nieuw"] if "\n" in f["nieuw"] else re.sub(r"^(.{1,62}) ", r"\1\n", f["nieuw"])
    bron[raak[0]] = "\n".join(regels) + "\n" + zin
    tekst = "\n\n".join(bron) + "\n"
    if f["oud"] in " ".join(tekst.split()):
        stop("de oude zin staat nog in de ondertitels")
    pad.write_text(tekst, encoding="utf-8", newline="\n")


def maak(f, werk, doel, proef):
    n, a, e = f["beelden"], f["begin"], f["eind"]
    if not f["film"].exists():
        stop(f"film ontbreekt: {f['film']}")
    for p in (doel, doel.with_suffix(".srt"), doel.with_name(doel.stem + "-controle.jpg")):
        if p.exists():
            stop(f"bestaat al, niets gedaan: {p}")
    if beeldspoor_md5(f["film"]) != f["md5"]:
        stop(f"andere film dan nagekeken: {f['film']}")
    pak = pakketten(f["film"])
    if len(pak) != n or not pak[a][1] or not pak[e][1]:
        stop("de knippunten zijn geen sleutelbeelden")
    werk.mkdir(parents=True, exist_ok=True)
    for q in werk.glob("d91-*"):                       # alleen eigen restjes van een afgebroken ronde
        q.unlink()
    voor = max(i for i, x in enumerate(pak) if x[1] and i < a); na = min([i for i, x in enumerate(pak) if x[1] and i > e] or [n])
    punten = [voor, a, e, na] if proef else [a, e]
    ff("-i", f["film"], "-map", "0:v:0", "-c", "copy", "-f", "segment", "-segment_frames", ",".join(str(x) for x in punten if 0 < x < n), "-reset_timestamps", "1", werk / "d91-deel%d.mp4")
    delen = sorted(werk.glob("d91-deel*.mp4"))
    i = 1 + (proef and voor > 0)                       # nummer van het oude middenstuk
    links, midden, rechts = delen[i - 1], delen[i], delen[i + 1]
    if len(pakketten(midden)) != e - a:
        stop("het middenstuk heeft een ander aantal beelden")
    nieuw = werk / "d91-nieuw.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-n", "-filter_threads", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *f["kleur"], "-an", "-c:v", "libx264",
                           "-preset", f["preset"], "-crf", f["crf"], "-x264-params", "rc-lookahead=8", "-threads", DRADEN, "-video_track_timescale", "15360", str(nieuw)], stdin=subprocess.PIPE)
    k = 0
    for im in {"bone": midden_bone, "vroid": midden_vroid}[f["wie"]](f):
        pr.stdin.write(im.tobytes()); k += 1
    pr.stdin.close()
    if pr.wait() or k != e - a or len(pakketten(nieuw)) != e - a:
        stop(f"middenstuk mislukt: {k} beelden, verwacht {e - a}")
    if len({kop(x) for x in (links, nieuw, rechts)}) != 1:
        stop("het nieuwe stuk heeft een andere kop dan de film, plakken zonder omrekenen mag dan niet")
    lijst = werk / "d91-lijst.txt"
    lijst.write_text("".join(f"file '{x.name}'\n" for x in (links, nieuw, rechts)), encoding="utf-8")
    bezig = werk / "d91-bezig.mp4"
    ff("-f", "concat", "-safe", "0", "-i", lijst, "-map", "0:v:0", "-c", "copy", "-an", "-video_track_timescale", "15360", "-movflags", "+faststart", bezig)
    # controles op het geheel
    eerste, laatste = (voor, na) if proef else (0, n)
    pn, fout = pakketten(bezig), []
    if len(pn) != laatste - eerste: stop(f"{len(pn)} beelden, verwacht {laatste - eerste}")
    schuif = max(abs((y[0] - pn[0][0]) - (x[0] - pak[eerste][0])) for x, y in zip(pak[eerste:laatste], pn))
    if schuif > 0.017: fout.append(f"beelden schuiven {schuif:.3f} s")
    ho, hn = hashes(f["film"])[eerste:laatste], hashes(bezig)
    anders = [j + eerste for j, (x, y) in enumerate(zip(ho, hn)) if x != y]
    if not anders or min(anders) < a or max(anders) >= e: fout.append(f"buiten het nieuwe stuk is iets veranderd: {anders[:1]} tot {anders[-1:]}")
    if probe(bezig, "-show_entries", "stream=codec_type") != "video": fout.append("er zit meer dan een beeldspoor in")
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-ss", f"{max(0, pn[a - eerste][0] - 2):.3f}", "-i", str(bezig), "-t", str((e - a) / FPS + 4), "-f", "null", "-"], capture_output=True, text=True)
    if r.stderr.strip(): fout.append("fout bij afspelen rond de knip: " + r.stderr.strip()[:300])
    fout += blad(f, bezig, eerste, doel.with_name(doel.stem + "-controle.jpg"))
    if fout:
        stop("controle, film blijft staan als " + str(bezig) + "\n  " + "\n  ".join(fout))
    srt(f, doel.with_suffix(".srt"))
    bezig.rename(doel)
    for q in werk.glob("d91-*"):
        q.unlink()
    print(f"[d91] KLAAR {doel}: {len(pn)} beelden, {len(pn) / FPS:.2f} s, geen geluid, {len(anders)} beelden nieuw, rest letterlijk gelijk. Hoofdstuktijden blijven gelijk.")


def muziek(f, nummer):
    film, nr = UIT / (f["naam"] + ".mp4"), Path(nummer)
    if not film.exists(): stop(f"eerst maak draaien: {film}")
    if not nr.exists(): stop(f"nummer ontbreekt: {nr}")
    if "muziek_hol" in nr.name.lower(): stop("muziek_hol gebruiken we niet meer")
    doel, duur = UIT / f"{f['naam']}-{re.sub(r'[^A-Za-z0-9]+', '-', nr.stem).strip('-').lower()}.mp4", f["beelden"] / FPS
    if doel.exists(): stop(f"bestaat al, niets gedaan: {doel}")
    ff("-i", film, "-stream_loop", "-1", "-i", nr, "-map", "0:v:0", "-map", "1:a:0", "-map_metadata", "-1", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
       "-af", f"volume={os.environ.get('VOLUME', '0.3')},afade=t=in:d=1.5,afade=t=out:st={duur - 3:.2f}:d=3", "-t", f"{duur:.3f}", "-threads", DRADEN, "-movflags", "+faststart", doel)
    if beeldspoor_md5(doel) != beeldspoor_md5(film): stop(f"beeld is veranderd: {doel}")
    print(f"[d91] KLAAR {doel}: zelfde beeld, met {nr.name}. Luister zelf naar het volume.")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in FILMS or sys.argv[2] not in ("proef", "maak", "muziek") or (sys.argv[2] != "maak" and len(sys.argv) < 4):
        sys.exit(__doc__)
    F = dict(FILMS[sys.argv[1]], wie=sys.argv[1])
    if sys.argv[2] == "muziek":
        muziek(F, sys.argv[3])
    elif sys.argv[2] == "proef":
        m_ = Path(sys.argv[3]); m_.mkdir(parents=True, exist_ok=True)
        maak(F, m_ / ("werk-" + F["wie"]), m_ / (F["naam"] + "-proef.mp4"), True)
    else:
        UIT.mkdir(parents=True, exist_ok=True)
        maak(F, UIT / ("werk-" + F["wie"]), UIT / (F["naam"] + ".mp4"), False)
