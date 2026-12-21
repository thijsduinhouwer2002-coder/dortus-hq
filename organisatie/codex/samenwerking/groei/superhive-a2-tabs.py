"""Toets lokale HTML-kopieën van Superhive Pro /faq en /docs. Schrijft niets."""
from pathlib import Path
import re
import sys

advies = "Some joints may be skipped, so check every joint before you print, even if you see no warning."
regels = {
    "faq": [
        ("A joint that does not fit is skipped, and the list tells you why.", advies),
    ],
    "docs": [
        ("The list shows each joint with its type and range. A joint that does not fit is skipped, and the list says why.",
         "Check the type and range of each listed joint. " + advies),
        ("Every joint in the list placed, or skipped with a reason you have read.",
         "Compare your model with the joints you expected. Check for missing joints even if you see no warning."),
    ],
}


def toets(tab, html):
    if "<title>Click Joints Pro:" not in html or f'href="/products/click-joints-pro/{tab}"' not in html:
        raise ValueError("Controleer de bestemming")
    resultaat = html
    for oud, nieuw in regels[tab]:
        if resultaat.count(oud) != 1 or nieuw in resultaat:
            raise ValueError(f"Herbeoordelen wegens gewijzigde tekst op {tab}")
        resultaat = resultaat.replace(oud, nieuw)
    if re.findall(r"<[^>]*>", html) != re.findall(r"<[^>]*>", resultaat):
        raise ValueError("HTML gewijzigd")
    for oud, nieuw in reversed(regels[tab]):
        resultaat = resultaat.replace(nieuw, oud)
    if resultaat != html:
        raise ValueError("Terugdraaien mislukt")


if __name__ == "__main__":
    for tab, pad in zip(("faq", "docs"), sys.argv[1:], strict=True):
        toets(tab, Path(pad).read_text(encoding="utf-8"))
        print(tab, len(regels[tab]), "vervangingen lokaal getest")
