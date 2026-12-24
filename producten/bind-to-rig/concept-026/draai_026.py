"""E47: Click Bind 0.2.6 "Try three ways" testen en meten. Gewone Python; start Blender zelf, een tegelijk op de HP.

  python -B -X utf8 draai_026.py --wacht               HP: rooktest in 5.3 en 4.2, dan de 20 figuren van M27, dan de noodrem
  python -B -X utf8 draai_026.py --rook                alleen de rooktest (--versie 5.3 voor een versie, --snel zonder de drie echte figuren)
  python3 -B draai_026.py --wolk <map producten/bind-to-rig/proef van tak ct-7f0jvz> --blender <blender> --modellen <map> --shd <map> --tegelijk 3
                                                       cloudproject: de 98, met de gewichten van elke manier en elke gratis weg, dan de grens
  python3 -B draai_026.py --nieuw <figuren.json> --bron <map surface-heat-2312> --blender ... --modellen ... --shd ... --tegelijk 3
                                                       de 40 nieuwe figuren, dan de tweede helft van de grens
Verder: --oordeel (alleen tellen wat er ligt), --streng (wat na een herhaling nog niet meetelt, telt als mislukt), --alleen <id>, --uit <map>. Opnieuw starten gaat verder waar hij was.
De grens staat in GRENS.md en stond vast voor de eerste meting. Verandert geen bronbestand, downloadt niets."""
import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import zipfile

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
BTR = os.path.dirname(HIER)
REPO = os.path.abspath(os.path.join(BTR, "..", ".."))
ROLLEN = os.path.join(REPO, "organisatie", "codex", "team", "rollen-2112")
M27, E34 = os.path.join(ROLLEN, "m27-bindmeting-2312"), os.path.join(ROLLEN, "e34-proeven")
UITG = os.path.abspath(os.path.join(REPO, "..", "dortus-uitgaven"))
OUD, NIEUW = os.path.join(BTR, "concept-025", "dist", "click_bind-0.2.5.zip"), os.path.join(HIER, "dist", "click_bind-0.2.6.zip")
TOOLS = "C:/Users/thijs/Tools/blender/"
BLENDERS = {"5.3": TOOLS + "blender-5.3.0-windows-x64/blender.exe", "4.2": TOOLS + "blender-4.2.23-windows-x64/blender.exe"}
GLB = ("RiggedFigure.glb", "Knight.glb", "D.glb")
FIGUREN = ("vroid-d vroid-f kaykit-barbarian kaykit-knight kaykit-skeleton-mage cesiumman riggedfigure michelle soldier xbot "
           "barbaar beul bosmonster imp trol scifi-soldaat quaternius-knight quaternius-mike seed-san tps-soldaat").split()
WOLK = (("surface-heat-2312", "figuren.json"), ("examen-025-2312", "figuren3.json"), ("laatste-ronde-2412", "figuren4.json"))
GRATIS = ("automatisch", "splitsen", "voxelkopie", "surface_heat")
MANIEREN = ("eigen", "copy", "parts")
TIJD, VRIJ_MB = 900, 1200
N_NIEUW = 40


def lees(pad):
    try:
        with open(pad, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def code_hash():
    """Vingerafdruk van de add-on, de grenswaarden (dit bestand) en het meetscript. Elke uitslag moet hiervan zijn (GRENS.md)."""
    h = hashlib.sha256()
    for p in sorted(os.listdir(os.path.join(HIER, "click_bind"))) + ["../draai_026.py", "../meet_026.py", "../scheiding.py"]:
        if p.endswith((".py", ".toml")):
            with open(os.path.join(HIER, "click_bind", p), "rb") as f:
                h.update(p.encode() + f.read().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def bevroren():
    with open(os.path.join(HIER, "GRENS.md"), encoding="utf-8") as f:
        m = re.search(r"\b[0-9a-f]{64}\b", f.read())
    return m[0] if m else None


def vrij(a):
    if os.name != "nt":
        return
    sys.path.insert(0, M27)
    import draai as m27
    while m27.blender_draait() or m27.vrij_mb() < VRIJ_MB:
        if not a.wacht:
            raise SystemExit(f"Er draait al een Blender, of er is minder dan {VRIJ_MB} MB vrij. Start later opnieuw of gebruik --wacht.")
        time.sleep(20)


# ------------------------------------------------------------------ rooktest
def regel(tekst, begin):
    return next((r for r in reversed(tekst.splitlines()) if r.startswith(begin)), "")


def rook(a):
    fout, werk = [], tempfile.mkdtemp(prefix="click-bind-026-")
    log = werk + "-log"
    os.makedirs(log)

    def zeg(naam, goed, extra=""):
        print(f"{'GOED' if goed else 'FOUT'}  {naam}" + (f"  {extra}" if extra else ""), flush=True)
        if not goed:
            fout.append(naam)

    def blender(versie, naam, *args, los=None):
        vrij(a)
        eigen = os.path.join(werk, "blender-" + versie)  # eigen instellingen: de gewone Blender van Thijs blijft zoals hij is
        env = dict(os.environ, BLENDER_USER_RESOURCES=eigen)
        for k in ("CONFIG", "SCRIPTS", "DATAFILES", "EXTENSIONS"):
            env["BLENDER_USER_" + k] = os.path.join(eigen, k.lower())
            os.makedirs(env["BLENDER_USER_" + k], exist_ok=True)
        pad = os.path.join(log, f"{versie}-{naam}.log")
        with open(pad, "w", encoding="utf-8") as f:
            try:
                rc = subprocess.run([BLENDERS[versie], *(los or ["-b", "--factory-startup", "--python-exit-code", "1", "-P", *args])], stdout=f,
                                    stderr=subprocess.STDOUT, env=env, timeout=900).returncode
            except subprocess.TimeoutExpired:
                rc = "te lang"
        with open(pad, encoding="utf-8", errors="replace") as f:
            return rc, f.read()
    try:
        with zipfile.ZipFile(OUD) as x, zipfile.ZipFile(NIEUW) as y:
            zeg("zip: zelfde bestanden als 0.2.5 plus drie.py en skelet.py", set(y.namelist()) - set(x.namelist()) == {"drie.py", "skelet.py"} and not set(x.namelist()) - set(y.namelist()))
            anders = sorted(n for n in x.namelist() if x.read(n).replace(b"\r\n", b"\n") != y.read(n).replace(b"\r\n", b"\n"))
            zeg("zip: alleen paneel, manifest, kern en posecontrole anders dan 0.2.5", anders == ["__init__.py", "blender_manifest.toml", "kern.py", "posecontrole.py"], ", ".join(anders))
            zeg("zip gelijk aan de bronmap", all(y.read(n) == open(os.path.join(HIER, "click_bind", n), "rb").read() for n in y.namelist()))
        for t, *extra in (("test_zonder_blender.py",), ("test_drie.py", "figuren"), ("test_skelet.py", "figuren")):
            r = subprocess.run([sys.executable, "-B", "-X", "utf8", os.path.join(HIER, "proef", t), *extra], capture_output=True, text=True, encoding="utf-8")
            zeg("zonder Blender: " + t, r.returncode == 0, ((r.stdout + r.stderr).strip().splitlines() or [""])[-1])
        mappen = {}
        for v, z in (("oud", OUD), ("nieuw", NIEUW)):
            mappen[v] = os.path.join(werk, v)
            with zipfile.ZipFile(z) as f:
                f.extractall(os.path.join(mappen[v], "click_bind"))
        nieuw = mappen["nieuw"]
        os.makedirs(os.path.join(nieuw, "proef"))
        shutil.copy(os.path.join(BTR, "bind_to_rig.py"), nieuw)  # proef.py zoekt dat naast zijn map (F1)
        for n in ("fouten.py", "proef.py"):
            shutil.copy(os.path.join(BTR, "proef", n), os.path.join(nieuw, "proef", n))
        for V in [v for v in BLENDERS if a.versie in (None, v)]:
            rc, t = blender(V, "validate", los=["--command", "extension", "validate", NIEUW])
            zeg(f"{V} Blender keurt de zip goed", rc == 0, "" if rc == 0 else t[-200:])
            proeven = [(n, os.path.join(E34, n + ".py"), ()) for n in ("p1_oude_gewichten", "p2_tweede_rig", "p3_gelinkt", "p4_verkeerde_rig")]
            proeven += [(n, os.path.join(HIER, "proef", "f_proeven.py"), (n,)) for n in "f1 f2 f3 f4 f5 f6 f7 f8 g1 g2".split()]
            proeven += [(n, os.path.join(HIER, "proef", "h_proeven.py"), (n,)) for n in "h1 h2 h3 h4 h5 h6 h7 h8 h9".split()]
            for naam, script, extra in proeven:
                rc, t = blender(V, naam, script, "--", nieuw, *extra)
                m = regel(t, "E34 ")
                if naam == "h8" and "NIET GETEST" in m:  # Rigify zelf wil niet starten zonder venster: geen fout van ons
                    print(f"LET OP {V} h8 (echt Rigify-skelet) niet getest: {m[:300]}", flush=True)
                    continue
                zeg(f"{V} {naam}", rc == 0 and " OK:" in m, m[:420] or t[-300:])
            for naam, script, args, eind in (
                    ("codex", os.path.join(BTR, "proef", "codex.py"), (nieuw,), "CB_CODEX 13 van 13"),
                    ("fouten", os.path.join(nieuw, "proef", "fouten.py"), (werk,), "CB_FOUTEN_OK"),
                    ("paneel", os.path.join(BTR, "proef", "paneel.py"), (NIEUW,), "CB_PANEEL_OK"),
                    ("hulplijst", os.path.join(BTR, "proef", "hulplijst.py"), (NIEUW, os.path.join(UITG, "click-bind-modellen", "Knight.glb")), "CB_HULP_OK")):
                rc, t = blender(V, naam, script, "--", *args)
                zeg(f"{V} oude proef {naam}", rc == 0 and bool(regel(t, eind)), "" if rc == 0 else t[-300:])
            for g in () if a.snel else GLB:
                npz, glb, script = os.path.join(werk, f"{V}-{g}.npz"), os.path.join(UITG, "click-bind-modellen", g), os.path.join(HIER, "proef", "gelijk.py")
                rc, t = blender(V, f"gelijk-{g}-025", script, "--", mappen["oud"], glb, npz)
                if rc == 0:
                    rc, t = blender(V, f"gelijk-{g}-026", script, "--", nieuw, glb, npz, "vergelijk")
                zeg(f"{V} {g}: alleen Click Bind is punt voor punt 0.2.5", rc == 0 and " OK: " in regel(t, "F1 GELIJK"), regel(t, "F1 GELIJK")[:400] or t[-300:])
    finally:
        shutil.rmtree(werk, ignore_errors=True)
    print("logboeken:", log)
    print("ROOKTEST", "FOUT: " + "; ".join(fout) if fout else "GOED", flush=True)
    return not fout


# ------------------------------------------------------------------ meten
def meet(f, a):
    pad = os.path.join(a.uit, f["id"] + ".json")
    u = lees(pad)
    if u and u.get("code") == a.code and u.get("status") in ("KLAAR", "ONGELDIG"):
        return u
    for p in (pad, pad[:-5] + "-gewichten.npz"):  # half klaar, of van andere code
        if os.path.exists(p):
            os.remove(p)
    vrij(a)
    opdracht = [a.blender, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(HIER, "meet_026.py"), "--", f["id"], pad, HIER,
                "bron=" + f["bron_map"], "figuren=" + f["lijst"], "gratis=" + ("nee" if a.hp else "ja"), "beeld=" + ("ja" if a.hp else "nee")]
    opdracht += ["shd=" + os.path.abspath(a.shd)] if a.shd else []
    t = time.time()
    with open(os.path.join(a.uit, f["id"] + ".log"), "w", encoding="utf-8") as log:
        try:
            rc = subprocess.run(opdracht, stdout=log, stderr=subprocess.STDOUT, timeout=TIJD,
                                env=dict(os.environ, **({"M27_PROJECTEN": a.modellen} if a.modellen else {}))).returncode
        except subprocess.TimeoutExpired:
            rc = "te lang"
    u = lees(pad) or {"id": f["id"], "routes": {}}
    if u.get("status") != "KLAAR" and "automatisch" in u["routes"]:  # Click Bind bleef hangen: telt tegen ons
        u["routes"].setdefault("click_bind", {"geweigerd": f"niet klaar ({rc})"})
        u["status"] = "KLAAR"
    elif u.get("status") != "KLAAR":
        u.update(status="FOUT", reden=u.get("reden") or f"gestopt met {rc}, zie {f['id']}.log")
    u["code"], u["start_tot_eind_s"] = a.code, round(time.time() - t, 1)
    with open(pad, "w", encoding="utf-8") as g:
        json.dump(u, g, indent=1, ensure_ascii=False)
    c = u["routes"].get("click_bind", {})
    print(f"{f['id']}: {u['status']} {u.get('reden', '')} koos {c.get('gekozen')} | {cel(c)} | {u['start_tot_eind_s']} s, piek {u.get('piek_ram_mb', '?')} MB "
          f"{c.get('beeld_fout') or ''}", flush=True)
    return u


def cel(r):
    if "fout_pct" not in r:
        return "geen: " + r.get("geweigerd", "niet gemeten")[:60]
    return f"{r['leeg']} / {r['fout_pct']:.1f} / {r['rek_extra_pct']:.1f}" + (f" / {r['keuze_rek_pct']:.1f}" if "keuze_rek_pct" in r else "") + f" / {r.get('tijd_s') or 0:.1f} s"


def zelfde(oud, nieuw, hp):
    """Reden als het niet hetzelfde figuur is, of als de eigen manier niet geeft wat 0.2.4 toen gaf (0.2.5 rekent hetzelfde)."""
    for k in ("punten", "meshes", "botten", "hoogte", "naden", "beweegt_deel", "maker"):
        if oud.get(k) != nieuw.get(k):
            return f"{k}: toen {oud.get(k)}, nu {nieuw.get(k)}"
    v24 = oud["routes"].get("click_bind_024") or oud["routes"]["click_bind"]
    for naam, x, y in (("Automatic Weights", oud["routes"]["automatisch"], nieuw["routes"]["automatisch"]), ("Click Bind zelf", v24, nieuw["routes"].get("eigen", {}))):
        for k in ("leeg", "fout_pct", "rek_extra_pct"):
            if abs(x.get(k, -1) - y.get(k, -1)) > (0.1 if k != "leeg" else 0.5):
                return f"{naam} geeft iets anders dan toen, {k}: {x.get(k)} en {y.get(k)}"
    return None


def laad(lijst, a):
    """([(figuur, routes)], [reden waarom een figuur niet meetelt])"""
    rijen, mist = [], []
    for f in lijst:
        u, oud = lees(os.path.join(a.uit, f["id"] + ".json")), lees(f["oud"]) if f.get("oud") else None
        c = (u or {}).get("routes", {}).get("click_bind", {})
        reden = "nog niet gemeten" if not u else u.get("reden") or u.get("status") if u.get("status") != "KLAAR" else \
            "andere code" if u.get("code") != a.code else f"keuzehouding te dicht bij de meethouding: {c['te_dicht']}" if c.get("te_dicht") else None
        if not reden and oud:
            reden = zelfde(oud, u, a.hp) if "eigen" in u["routes"] else None
        if reden:
            mist.append(f"{f['id']}: {reden}")
            continue
        r = dict(u["routes"])
        if oud:  # vergelijk met de gratis wegen van toen: die lagen er al voor deze code bestond
            r.update({k: oud["routes"][k] for k in GRATIS if k in oud["routes"]})
            r.setdefault("eigen", oud["routes"].get("click_bind_024") or oud["routes"]["click_bind"])
        r.setdefault("eigen", {"geweigerd": "liep niet"})
        rijen.append((f, r))
    return rijen, mist


def oordeel(lijst, a):
    sys.path.insert(0, lijst[0]["bron_map"])
    import maat
    B, V = maat.bruikbaar, maat.vergelijk
    rijen, mist = laad(lijst, a)
    if a.streng:  # GRENS.md: wat na een herhaling nog niet meetelt, telt als niet bruikbaar en niet dichterbij
        gehad = {f["id"] for f, _ in rijen}
        for f in lijst:
            if f["id"] not in gehad:
                oud = (lees(f["oud"]) or {"routes": {}})["routes"] if f.get("oud") else {}
                rijen.append((f, {**{k: oud.get(k, {"geweigerd": "geen"}) for k in GRATIS}, "eigen": oud.get("click_bind_024") or oud.get("click_bind") or {"geweigerd": "geen"},
                                  "click_bind": {"geweigerd": "telt niet mee, onopgelost"}}))
    print("\nPunten zonder gewicht / foute punten % / extra rek % in de meethouding / rek % in de keuzehoudingen / tijd")
    for f, r in rijen:
        print(f"| {f['id']} | " + " | ".join(f"{k} {cel(r.get(k, {}))}" for k in ("eigen", "copy", "parts")) + f" | koos {r['click_bind'].get('gekozen')} |")
    for m in mist:
        print("TELT NIET MEE:", m)
    if not rijen:
        return 2
    n = len(rijen)
    tel = lambda x, y: tuple(sum(V(r[x], r[y]) == v for _, r in rijen) for v in (1, 0, -1))  # noqa: E731
    vrij_ = [k for k in GRATIS if all(k in r for _, r in rijen)]
    br = {k: sum(B(r[k]) for _, r in rijen) for k in ("eigen", "click_bind", *vrij_)}
    dicht, _g, ver = tel("click_bind", "eigen")
    print(f"\n{n} figuren. Gekozen:", {m: sum(r["click_bind"].get("gekozen") == m for _, r in rijen) for m in MANIEREN}, "\nBruikbaar:", br)
    for k in ("eigen", *vrij_):
        print(f"  drie manieren tegen {k:13} dichterbij / gelijk / verder {tel('click_bind', k)}" + ("" if k == "eigen" else f"   (0.2.5 alleen: {tel('eigen', k)})"))
    # hoe goed voorspelt de keuzehouding de meethouding? alleen melden
    g = f_ = 0
    for _, r in rijen:
        for i, x in enumerate(MANIEREN):
            for y in MANIEREN[i + 1:]:
                if "keuze_rek_pct" in r.get(x, {}) and "keuze_rek_pct" in r.get(y, {}) and V(r[x], r[y]) and r[x]["keuze_rek_pct"] != r[y]["keuze_rek_pct"]:
                    goed = (r[x]["keuze_rek_pct"] < r[y]["keuze_rek_pct"]) == (V(r[x], r[y]) > 0)
                    g, f_ = g + goed, f_ + (not goed)
    print(f"  kleinste rek in de keuzehoudingen wijst de betere aan: {g} van {g + f_} paren (keuze en meting in andere houdingen)")
    extra = sorted(max(r["click_bind"].get("tijd_s", TIJD) - (r["eigen"].get("tijd_s") or 0), 0) for _, r in rijen if "stijf" in r["eigen"])
    p50, p90 = (statistics.median(extra), extra[min(len(extra) - 1, int(0.9 * len(extra)))]) if extra else (TIJD, TIJD)
    for k, naam in (("eigen", "0.2.5"), ("click_bind", "de keuze")):  # los van de grens: M27 buigt geen elleboog
        el = [r[k]["elleboog_fout_pct"] for _, r in rijen if "elleboog_fout_pct" in r[k]]
        if el:
            print(f"  ELLEBOOGPROEF (telt niet mee), {naam}: midden {statistics.median(el):.1f}% foute punten, boven 25% bij {sum(x > 25 for x in el)} van {len(el)}")
    ms = [f["id"] for f, r in rijen if r["click_bind"].get("maker_stijf")]
    print(f"  gewichtscontrole: gewichten van de maker zelf zouden afvallen bij {len(ms)} van {n}: {ms}")
    print(f"  afgevallen op een gewricht: copy {sum(bool(r.get('copy', {}).get('stijf')) for _, r in rijen)}, parts {sum(bool(r.get('parts', {}).get('stijf')) for _, r in rijen)}, eigen {sum(bool(r['eigen'].get('stijf')) for _, r in rijen)}; te groot voor drie manieren {sum(bool(r['click_bind'].get('alleen_eigen')) for _, r in rijen)}")
    print(f"  extra tijd: midden {p50:.1f} s, 1 op 10 meer dan {p90:.1f} s")
    if a.hp:
        eisen = [(f"niet minder bruikbaar dan 0.2.5: {br['click_bind']} tegen {br['eigen']}", br["click_bind"] >= br["eigen"]),
                 (f"niet vaker verder weg dan dichterbij: {dicht} dichterbij, {ver} verder", dicht >= ver)]
        kop, nodig = "NOODREM (de 20 op de HP; geen besluit over uitbrengen)", len(FIGUREN)
    elif a.wolk:
        sh = tel("click_bind", "surface_heat")[0]
        eisen = [(f"1. bruikbaar: {br['click_bind']}, nodig 53, en minstens 7 meer dan 0.2.5 ({br['eigen']})", br["click_bind"] >= 53 and br["click_bind"] >= br["eigen"] + 7),
                 (f"2. dichterbij dan 0.2.5: {dicht}, nodig 20, en verder weg {ver}, hooguit een derde daarvan", dicht >= 20 and 3 * ver <= dicht),
                 (f"3. dichterbij dan Surface Heat: {sh}, nodig 54", sh >= 54),
                 (f"4. extra tijd: midden {p50:.1f} s, hooguit 6, en 9 van 10 onder 15 s ({p90:.1f})", p50 <= 6 and p90 <= 15)]
        kop, nodig = "GRENS deel A, de 98 (GRENS.md)", 98
    else:
        eisen = [(f"5. bruikbaar: {br['click_bind']}, minstens 3 meer dan 0.2.5 ({br['eigen']})", br["click_bind"] >= br["eigen"] + 3),
                 (f"6. dichterbij dan 0.2.5: {dicht}, nodig 8, en verder weg {ver}, hooguit een derde daarvan", dicht >= 8 and 3 * ver <= dicht)]
        kop, nodig = f"GRENS deel B, {N_NIEUW} nieuwe figuren (GRENS.md)", N_NIEUW
    print("\n" + kop)
    for t, ok in eisen:
        print("  ", "JA " if ok else "NEE", t)
    if a.code != bevroren():
        print("BESLUIT: GEEN OORDEEL, de code is niet de bevroren code uit GRENS.md")
        return 2
    if n != nodig:
        print(f"BESLUIT: NOG GEEN OORDEEL, {n} van {nodig} figuren tellen mee; zoek eerst de regels TELT NIET MEE uit")
        return 2
    goed = all(ok for _, ok in eisen)
    print("BESLUIT:", "GEHAALD" if goed else "NIET GEHAALD, 0.2.6 komt niet uit en er komt geen tweede poging op deze figuren")
    return 0 if goed else 1


def main():
    p = argparse.ArgumentParser()
    for x in ("--wolk", "--nieuw", "--bron", "--modellen", "--shd", "--alleen", "--uit"):
        p.add_argument(x)
    for x in ("--rook", "--snel", "--oordeel", "--wacht", "--streng"):
        p.add_argument(x, action="store_true")
    p.add_argument("--versie", choices=sorted(BLENDERS))
    p.add_argument("--tegelijk", type=int, default=1)
    p.add_argument("--blender", default=BLENDERS["5.3"])
    a = p.parse_args()
    a.hp = not (a.wolk or a.nieuw)
    a.uit = os.path.abspath(a.uit or (os.path.join(HIER, "uit-98") if a.wolk else os.path.join(HIER, "uit-nieuw") if a.nieuw else os.path.join(UITG, "bindmeting-026")))
    a.code = code_hash()
    if a.rook:
        return 0 if rook(a) else 3
    os.makedirs(a.uit, exist_ok=True)
    if a.wolk:
        bron, lijst = os.path.abspath(os.path.join(a.wolk, WOLK[0][0])), []
        for map_, naam in WOLK:
            pad = os.path.abspath(os.path.join(a.wolk, map_, naam))
            lijst += [dict(f, lijst=pad, bron_map=bron, oud=os.path.join(a.wolk, map_, "uitslag", f["id"] + ".json")) for f in lees(pad) or sys.exit(f"{pad} niet gevonden")]
    elif a.nieuw:
        if not a.bron:
            p.error("--nieuw vraagt --bron <map surface-heat-2312 met meting.py van het cloudproject>")
        lijst = [dict(f, lijst=os.path.abspath(a.nieuw), bron_map=os.path.abspath(a.bron)) for f in lees(a.nieuw) or sys.exit("lijst niet gevonden")]
    else:
        alle = {f["id"]: f for f in lees(os.path.join(M27, "figuren.json"))}
        lijst = [dict(alle[n], lijst=os.path.join(M27, "figuren.json"), bron_map=M27, oud=os.path.join(UITG, "bindmeting-2312", n + ".json")) for n in FIGUREN]
    if a.oordeel:
        return oordeel(lijst, a)
    if a.code != bevroren():
        raise SystemExit("De code is niet de bevroren code uit GRENS.md. Niet meten.")
    if not a.hp and not a.shd:
        print("LET OP: zonder --shd wordt Surface Heat niet opnieuw gemeten" + ("." if a.wolk else "; voor nieuwe figuren is dat jammer, geen eis."))
    if a.alleen:
        print(json.dumps(meet(next(f for f in lijst if f["id"] == a.alleen), a), indent=1, ensure_ascii=False))
        return 0
    if a.hp and not rook(a):
        return 3
    with cf.ThreadPoolExecutor(1 if os.name == "nt" else max(1, a.tegelijk)) as ex:
        list(ex.map(lambda f: meet(f, a), lijst))
    return oordeel(lijst, a)


if __name__ == "__main__":
    sys.exit(main())
