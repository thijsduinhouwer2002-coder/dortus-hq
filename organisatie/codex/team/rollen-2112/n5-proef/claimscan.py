"""N5 claimscan (TIEN-2112): zoek in opgeslagen winkelpagina's naar zinnen die de claimlijst verbiedt.

Gebruik:  python -I claimscan.py <naam>=<bestand> [<naam>=<bestand> ...]
Bestanden: met curl opgeslagen HTML, of Gumroad .json (veld description_html), of BOOTH .json (veld description).
Leest alleen. Patronen volgen organisatie/codex/team/rollen-2112/claimlijst.md (A1 tot A6, B1 en B2, C1 tot C5).
Een treffer is een kandidaat: de mens kijkt of de zin in zijn context echt verboden is.
"""
import html
import json
import re
import sys
sys.stdout.reconfigure(encoding="utf-8")

# regel: (patroon, uitzondering of None). Uitzondering = zin is de toegestane vorm.
REGELS = {
    "A1": [(r"whole figure|every (elbow|knee)|elbow and knee.{0,40}(every|all)|all the main joints|全身の関節|in one click: that is", None)],
    "A2": [(r"tells? you (which|why)|list tells you|with the reason|and why\b|理由", None)],
    "A3": [(r"all (9|nine) joints|nine joints from one button|\b9 of 9\b|places? every joint|9か所すべて|9つすべて", r"results (vary|differ)|結果は")],
    "A4": [(r"±\s?(15|20)\s?°|(15|20)° each way", r"ball joint, 15° each way")],
    "A5": [(r"adds? the joints to your rigged figure", None)],
    "A6": [(r"place (that one|it|them|those|the \w+ joint)? ?by hand|which ones to place by hand|手で(入れ|置)", r"try that one by hand|手で入れてみることもできます")],
    "B1": [(r"does the same joints one click at a time", None)],
    "C1": [(r"STL parts you print yourself|自分でプリントするSTL", None)],
    "C2": [(r"does exactly that cut|limbs stay in place", None)],
    "C3": [(r"\bwe printed\b|\b(it|joint|that) clicks\b|clicks? (into|in) place|holds? (a|any|its|the) pose|\bsnaps?\b|not print tested|カチッ|パチッ|ポーズを保", None)],
    "C4": [(r"watertight fixes|fixes that", None)],
    "C5": [(r"in any pose|どんなポーズ", None)],
}


def tekst_uit(pad):
    ruw = open(pad, encoding="utf-8", errors="replace").read()
    if ruw.lstrip().startswith("{"):
        d = json.loads(ruw)
        ruw = (d.get("summary") or "") + "\n" + (d.get("description_html") or d.get("description") or "")
    ruw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", ruw)
    ruw = re.sub(r"(?i)<(br|/p|/li|/h\d|/div|/td|/tr)[^>]*>", "\n", ruw)
    ruw = html.unescape(re.sub(r"<[^>]+>", " ", ruw))
    return ruw


def zinnen(tekst):
    uit = []
    for regel in tekst.split("\n"):
        for z in re.split(r"(?<=[.!?。！？])\s+|(?<=[。！？])", regel):
            z = " ".join(z.split())
            if len(z) > 3:
                uit.append(z)
    return uit


def scan(naam, pad):
    tekst = tekst_uit(pad)
    gezien = {}
    for z in zinnen(tekst):
        for regel, paren in REGELS.items():
            for pat, mag in paren:
                if re.search(pat, z, re.I) and not (mag and re.search(mag, z, re.I)):
                    sleutel = (regel, z)
                    gezien[sleutel] = gezien.get(sleutel, 0) + 1
    for (regel, z), n in gezien.items():
        print(f"{naam}\t{regel}\t{n}x\t{z}")


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        naam, pad = arg.split("=", 1)
        scan(naam, pad)
