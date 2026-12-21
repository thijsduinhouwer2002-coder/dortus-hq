"""PRO-MELDING-1812-C: een record buiten de zichtbare exportselectie laat een ontbrekend gewricht nooit stil verdwijnen.

python3 proef_c.py [map met de twee CI-logs]
Zonder map haalt de proef de logs uit commit dc9d159cc4 (tak actions-logs) via git show, in een tijdelijke map.
Uitvoer: uitslag-c.txt naast dit bestand. Geen Blender, geen productwijziging.

Bron van de situaties: samenwerking/groei/toets_nek_zichtbaar.py (Codex): 18 echte Neck-meldingen x 6 fictieve situaties
x 2 volgordes. Verwachting hier is wat terugvinden.py zelf moet zeggen: GEPLAATST alleen als het record in de export zit.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HIER = Path(__file__).resolve().parent
ROOT = HIER.parents[3]
GROEI = ROOT / "organisatie/codex/samenwerking/groei"
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(GROEI))
import terugvinden as t  # noqa: E402
from toets_reis_nek import RUNS, toets  # noqa: E402

UTF8 = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
regels, fouten = [], []


def meld(ok, tekst):
    regels.append(f"{'GOED' if ok else 'FOUT'}  {tekst}")
    if not ok:
        fouten.append(tekst)


def logs(map_):
    if map_:
        return Path(map_), None
    tmp = tempfile.TemporaryDirectory()
    for f in RUNS:
        inhoud = subprocess.run(["git", "-C", str(ROOT), "show", f"dc9d159cc4:organisatie/actions-logs/{f}"],
                                capture_output=True, check=True).stdout
        (Path(tmp.name) / f).write_bytes(inhoud)
    return Path(tmp.name), tmp


# 0. De spiegel klopt nog met exporteer.py regel 32 (alleen lezen).
r32 = (ROOT / "producten/blender-gewrichten/click_joints/exporteer.py").read_text(encoding="utf-8").splitlines()[31]
meld('o.get("cj_deel") and o.visible_get()' in r32 and "context.view_layer.objects" in r32,
     f"exporteer.py r32 is nog de regel die export_selectie spiegelt: {r32.strip()}")

RECORD = json.dumps([{"naam": "Neck", "preset": "NECK", "punt": [0, 0, 1]}])
# naam: (dragers, verwachte plaatsing, verwachte plaatsing_records)
SITUATIES = {
    "zonder": (lambda x: [], t.OPEN, t.OPEN),
    "andere figuur": (lambda x: [dict(x, cj_figuur="E")], t.OPEN, t.OPEN),
    "verborgen": (lambda x: [dict(x, visible=False)], t.ONZEKER, t.GEPLAATST),
    "geen deel": (lambda x: [dict(x, cj_deel=False)], t.ONZEKER, t.GEPLAATST),
    "zichtbaar": (lambda x: [x], t.GEPLAATST, t.GEPLAATST),
    "beide": (lambda x: [x, dict(x, name="oud", visible=False)], t.GEPLAATST, t.GEPLAATST),
}


def situaties(melding, reden):
    basis = [dict(name=str(i), type="MESH", cj_figuur="D", cj_deel=True, visible=True,
                  cj_rig_overgeslagen=melding) for i in range(9)]
    extra = dict(basis[0], name="kopie", cj_gewrichten=RECORD)
    for naam, (maak, verwacht, ruw) in SITUATIES.items():
        dragers = maak(extra)
        for volgorde, delen in (("basis eerst", basis + dragers), ("dragers eerst", dragers + basis)):
            u = t.terugvinden(delen, "D")
            nek = u["gewrichten"][0] if len(u["gewrichten"]) == 1 else {}
            ok = (u["status"] == t.MELDINGEN and nek.get("naam") == "Neck" and nek.get("redenen") == [reden]
                  and nek.get("plaatsing") == verwacht and nek.get("plaatsing_records") == ruw
                  and u["nog_open"] == (["Neck"] if verwacht == t.OPEN else [])
                  and u["niet_in_export"] == (["Neck"] if verwacht == t.ONZEKER else []))
            if verwacht == t.ONZEKER:
                # Niet stil: waarschuwing noemt het gewricht, de drager buiten de export en de oorspronkelijke reden.
                ok = ok and any(w.startswith("Neck: record alleen buiten de export (") and "kopie" in w and reden in w
                                for w in u["waarschuwingen"])
                ok = ok and "[alle records GEPLAATST, export OPEN]" in t.tekst(u) and reden in t.tekst(u)
            yield naam, volgorde, ok, nek.get("plaatsing"), nek.get("plaatsing_records")


map_, tmp = logs(sys.argv[1] if len(sys.argv) > 1 else None)
per_situatie = {(n, v): [0, 0] for n in SITUATIES for v in ("basis eerst", "dragers eerst")}
aantal_meldingen = 0
for bestand, versies in RUNS.items():
    tekst = (map_ / bestand).read_text(encoding="utf-8")
    runs = list(toets(tekst, versies))
    meldingen = re.findall(r"^\[cj-reis\] Figure from rig .*overgeslagen (Neck \(.*\)), \d+ s$", tekst, re.M)
    meld(len(meldingen) == len(runs) and len(runs) > 0, f"{bestand}: {len(meldingen)} meldingen, {len(runs)} runs")
    for melding in meldingen:
        aantal_meldingen += 1
        reden = t.item(melding)[1]
        for naam, volgorde, ok, pl, ruw in situaties(melding, reden):
            per_situatie[(naam, volgorde)][0 if ok else 1] += 1
            if not ok:
                fouten.append(f"{bestand} {naam} {volgorde}: plaatsing {pl}, records {ruw}")
for (naam, volgorde), (goed, fout) in per_situatie.items():
    verwacht = SITUATIES[naam][1]
    regels.append(f"{'GOED' if not fout else 'FOUT'}  {naam:<14} {volgorde:<14} verwacht {verwacht:<9} {goed}/{goed + fout}")
meld(aantal_meldingen == 18, f"echte Neck-meldingen uit de logs: {aantal_meldingen} (verwacht 18)")
if tmp:
    tmp.cleanup()

# Rand: object zonder veld visible telt niet als zichtbaar (niet bewezen dat het meegaat).
melding = "Neck (only a tiny ball fits here)"
basis = [dict(name="a", type="MESH", cj_figuur="D", cj_deel=True, visible=True, cj_rig_overgeslagen=melding)]
zonder_vlag = {"name": "z", "type": "MESH", "cj_figuur": "D", "cj_deel": True, "cj_gewrichten": RECORD}
u = t.terugvinden(basis + [zonder_vlag], "D")
meld(u["gewrichten"][0]["plaatsing"] == t.ONZEKER and u["niet_in_export"] == ["Neck"],
     "rand: drager zonder veld visible geeft ONZEKER, niet GEPLAATST")

# Regressie, ongewijzigde verwachtingen.
regressie = []
with tempfile.TemporaryDirectory() as d:
    p = subprocess.run([sys.executable, str(HIER / "proef.py"), str(Path(d) / "u.txt")], capture_output=True, text=True,
                       encoding="utf-8", env=UTF8)
    totaal = (Path(d) / "u.txt").read_text(encoding="utf-8").strip().splitlines()[-1] if (Path(d) / "u.txt").exists() else ""
    regressie.append(("proef.py", p.returncode, totaal, totaal == "TOTAAL: 10/10 goed"))
    vooraf = (HIER / "uitslag-b.txt").read_bytes()
    p = subprocess.run([sys.executable, str(HIER / "proef_b.py")], capture_output=True, text=True, encoding="utf-8", env=UTF8)
    totaal = [r for r in (HIER / "uitslag-b.txt").read_text(encoding="utf-8").splitlines() if r.startswith("TOTAAL")][-1:]
    regressie.append(("proef_b.py", p.returncode, " ".join(totaal), totaal == ["TOTAAL: 21/21 goed"]))
    regressie.append(("uitslag-b.txt na proef_b.py byte-gelijk aan ervoor", 0, "", (HIER / "uitslag-b.txt").read_bytes() == vooraf))
p = subprocess.run([sys.executable, str(GROEI / "toets_schouderdelen.py"), str(ROOT)], capture_output=True, text=True,
                   encoding="utf-8", env=UTF8)
regressie.append(("samenwerking/groei/toets_schouderdelen.py", p.returncode, (p.stdout + p.stderr).strip()[-120:], True))
for naam, code, totaal, ok in regressie:
    meld(code == 0 and ok, f"REGRESSIE {naam}: exit {code} {totaal}".rstrip())

goed = sum(r.startswith("GOED") for r in regels)
regels.append(f"TOTAAL: {goed}/{len(regels)} goed, {aantal_meldingen} meldingen x 6 situaties x 2 volgordes = "
              f"{sum(g for g, _ in per_situatie.values())}/{aantal_meldingen * 12} controles goed")
regels += [f"  FOUT: {f}" for f in fouten]
(HIER / "uitslag-c.txt").write_text("\n".join(regels) + "\n", encoding="utf-8")
print("\n".join(regels))
sys.exit(1 if fouten else 0)
