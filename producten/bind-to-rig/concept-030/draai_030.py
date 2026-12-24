"""E11: meet Click Bind 0.3.0 zonder scherm, een Blender-start per figuur. Gewone Python, geen Blender nodig om te starten.

Op de HP (figuren van M27):
  python -B -X utf8 draai_030.py             rooktest op 2 figuren (Blender 5.3 en 4.2), daarna de 20 van M27 en het oordeel
  python -B -X utf8 draai_030.py --rook      alleen de rooktest
In het cloudproject (de 98 figuren, naast de uitslagen die daar al liggen; grens in GRENS.md):
  python3 -B draai_030.py --wolk <map producten/bind-to-rig/proef van tak ct-7f0jvz> --blender <blender> --modellen <map van figuren4> [--tegelijk 3]
Verder: --oordeel (alleen tellen wat er ligt), --alleen <id>, --uit <map>, --wacht (wacht tot er geen andere Blender draait).
Opnieuw starten gaat verder waar hij was. Verandert geen bronbestand, downloadt niets.
"""
import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import subprocess
import sys
import time

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
M27 = os.path.abspath(os.path.join(HIER, "..", "..", "..", "organisatie", "codex", "team", "rollen-2112", "m27-bindmeting-2312"))
UITG = "C:/Users/thijs/Projects/dortus-uitgaven/"
TOOLS = "C:/Users/thijs/Tools/blender/"
ROOK = ("kaykit-knight", "beul")  # losse delen uit een .glb, en een .blend uit een stuk
FIGUREN = ("vroid-d vroid-f kaykit-barbarian kaykit-knight kaykit-skeleton-mage cesiumman riggedfigure michelle soldier xbot "
           "barbaar beul bosmonster imp trol scifi-soldaat quaternius-knight quaternius-mike seed-san tps-soldaat").split()
WOLK = (("surface-heat-2312", "figuren.json"), ("examen-025-2312", "figuren3.json"), ("laatste-ronde-2412", "figuren4.json"))
GEZIEN = {"kaykit-barbarian", "riggedfigure", "michelle", "soldier", "kaykit-knight", "kaykit-skeleton-mage", "cesiumman", "xbot", "seed-san"}
GRATIS = ("automatisch", "splitsen", "voxelkopie", "surface_heat")
TIJD, VRIJ_MB = 900, 1200


def lees(pad):
    try:
        with open(pad, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def code_hash():
    """Vingerafdruk van de add-on: alle uitslagen moeten van dezelfde code zijn."""
    h, m = hashlib.sha256(), os.path.join(HIER, "click_bind")
    for n in sorted(os.listdir(m)):
        if n.endswith((".py", ".toml")):
            with open(os.path.join(m, n), "rb") as f:
                h.update(n.encode() + f.read().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def vrij(a):
    """Op de HP draait maar een Blender tegelijk en moet er genoeg geheugen zijn."""
    if os.name != "nt":
        return
    sys.path.insert(0, M27)
    import draai as m27
    while m27.blender_draait() or m27.vrij_mb() < VRIJ_MB:
        if not a.wacht:
            raise SystemExit(f"Er draait al een Blender, of er is minder dan {VRIJ_MB} MB vrij. Start later opnieuw of gebruik --wacht.")
        time.sleep(20)


def meet(f, a):
    pad = os.path.join(a.uit, f["id"] + ".json")
    u = lees(pad)
    if u and u.get("code") == a.code and u.get("status") in ("KLAAR", "ONGELDIG"):
        return u
    if os.path.exists(pad):  # half klaar, of van andere code
        os.remove(pad)
    vrij(a)
    opdracht = [a.blender, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(HIER, "meet_030.py"), "--",
                f["id"], pad, HIER, "bron=" + f["bron_map"], "figuren=" + f["lijst"]]
    omgeving = dict(os.environ, **({"M27_PROJECTEN": a.modellen} if a.modellen else {}))
    t = time.time()
    with open(os.path.join(a.uit, f["id"] + ".log"), "w", encoding="utf-8") as log:
        try:
            rc = subprocess.run(opdracht, stdout=log, stderr=subprocess.STDOUT, timeout=TIJD, env=omgeving).returncode
        except subprocess.TimeoutExpired:
            rc = "te lang"
    u = lees(pad) or {"id": f["id"], "routes": {}}
    if u.get("status") != "KLAAR" and "automatisch" in u["routes"]:  # dan bleef Click Bind hangen: telt tegen ons
        u["routes"].setdefault("click_bind", {"geweigerd": f"niet klaar ({rc})"})
        u["status"] = "KLAAR"
    elif u.get("status") != "KLAAR":
        u.update(status="FOUT", reden=u.get("reden") or f"gestopt met {rc}, zie {f['id']}.log")
    u["code"], u["start_tot_eind_s"] = a.code, round(time.time() - t, 1)
    with open(pad, "w", encoding="utf-8") as g:
        json.dump(u, g, indent=1, ensure_ascii=False)
    c = u["routes"].get("click_bind", {})
    print(f"{f['id']}: {u['status']} {u.get('reden', '')} {cel(c)} {c.get('methode', '')} {c.get('snel_fout') or ''} "
          f"{c.get('beeld_fout') or ''} | {u['start_tot_eind_s']} s, piek {u.get('piek_ram_mb', '?')} MB", flush=True)
    return u


def cel(r):
    return "mislukt" if "fout_pct" not in r else f"{r['leeg']} / {r['fout_pct']:.1f} / {r['rek_extra_pct']:.1f} / {r['tijd_s']:.1f} s"


def zelfde(oud, nieuw):
    """Reden als de nieuwe meting niet op hetzelfde figuur slaat als de oude (zelfde regels als proef-surface-heat/shd.py)."""
    for k in ("punten", "meshes", "botten", "hoogte", "naden", "beweegt_deel", "maker"):
        if oud.get(k) != nieuw.get(k):
            return f"{k}: toen {oud.get(k)}, nu {nieuw.get(k)}"
    a, b = oud["routes"]["automatisch"], nieuw["routes"]["automatisch"]
    for k in ("leeg", "fout_pct", "rek_extra_pct"):
        if abs(a.get(k, -1) - b.get(k, -1)) > 0.1:
            return f"Automatic Weights geeft iets anders dan toen, {k}: {a.get(k)} en {b.get(k)}"
    return None


def oordeel(lijst, a):
    sys.path.insert(0, lijst[0]["bron_map"])
    import maat
    rijen, mist, over = [], [], 0
    print("\nPer manier: punten zonder gewicht / foute punten % / extra rek % van de hoogte / tijd")
    print("| Figuur | " + " | ".join(GRATIS if a.wolk else GRATIS[:2]) + " | 0.2.4 | 0.3.0 | methode |")
    for f in lijst:
        oud, u = lees(f["oud"]), lees(os.path.join(a.uit, f["id"] + ".json"))
        if not u or u.get("status") != "KLAAR":
            mist.append(f"{f['id']}: {u.get('reden') if u else 'nog niet gemeten'}")
            continue
        reden = "andere code dan de rest" if u.get("code") != a.code else zelfde(oud, u)
        if reden:
            mist.append(f"{f['id']}: {reden}")
            continue
        r = dict(oud["routes"], nieuw=u["routes"]["click_bind"])
        r["v024"] = r.get("click_bind_024") or r["click_bind"]
        over += r["nieuw"].get("methode") == "classic"
        rijen.append((f, r))
        print(f"| {f['id']} | " + " | ".join(cel(r[k]) for k in (GRATIS if a.wolk else GRATIS[:2])) +
              f" | {cel(r['v024'])} | {cel(r['nieuw'])} | {r['nieuw'].get('methode')} |")
    for m in mist:
        print("NIET VERGELIJKBAAR:", m)
    print(f"\nTeruggevallen op de oude methode: {over} keer. Code {a.code[:12]}")
    if not rijen:
        return 2
    tel = lambda L, b, regel=maat.vergelijk: "{} / {} / {}".format(*(sum(regel(r["nieuw"], r[b]) == v for _, r in L) for v in (1, 0, -1)))  # noqa: E731

    def eerlijk(x, y):
        v = maat.vergelijk(x, y)
        return 0 if (v > 0 and not maat.bruikbaar(x)) or (v < 0 and not maat.bruikbaar(y)) else v
    if a.wolk:
        for naam, L in (("alle", rijen), ("nooit eerder door E2 of E11 gebruikt", [x for x in rijen if x[0]["id"] not in GEZIEN])):
            print(f"\n{naam}: {len(L)} figuren. Bruikbaar:", {k: sum(maat.bruikbaar(r[k]) for _, r in L) for k in (*GRATIS, "v024", "nieuw")})
            for b in (*GRATIS, "v024"):
                print(f"  0.3.0 tegen {b:13} dichterbij / gelijk / verder {tel(L, b)}   alleen als de winnaar bruikbaar is {tel(L, b, eerlijk)}")
        n = len(lijst)
        dicht = sum(maat.vergelijk(r["nieuw"], r["surface_heat"]) == 1 for _, r in rijen)
        br = {k: sum(maat.bruikbaar(r[k]) for _, r in rijen) for k in (*GRATIS, "nieuw")}
        eisen = ((f"dichter bij het origineel dan Surface Heat: {dicht} van {n}, nodig 59", dicht >= 0.6 * n),
                 (f"bruikbaar begin: {br['nieuw']} van {n}, nodig 60", br["nieuw"] >= 60),
                 (f"meer dan elke gratis weg: {br}", all(br["nieuw"] > br[k] for k in GRATIS)))
        print("\nGRENS (GRENS.md):")
        for t, ok in eisen:
            print("  ", "JA " if ok else "NEE", t)
        if n != 98 or mist:
            print("BESLUIT: nog geen oordeel, eerst de figuren hierboven uitzoeken")
            return 2
        goed = all(ok for _, ok in eisen)
        print("BESLUIT:", "DOORGAAN" if goed else "STOPPEN, definitief")
        return 0 if goed else 1
    lijst_, tegen = [], []
    for f, r in rijen:
        o, vrij_ = maat.oordeel_figuur({"automatisch": r["automatisch"], "splitsen": r["splitsen"], "click_bind": r["nieuw"]})
        lijst_.append((f["groep"], o))
        tegen.append(f"{f['id']}: {o} (tegen {vrij_})")
    print("\n".join(tegen))
    print(f"0.3.0 tegen 0.2.4, beter / gelijk / slechter: {tel(rijen, 'v024')}")
    print("Bruikbaar:", {k: sum(maat.bruikbaar(r[k]) for _, r in rijen) for k in ("automatisch", "splitsen", "v024", "nieuw")})
    besluit, telling = maat.oordeel_lijst(lijst_)
    if mist:
        besluit = "GEEN OORDEEL (nog niet alle 20)"
    print(f"BESLUIT volgens de vaste grens van M27: {besluit} ({telling}). Surface Heat zit hier niet bij; daarvoor telt GRENS.md.")
    return {"DOORGAAN": 0, "STOPPEN": 1}.get(besluit, 2)


def rook(a):
    goed = True
    for blender in dict.fromkeys((a.blender, a.blender42)):
        if not os.path.exists(blender):
            print("Overgeslagen, bestaat niet:", blender)
            continue
        for naam in ROOK:
            vrij(a)
            pad = os.path.join(a.uit, f"rook-{naam}-{'4.2' if blender == a.blender42 else '5.3'}.log")
            with open(pad, "w", encoding="utf-8") as log:
                try:
                    rc = subprocess.run([blender, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(HIER, "rook_030.py"),
                                         "--", naam, HIER], stdout=log, stderr=subprocess.STDOUT, timeout=TIJD).returncode
                except subprocess.TimeoutExpired:
                    rc = "te lang"
            with open(pad, encoding="utf-8", errors="replace") as f:
                regels = [r.rstrip() for r in f if r.startswith("CB_")]
            print("\n".join(regels) or f"geen uitslag, zie {pad}")
            goed &= rc == 0 and any("ALLES GOED" in r for r in regels)
    print("ROOKTEST", "GOED" if goed else f"FOUT, zie {a.uit}/rook-*.log", flush=True)
    return goed


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--wolk")
    p.add_argument("--modellen", help="map waar de paden in figuren4.json onder vallen")
    p.add_argument("--rook", action="store_true")
    p.add_argument("--oordeel", action="store_true")
    p.add_argument("--wacht", action="store_true")
    p.add_argument("--alleen")
    p.add_argument("--tegelijk", type=int, default=1)
    p.add_argument("--blender", default=TOOLS + "blender-5.3.0-windows-x64/blender.exe")
    p.add_argument("--blender42", default=TOOLS + "blender-4.2.23-windows-x64/blender.exe")
    p.add_argument("--uit")
    a = p.parse_args()
    a.uit = os.path.abspath(a.uit or (os.path.join(HIER, "uit-98") if a.wolk else UITG + "bindmeting-030"))
    a.code = code_hash()
    os.makedirs(a.uit, exist_ok=True)
    lijst = []
    if a.wolk:
        bron = os.path.abspath(os.path.join(a.wolk, WOLK[0][0]))
        for map_, naam in WOLK:
            pad = os.path.abspath(os.path.join(a.wolk, map_, naam))
            for f in lees(pad) or sys.exit(f"{pad} niet gevonden"):
                lijst.append(dict(f, lijst=pad, bron_map=bron, oud=os.path.join(a.wolk, map_, "uitslag", f["id"] + ".json")))
    else:
        alle = {f["id"]: f for f in lees(os.path.join(M27, "figuren.json"))}
        lijst = [dict(alle[n], lijst=os.path.join(M27, "figuren.json"), bron_map=M27, oud=UITG + f"bindmeting-2312/{n}.json") for n in FIGUREN]
    if a.oordeel:
        return oordeel(lijst, a)
    if a.alleen:
        print(json.dumps(meet(next(f for f in lijst if f["id"] == a.alleen), a), indent=1, ensure_ascii=False))
        return 0
    if not a.wolk and not rook(a):
        return 3
    if a.rook:
        return 0
    with cf.ThreadPoolExecutor(max(1, a.tegelijk if os.name != "nt" else 1)) as ex:
        list(ex.map(lambda f: meet(f, a), lijst))
    return oordeel(lijst, a)


if __name__ == "__main__":
    sys.exit(main())
