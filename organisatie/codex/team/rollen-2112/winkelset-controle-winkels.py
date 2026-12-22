"""Controle van de andere winkels na Gumroad Pro (V5, 22 dec 2026, 15:40). Leest alleen, wijzigt niets.
Winkels: free, bundel, profiel (Gumroad), itch-pro, itch-free, superhive.
python winkelset-controle-winkels.py vooraf <winkel> <map met beelden>            alles klaar? wat verandert er aan de links?
python winkelset-controle-winkels.py tel <winkel>                                 wat staat er nu openbaar (oud of nieuw)
python winkelset-controle-winkels.py live <winkel> <map met beelden>              openbare pagina = wat wij wilden?
python winkelset-controle-winkels.py live superhive <map> --pagina <bestand>      Superhive geeft 403: bewaar de paginatekst uit Chrome als bestand
python winkelset-controle-winkels.py plak superhive <adressen.txt> <uit.html>      maakt de plakklare HTML: regels "4 https://assets.superhivemarket.com/..." worden de beelden
python winkelset-controle-winkels.py maak <winkel> <map met beelden> <nieuwe map>   eigen map: beelden, sha256.txt, plak.html en beelden.txt
Hoofdbeeld is overal 1e (hond, VRoid G, robot), behalve bij de gratis versie: daar F1, want 1e laat Pro zien. Beeld 6 is een stilbeeld.
Opties, zelfde namen als in bevries.py: --zonder-3, --vier gif (itch: de herstelde GIF; gewoon het stilbeeld). Verder: --zonder F3 (die opname is er nog niet), --na-actie (vanaf 27 dec). Uitgang 0 = goed."""
import csv, hashlib, html, io, json, os, re, shutil, subprocess, sys
from PIL import Image, ImageChops, ImageStat
sys.stdout.reconfigure(encoding="utf-8")
HQ = os.path.abspath(__file__).replace("\\", "/").rsplit("/organisatie/", 1)[0]
TEKSTEN, OUD = HQ + "/ontwerp/winkelset/teksten/", os.path.dirname(HQ) + "/dortus-uitgaven/winkelset-2212/oud-live/"
A = sys.argv[1:]; waarde = lambda n: A[A.index(n) + 1] if n in A else None
NA = "--na-actie" in A
ZONDER = set(filter(None, (waarde("--zonder") or "").split(","))) | ({"3"} if "--zonder-3" in A else set())
G = "https://duinhouwer8.gumroad.com/l/"
W = {
 "free": dict(url=G + "click-joints-free", tekst="gumroad-free-klaar.html", rij=["F1-en-1920x1080.jpg", "F2-en-1920x1080.jpg", "F3-960x540.gif", "8-en-1920x1080.jpg"], tegel="tegel-free-en-1200x1200.jpg", cent=0, oud="gumroad:click-joints-free", kopie="gumroad_click-joints-free.json"),
 "bundel": dict(url=G + "pose-and-print-bundle", tekst="gumroad-bundel-klaar.html", rij=["tegel-bundel-en-1920x1080.jpg"], tegel="tegel-bundel-en-1200x1200.jpg", cent=2700, oud="gumroad:pose-and-print-bundle", kopie="gumroad_pose-and-print-bundle.json"),
 "profiel": dict(url="https://duinhouwer8.gumroad.com/", tekst="gumroad-profiel-klaar.html", rij=["profiel-en-1920x800.jpg"], oud="gumroad:profiel", kopie="gumroad_profiel.html"),
 "itch-pro": dict(url="https://thijs-dortus.itch.io/click-joints-pro", tekst="itch-pro.html", cover="1e-en-630x500.jpg", rij=["1e-en-1920x1080.jpg", "4-960x540.gif"], oud="itch:click-joints-pro", kopie="itch_click-joints-pro.html",
                  beeld={"2": "2-960x540.gif", "3": "3-en-1920x1080.jpg", "5": "5-960x540.gif", "6": "6-en-1920x1080.jpg", "7": "7-en-1920x1080.jpg", "8": "8-en-1920x1080.jpg"}),
 "itch-free": dict(url="https://thijs-dortus.itch.io/click-joints", tekst="itch-free.html", cover="F1-en-630x500.jpg", rij=["F1-en-1920x1080.jpg", "F2-en-1920x1080.jpg", "F3-960x540.gif"], beeld={"8": "8-en-1920x1080.jpg"}, oud="itch:click-joints", kopie="itch_click-joints.html"),
 "superhive": dict(url="https://superhivemarket.com/products/click-joints-pro", tekst="superhive-product-page.html", cover="1e-en-2400x1200.jpg", rij=[f"{n}-en-2400x1200.jpg" for n in "347568"], oud="superhive:pro",
                   beeld={"2": "4-en-2400x1200.jpg", **{n: f"{n}-en-2400x1200.jpg" for n in "35678"}}),
}
if waarde("--vier") != "gif": W["itch-pro"]["rij"] = [f.replace("4-960x540.gif", "4-en-1920x1080.jpg") for f in W["itch-pro"]["rij"]]
NIET = ["CONCEPT", "[BEELD", "HIER BEELD", "ACTIE START", "PLACEHOLDER", "On your desk. In your hand", "In your hand.", "Sped up.", "wooden doll", "macOS", "the whole figure in one click"]
fout, let = [], []
GRENS, GRENS_VAK = 2, 12  # pixelverschil van 255: gemiddeld en in het slechtste vakje


def curl(u): return subprocess.run(["curl", "-sSL", "-m", "90", "-A", "Mozilla/5.0", html.unescape(u)], capture_output=True).stdout
def sha(b): return hashlib.sha256(b).hexdigest()
def kaal(t): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<!--.*?-->|<[^>]+>", " ", t, flags=re.S)))
def schoon(t): return re.sub(r"\s+", "", kaal(t).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"'))
def mag(f): return f.split("-")[0] not in ZONDER
def links(t): return {html.unescape(u) for u in re.findall(r'href="([^"]+)"', t) if u.startswith("http")}


# afstand, beeldje, duur en anders: gelijk aan winkelset-controle-gumroad.py, want Gumroad maakt bestanden kleiner
def afstand(a, b):
    """Gemiddeld verschil per kleur, en het verschil in het slechtste van 32 x 18 vakjes (0 tot 255). Dat vakje vangt een klein ander woord,
    dat in het gemiddelde wegvalt: beeld 6 met de oude pil gaf gemiddeld 1,5 maar in een vakje 44. Gumroad zelf geeft 0,9 tot 1,2 en 5 (22 dec)."""
    v = ImageChops.difference(a.convert("RGB"), b.convert("RGB"))
    return sum(ImageStat.Stat(v).mean) / 3, v.convert("L").resize((32, 18), Image.BOX).getextrema()[1]
def beeldje(im, ms):  # het beeldje dat na ms milliseconden te zien is; Gumroad voegt gelijke beeldjes samen, dus tellen op nummer kan niet
    t = 0
    for i in range(im.n_frames):
        im.seek(i); t += im.info.get("duration", 0)
        if t > ms: break
    return im.convert("RGB")
def duur(im):
    t = 0
    for i in range(im.n_frames): im.seek(i); t += im.info.get("duration", 0)
    return t
def anders(b, p):
    """Leeg als het live beeld (bytes) hetzelfde is als bestand p, ook na het verkleinen van bestanden door Gumroad. Anders de reden."""
    if sha(b) == sha(open(p, "rb").read()): return ""
    try: x, y = Image.open(io.BytesIO(b)), Image.open(p); x.load()
    except Exception as e: return f"niet te lezen ({len(b)} bytes, {type(e).__name__})"
    if x.size != y.size: return f"maat {x.size}, moet {y.size}"
    momenten = [0]
    if getattr(y, "n_frames", 1) > 1:
        if getattr(x, "n_frames", 1) < 2: return "beweegt niet"
        dx, dy = duur(x), duur(y)
        if abs(dx - dy) > 50: return f"duurt {dx} ms, moet {dy}"
        momenten = [0, dy // 2]
    elif getattr(x, "n_frames", 1) > 1: return "is een GIF, moet stil zijn"
    for ms in momenten:
        gem, vak = afstand(beeldje(x, ms), beeldje(y, ms)) if len(momenten) > 1 else afstand(x, y)
        if gem > GRENS or vak > GRENS_VAK: return f"verschil gemiddeld {gem:.1f} (grens {GRENS}), slechtste vakje {vak} (grens {GRENS_VAK})" + (f", op {ms} ms" if ms else "")
    return ""


def onze_tekst(w):
    """Het plakbestand zoals het op de pagina hoort: zonder commentaar, zonder beelden die niet meedoen en hun onderschrift."""
    if not w["tekst"]: return "", list(w.get("intekst", []))
    t = open(TEKSTEN + w["tekst"], encoding="utf8").read()
    if NA: t = re.sub(r"<!-- ACTIE START.*?ACTIE EINDE -->", "", t, flags=re.S)
    beelden = []
    for m in list(re.finditer(r"<!-- HIER BEELD (\w+): ([\w-]+\.(?:jpg|gif)).*?-->|<p>\[BEELD (\w+)\]</p>", t, flags=re.S)):
        n = m[1] or m[3]; f = m[2] or w.get("beeld", {}).get(n)
        if n in ZONDER: t = re.sub(re.escape(m[0]) + r"\s*<p><em>.*?</em></p>", "", t, count=1, flags=re.S)
        elif f: beelden.append(f)
    return re.sub(r"<!--.*?-->|<p>\[BEELD \w+\]</p>", "", t, flags=re.S), beelden


def oude(w):
    with open(OUD + "lijst.csv", encoding="utf-8-sig") as f: return {r["sha256"]: f"oud beeld van {r['plek']}, {r['positie']}" for r in csv.DictReader(f, delimiter=";") if r["plek"].split(":")[0] in ("gumroad", "itch", "superhive") and "profielfoto" not in r["positie"]}


def pagina(naam, w):
    """(beschrijving html, rij, cover of tegel, rest) van de openbare pagina."""
    if naam == "profiel":
        t = html.unescape(curl(w["url"]).decode("utf8", "replace")).replace("\\/", "/"); i = t.index('"sections":['); d = json.JSONDecoder().raw_decode(t[i + 11:])[0]
        rijk = [s["text"] for s in d if s["type"] == "SellerProfileRichTextSection"]; b, txt, href = [], [], []
        def loop(n):
            if n.get("type") == "image": b.append(n["attrs"]["src"])
            if n.get("type") == "text": txt.append(n["text"]); href.extend(m["attrs"]["href"] for m in n.get("marks", []) if m["type"] in ("link", "tiptap-link"))
            if n.get("type") in ("tiptap-link", "link") and "href" in n.get("attrs", {}): href.append(n["attrs"]["href"])  # Gumroad bewaart een link als eigen blok; json.loads maakt van \\u0026 weer &
            for x in n.get("content", []): loop(x)
            if n.get("type") in ("paragraph", "heading"): txt.append("\n")
        for r in rijk: loop(r)
        bio = re.search(r'"bio":"((?:[^"\\]|\\.)*)"', t); return html.escape("".join(txt)) + "".join(f'<a href="{html.escape(h)}"></a>' for h in href), b, None, dict(bio=bio and bio[1])
    if naam.startswith("itch"):
        t = curl(w["url"]).decode("utf8", "replace"); i = t.index('class="formatted_description'); e = [x for x in (t.find('class="more_information', i), t.find('class="download', i)) if x > 0]
        m = re.search(r'og:image"[^>]*content="([^"]+)|content="([^"]+)"[^>]*og:image"', t)
        return t[i:min(e + [len(t)])], [x[0] or x[1] for x in re.findall(r'<a[^>]+href="([^"]+)"[^>]*data-image_lightbox|<a[^>]+data-image_lightbox[^>]*href="([^"]+)"', t)], m and (m[1] or m[2]), {}
    j = json.loads(curl(w["url"] + ".json")); p = j.get("product", j)
    return p["description_html"], [c.get("original_url") or c.get("url") for c in p["covers"]], p.get("thumbnail_url"), dict(cent=p["price_cents"])


def vooraf(naam, w, map_):
    tekst, beelden = onze_tekst(w); alles = [f for f in w["rij"] if mag(f)] + [x for x in (w.get("cover"), w.get("tegel")) if x] + [b for b in beelden if mag(b)]
    print("beelden:", ", ".join(dict.fromkeys(alles)))
    for f in dict.fromkeys(alles):
        p = f"{map_}/{f}"
        if not os.path.exists(p): fout.append(f"ontbreekt: {f}" + (" (staat in OPNIEUW)" if os.path.exists(f"{map_}/OPNIEUW/{f}") else "")); continue
        im = Image.open(p); maat = tuple(map(int, re.search(r"(\d+)x(\d+)\.", f).groups())); mb = os.path.getsize(p) / 1e6; gif = f.endswith("gif")
        if gif and (abs(im.width / im.height - maat[0] / maat[1]) > .02 or getattr(im, "n_frames", 1) < 10): fout.append(f"{f}: verhouding fout of beweegt niet")
        if not gif and im.size != maat: fout.append(f"{f}: {im.size}, moet {maat}")
        grens = 3 if naam.startswith("itch") else 8  # itch 3 MB; Gumroad zelf: 50 MB galerij, 10 MB tekst (V4)
        if mb > grens: fout.append(f"{f}: {mb:.1f} MB, hooguit {grens}")
    if naam in ("itch-pro", "superhive") and "Yte--ysR1ZI" not in tekst: let.append("geen verwijzing naar de YouTube-film in de tekst")
    k = kaal(tekst)
    for z in NIET:
        if z in k: fout.append("tekstbestand: mag niet: " + z)
    if naam in ("itch-pro", "superhive", "bundel"):
        if "Recorded in Blender with our sample robot. Processing time cut." in k: fout.append("onderschrift van 6 hoort bij een opname, maar 6 is een stilbeeld: Still from a Blender recording with our sample robot.")
    if naam in ("itch-pro", "superhive"):  # hier staan de hond en VRoid G in beeld
        hond = "The dog in our main picture uses arm bone names for its front legs." if naam == "superhive" else "The dog's front legs use arm bone names."
        if hond not in k: fout.append("de zin over de hond ontbreekt (V1): " + hond)
        if "8 and skipped the neck" not in k: fout.append("de tekst zegt niet dat VRoid G 8 gewrichten kreeg en de nek is overgeslagen")
    if w.get("kopie") and w["tekst"] and naam != "profiel":
        o = open(OUD + "teksten-1415/" + w["kopie"], encoding="utf8").read()
        if w["kopie"].endswith("json"): j = json.loads(o); o = j.get("product", j)["description_html"]
        else: i = o.index('class="formatted_description'); o = o[i:o.find('class="more_information', i)]
        kort = lambda x: re.sub(r"option=[^&]*&?", "", x)  # een voorgekozen versie erbij is geen andere link
        for u in sorted(u for u in links(o) if kort(u) not in map(kort, links(tekst))): let.append("deze link verdwijnt (meetgegevens!): " + u)


def live(naam, w, map_):
    tekst, beelden = onze_tekst(w); beelden = [b for b in beelden if mag(b)]; rij_wil = [f for f in w["rij"] if mag(f)]; oud = oude(w)
    if naam == "superhive":
        if not waarde("--pagina"): sys.exit("Superhive geeft 403 met curl. Bewaar de paginatekst uit Chrome en geef --pagina <bestand>.")
        d = open(waarde("--pagina"), encoding="utf8").read(); rij, voor, rest = None, None, {}
        let.append("beelden, prijs en galerij van Superhive ziet dit script niet: lijst in het plaatsplan met het oog afvinken")
    else: d, rij, voor, rest = pagina(naam, w)
    def wat(u): b = curl(u); return b, oud.get(sha(b))
    if rij is not None:
        gezien = [(u, *wat(u)) for u in rij]; print(len(rij), "beelden in de rij:", ", ".join(o or "nieuw" for _, _, o in gezien))
        if voor: vb, vo = wat(voor); print("cover of tegel:", vo or "nieuw")
        if map_ is None: return
        mist = [f for f in rij_wil + [x for x in (w.get("cover"), w.get("tegel")) if x] if not os.path.exists(f"{map_}/{f}")]
        if mist: fout.append("vergelijken kan niet, niet in de map: " + ", ".join(mist)); return
        if len(rij) != len(rij_wil): fout.append(f"{len(rij)} beelden in de rij, moet {len(rij_wil)}")
        for i, ((u, b, o), f) in enumerate(zip(gezien, rij_wil), 1):
            if o: fout.append(f"plek {i}: {o}")
            elif anders(b, f"{map_}/{f}"): fout.append(f"plek {i} is niet {f}: {anders(b, f'{map_}/{f}')}")
        f = w.get("cover") or w.get("tegel")
        if f and not voor: fout.append("cover of tegel ontbreekt")
        elif f and vo: fout.append("cover of tegel: " + vo)
        elif f and anders(vb, f"{map_}/{f}"): let.append(f"cover of tegel is niet {f} (kan verkleind zijn, kijk zelf): {anders(vb, f'{map_}/{f}')}")
        if naam != "profiel":
            it = [u for u in re.findall(r'<img[^>]+src="([^"]+)"', d) if "ytimg" not in u]
            if len(it) != len(beelden): fout.append(f"{len(it)} beelden in de tekst, moet {len(beelden)}: {', '.join(beelden)}")
            for u in it:
                b, o = wat(u)
                if o or "gratis-vs-pro-staand" in u: fout.append("in de tekst: " + (o or "oude GIF van dortus.com"))
                elif len(b) < 5000: fout.append("in de tekst laadt een beeld niet: " + u)
    nu = schoon(d)
    for a in re.findall(r"<(?:p|li|h[1-4])>(.*?)</(?:p|li|h[1-4])>", tekst, flags=re.S):
        if schoon(a) and schoon(a) not in nu: fout.append("alinea ontbreekt of wijkt af: " + re.sub(r"<[^>]+>", "", a)[:80])
    if naam != "superhive":
        for u in links(tekst) - links(d): fout.append("link ontbreekt: " + u)
    k = kaal(d)
    for z in NIET:
        if z in k and not (naam == "itch-free"): fout.append("mag niet: " + z)
    if "cent" in w and rest["cent"] != w["cent"]: fout.append(f"prijs {rest['cent']}, moet {w['cent']}")
    if naam == "profiel":
        wil = re.search(r"BIO[^\n]*\n(.*?)\n-->", open(TEKSTEN + w["tekst"], encoding="utf8").read(), flags=re.S)[1].strip()
        if rest["bio"] != wil: fout.append(f"bio is: {rest['bio']}")


ALT = {"4": "3D render: our sample robot bends its elbows and one knee. Text: Elbows and knees that bend.", "5": "3D render: a ball joint at the shoulder and a hinge at the knee, up close",
       "3": "3D render: the same VRoid sample avatar in three poses: waving, hand on her hip, and one knee bent. Text: A new pose every day.",
       "6": "Two stills from a Blender recording: a robot with its rig and the Figure from rig button, then the same robot in ten parts, each in its own color. Text: 1 Figure from rig. 2 See the ten parts. One button: Figure from rig.",
       "7": "3D render: our sample robot in one piece, and next to it the same robot in ten parts", "8": "3D render: left the free version with one joint, right Pro with nine joints on the same robot"}


def plak(w, lijst, uit):
    """Zet de adressen van de geüploade beelden in de tekst van Superhive en haalt alle opmerkingen eruit."""
    adres = dict(re.findall(r"^\s*(\d)\s+(https://\S+)", open(lijst, encoding="utf8").read(), flags=re.M)); t = open(TEKSTEN + w["tekst"], encoding="utf8").read()
    if NA or "--zonder-actie" in A: t = re.sub(r"<!-- ACTIE START.*?ACTIE EINDE -->", "", t, flags=re.S)
    for m in list(re.finditer(r"<p>\[BEELD (\w+)\]</p>(\s*<p><em>.*?</em></p>)?", t, flags=re.S)):
        n = w["beeld"][m[1]].split("-")[0]
        if m[1] in ZONDER: t = t.replace(m[0], "", 1); continue
        if n not in adres: fout.append(f"geen adres voor beeld {n}"); continue
        t = t.replace(m[0], f'<p><img src="{html.escape(adres[n])}" alt="{html.escape(ALT[n])}"></p>' + (m[2] or ""), 1)
    dubbel = {a for a in adres.values() if list(adres.values()).count(a) > 1}
    if dubbel: fout.append("hetzelfde adres staat er twee keer in: " + ", ".join(dubbel))
    t = re.sub(r"\n{3,}", "\n\n", re.sub(r"<!--.*?-->\n?", "", t, flags=re.S)).strip() + "\n"
    if "[BEELD" in t and not fout: fout.append("er staat nog een [BEELD")
    if not fout: open(uit, "w", encoding="utf8", newline="\n").write(t); print(len(re.findall("<img", t)), "beelden in", uit)


TWEE_STILS = ALT["6"]
ALTS = {"F1": "3D render: a robot with one ball joint open at the shoulder. Text: Add a ball joint. Free.", "F2": "3D render in two steps: a robot, then the same robot with a ball joint in the shoulder. Text: Pick a spot. Place a joint.",
        "F3": "Blender recording: placing a joint with the free version of Click Joints", "1e": "3D render: a dog, a VRoid sample avatar and a robot side by side, each pulled apart at its joints. Text: Your character, made to pose. Blender add-on.",
        "2": "Animated 3D render: a dog, a robot, an artist's mannequin and a VRoid sample avatar come apart at their joints and go back together in a new pose", "5": "Animated 3D render: a shoulder ball joint tilts and a knee hinge bends, up close",
        "8gratis": "3D render: a robot with one joint, marked Free, next to the same robot with nine joints, marked Pro. Text: Place joints manually. Or use your rig.",
        "profiel": "3D render: a dog, a VRoid sample avatar and a robot, each pulled apart at its joints. Text: Your characters, made to pose.",
        "tegel": "", "tegel-bundel": "3D render: a robot and a VRoid sample avatar, each pulled apart at its joints. Text: Click Joints Pro + Click Bind"}


def maak(naam, w, bron, doel):
    """Eigen map voor één winkel: alleen de beelden die meedoen, sha256.txt, plak.html met @@BEELDn@@ en beelden.txt met plek, bestand en alt."""
    alt = lambda f: ALTS["8gratis"] if f[0] == "8" and "free" in naam else ALTS["tegel-bundel"] if f.startswith("tegel-bundel") else ALTS.get(f.split("-")[0], ALT.get(f.split("-")[0], ""))
    rij = [f for f in w["rij"] if mag(f)]; regels = [("cover", w["cover"])] if w.get("cover") else []
    regels += [(("cover" if naam in ("free", "bundel") else "banner" if naam == "profiel" else "screenshot") + f" {i}", f) for i, f in enumerate(rij, 1)] + ([("tegel", w["tegel"])] if w.get("tegel") else [])
    t = open(TEKSTEN + w["tekst"], encoding="utf8").read()
    if NA: t = re.sub(r"<!-- ACTIE START.*?ACTIE EINDE -->", "", t, flags=re.S)
    for m in list(re.finditer(r"(?:<!-- HIER BEELD (\w+): ([\w-]+\.(?:jpg|gif)).*?-->|<p>\[BEELD (\w+)\]</p>)(\s*<p><em>.*?</em></p>)?", t, flags=re.S)):
        n = m[1] or m[3]; f = m[2] or w["beeld"][n]
        t = t.replace(m[0], "" if n in ZONDER else f"<p>@@BEELD{n}@@</p>" + (m[4] or ""), 1)
        if n not in ZONDER: regels.append((f"@@BEELD{n}@@", f))
    bio = re.search(r"BIO[^\n]*\n(.*?)\n-->", t, flags=re.S)
    if bio: regels.append(("bio (Settings)", bio[1].strip()))
    t = re.sub(r"\n{3,}", "\n\n", re.sub(r"<!--.*?-->\n?", "", t, flags=re.S)).strip() + "\n"
    for z in NIET + ["BEELD ", "<!--"]:
        if z in t: fout.append("plak.html: mag niet: " + z)
    los = [f for _, f in regels if re.search(r"\.(jpg|gif)$", f)]; mist = [f for f in dict.fromkeys(los) if not os.path.exists(f"{bron}/{f}")]
    if mist: fout.append("ontbreekt in de bronmap: " + ", ".join(mist))
    if os.path.exists(doel): fout.append(f"{doel} bestaat al")
    if fout: return
    os.makedirs(doel)
    for f in dict.fromkeys(los): shutil.copy2(f"{bron}/{f}", f"{doel}/{f}")
    schrijf = lambda n, x: open(f"{doel}/{n}", "w", encoding="utf8", newline="\n").write(x)
    schrijf("sha256.txt", "".join(f"{sha(open(f'{doel}/{f}', 'rb').read())} *{f}\n" for f in sorted(set(los)))); schrijf("plak.html", t)
    schrijf("beelden.txt", "plek -> bestand -> alt\n" + "".join(f"{p} -> {f}" + (f" -> {alt(f)}" if f in los and alt(f) else "") + "\n" for p, f in regels))


def main():
    a = [x for i, x in enumerate(A) if not x.startswith("--") and not (i and A[i - 1] in ("--zonder", "--pagina", "--vier"))]
    if len(a) < 2 or a[0] not in ("vooraf", "tel", "live", "plak", "maak") or a[1] not in W or (a[0] != "tel" and len(a) < 3) or (a[0] == "plak" and (a[1] != "superhive" or len(a) < 4)): sys.exit(__doc__)
    if a[0] == "maak":
        if len(a) < 4: sys.exit(__doc__)
        maak(a[1], W[a[1]], a[2], a[3])
    elif a[0] == "plak": plak(W[a[1]], a[2], a[3])
    elif a[0] == "vooraf": vooraf(a[1], W[a[1]], a[2])
    else: live(a[1], W[a[1]], a[2] if a[0] == "live" else None)
    for x in let: print("LET OP", x)
    if a[0] != "tel": print("\n".join("FOUT " + f for f in fout) or "GOED")
    sys.exit(1 if fout else 0)


main()
