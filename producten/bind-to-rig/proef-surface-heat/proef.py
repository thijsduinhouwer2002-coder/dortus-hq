"""E3: Surface Heat (gratis) naast Click Bind op de 20 figuren van M27. Gewone Python, geen Blender nodig om te starten.

  python -B -X utf8 proef.py --uitpakken <shd-blender-addon.zip>   pakt uit en controleert; bindt nog niets
  python -B -X utf8 proef.py --alleen riggedfigure                 een figuur (proefrit)
  python -B -X utf8 proef.py                                       alle 20, daarna het oordeel; gaat na een onderbreking verder
  python -B -X utf8 proef.py --oordeel                             alleen het oordeel over wat er ligt
  --cb <map waar click_bind in staat>   meet Click Bind opnieuw (bijvoorbeeld een nieuwe versie) in plaats van de uitslag van M27
Downloadt niets en verandert geen bronbestand. Uitvoer: dortus-uitgaven/surface-heat-meting/.
"""
import argparse
import ast
import hashlib
import json
import os
import subprocess
import sys
import time
import zipfile

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import shd  # noqa: E402

M27 = os.path.abspath(os.path.join(HIER, "..", "..", "..", "organisatie", "codex", "team", "rollen-2112", "m27-bindmeting-2312"))
sys.path.insert(0, M27)
import draai as m27  # noqa: E402  (blender_draait, vrij_mb, lees)
import maat  # noqa: E402

OUD = "C:/Users/thijs/Projects/dortus-uitgaven/bindmeting-2312"
UIT = "C:/Users/thijs/Projects/dortus-uitgaven/surface-heat-meting"
BLENDER = "C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/blender.exe"
TIJD_EXTRA = 600  # seconden voor laden en de controle, boven op de tijd van de manieren zelf
# de 20 die in M27 meetelden, vast; geen reserves, zodat elke uitslag op dezelfde figuren slaat
FIGUREN = ("vroid-d vroid-f kaykit-barbarian kaykit-knight kaykit-skeleton-mage cesiumman riggedfigure michelle soldier xbot "
           "barbaar beul bosmonster imp trol scifi-soldaat quaternius-knight quaternius-mike seed-san tps-soldaat").split()
VERWACHT = dict(surface_resolution=128, surface_loops=5, surface_samples=64, surface_influence=8, surface_falloff=0.2,
                surface_sharpness="3", detect_surface_solidify=False)


def uitpakken(zippad, doel):
    if os.path.exists(doel):
        raise SystemExit(f"{doel} bestaat al. Eerst zelf bekijken.")
    werk = [(zippad, doel)]
    while werk:  # de add-on zit als shd.zip in de zip
        z, d = werk.pop()
        with zipfile.ZipFile(z) as f:
            f.extractall(d)
        werk += [(os.path.join(m, n), os.path.join(m, n[:-4] + "-uitgepakt")) for m, _, ns in os.walk(d) for n in ns if n.lower().endswith(".zip")]
    return controle(doel)


def controle(doel):
    """Geeft het pad van de nieuwste 64-bits shd.exe, na vergelijking van de standaardwaarden in de meegeleverde add-on."""
    exes = [os.path.join(m, n) for m, _, ns in os.walk(doel) for n in ns if n.lower() == "shd.exe" and "x64" in m.replace("\\", "/").split("/")]
    exes = [e for e in exes if "/2.7/" not in e.replace("\\", "/")]
    if len(exes) != 1:
        raise shd.Kapot(f"Verwacht een x64/shd.exe voor Blender 2.8+, gevonden: {exes}")
    exe = exes[0]
    init = os.path.join(os.path.dirname(exe), "..", "..", "..", "__init__.py")
    with open(init, encoding="utf-8") as f:
        boom = ast.parse(f.read())
    stand, versie = {}, None
    for k in ast.walk(boom):
        if isinstance(k, ast.Assign) and isinstance(k.targets[0], ast.Attribute) and isinstance(k.value, ast.Call):
            stand.update({k.targets[0].attr: ast.literal_eval(w.value) for w in k.value.keywords if w.arg == "default"})
        elif isinstance(k, ast.Assign) and getattr(k.targets[0], "id", "") == "bl_info":
            versie = ast.literal_eval(k.value).get("version")
    anders = {k: stand.get(k) for k, v in VERWACHT.items() if stand.get(k) != v}
    if anders:
        raise shd.Kapot(f"Andere standaardwaarden dan in de broncode op GitHub: {anders}. Pas eerst STANDAARD in shd.py aan.")
    with open(exe, "rb") as f:
        print(f"Surface Heat {versie}, {os.path.normpath(exe)}\nsha256 {hashlib.sha256(f.read()).hexdigest()}")
    print("Licentiebestanden:", [n for _, _, ns in os.walk(doel) for n in ns if "licen" in n.lower() or "copying" in n.lower()] or "geen in de zip")
    return os.path.normpath(exe)


def compleet(u):
    return bool(u) and u.get("status") == "KLAAR" and all(f"surface_heat_{i + 1}" in u["routes"] for i in range(shd.KEREN))


def meet(naam, a, exe):
    pad = os.path.join(a.uit, naam + ".json")
    u = m27.lees(pad)
    if compleet(u):
        return u
    if m27.blender_draait():
        raise SystemExit("Er draait al een Blender. Eerst wachten.")
    if m27.vrij_mb() < m27.VRIJ_MB:
        raise SystemExit(f"Minder dan {m27.VRIJ_MB} MB vrij. Sluit iets en start opnieuw; hij gaat verder waar hij was.")
    cb = os.path.abspath(a.cb) if a.cb else os.path.join(OUD, "zip-0.2.4")
    opdracht = [a.blender, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(HIER, "meet_shd.py"), "--",
                naam, pad, cb, f"programma={exe}"] + (["meetcb=ja"] if a.cb else [])
    t = time.time()
    with open(os.path.join(a.uit, naam + ".log"), "w", encoding="utf-8") as log:
        try:
            rc = subprocess.run(opdracht, stdout=log, stderr=subprocess.STDOUT,
                                timeout=TIJD_EXTRA + shd.TIJD * (shd.KEREN + bool(a.cb))).returncode
        except subprocess.TimeoutExpired:
            rc = "te lang"
    u = m27.lees(pad) or {"id": naam, "routes": {}}
    if u.get("status") != "KLAAR":
        if a.cb and f"surface_heat_{shd.KEREN}" in u["routes"]:  # alleen Click Bind bleef hangen: telt tegen ons
            u["routes"].setdefault("click_bind", {"geweigerd": f"niet klaar ({rc})"})
            u["status"] = "KLAAR"
            with open(pad, "w", encoding="utf-8") as f:
                json.dump(u, f, indent=1, ensure_ascii=False)
        else:
            raise SystemExit(f"{naam}: gestopt met {rc}, {u.get('reden', 'zie het log')}. Kijk in {naam}.log. Er telt niets mee.")
    print(f"{naam}: klaar in {time.time() - t:.0f} s, piek {u.get('piek_ram_mb', '?')} MB", flush=True)
    return u


def cel(r):
    return "mislukt: " + r["geweigerd"][:40] if "geweigerd" in r else f"{r['leeg']} / {r['fout_pct']:.1f} / {r['rek_extra_pct']:.1f} / {r['tijd_s']:.1f} s"


def oordeel(a):
    print("\nPer manier: punten zonder gewicht / foute punten % / extra rek % van de hoogte / tijd. Surface Heat: de middelste van drie.")
    print("| Figuur | Surface Heat | Click Bind | Beste gratis zonder Surface Heat | Click Bind tegen Surface Heat | streng | Tegen beste van alle gratis |")
    print("|---|---|---|---|---|---|---|")
    duel, str_, rijen, str_vrij, wiebel, mist = [], [], [], [], [], []
    for naam in FIGUREN:
        oud, u = m27.lees(os.path.join(OUD, naam + ".json")), m27.lees(os.path.join(a.uit, naam + ".json"))
        reden = "nog niet gemeten" if not compleet(u) else shd.zelfde_figuur(oud, u)
        if reden:
            mist.append(f"{naam}: {reden}")
            continue
        runs = [u["routes"][f"surface_heat_{i + 1}"] for i in range(shd.KEREN)]
        s = shd.middelste(maat, runs)
        c = u["routes"].get("click_bind") or oud["routes"]["click_bind"]
        gratis = {k: oud["routes"][k] for k in ("automatisch", "splitsen")}
        alles = dict(gratis, surface_heat=s, click_bind=c)
        d, st = maat.vergelijk(c, s), shd.streng(maat, c, s)
        o, beste = maat.oordeel_figuur(alles)
        oude_beste = maat.beste_gratis(gratis)
        duel.append(d)
        str_.append(st)
        str_vrij.append(min(shd.streng(maat, c, r) for k, r in alles.items() if k != "click_bind"))
        rijen.append((oud["groep"], o))
        if len({maat.vergelijk(c, r) for r in runs}) > 1:
            wiebel.append(naam)
        w = {1: "beter", 0: "gelijk", -1: "slechter"}
        print(f"| {naam} | {cel(s)} | {cel(c)} | {oude_beste}: {cel(gratis[oude_beste])} | {w[d]} | {w[st]} | {o} ({beste}) |")
    tel = lambda x: f"{x.count(1)} beter, {x.count(0)} gelijk, {x.count(-1)} slechter"  # noqa: E731
    for m in mist:
        print("Telt niet mee:", m)
    if wiebel:
        print("Uitslag wisselt per keer Surface Heat, dus zwak:", ", ".join(wiebel))
    print(f"\nClick Bind tegen Surface Heat, {len(duel)} figuren: {tel(duel)}; streng: {tel(str_)}")
    print(f"Click Bind tegen de beste van alle gemeten gratis manieren, streng: {tel(str_vrij)}")
    besluit, telling = maat.oordeel_lijst(rijen) if rijen else ("GEEN OORDEEL", "niets gemeten")
    if mist:
        besluit = "GEEN OORDEEL (nog niet alle 20)"
    print(f"BESLUIT volgens de grens van M27: {besluit} ({telling})")
    print("Voor winkelteksten: gebruik de telling 'streng'.")
    return {"DOORGAAN": 0, "STOPPEN": 1}.get(besluit, 2)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--uitpakken")
    p.add_argument("--alleen", choices=FIGUREN)
    p.add_argument("--oordeel", action="store_true")
    p.add_argument("--cb")
    p.add_argument("--uit", default=UIT)
    p.add_argument("--blender", default=BLENDER)
    a = p.parse_args()
    a.uit = os.path.abspath(a.uit)
    programma = os.path.join(a.uit, "programma")
    if a.uitpakken:
        uitpakken(a.uitpakken, programma)
        return 0
    if a.cb:
        if not os.path.isfile(os.path.join(a.cb, "click_bind", "kern.py")):
            raise SystemExit("--cb: geen click_bind/kern.py in die map")
        a.uit = os.path.join(a.uit, "cb-" + os.path.basename(os.path.abspath(a.cb)))
    os.makedirs(a.uit, exist_ok=True)
    if a.oordeel:
        return oordeel(a)
    exe = controle(programma)
    if a.alleen:
        print(json.dumps(meet(a.alleen, a, exe)["routes"], indent=1, ensure_ascii=False))
        return 0
    for naam in FIGUREN:
        meet(naam, a, exe)
    return oordeel(a)


if __name__ == "__main__":
    sys.exit(main())
