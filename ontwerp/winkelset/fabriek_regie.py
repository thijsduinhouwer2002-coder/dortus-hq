"""Filmfabriek, alles wat geen Blender nodig heeft. fabriek.sh roept dit aan; los mag ook.
  lijst                           bestaan alle bronbestanden, is elke vraag kort genoeg, staat er een licentie bij
  figuur <id> <uit.json>          de regel uit de lijst met volledige paden (voor fabriek_bouw.py)
  knippen <map> <uit.json>        knippenlijst van 30 tellen uit wat er echt is opgenomen; een gewricht dat Pro oversloeg komt er niet in
  tekst <map> <uitmap>            titel, beschrijving, vaste reactie en plaatsblad
  keur <map> <uitmap>             zelfcontrole van de film; afsluitcode 0 GOED, 6 NAKIJKEN
  stand                           waar staat elk figuur
  wakker <pid>                    houdt het scherm aan zolang dat proces leeft (verandert geen instelling van Windows)
<map> is de werkmap van een figuur: winkelset-2212/fabriek/<id>."""
import glob, json, math, os, re, subprocess, sys, time
HIER = os.path.dirname(os.path.abspath(__file__)); LIJST = os.environ.get("FAB_LIJST") or os.path.join(HIER, "fabriek_figuren.json")
TEKSTEN = os.path.join(HIER, "fabriek_teksten.json")      # gekeurde teksten per figuur, met volgorde en plaatsdatum
WORTELS = {"HQ": "C:/Users/thijs/Projects/dortus-hq", "U": "C:/Users/thijs/Projects/dortus-uitgaven", "LOK": "C:/Users/thijs/dortus-lokaal"}
WERK = os.environ.get("FAB_WERK") or WORTELS["U"] + "/winkelset-2212/fabriek"
VERBODEN = ("we printed", "i printed", "snaps together", "clicks together", "not print tested", "ready to print", "guaranteed", "% off", "discount", "$", "—", "–")


def lees(p): return json.load(open(p, encoding="utf-8"))
def pad(p): a, _, b = p.partition("/"); return WORTELS[a] + "/" + b if a in WORTELS and b else p
def alle():
    d = lees(LIJST); uit = []
    for f in d["figuren"]:
        f = dict(f, min=d["min"], bron=pad(f["bron"])); uit.append(dict(f, textuur=pad(f["textuur"])) if f.get("textuur") else f)
    return uit
def een(i): return next((f for f in alle() if f["id"] == i), None) or sys.exit(f"[regie] onbekend figuur: {i}")


def woorden(i): d = lees(TEKSTEN); return next((dict(x, overgeslagen_zin=d["overgeslagen_zin"]) for x in d["figuren"] if x["id"] == i), None) or sys.exit(f"[regie] geen tekst voor {i}")


def lijst():
    fout, F = [], alle(); T = {x["id"]: x for x in lees(TEKSTEN)["figuren"]}
    for f in F:
        t = T.get(f["id"])
        if not t: fout.append(f"{f['id']}: geen tekst"); continue
        for k in ("vraag", "credit", "tags"):
            if f[k] != t[k]: fout.append(f"{f['id']}: {k} in lijst en teksten verschillen")
        if any(w not in t["beschrijving"] for w in ("{delen}", "{gewrichten}", "{overgeslagen}", t["credit"], t["link"])): fout.append(f"{f['id']}: beschrijving mist een invulplek, naamsvermelding of link")
        if len(t["titel"]) > 70: fout.append(f"{f['id']}: titel te lang")
    for f in F:
        for k in ("bron", "textuur"):
            if f.get(k) and "/" in f[k] and not os.path.isfile(f[k]): fout.append(f"{f['id']}: {k} ontbreekt ({f[k]})")
        for k in ("vraag", "licentie", "credit", "naam", "hoogte", "tags"):
            if not f.get(k): fout.append(f"{f['id']}: {k} ontbreekt")
        if len(f["vraag"].split()) > 5: fout.append(f"{f['id']}: vraag langer dan 5 woorden")
        if f["soort"] not in ("eigen", "vroid", "model"): fout.append(f"{f['id']}: soort onbekend")
        if "CC BY" in f["licentie"] and "CC BY" not in f["credit"]: fout.append(f"{f['id']}: naamsvermelding mist de licentie")
        if not re.fullmatch(r"[a-z0-9-]+", f["id"]): fout.append(f"{f['id']}: id alleen kleine letters, cijfers en streepje")
    for k in ("id", "vraag"):
        if len({f[k] for f in F}) != len(F): fout.append(f"dubbele {k} in de lijst")
    print(f"[regie] {len(F)} figuren, {sum(f['bewezen'] for f in F)} bewezen; {'GOED' if not fout else 'FOUT'}"); [print("  " + x) for x in fout]; sys.exit(1 if fout else 0)


# ---------- knippen
def opname(m, naam):
    j = lees(open_pad(m, naam)[:-4] + ".json"); n, fps = len(j["beelden"]), j["fps"]; d = sorted(j["delen"].items(), key=lambda x: x[1])
    return j, {k: (s / fps, (min([e for _, e in d if e > s] + [n]) - s) / fps) for k, s in d}, n / fps
def open_pad(m, naam):
    p = open(os.path.join(m, f".klaar-{naam}"), encoding="utf-8").read().strip(); return os.path.join(p, naam + ".mp4") if os.path.isdir(p) else p


KNOPVAK, RIGVAK, LOSVAK, INGEZOOMD = [200, 0, 864], [330, 0, 720], [200, 384, 864], [160, 240, 760]
BUIGVAK = [0, 380, 540]                                  # zonder het paneel: gewricht in het midden, twee keer zo groot
# Tel 1 toont het figuur uit elkaar, daarna heel, en de klik komt op 3,6 s (D17, 23 dec).
# per tel: keuzes in volgorde. (opname, scene, vanaf s, tempo, vak). Wat niet bestaat of te kort is, valt weg; een scene mag bij een andere tel terugkomen, een stukje niet.
VAST = [
 [("buigen", "los_draai", 1.20, 1.2, None)], [("begin", "start", .10, 1.2, None)], [("begin", "start", 1.45, 1.2, None)], [("begin", "gezicht", .10, 1.2, None)], [("begin", "gezicht", 1.05, 1, INGEZOOMD)],
 [("begin", "naar_knop", .25, 1, KNOPVAK)], [("knop", "klik_rig", -.52, 1, RIGVAK)], [("knop", "resultaat", .10, 1.4, None)], [("knop", "resultaat", 1.20, 1.2, None)], [("knop", "groot", .05, 1.1, None)], [("knop", "groot", .75, 1, [0, 130, 760])], [("knop", "dichtbij", .05, 1.2, None)],
 [("knop", "dichtbij", .90, 1.2, [110, 200, 860])], [("knop", "dichtbij2", .55, 1.3, None)]]
BOCHT = [("arm_buigt", .75, 1.3), ("arm_buigt", 1.65, 1.2), ("knie_buigt", .75, 1.3), ("knie_buigt", 1.65, 1.2), ("arm2_buigt", .75, 1.2), ("knie2_buigt", .75, 1.2)]
RESERVE = [("buigen", "geheel"), ("knop", "groot"), ("knop", "dichtbij2"), ("knop", "resultaat"), ("knop", "dichtbij"), ("buigen", "knie_buigt"), ("buigen", "arm_buigt"), ("buigen", "knie2_buigt"), ("buigen", "arm2_buigt"),
           ("buigen", "nek"), ("buigen", "knie"), ("buigen", "arm")]      # hier zoekt hij zelf een stukje dat nog niet in de film zit; niets van voor de klik, anders is het figuur ineens weer heel
SLOT = [[("buigen", "nek", .05, 1, None)], [("buigen", "nek", .95, 1.1, None)], [("buigen", "nek", 1.75, 1.1, None)], [("buigen", "geheel", .15, 1.4, None)], [("buigen", "geheel", 1.30, 1.3, None)], [("buigen", "klik_los", -.50, 1, LOSVAK)], [("buigen", "los_draai", .15, 1.4, None)], [("buigen", "los_draai", 2.35, 1.1, [200, 560, 760])],
        [("buigen", "losse_kop", 0, 1, None)], [("buigen", "losse_kop", .95, 1, None)]]


def knippen(m, uit):
    f = een(os.path.basename(os.path.normpath(m))); O = {n: opname(m, n) for n in ("begin", "knop", "buigen")}; gebruikt, rij = [], []
    def past(k):
        b, sc, van, tempo, _ = k; j, S, tot = O[b]
        if sc not in S: return None
        s, lang = S[sc]; duur = .6 * tempo; klik = van < 0
        if not klik and van + duur > lang + .02: van = lang - duur - .02
        if not klik and van < 0: return None
        a = s + van; e = a + duur
        if a < 0 or e > tot or not klik and any(b == q[0] and a < q[2] - .12 and e > q[1] + .12 for q in gebruikt): return None
        return round(van, 3), a, e
    def pak(keuzes):
        for k in keuzes:
            r = past(k)
            if r: gebruikt.append((k[0], r[1], r[2])); d = dict(bron=k[0], deel=k[1], van=r[0], tellen=1, tempo=k[3]); return dict(d, vak=k[4]) if k[4] else d
    def vrij(buren):                                     # liefst een andere scene dan de knip ervoor en erna
        for keus in ([r for r in RESERVE if r not in buren], RESERVE):
            for b, sc in keus:
                for van in range(1, 40):
                    k = pak([(b, sc, van / 10, 1.1, BUIGVAK if sc[:3] in ("arm", "kni") else None)])
                    if k and k["van"] == van / 10: return k
                    if k: gebruikt.pop()
    plan = VAST + [[("buigen", s, v, t, BUIGVAK)] for s, v, t in BOCHT] + SLOT
    gemist = []
    for i, p in enumerate(plan):
        k = pak(p); rij.append(k)
        if k is None: gemist.append((i, p[0][:2]))
    for i, wat in gemist:                                # gat vullen met iets wat er wel is
        rij[i] = vrij([(q["bron"], q["deel"]) for q in rij[max(0, i - 1):i + 2] if q]); print(f"[regie] tel {i + 1}: {'/'.join(wat)} is er niet, vervangen door {rij[i]['deel'] if rij[i] else 'niets'}")
    rij = [k for k in rij if k]
    if len(rij) != 30: sys.exit(f"[regie] FOUT: {len(rij)} knippen in plaats van 30, te weinig opname")
    zin = f["vraag"]; maat = 56
    json.dump(dict(uitleg=f"Gemaakt door fabriek_regie.py voor {f['id']}", fps=30, tel=.6, tekst=dict(zin=zin, x=60, y=1400, maat=maat), label=dict(zin="3D render", x=60, y=320, maat=40), plank_s=10, knippen=rij),
              open(uit, "w", encoding="utf-8"), indent=1); print(f"[regie] 30 knippen, {len({(k['bron'], k['deel']) for k in rij})} scenes, {len(gemist)} vervangen: {uit}")


# ---------- teksten
def tel(m):
    k = opname(m, "knop")[0]; d = len(k["onderdelen"]); return d, d - 1, k["kogels"], k["scharnieren"], k.get("overgeslagen") or "", k.get("rekentijd_s") or 0
def meervoud(n, w): woorden = ("no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"); return f"{woorden[n] if n < 11 else n} {w}{'' if n == 1 else 's'}"


def tekst(m, uit):
    f = een(os.path.basename(os.path.normpath(m))); delen_, gew, kogel, scharnier, over, _ = tel(m); plek = []
    for w, mv in (("neck", "neck"), ("shoulder", "shoulders"), ("elbow", "elbows"), ("hip", "hips"), ("knee", "knees")):
        n = len(re.findall(rf"\b{w}\s*\(", over, re.I)); s = re.search(rf"\b(left|right) {w}\s*\(", over, re.I)
        if n: plek.append(mv if w == "neck" or n > 1 else f"{s.group(1).lower() if s else 'one'} {w}")
    t = woorden(f["id"]); soorten = " and ".join(meervoud(n, w) for n, w in ((kogel, "ball joint"), (scharnier, "hinge")) if n); titel, reactie = t["titel"], t["reactie"]
    rest = t["overgeslagen_zin"].replace("{plekken}", plek[0] if len(plek) == 1 else ", ".join(plek[:-1]) + " and " + plek[-1]) if plek else ""
    besch = t["beschrijving"].replace("{delen}", str(delen_)).replace("{gewrichten}", soorten).replace("{overgeslagen}", rest)
    os.makedirs(uit, exist_ok=True)
    for n, inhoud in (("titel.txt", titel + "\n"), ("beschrijving.txt", besch), ("reactie.txt", reactie)): open(os.path.join(uit, n), "w", encoding="utf-8", newline="\n").write(inhoud)
    open(os.path.join(uit, "plaatsen.md"), "w", encoding="utf-8", newline="\n").write(
        f"# {f['id']}: plaatsblad\n- Plaatsen: {t['datum'] + ' om ' + t['tijd_nl'] + ' NL' if t.get('datum') else 'reserve, nummer ' + str(t['volgorde'])}\n- Film: `{f['id']}.mp4`, 28 s, staand, zonder geluid. Eerst muziek kiezen (zie D3-verslag), daarna een keer op normale snelheid afspelen.\n- Licentie: {f['licentie']}\n"
        f"- {delen_} delen, {gew} gewrichten ({kogel} kogel, {scharnier} scharnier). Overgeslagen: {over or 'niets'}\n- YouTube: titel uit titel.txt, tekst uit beschrijving.txt, niet voor kinderen, reactie.txt vastzetten, Related video instellen.\n"
        f"- Controle na plaatsen: `curl -s -o /dev/null -w '%{{http_code}}' 'https://dortus.com/yt/?utm_source=controle'` geeft 200.\n")
    fout = [w for w in VERBODEN if w in (titel + besch + reactie).lower()] + (["titel te lang"] if len(titel) > 70 else []) + (["naamsvermelding ontbreekt"] if f["credit"] not in besch else [])
    print(f"[regie] tekst: {'GOED' if not fout else 'FOUT ' + ', '.join(fout)}"); return fout


# ---------- zelfcontrole
def beelden(film, momenten, b=270, h=480):
    """Losse beelden als numpy, klein: genoeg om leeg, kleur en stilstand te meten."""
    import numpy as np
    uit = []
    for t in momenten:
        r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-ss", f"{t:.3f}", "-i", film, "-frames:v", "1", "-vf", f"scale={b}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
        uit.append(np.frombuffer(r.stdout, np.uint8).reshape(h, b, 3).astype(np.float32) / 255 if len(r.stdout) == b * h * 3 else None)
    return uit
def vulling(im):
    """Welk deel van het midden is figuur: anders dan de rustige rand linksboven van het 3D-venster."""
    import numpy as np
    h, b = im.shape[:2]; rand = im[int(h * .08):int(h * .2), 2:int(b * .06)].reshape(-1, 3); m = np.abs(im - np.median(rand, 0)).max(-1) > .07; mid = m[int(h * .25):int(h * .75), int(b * .1):int(b * .9)]; return float(mid.mean()), m
def tint(im, m):
    """(verdeling over 12 kleuren gewogen met verzadiging, gemiddelde verzadiging) van het figuur."""
    import numpy as np
    p = im[m]; p = p[~((p[:, 1] > .45) & (p[:, 1] - p[:, 0] > .22) & (p[:, 1] - p[:, 2] > .08) & (p[:, 2] - p[:, 0] > .05))]      # de groene passingkleur van Pro telt niet mee
    if not len(p): return np.zeros(12), 0.0
    mx, mn = p.max(1), p.min(1); s = mx - mn; g = s > .06
    if g.sum() < 50: return np.zeros(12), float(s.mean()) if len(s) else 0.0
    q, a, z = p[g], mx[g], s[g]; k = q.argmax(1); hoek = np.where(k == 0, (q[:, 1] - q[:, 2]) / z % 6, np.where(k == 1, (q[:, 2] - q[:, 0]) / z + 2, (q[:, 0] - q[:, 1]) / z + 4)); v = np.bincount((hoek * 2).astype(int) % 12, z, 12); return v / (np.linalg.norm(v) + 1e-9), float(s.mean())
def oordeel(vul, stand, kleur, stil):
    """Zuivere regels op gemeten waarden, los te testen: geeft (fout, let op)."""
    fout, let = [], []
    if vul["eerste"] < .12: fout.append(f"eerste beeld bijna leeg: figuur {vul['eerste']:.0%} van het midden")
    for t, v, licht, roze in stand:
        if licht[1] < .02 or licht[0] < .02: fout.append(f"leeg of zwart beeld op {t:.1f} s")
        elif v < .03 and t < 18: fout.append(f"bijna niets in beeld op {t:.1f} s ({v:.0%})")
        if roze > .004: fout.append(f"foutkleur roze op {t:.1f} s")
    if kleur["gelijk"] < .60: fout.append(f"kleur verschilt tussen de opnames (gelijkenis {kleur['gelijk']:.2f})")
    elif kleur["gelijk"] < .80: let.append(f"kleur verschilt iets tussen de opnames ({kleur['gelijk']:.2f})")
    if kleur["verwacht"] > .12 and kleur["gemeten"] < .05: fout.append("figuur is grijs terwijl het model kleur heeft")
    if stil > 1.3: let.append(f"beeld staat {stil:.1f} s stil")
    return fout, let


def keur(m, uit):
    import numpy as np
    f = een(os.path.basename(os.path.normpath(m))); film = os.path.join(uit, f["id"] + ".mp4"); K = lees(os.path.join(m, "knippen.json")); meta = lees(os.path.join(m, "meta.json"))
    r = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "json", film], capture_output=True, text=True).stdout or "{}").get("streams", [{}])[0]
    fout, let = [], []
    if (r.get("width"), r.get("height"), r.get("r_frame_rate"), int(r.get("nb_read_packets", 0))) != (1080, 1920, "30/1", 840): fout.append(f"maat of lengte klopt niet: {r}")
    tijden = [.6 * i + .3 for i in range(30)] + [18.3, 20, 22, 24, 26, 27.9]; eerste = beelden(film, [0])[0]; ims = beelden(film, tijden)
    if eerste is None or any(i is None for i in ims): fout.append("film is niet overal te lezen")
    else:
        stand = []
        for t, im in zip(tijden, ims): stand.append((t, vulling(im)[0], (float(im.mean()), float(im.std())), float(((im[..., 0] > .8) & (im[..., 2] > .8) & (im[..., 1] < .35)).mean())))
        for t, k, s in zip(tijden, K["knippen"], list(stand)):                                      # in het paneel staat het figuur niet altijd in het midden
            if "klik" in k["deel"] or k["deel"] in ("paneel", "naar_knop"): stand[stand.index(s)] = (s[0], max(s[1], .05), s[2], s[3])
        # kleur: hetzelfde figuur in begin, na de knop en in buigen, uit scenes zonder paneel
        W = []
        for b, sc in (("begin", "start"), ("knop", "groot"), ("buigen", "geheel")):
            _, S, _ = opname(m, b); im = beelden(open_pad(m, b), [S[sc][0] + .5])[0]
            if im is not None: h = im.shape[0]; masker = vulling(im)[1]; masker[:int(h * .10)] = False; masker[:, -int(im.shape[1] * .13):] = False; W.append(tint(im, masker))
        gelijk = min((float(a[0] @ b[0]) for i, a in enumerate(W) for b in W[i + 1:] if a[0].any() and b[0].any()), default=1.0)
        verw = sum(q * (max(c) - min(c)) for h, q in zip(meta["kleuren"], meta["kleurdeel"]) for c in [[int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]])
        fijn = beelden(film, [i / 5 for i in range(140)], 108, 192); ver = [float(np.abs(a - b).mean()) if a is not None and b is not None else 1 for a, b in zip(fijn, fijn[1:])]; stil = mx = 0
        for v in ver: stil = stil + .2 if v < .0012 else 0; mx = max(mx, stil)
        a, b = oordeel(dict(eerste=vulling(eerste)[0]), stand, dict(gelijk=gelijk, verwacht=verw, gemeten=max((w[1] for w in W), default=0)), mx); fout += a; let += b
    k = opname(m, "knop")[0]; let += k.get("let_op", []); p = os.path.join(open(os.path.join(m, ".klaar-plank"), encoding="utf-8").read().strip(), "plank.json"); let += lees(p)["let_op"] if os.path.isfile(p) else ["plank.json ontbreekt"]
    if meta.get("stukken", 1) > 1: let.append(f"het figuur bestaat uit {meta['stukken']} losse stukken")
    d = tel(m)[0]
    if f"{d} parts" not in open(os.path.join(uit, "beschrijving.txt"), encoding="utf-8").read(): fout.append("aantal delen in de tekst klopt niet met de opname")
    fout += [f"tekst: {x}" for x in tekst(m, uit)]; uitslag = "GOED" if not fout else "NAKIJKEN"
    json.dump(dict(figuur=f["id"], uitslag=uitslag, fout=fout, let_op=let, nog_met_de_hand=["een keer op normale snelheid afspelen, met de gekozen muziek", "blad.jpg: snijvlakken en gewrichten bekijken", "naast een Short van Cleave leggen"]),
              open(os.path.join(uit, "keuring.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"[keur] {f['id']}: {uitslag}"); [print("  FOUT " + x) for x in fout]; [print("  let op: " + x) for x in let]; sys.exit(0 if not fout else 6)


def stand():
    for f in alle():
        m = os.path.join(WERK, f["id"]); st = [s for s in ("bouw", "proef", "begin", "knop", "buigen", "plank", "film") if os.path.exists(os.path.join(m, ".klaar-" + s))]; af = os.path.join(m, ".afgevallen")
        mis = [os.path.basename(p)[10:] + " x" + str(sum(1 for _ in open(p))) for p in glob.glob(glob.escape(m) + "/.mislukt-*")]
        print(f"{f['id']:<18}{'bewezen ' if f['bewezen'] else 'proef   '}{'AFGEVALLEN: ' + open(af, encoding='utf-8').read().strip()[:90] if os.path.exists(af) else 'KLAAR' if 'film' in st else ' > '.join(st) or 'nog niet begonnen'}{'   mislukt: ' + ', '.join(mis) if mis else ''}")


def wakker(pid):
    import ctypes
    k = ctypes.windll.kernel32; h = k.OpenProcess(0x00100000, False, int(pid))
    if not h: sys.exit("[regie] proces niet gevonden")
    k.SetThreadExecutionState(0x80000003)                # systeem en scherm aan, alleen zolang dit proces leeft
    while k.WaitForSingleObject(h, 30000) == 0x102: k.SetThreadExecutionState(0x80000003)


if __name__ == "__main__":
    a = sys.argv[1:] or ["stand"]
    if a[0] == "figuur": json.dump(een(a[1]), open(a[2], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    elif a[0] == "nummer": print(f"{woorden(a[1])['volgorde']:02d}")
    elif a[0] == "ids": print("\n".join(f"{f['id']} {int(f['bewezen'])}" for f in alle()))
    elif a[0] == "tekst": sys.exit(1 if tekst(a[1], a[2]) else 0)
    elif a[0] in ("lijst", "knippen", "keur", "stand", "wakker"): globals()[a[0]](*a[1:])
    else: sys.exit(__doc__)
