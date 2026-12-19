"""Lokale tekstproef op de openbare Gumroad-beschrijving. Geen kooplinks openen."""
from html import unescape
import json
from pathlib import Path
import re
import runpy
import sys

from toets_proknoppen import lees

FREE = "https://duinhouwer8.gumroad.com/l/click-joints-free"
# Eén consistente belofte in de opening en rond beide Pro-links.
TEKSTEN = (
    ("Your own avatar as a figure on your desk, in one click: that is Click Joints Pro. "
     "It reads your VRoid, VRChat or Mixamo rig and gives the whole figure hinges and ball joints to 3D print.",
     "With one click, Click Joints Pro tries to place up to nine joints on a supported rig. "
     "Which joints fit depends on your model."),
    ("Pro: one button for all of them (all 9 joints on the VRoid sample avatar).",
     "Pro: one click to try multiple joints. Check which ones fit your model."),
)
VOORSTEL = ("Want moving elbows and knees? Click Joints Pro uses hinges with end stops and ball joints. "
            "Some joints may be skipped. Check the result before printing")


def variant(tekst):
    nieuw = tekst
    for bron, vervanging in TEKSTEN:
        if nieuw.count(bron) != 1:
            raise ValueError("Controleer de gewijzigde Pro-tekst")
        nieuw = nieuw.replace(bron, vervanging)
    return nieuw


def proef(team, pagina):
    splits = runpy.run_path(str(team / "pro-melding/terugvinden.py"))["splits"]
    verwacht = {"Neck"} | {kant + " " + plek for kant in ("Left", "Right")
                            for plek in ("elbow", "knee", "shoulder", "hip")}
    for pad in ("kits-eg-opnieuw/E-uitslag.json", "kits-eg-opnieuw/G-uitslag.json",
                "pro-schouder/uitslag/ridder-B.json"):
        data = json.loads((team / pad).read_text(encoding="utf-8-sig"))
        regels = data.get("regels", data["gewrichten"])
        geplaatst = [r.split(" · ")[0] for r in regels]
        gemist = [r.split(" (")[0] for r in splits(data["overgeslagen"])]
        if sorted(geplaatst + gemist) != sorted(verwacht):
            raise ValueError("Geen negen unieke posities in " + pad)
        print(pad, len(geplaatst), "geplaatst, overgeslagen", gemist)

    props = json.loads(unescape(re.search(r'data-page="([^"]+)"', pagina)[1]))["props"]
    tekst = props["product"]["description_html"]
    oud, = re.findall(r"Want a whole figure that moves\? [^<]+(?=: <a )", tekst)
    if "at every elbow and knee" not in oud or len(VOORSTEL) >= len(oud):
        raise ValueError("Vergelijk de gewijzigde winkeltekst opnieuw")
    nieuw = variant(tekst.replace(oud + ": ", VOORSTEL + ". ", 1))
    if "at every elbow and knee" in nieuw or nieuw.count(VOORSTEL) != 1:
        raise ValueError("Vervanging mislukt")
    links = re.findall(r'<a [^>]*href="([^"]+)"', tekst)
    if (sum(link.startswith(FREE.removesuffix("free") + "pro?") for link in links) != 2
            or re.findall(r'<a [^>]*href="([^"]+)"', nieuw) != links):
        raise ValueError("Controleer de kooplinks")
    if re.findall(r"<[^>]+>", tekst) != re.findall(r"<[^>]+>", nieuw):
        raise ValueError("Opmaak of media gewijzigd")
    if "Click Joints Pro, $19" not in nieuw or nieuw.index("up to nine joints") > nieuw.index("Want moving"):
        raise ValueError("Controleer prijslabel of volgorde")
    print("Beide links, prijslabel en HTML-tags behouden.", len(tekst) - len(nieuw), "tekens korter")
    return nieuw


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[4]
    proef(root / "organisatie/codex/team", lees(FREE).decode())
