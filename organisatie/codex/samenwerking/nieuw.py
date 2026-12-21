"""Lees werklijst, open overdrachten en logverschil uit één revisie."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BORD = "organisatie/codex/aan-claude.md"
LOG = "organisatie/codex/van-claude.md"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, encoding="utf-8")


def onderzoek(bord):
    """Alleen de actieve onderzoeksrij. Geen log of historische opdrachten."""
    actief, grens, _ = bord.replace("\r\n", "\n").partition("\n---\n")
    kop = "## Werk per eigenaar\n"
    if not grens or actief.count(kop) != 1:
        raise SystemExit("Controleer de tabel en archiefgrens op het dashboard.")
    tabel = actief.split(kop, 1)[1].split("\n## ", 1)[0]
    taken = {}
    for regel in tabel.splitlines():
        if not regel.startswith("|"):
            continue
        velden = [x.strip() for x in regel.strip().strip("|").split("|")]
        if velden[0] == "Werk" or set(velden[0]) == {"-"}:
            continue
        if len(velden) != 4 or not all(velden):
            raise SystemExit("Onvolledige taak op het dashboard.")
        sleutel = velden[0].split()[0].upper()
        if sleutel in taken:
            raise SystemExit("Dubbele taak op het dashboard: " + sleutel)
        taken[sleutel] = velden
    rijen = [v for k, v in taken.items() if k.startswith("ONDERZOEK-")]
    if not rijen and "onderzoek/synthese.md) expliciet afgesloten" in actief:
        return "Onderzoek afgesloten. Geen onderzoeksopdracht hervatten."
    if len(rijen) != 1 or rijen[0][1] != "Codex cloud":
        raise SystemExit("Controleer de onderzoekstaak en eigenaar.")
    return " | ".join(rijen[0])


ROLLENBORD = "organisatie/codex/team/rollen-2112/bord.md"


CODES = [f"{groep}{i}" for groep in "VN" for i in range(1, 6)]


def werklijst(bord):
    actief, grens, _ = bord.replace("\r\n", "\n").partition("\n---\n")
    kop = "### Tien rollen\n"
    if not grens or actief.count(kop) != 1:
        raise SystemExit("Controleer de actieve werklijst en archiefgrens.")
    tabel = actief.split(kop, 1)[1].strip().split("\n\n", 1)[0]
    taken = {}
    for regel in tabel.splitlines()[2:]:
        velden = [x.strip() for x in regel.strip("|").split("|")]
        if len(velden) != 2 or not all(velden):
            raise SystemExit("Onvolledige rol in de werklijst.")
        code = velden[0].split()[0]
        if code in taken:
            raise SystemExit("Dubbele rol " + code)
        taken[code] = " | ".join(velden)
    if set(taken) != set(CODES):
        raise SystemExit("Ontbrekende of onbekende rol. Controleer het dashboard.")
    return [taken[code] for code in CODES]


def overdracht(log, rollen):
    """Toon ook open punten van vóór het controlepunt. Geen automatische keuring."""
    ontvangst = re.search(
        r"TIEN-2112 ontvangen door hoofdchat\b|Hoofdchat \(interactief, HP,[^\n]+"
        r"geladen revisie [0-9a-f]{7,40}[^\n]*TIEN-2112 ontvangen[.]",
        log, re.I)
    if ontvangst:
        yield "TIEN-2112 ontvangst hoofdchat gemeld. Controleer de starts afzonderlijk."
    else:
        yield "TIEN-2112 ontvangst hoofdchat onbevestigd. Controleer verbinding en origineel."
    taken = {}
    codes = CODES
    for regel in rollen.splitlines():
        if not regel.startswith("TIEN-2112 |"):
            continue
        velden = [x.strip() for x in regel.split("|")]
        if len(velden) != 5 or velden[1] not in codes:
            yield "Ongeldige rolregel. Controleer het bord."
            continue
        _, code, fase, bewijs, actie = velden
        taken.setdefault(code, []).append((fase, bewijs, actie))
    losse_start = any(re.search(r"\b[VN][1-5]\b", regel) and
                      re.search(r"\b(gestart|start|bezig)\b", regel, re.I)
                      for regel in rollen.splitlines())
    if not taken and losse_start:
        yield "Vrije startmeldingen gevonden. Controleer eigenaar en bewijs op het bord. Geen nieuw startsignaal."
    if not taken and not losse_start:
        route = re.findall(r"\bR2112 (gereserveerd|bezorgd|vastgehouden|geblokkeerd)\b", log, re.I)
        if route:
            yield f"R2112 {route[-1]}. Geen herhaling. Controleer oorspronkelijke melding."
        else:
            yield "R2112 zonder bewijs. Alleen Claude halfuur controleert de voorwaarden onder HP-retour. Bij start of nieuwe blokkade geen bericht."
    ontbreekt = []
    for code in codes:
        regels = taken.get(code, [])
        if not regels:
            ontbreekt.append(code)
            continue
        if len(regels) != 1:
            yield f"{code} dubbele rolregel. Controleer overlap."
            continue
        fase, bewijs, actie = regels[0]
        if not bewijs or not actie or bewijs in ("-", "?") or actie in ("-", "?"):
            yield f"{code} onvolledig bewijs of vervolg."
        if fase == "live" and not re.search(r"https?://[^\s]+", bewijs):
            yield f"{code} openbare bestemming ontbreekt."
        advies = {
            "ontvangen": "controleer start", "gestart": "controleer voortgang",
            "geleverd": "controleer onafhankelijke keuring", "gekeurd": "controleer overdracht",
            "afgekeurd": "beslis herstel of stop", "geblokkeerd": "controleer blokkade",
            "gestopt": "toets stopreden", "live": "verifieer openbare bestemming",
        }
        yield f"{code} {advies.get(fase, 'onbekende fase')} | {actie}"
    if ontbreekt:
        yield "Geen rolregel, controleer origineel voor " + ", ".join(ontbreekt)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser()
    keuze = parser.add_mutually_exclusive_group()
    keuze.add_argument("--onderzoek", action="store_true", help="Controleer de onderzoeksstatus")
    keuze.add_argument("--werklijst", action="store_true", help="Toon ook de tien rolopdrachten")
    args = parser.parse_args()
    tip = git("rev-parse", "origin/main").strip()
    bord = git("show", f"{tip}:{BORD}")
    if args.werklijst:
        print("TEAM-DORTUS", tip, BORD)
        print("Lees vóór uitvoering de taakdetails en stops. Rolopdrachten zijn geen bewijs van start.")
        print(*werklijst(bord), sep="\n")
    if args.onderzoek:
        print(onderzoek(bord))
        print("Log overgeslagen. Controlepunt blijft staan.")
        return
    if "TIEN-2112" in bord.split("\n---\n", 1)[0]:
        for melding in overdracht(git("show", f"{tip}:{LOG}"), git("show", f"{tip}:{ROLLENBORD}")):
            print(melding)
    match = re.search(r"sinds \[dit controlepunt\]\([^)]*/blob/([0-9a-f]{40})/", bord)
    if not match:
        raise SystemExit("Controlepunt ontbreekt. Lees het log handmatig.")
    basis = match[1]
    git("merge-base", "--is-ancestor", basis, tip)
    print("GEZIEN", basis[:8], "tot", tip[:8])
    oud = git("show", f"{basis}:{LOG}")
    nieuw = git("show", f"{tip}:{LOG}")
    if not nieuw.startswith(oud):
        raise SystemExit("Log herschreven. Controleer het volledige verschil met git diff.")
    print(nieuw[len(oud):].strip() or "Geen nieuwe meldingen in dit interval.")
    print("Gewijzigde paden buiten het dashboard en log")
    paden = git("diff", "--name-only", basis, tip, "--", "organisatie/codex",
                "commercie", "meters", "organisatie/blindtest", "organisatie/bord.md")
    print("\n".join(p for p in paden.splitlines() if p not in (BORD, LOG)) or "Geen")


if __name__ == "__main__":
    main()
