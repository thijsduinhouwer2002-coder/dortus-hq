"""E12: de gratis route zoals onze gids hem beschrijft, op de 20 figuren van M27. Gewone Python (numpy; Pillow voor de beelden).

  python -B -X utf8 draai_gratis.py                    alle 20, de drie KayKit-figuren eerst; gaat na een onderbreking verder
  python -B -X utf8 draai_gratis.py --groep kaykit     alleen de drie KayKit-figuren
  python -B -X utf8 draai_gratis.py --alleen <id>      een figuur; met --opnieuw ook als hij al klaar is
  python -B -X utf8 draai_gratis.py --tabel            alleen de tabel over wat er ligt, zonder Blender
Wacht zelf op het Blender-slot en op geheugen. Netjes stoppen: maak het bestand STOP in de uitvoermap.
Verandert geen bronbestand. Uitvoer: dortus-uitgaven/bindmeting-gratis-eerlijk-2412/ (json, log, beeld per figuur, tabel.md).
"""
import argparse
import contextlib
import hashlib
import json
import os
import signal
import subprocess
import sys
import time
import zipfile

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
M27 = os.path.abspath(os.path.join(HIER, "..", "..", "..", "organisatie", "codex", "team", "rollen-2112", "m27-bindmeting-2312"))
sys.path[:0] = [os.path.join(HIER, "..", "proef-surface-heat"), M27]
import draai as m27  # noqa: E402  (blender_draait, vrij_mb, lees, ZIP)
import maat  # noqa: E402
import shd  # noqa: E402  (streng en zelfde_figuur van E3)

UITGAVEN = "C:/Users/thijs/Projects/dortus-uitgaven"
OUD = UITGAVEN + "/bindmeting-2312"
UIT = UITGAVEN + "/bindmeting-gratis-eerlijk-2412"
BLENDER = "C:/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/blender.exe"
SLOT = "C:/Users/thijs/dortus-lokaal/blender-slot"
KAYKIT = "kaykit-knight kaykit-barbarian kaykit-skeleton-mage".split()
FIGUREN = KAYKIT + ("riggedfigure cesiumman vroid-d vroid-f michelle soldier xbot barbaar beul bosmonster imp trol scifi-soldaat "
                    "quaternius-knight quaternius-mike seed-san tps-soldaat").split()
NAMEN = {"maker": "gewichten van de maker", "splitsen": "gratis oud: splitsen", "samenvoegen": "gratis: alleen samenvoegen",
         "gratis_eerlijk": "gratis eerlijk", "gratis_stap4": "gratis eerlijk + stap 4", "click_bind": "Click Bind 0.2.4"}


def zeg(*x):
    print(time.strftime("%H:%M"), *x, flush=True)


def schrijf(pad, u):
    with open(pad + ".deel", "w", encoding="utf-8") as f:
        json.dump(u, f, indent=1, ensure_ascii=False)
    os.replace(pad + ".deel", pad)


# ------------------------------------------------------------------ het gedeelde slot, zoals fabriek.sh
def leeft(pid):
    r = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True, errors="replace")
    return str(pid) in r.stdout.split()


def oud_slot_weg(merk, slot):
    """Na een harde stop ligt ons eigen slot er nog. Een slot van een ander (andere tijd) raken we nooit aan."""
    m = m27.lees(merk)
    if not m:
        return
    if leeft(m["pid"]) and m["pid"] != os.getpid():
        raise SystemExit(f"Deze proef draait al (proces {m['pid']}).")
    if os.path.isdir(slot) and os.stat(slot).st_mtime_ns == m["tijd"] and not m27.blender_draait():
        with contextlib.suppress(OSError):
            os.rmdir(slot)
            zeg("eigen slot van een afgebroken run opgeruimd")
    if not (os.path.isdir(slot) and os.stat(slot).st_mtime_ns == m["tijd"]):
        os.remove(merk)


@contextlib.contextmanager
def blenderslot(a):
    begin, n, merk = time.time(), 0, os.path.join(a.uit, "slot-is-van-ons.json")
    oud_slot_weg(merk, a.slot)
    while True:
        if os.path.exists(os.path.join(a.uit, "STOP")):
            raise SystemExit("STOP gevonden. Haal het bestand weg en start opnieuw; hij gaat verder waar hij was.")
        reden = "een andere Blender" if m27.blender_draait() else (f"{m27.VRIJ_MB} MB vrij geheugen" if m27.vrij_mb() < m27.VRIJ_MB else None)
        if not reden:
            try:
                os.mkdir(a.slot)
                break
            except FileExistsError:
                reden = "het Blender-slot van een ander"
        if time.time() - begin > a.wacht * 60:
            raise SystemExit(f"Na {a.wacht:.0f} minuten nog steeds wachten op {reden}. Start later opnieuw.")
        if n % 20 == 0:
            zeg("wacht op", reden)
        n += 1
        time.sleep(a.pauze)
    try:
        schrijf(merk, {"pid": os.getpid(), "tijd": os.stat(a.slot).st_mtime_ns})
        yield
    finally:
        with contextlib.suppress(OSError):
            os.rmdir(a.slot)
        with contextlib.suppress(OSError):
            os.remove(merk)


# ------------------------------------------------------------------ meten
def af(u):
    return bool(u) and u.get("status") in ("KLAAR", "GESTOPT", "ONGELDIG")


def meet(naam, a):
    pad = os.path.join(a.uit, naam + ".json")
    u = m27.lees(pad)
    if af(u) and not a.opnieuw:
        if not os.path.exists(pad[:-5] + ".jpg"):  # vorige keer gestopt tussen meten en plakken
            with contextlib.suppress(Exception):
                plak(naam, a.uit, u)
        return
    with blenderslot(a):
        if af(m27.lees(pad)) and not a.opnieuw:
            return
        with contextlib.suppress(OSError):
            os.remove(pad)
        opdracht = [*a.blender, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(HIER, "meet_gratis.py"), "--",
                    naam, pad, OUD + "/zip-0.2.4", f"oud={OUD}/{naam}.json", f"tijd={a.tijd}"] + (["alles=ja"] if naam in KAYKIT else [])
        t = time.time()
        with open(os.path.join(a.uit, naam + ".log"), "w", encoding="utf-8") as log:
            try:
                rc = subprocess.run(opdracht, stdout=log, stderr=subprocess.STDOUT, timeout=a.tijd).returncode
            except subprocess.TimeoutExpired:
                rc = f"te lang, meer dan {a.tijd} s"
        sec = round(time.time() - t, 1)
    u = m27.lees(pad) or {"id": naam, "routes": {}}
    if u.get("status") not in ("KLAAR", "ONGELDIG"):
        u.update(status="GESTOPT", reden=f"gestopt ({rc}) na {sec} s, zie {naam}.log")
    u["start_tot_eind_s"] = sec
    schrijf(pad, u)
    r = u["routes"].get("gratis_eerlijk", {})
    zeg(f"{naam}: {u['status']} {u.get('reden', '')} in {sec} s, piek {u.get('piek_ram_mb', '?')} MB; gratis eerlijk {cel(r)}", u.get("beeld_fout", ""))
    try:
        plak(naam, a.uit, u)
    except Exception as x:  # noqa: BLE001  een beeld mag de meting niet stoppen
        zeg(f"{naam}: beeld niet geplakt: {x}")


def plak(naam, uit, u):
    """Een beeld per figuur: boven het hele figuur, onder de geheven hand. Rood = punt dat fout telt."""
    from PIL import Image, ImageDraw, ImageFont
    map_ = os.path.join(uit, naam + "-panelen")
    wie = [k for k in NAMEN if os.path.exists(os.path.join(map_, f"heel-{k}.png"))]
    if not wie:
        return zeg(f"{naam}: geen beeld ({u.get('beeld_fout', 'geen panelen')})")
    rijen = [z for z in ("heel", "hand") if os.path.exists(os.path.join(map_, f"{z}-maker.png"))]
    b, h = Image.open(os.path.join(map_, "heel-maker.png")).size
    blad = Image.new("RGB", (len(wie) * (b + 6) - 6, 64 + len(rijen) * (h + 6) - 6), (18, 18, 20))
    try:
        letter = ImageFont.truetype("arial.ttf", 22)
    except OSError:
        letter = ImageFont.load_default()
    for i, k in enumerate(wie):
        r = u["routes"].get(k)
        ImageDraw.Draw(blad).multiline_text((i * (b + 6) + 10, 6), NAMEN[k] + "\n" + (cel(r) if r else "de maatstaf"), fill=(240, 240, 240), font=letter)
        for j, z in enumerate(rijen):
            p = os.path.join(map_, f"{z}-{k}.png")
            if os.path.exists(p):
                blad.paste(Image.open(p).convert("RGB"), (i * (b + 6), 64 + j * (h + 6)))
    blad.save(os.path.join(uit, naam + ".jpg"), quality=90)


# ------------------------------------------------------------------ tabel
def cel(r):
    if not r:
        return "-"
    if "geweigerd" in r:
        return "niet klaar" if "gestopt" in r["geweigerd"] else "mislukt"
    return f"{r['fout_pct']:.1f}% fout, rek {r['rek_extra_pct']:.1f}%" + (f", {r['leeg']} leeg" if r["leeg"] else "")


def tel(x):
    return f"{x.count(1)} beter, {x.count(0)} gelijk, {x.count(-1)} slechter"


def beste(vrij):
    b = None
    for k, r in vrij.items():
        if b is None or maat.vergelijk(r, vrij[b]) > 0:
            b = k
    return b


def tabel(uit, namen, bestand):
    regels = ["# De gratis route opnieuw gemeten, met Merge by Distance", "",
              "Per manier: foute punten (van de punten die horen te bewegen) en extra rek (deel van de hoogte). Zelfde 20 figuren, houding en maat als M27.",
              "Gratis oud: splitsen zonder samenvoegen (M27). Gratis eerlijk: Merge by Distance, splitsen, Automatic Weights, weer samenvoegen.",
              "Stap 4: daarbij Deform uit op de stuurbotten. Oordeel: Click Bind tegen de beste van alle gratis manieren samen, ook Automatic Weights.", "",
              "| Figuur | Gratis oud | Gratis eerlijk | Eerlijk + stap 4 | Alleen samenvoegen | Click Bind 0.2.4 | Oordeel M27 | Oordeel nu | Beste gratis nu |",
              "|---|---|---|---|---|---|---|---|---|"]
    duel = {k: [] for k in ("toen", "eerlijk", "nu", "toen_s", "eerlijk_s", "nu_s")}
    mist, let_op = [], []
    for naam in namen:
        oud, u = m27.lees(os.path.join(OUD, naam + ".json")), m27.lees(os.path.join(uit, naam + ".json"))
        if not u or "gratis_eerlijk" not in u["routes"]:
            mist.append(f"{naam}: " + ((u or {}).get("reden") or "nog niet gemeten"))
            continue
        reden = shd.zelfde_figuur(oud, u)
        if reden:
            mist.append(f"{naam}: niet hetzelfde figuur als bij M27, {reden}")
            continue
        if u["status"] != "KLAAR":
            let_op.append(f"{naam}: {u.get('reden')}; de manieren die klaar waren tellen mee")
        o, r, cb = oud["routes"], u["routes"], oud["routes"]["click_bind"]
        toen = {k: o[k] for k in ("automatisch", "splitsen")}
        nu = dict(toen, **{k: r[k] for k in ("samenvoegen", "gratis_eerlijk", "gratis_stap4") if k in r})
        for k in ("splitsen", "click_bind"):
            if k in r and ("geweigerd" in r[k] or any(abs(r[k][x] - o[k][x]) > 0.5 for x in ("fout_pct", "rek_extra_pct"))):
                let_op.append(f"{naam}: {k} opnieuw gemeten geeft iets anders dan M27: {cel(r[k])} tegen {cel(o[k])}")
        oordeel = lambda v: {1: "beter", 0: "gelijk", -1: "slechter"}[v]  # noqa: E731
        a_, b_ = maat.vergelijk(cb, toen[beste(toen)]), beste(nu)
        if a_ > 0 and not maat.bruikbaar(cb):
            a_ = 0
        c_ = maat.vergelijk(cb, nu[b_])
        c_ = 0 if c_ > 0 and not maat.bruikbaar(cb) else c_
        e_ = maat.vergelijk(cb, r["gratis_eerlijk"])
        duel["toen"].append(a_)
        duel["nu"].append(c_)
        duel["eerlijk"].append(0 if e_ > 0 and not maat.bruikbaar(cb) else e_)
        duel["toen_s"].append(min(shd.streng(maat, cb, x) for x in toen.values()))
        duel["nu_s"].append(min(shd.streng(maat, cb, x) for x in nu.values()))
        duel["eerlijk_s"].append(shd.streng(maat, cb, r["gratis_eerlijk"]))
        regels.append(f"| {naam} | {cel(o['splitsen'])} | {cel(r['gratis_eerlijk'])} | {cel(r.get('gratis_stap4'))} | {cel(r.get('samenvoegen'))} "
                      f"| {cel(cb)} | {oordeel(a_)} | {oordeel(c_)} | {b_} |")
    n = len(duel["nu"])
    regels += ["", f"Click Bind op {n} van {len(namen)} figuren, met de regel van M27 (tussen haakjes de strenge telling van E3, voor winkelteksten):",
               f"- tegen de beste gratis manier van M27: {tel(duel['toen'])} ({tel(duel['toen_s'])})",
               f"- tegen gratis eerlijk alleen: {tel(duel['eerlijk'])} ({tel(duel['eerlijk_s'])})",
               f"- tegen de beste van alle gratis manieren nu: {tel(duel['nu'])} ({tel(duel['nu_s'])})"]
    regels += ["", *("Telt niet mee: " + m for m in mist), *("Let op: " + x for x in let_op)]
    tekst = "\n".join(regels).rstrip() + "\n"
    with open(os.path.join(uit, bestand), "w", encoding="utf-8") as f:
        f.write(tekst)
    print("\n" + tekst + f"\nOpgeslagen: {os.path.join(uit, bestand)}", flush=True)
    return 2 if mist else 0


def zip_klopt():
    """De uitgepakte Click Bind in de map van M27 moet precies de zip 0.2.4 zijn."""
    with open(m27.ZIP, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != m27.ZIP_SHA:
            raise SystemExit("De zip is niet click_bind-0.2.4 van M27. Niet meten.")
    with zipfile.ZipFile(m27.ZIP) as z:
        for n in z.namelist():
            if n.endswith(".py"):
                with open(os.path.join(OUD, "zip-0.2.4", "click_bind", n), "rb") as f:
                    if f.read() != z.read(n):
                        raise SystemExit(f"{n} in {OUD}/zip-0.2.4 is niet gelijk aan de zip. Niet meten.")


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--alleen", choices=FIGUREN)
    p.add_argument("--groep", choices=["kaykit"])
    p.add_argument("--opnieuw", action="store_true", help="alleen samen met --alleen")
    p.add_argument("--tabel", action="store_true")
    p.add_argument("--tijd", type=int, default=900, help="seconden per figuur, zoals M27")
    p.add_argument("--wacht", type=float, default=240, help="minuten wachten op slot of geheugen, per figuur")
    p.add_argument("--uit", default=UIT)
    a = p.parse_args(argv)
    if a.opnieuw and not a.alleen:
        p.error("--opnieuw werkt alleen met --alleen <id>")
    a.uit, a.blender, a.slot, a.pauze = os.path.abspath(a.uit), [BLENDER], SLOT, 30
    return gang(a)


def gang(a):
    os.makedirs(a.uit, exist_ok=True)
    if not a.tabel:
        zip_klopt()
        for s in (signal.SIGTERM, getattr(signal, "SIGBREAK", signal.SIGTERM)):
            signal.signal(s, lambda *_: sys.exit(130))  # zodat het slot netjes vrijkomt
        if a.alleen:
            meet(a.alleen, a)
            return tabel(a.uit, [a.alleen], f"tabel-{a.alleen}.md")
        for naam in KAYKIT:
            meet(naam, a)
    if a.groep or not a.tabel:
        rc = tabel(a.uit, KAYKIT, "tabel-kaykit.md")
        if a.groep:
            return rc
        for naam in FIGUREN[len(KAYKIT):]:
            meet(naam, a)
    return tabel(a.uit, FIGUREN, "tabel.md")


if __name__ == "__main__":
    sys.exit(main())
