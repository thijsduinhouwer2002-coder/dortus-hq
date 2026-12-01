"""Kijkt update-1.1.md na tegen de tak: changelog, versie, woorden in de code, startspeling en de plek in de beschrijving.

Draaien vanuit de root van de repo: python3 producten/blender-splitser/winkel/controleer_update.py
Waarom (#248): de winkeltekst van 1.1 mag niets beloven wat niet in de zip zit.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PROD = ROOT / "producten/blender-splitser"
HIER = Path(__file__).resolve().parent


def main():
    tekst = (HIER / "update-1.1.md").read_text()
    blokken = re.findall(r"```\n(.*?)```", tekst, flags=re.S)
    fouten = []

    # 1. versie in het manifest
    man = (PROD / "split_joints/blender_manifest.toml").read_text()
    if not re.search(r'version = "1\.1\.\d+"', man):
        fouten.append("manifest is niet 1.1.x")

    # 2. releasenote = kop 1.1.0 van de changelog, regel voor regel, hooguit 5 regels
    log = (PROD / "CHANGELOG.md").read_text()
    m = re.search(r"## 1\.1\.0[^\n]*\n(.*?)\n## ", log, flags=re.S)
    if not m:
        fouten.append("geen kop 1.1.0 in CHANGELOG.md")
    else:
        uit_log = [r for r in m.group(1).splitlines() if r.strip()]
        note = [r for r in blokken[0].splitlines()[1:] if r.strip()]
        if uit_log != note:
            fouten.append("releasenote wijkt af van CHANGELOG.md 1.1.0")
        if len(uit_log) > 5:
            fouten.append(f"changelog 1.1.0 heeft {len(uit_log)} regels (hooguit 5)")

    # 2b. blok "What's new in 1.1.1" op de plakkaart (deel 4b) = kop 1.1.1 van de changelog (28 nov, #386)
    m11 = re.search(r"## 1\.1\.1(?!\d)[^\n]*\n(.*?)\n## ", log, flags=re.S)
    kaart = (HIER / "plak-laatste-meter.md").read_text()
    b11 = re.search(r"```\nWhat's new in 1\.1\.1\n(.*?)\n\n", kaart, flags=re.S)
    if m11 and b11:
        if [r for r in m11.group(1).splitlines() if r.strip()] != b11.group(1).splitlines():
            fouten.append("blok What's new in 1.1.1 op de plakkaart wijkt af van CHANGELOG.md 1.1.1")
    elif m11:
        fouten.append("kop 1.1.1 in de changelog, maar geen blok What's new in 1.1.1 op de plakkaart")

    # 2c. blok "What's new in 1.1.2" op de plakkaart (deel 5) = kop 1.1.2 van de changelog (29 nov, #426)
    m12 = re.search(r"## 1\.1\.2[^\n]*\n(.*?)\n## ", log, flags=re.S)
    b12 = re.search(r"```\nWhat's new in 1\.1\.2\n(.*?)\n\n", kaart, flags=re.S)
    if m12 and b12:
        if [r for r in m12.group(1).splitlines() if r.strip()] != b12.group(1).splitlines():
            fouten.append("blok What's new in 1.1.2 op de plakkaart wijkt af van CHANGELOG.md 1.1.2")
    elif m12:
        fouten.append("kop 1.1.2 in de changelog, maar geen blok What's new in 1.1.2 op de plakkaart")

    # 2d. deel 6 (29 nov, #422 #456 #496): één blok "What's new in 1.1.6" tot en met 1.1.1, elk stuk = de changelog
    b6 = re.search(r"```\n(What's new in 1\.1\.15\n.*?)```", kaart, flags=re.S)
    if not b6:
        fouten.append("geen blok What's new in 1.1.15 (deel 6) op de plakkaart")
    else:
        stukken = dict(re.findall(r"What's new in (1\.1\.\d+)\n(.*?)(?:\n\n|\Z)", b6.group(1), flags=re.S))
        for v in ["1.1.15", "1.1.14", "1.1.13", "1.1.12", "1.1.11", "1.1.10", "1.1.9", "1.1.8", "1.1.7", "1.1.6", "1.1.5", "1.1.4", "1.1.3", "1.1.2", "1.1.1"]:
            mv = re.search(r"## " + re.escape(v) + r"(?!\d)[^\n]*\n(.*?)\n## ", log, flags=re.S)
            uit_log = [r for r in mv.group(1).splitlines() if r.strip()] if mv else None
            if uit_log != stukken.get(v, "").strip().splitlines():
                fouten.append(f"deel 6: blok What's new in {v} wijkt af van CHANGELOG.md {v}")

    # 3. elke knopnaam en melding die de tekst noemt, staat in de code
    code = "\n".join(p.read_text() for p in (PROD / "split_joints").glob("*.py"))
    for woord in ["Draw cut", "Flip side", "comes off", "Add free cut", "Cut piece", "Split to fit",
                  "Clearance changed: press", "Convert to mm", "Export parts",
                  "split a watertight copy", "Make watertight"]:
        if woord in tekst or woord in log:
            if woord not in code:
                fouten.append(f"niet in de code: {woord}")

    # 4. startspeling per materiaal gelijk aan passing.py
    sp = re.search(r"STARTSPELING = \{(.*?)\}", (PROD / "split_joints/passing.py").read_text()).group(1)
    waarden = {k: float(v) for k, v in re.findall(r'"(\w+)": ([0-9.]+)', sp)}
    verwacht = {"RESIN": 0.10, "PLA": 0.20, "PETG": 0.25, "ABS": 0.25, "TPU": 0.30}
    for k, v in verwacht.items():
        if abs(waarden.get(k, -1) - v) > 1e-9:
            fouten.append(f"startspeling {k} is {waarden.get(k)} in de code, tekst zegt {v}")

    # 5. de twee regels die vervangen worden, staan zo in de beschrijving van lancering.md
    lan = (HIER / "lancering.md").read_text()
    for kop in ["- **Free cut:**", "- **Fit test:**"]:
        if lan.count(kop) != 1:
            fouten.append(f"regel {kop} staat niet precies één keer in lancering.md")

    # 6. uitgave-workflow niet meer vast op 1.0.0
    wf = (ROOT / ".github/workflows/click-cuts-uitgave.yml").read_text()
    if 'VERSIE: "1.0.0"' in wf:
        fouten.append("click-cuts-uitgave.yml staat nog vast op 1.0.0")

    # 7. geen beweringen die niet mogen
    for zin in ["print tested", "not print tested", "AI", "clicks together"]:
        if re.search(rf"\b{re.escape(zin)}\b", "\n".join(blokken)):
            fouten.append(f"verboden in een plakblok: {zin}")

    print(f"{len(blokken)} plakblokken nagekeken.")
    for f in fouten:
        print("FOUT:", f)
    print("OK" if not fouten else f"{len(fouten)} fouten")
    return 1 if fouten else 0


if __name__ == "__main__":
    sys.exit(main())
