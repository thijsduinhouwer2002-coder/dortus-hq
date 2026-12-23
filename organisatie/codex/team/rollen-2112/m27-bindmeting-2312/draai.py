"""M27: draait alle figuren na elkaar, een Blender-start per figuur, en geeft daarna het oordeel. Gewone Python, geen Blender.

  python -X utf8 draai.py                     alles, met reserves als een figuur ongeldig is
  python -X utf8 draai.py --alleen vroid-d    een figuur (proefrit)
  python -X utf8 draai.py --oordeel           alleen het oordeel over wat er al ligt
Opties: --uit <map>  --heur BLENDER  --shd <map>  --blender <exe>
Opnieuw starten gaat verder waar hij was: een figuur met status KLAAR of ONGELDIG wordt overgeslagen.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
import zipfile

import maat

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, *[".."] * 5))
ZIP = os.path.join(REPO, "producten", "bind-to-rig", "dist", "click_bind-0.2.4.zip")
ZIP_SHA = "916269c29a2714deec623bda8a998cf4ba8554989f043667ac89a6c9065502fe"
TIJD = 900        # seconden per figuur
VRIJ_MB = 1200    # zoveel vrij geheugen moet er zijn voor een start


def vrij_mb():
    r = subprocess.run(["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory"],
                       capture_output=True, text=True)
    return int(r.stdout.strip() or 0) // 1024


def blender_draait():
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq blender.exe"], capture_output=True, text=True, errors="replace")
    return "blender.exe" in r.stdout.lower()


def lees(pad):
    try:
        with open(pad, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def geldig(u):
    return bool(u) and u.get("status") == "KLAAR" and all(r in u["routes"] for r in ("automatisch", "splitsen", "click_bind"))


def afronden(u, rc, sec, shd=False):
    """Te lang of gecrasht. Waren alle gratis manieren al klaar, dan liep Click Bind vast en telt dat tegen Click Bind.
    Anders is het figuur ongeldig: geen winst voor wie dan ook."""
    if u.get("status") in ("KLAAR", "ONGELDIG"):
        return u
    reden = f"gestopt ({rc}) na {sec:.0f} s, klaar: {list(u['routes'])}"
    if all(r in u["routes"] for r in ("automatisch", "splitsen") + (("surface_heat",) if shd else ())):
        u["routes"].setdefault("click_bind", {"geweigerd": reden})
        u["status"] = "KLAAR"
    else:
        u.update(status="ONGELDIG", reden=reden)
    return u


def draai(fig, a, cb):
    pad = os.path.join(a.uit, fig["id"] + ".json")
    oud = lees(pad)
    if oud and oud.get("status") in ("KLAAR", "ONGELDIG"):
        return oud
    if blender_draait():
        raise SystemExit("Er draait al een Blender. Eerst wachten.")
    if vrij_mb() < VRIJ_MB:
        raise SystemExit(f"Minder dan {VRIJ_MB} MB vrij. Sluit iets en start opnieuw; hij gaat verder waar hij was.")
    opdracht = [a.blender, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(HIER, "meting.py"), "--",
                fig["id"], pad, cb, f"heur={a.heur}"] + ([f"shd={a.shd}"] if a.shd else [])
    t = time.time()
    with open(os.path.join(a.uit, fig["id"] + ".log"), "w", encoding="utf-8") as log:
        try:
            rc = subprocess.run(opdracht, stdout=log, stderr=subprocess.STDOUT, timeout=TIJD).returncode
        except subprocess.TimeoutExpired:
            rc = "te lang"
    u = lees(pad) or {"id": fig["id"], "groep": fig["groep"], "routes": {}}
    u = afronden(u, rc, time.time() - t, bool(a.shd))
    u["start_tot_eind_s"] = round(time.time() - t, 1)
    with open(pad, "w", encoding="utf-8") as f:
        json.dump(u, f, indent=1, ensure_ascii=False)
    print(f"{fig['id']}: {u['status']} {u.get('reden', '')} {u['start_tot_eind_s']} s, piek {u.get('piek_ram_mb', '?')} MB", flush=True)
    return u


def kies_lijst(figuren, doe):
    """Vaste lijst, en per groep in vaste volgorde een reserve voor elk ongeldig figuur."""
    uit = []
    for groep in ("bekend", "nieuw"):
        eigen = [f for f in figuren if f["groep"] == groep]
        rij, reserve = [f for f in eigen if not f["reserve"]], [f for f in eigen if f["reserve"]]
        while rij:
            f = rij.pop(0)
            u = doe(f)
            if geldig(u):
                uit.append(u)
            elif u is not None and reserve:
                rij.append(reserve.pop(0))
    return uit


def cel(r):
    if "geweigerd" in r:
        return "geweigerd"
    return f"{r.get('foutmeldingen', '-')} / {r['leeg']} / {r['fout_pct']:.1f} / {r['rek_extra_pct']:.1f} / {r['tijd_s']:.1f} s"


def oordeel(uitslagen, figuren, map_):
    print("\nPer manier: keer foutmelding / punten zonder gewicht / foute punten % / extra rek % van de hoogte / tijd")
    print("| Figuur | Groep | Automatic Weights | Splitsen | Click Bind | Beste gratis | Oordeel | pp AW, splitsen, CB |")
    print("|---|---|---|---|---|---|---|---|")
    rijen, tegen_aw = [], []
    for u in uitslagen:
        o, vrij = maat.oordeel_figuur(u["routes"])
        rijen.append((u["groep"], o))
        r = u["routes"]
        tegen_aw.append(maat.vergelijk(r["click_bind"], r["automatisch"]))
        pp = ", ".join(str(r[k].get("pp", "-")) for k in ("automatisch", "splitsen", "click_bind"))
        print(f"| {u['id']} | {u['groep']} | {cel(r['automatisch'])} | {cel(r['splitsen'])} | {cel(r['click_bind'])} | {vrij} | {o} | {pp} |")
    for f in figuren:
        u = lees(os.path.join(map_, f["id"] + ".json"))
        if u and not geldig(u):
            print(f"Ongeldig: {f['id']}: {u.get('reden')}")
    besluit, telling = maat.oordeel_lijst(rijen)
    print(f"\nTegen alleen Automatic Weights: {tegen_aw.count(1)} beter, {tegen_aw.count(0)} gelijk, {tegen_aw.count(-1)} slechter "
          "(telt niet mee voor het besluit)")
    print(f"BESLUIT: {besluit} ({telling})")
    return {"DOORGAAN": 0, "STOPPEN": 1}.get(besluit, 2)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--uit", default="C:/Users/thijs/Projects/dortus-uitgaven/bindmeting-2312")
    p.add_argument("--heur", default="TEMPERANCE", choices=["TEMPERANCE", "BLENDER"])
    p.add_argument("--shd")
    p.add_argument("--alleen")
    p.add_argument("--oordeel", action="store_true")
    p.add_argument("--blender", default="C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/blender.exe")
    a = p.parse_args()
    a.uit = os.path.abspath(a.uit + ("-standaardimport" if a.heur == "BLENDER" else "") + ("-shd" if a.shd else ""))
    with open(os.path.join(HIER, "figuren.json"), encoding="utf-8") as f:
        figuren = json.load(f)
    if a.oordeel:
        return oordeel(kies_lijst(figuren, lambda f: lees(os.path.join(a.uit, f["id"] + ".json"))), figuren, a.uit)
    with open(ZIP, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != ZIP_SHA:
            raise SystemExit("De zip is niet click_bind-0.2.4 van M17. Niet meten.")
    cb = os.path.join(a.uit, "zip-0.2.4")
    os.makedirs(os.path.join(cb, "click_bind"), exist_ok=True)
    with zipfile.ZipFile(ZIP) as z:
        z.extractall(os.path.join(cb, "click_bind"))
    if a.alleen:
        fig = next((f for f in figuren if f["id"] == a.alleen), None)
        if fig is None:
            raise SystemExit("Onbekend figuur. Kies uit: " + ", ".join(f["id"] for f in figuren))
        print(json.dumps(draai(fig, a, cb), indent=1, ensure_ascii=False))
        return 0
    return oordeel(kies_lijst(figuren, lambda f: draai(f, a, cb)), figuren, a.uit)


if __name__ == "__main__":
    sys.exit(main())
