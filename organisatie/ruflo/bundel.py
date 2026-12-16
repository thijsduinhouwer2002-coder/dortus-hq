"""Maak één tijdelijk Ruflo-importbestand. Laat de losse bronbestanden intact."""
import json
from pathlib import Path
import re
import sys


def lees(pad):
    data = pad.read_bytes()
    try:
        tekst = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        tekst = data.decode("cp1252")  # oudere Windows-lessen
    doc = json.loads(tekst)
    if not isinstance(doc, dict):
        raise ValueError("geen object")
    if "les" in doc and "entries" not in doc:
        return [{"key": "les-" + pad.stem, "namespace": "dortus", "value": doc["les"]}]
    if not isinstance(doc.get("entries"), list):
        raise ValueError("entries ontbreekt")
    return doc["entries"]


def bundel(mapje):
    lessen = []
    for pad in [mapje / "geheugen.json", *sorted((mapje / "lessen").glob("*.json"))]:
        try:
            records = lees(pad)
        except (OSError, ValueError) as fout:
            print(f"Ruflo slaat {pad.name} over ({fout}).", file=sys.stderr)
            continue
        for record in records:
            if (not isinstance(record, dict) or record.get("namespace") != "dortus"
                    or not isinstance(record.get("value"), str)
                    or not isinstance(record.get("key"), str) or not record["key"].strip()
                    or re.search(r"[;&|`$(){}\[\]<>!#\\\x00]|\.\.[/\\]", record["key"])):
                print(f"Ruflo slaat ongeldige les uit {pad.name} over.", file=sys.stderr)
                continue
            lessen.append(record)
    return {"schema": "ruflo-memory-export/v1.1", "namespace": "dortus",
            "count": len(lessen), "entries": lessen}


def zoek_lokaal(pakket, taak):
    """Toon de beste woordovereenkomsten als semantisch zoeken uitvalt."""
    def woorden(tekst):
        return set(re.findall(r"\w{3,}", tekst.casefold()))

    termen = woorden(taak) - {"het", "een", "voor", "met", "van", "dit", "the", "and"}
    records = json.loads(Path(pakket).read_text())["entries"]
    treffers = []
    for record in records:
        score = len(termen & woorden(record["value"]))
        if score:
            treffers.append((score, record["value"]))
    for _, tekst in sorted(treffers, key=lambda match: -match[0])[:5]:
        print("-", " ".join(tekst.split())[:500])
    if not treffers:
        print("Geen lokale woordovereenkomst gevonden.")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        zoek_lokaal(sys.argv[1], sys.argv[2])
    else:
        json.dump(bundel(Path(__file__).parent), sys.stdout)
