"""N5 proef (TIEN-2112): vergelijk pakketinhoud met winkeltekst, zonder extern model.

Draaien vanuit de repo-wortel:  python -I organisatie/codex/team/rollen-2112/n5-proef/pakket_tegen_tekst.py

Stap 1  Pakket: lees uit de bron welke knoppen (bl_label) in de gratis en in de Pro-build zitten.
        Gratis = click_joints/ zonder betaald/ (zoals e2e/maak_zip.sh), Pro = alles.
Stap 2  Losse bestanden die bij een functie horen (de gratis strip-STL): vers of verouderd?
        Verouderd als de laatste commit van het bestand ouder is dan de laatste wijziging van
        de standaardwaarde waar het van afhangt (opening in eigenschappen.py).
Stap 3  Tekst: woordenlijst per functie, Engels en Japans, plus het anker van de link.
        Per zin de context: noemt de zin Pro, of staat hij in een Pro-vermelding, dan geldt het Pro-pakket.
Stap 4  Alarm als een zin een functie aanbeveelt die in die context niet in het pakket zit,
        of die alleen bestaat als verouderd los bestand.
Leest alleen. Schrijft niets, downloadt niets.
"""
import re
import subprocess
import sys
from pathlib import Path

WORTEL = Path(__file__).resolve().parents[5]
BRON = WORTEL / "producten/blender-gewrichten/click_joints"
PATCH_JA = WORTEL / "organisatie/codex/samenwerking/groei/k3-ja.patch"


def git_datum(*args):
    uit = subprocess.run(["git", "-C", str(WORTEL), "log", "-1", "--format=%ct", *args],
                         capture_output=True, text=True, encoding="utf-8").stdout.strip()
    return int(uit) if uit else None


# ---------- stap 1: pakketinhoud ----------
def knoppen(map_, zonder_betaald):
    labels = set()
    for f in map_.rglob("*.py"):
        if zonder_betaald and "betaald" in f.relative_to(map_).parts:
            continue
        for m in re.finditer(r'bl_label\s*=\s*"([^"]+)"', f.read_text(encoding="utf-8")):
            labels.add(m.group(1))
    return labels


PAKKET = {"gratis": knoppen(BRON, True), "pro": knoppen(BRON, False)}

# ---------- stap 2: losse bestanden ----------
STRIP = "commercie/blender-click-joints/testprint/fit-test-strip.stl"
strip_datum = git_datum("--", STRIP)
opening_datum = git_datum("-S", "default=0.98", "--", "producten/blender-gewrichten/click_joints/eigenschappen.py")
LOS = {"fit_test_strip": {"bestand": STRIP, "vers": bool(strip_datum and opening_datum and strip_datum >= opening_datum)}}

# ---------- stap 3: functies en hun woorden ----------
FUNCTIES = {
    # functie: (knop in het pakket, los bestand voor gratis, woorden EN+JA, linkanker)
    "fit_test_strip": {
        "knop": "Fit test strip",
        "los": "fit_test_strip",
        "woorden": [r"fit[ -]?test strip", r"フィットテスト", r"テスト\s*ストリップ"],
        "anker": r"#fit-test\b",
    },
}
PRO_WOORD = re.compile(r"\bPro\b|プロ版")


def zinnen(tekst):
    tekst = re.sub(r"<[^>]+>", " ", tekst) if "<" in tekst and "href" not in tekst else tekst
    return [z for z in re.split(r"(?<=[.!?。！？])\s*|\n", tekst) if z.strip()]


def toets(tekst, product):
    """Geeft lijst van (functie, reden, zin) voor elk alarm."""
    alarmen = []
    for zin in zinnen(tekst):
        for naam, f in FUNCTIES.items():
            woord = any(re.search(w, zin, re.I) for w in f["woorden"])
            anker = re.search(f["anker"], zin)
            if not (woord or anker):
                continue
            ctx = "pro" if (product == "pro" or PRO_WOORD.search(zin)) else "gratis"
            if f["knop"] in PAKKET[ctx]:
                continue  # zit als knop in dit pakket: belofte klopt
            los = LOS.get(f["los"])
            if los and los["vers"]:
                continue
            reden = (f"'{f['knop']}' zit niet in het {ctx}-pakket"
                     + (f"; los bestand {los['bestand']} is ouder dan de laatste wijziging van de opening" if los else ""))
            alarmen.append((naam, reden, zin.strip()[:120]))
    return alarmen


# ---------- proefpaar K3 (letterlijk uit verkoop-2112/strip-winkel-k3.md) ----------
K3 = [
    ("itch gratis EN", "gratis",
     'Print the Fit test strip first, every printer is different: <a href="https://dortus.com/click-joints/#fit-test" rel="nofollow noopener" referrerpolicy="origin">https://dortus.com/click-joints/#fit-test</a>',
     "Before printing the whole figure, print one joint from your model and check how it fits."),
    ("Gumroad gratis EN", "gratis",
     'Print the Fit test strip first, every printer is different: <a href="https://dortus.com/click-joints/#fit-test" target="_blank" rel="noopener noreferrer nofollow">https://dortus.com/click-joints/#fit-test</a>',
     "Before printing the whole figure, print one joint from your model and check how it fits."),
    ("BOOTH gratis JA", "gratis",
     "プリンターごとに差があるので、まず Fit test strip をプリントしてください：https://dortus.com/click-joints/#fit-test",
     "フィギュア全体を印刷する前に、ご自身のモデルの関節を一つだけ印刷して、はめ合いを確認してください。"),
    ("BOOTH gratis JA variant", "gratis",
     None,
     "フィギュア全体をプリントする前に、ご自身のモデルの関節を1か所だけプリントして、はめ合いを確認してください。"),
]

# Controles die moeten blijven staan (ook uit strip-winkel-k3.md en de JA-keuring)
BLIJF = [
    ("itch gratis, fit ring", "gratis", "Fit ring on the cut: green good, yellow tight, red too thin"),
    ("itch gratis, auto size", "gratis", "Auto size: the largest ball with a good fit, Clearance in mm (0.1 to 0.3 mm is typical)"),
    ("itch Pro, knop Fit test", "pro", "Print the Fit test strip first, every printer is different."),
    ("/ja/avatar/ Pro-functie", "gratis", "Fit test strip は Pro だけの機能です。"),
]


def patch_regels(pad):
    oud, nieuw = [], []
    for r in pad.read_text(encoding="utf-8").splitlines():
        if r.startswith("-") and not r.startswith("---"):
            oud.append(r[1:])
        elif r.startswith("+") and not r.startswith("+++"):
            nieuw.append(r[1:])
    return oud, nieuw


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Pakket gratis: {len(PAKKET['gratis'])} knoppen, 'Fit test strip' erin: {'Fit test strip' in PAKKET['gratis']}")
    print(f"Pakket Pro:    {len(PAKKET['pro'])} knoppen, 'Fit test strip' erin: {'Fit test strip' in PAKKET['pro']}")
    print(f"Los bestand {STRIP}: vers={LOS['fit_test_strip']['vers']} (bestand {strip_datum}, opening 0.98 {opening_datum})")
    treffers = oud_n = vals = nieuw_n = 0
    print("\n== K3-proefpaar ==")
    for naam, prod, oud, nieuw in K3:
        if oud is not None:
            oud_n += 1
            a = toets(oud, prod)
            treffers += bool(a)
            print(f"OUD  {naam}: {'TREFFER' if a else 'gemist'}" + (f"  ({a[0][1]})" if a else ""))
        nieuw_n += 1
        a = toets(nieuw, prod)
        vals += bool(a)
        print(f"NIEUW {naam}: {'VALS ALARM ' + str(a) if a else 'stil'}")
    print("\n== JA-gidsen (k3-ja.patch, 7 oud en 7 nieuw) ==")
    oud_p, nieuw_p = patch_regels(PATCH_JA)
    t_p = sum(bool(toets(r, "gratis")) for r in oud_p)
    v_p = sum(bool(toets(r, "gratis")) for r in nieuw_p)
    print(f"oud: {t_p}/{len(oud_p)} treffers; nieuw: {v_p}/{len(nieuw_p)} vals alarm")
    print("\n== Moeten blijven staan ==")
    v_b = 0
    for naam, prod, tekst in BLIJF:
        a = toets(tekst, prod)
        v_b += bool(a)
        print(f"{naam}: {'VALS ALARM ' + str(a) if a else 'stil'}")
    print("\n== Tegenproef: strip-STL als vers gemarkeerd (alarm moet uit het pakket komen, niet uit het woord) ==")
    LOS["fit_test_strip"]["vers"] = True
    stil = sum(not toets(o, p) for _, p, o, _ in K3 if o is not None)
    print(f"oude K3-zinnen stil bij verse strip: {stil}/{oud_n}")
    LOS["fit_test_strip"]["vers"] = False
    print("\n== Blinde vlek (zelf verzonnen omschrijving, telt niet mee) ==")
    for zin in ["Print our test piece from the website first.", "まず公式サイトのテストパーツをプリントしてください。"]:
        print(f"{zin}: {'TREFFER' if toets(zin, 'gratis') else 'gemist'}")
    print(f"\nUITSLAG K3: treffers oud {treffers}/{oud_n}, vals alarm nieuw {vals}/{nieuw_n}")
    print(f"UITSLAG ruim: treffers oud {treffers + t_p}/{oud_n + len(oud_p)}, "
          f"vals alarm {vals + v_p + v_b}/{nieuw_n + len(nieuw_p) + len(BLIJF)}")
    return 0 if (treffers == oud_n and vals == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
