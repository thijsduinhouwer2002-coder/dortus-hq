"""D102: kijkt per veld of de oude tekst nog live staat of de nieuwe. Leest alleen, een verzoek per pagina.
Gebruik, vanuit deze map:  python -X utf8 controle.py        (alle pagina's)
                           python -X utf8 controle.py 01 03  (alleen deze)
Superhive (06, 07, 08) doe je met de hand in Chrome."""
import html
import json
import re
import subprocess
import sys
import time

V = json.load(open("velden.json", encoding="utf8"))
WANNEER = {"nu1": "nu, eerst", "nu2": "nu, daarna", "nu3": "voor 27 dec", "27": "27 dec 07:00", "29": "29 dec", "B": "variant B (vraag 2)"}


def haal(url):
    r = subprocess.run(["curl", "-sSL", "--max-time", "60", url], capture_output=True, timeout=90)
    return r.stdout.decode("utf8", "replace")


def plat(s):
    s = re.sub(r"<(script|style)\b.*?</\1>", "", s, flags=re.S)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\s+", "", s)


def pagina(url):
    ruw = haal(url)
    if "gumroad.com" in url:
        m = re.search(r'data-page="([^"]*)"', ruw)
        if not m:
            return None
        p = json.loads(html.unescape(m[1]))["props"]["product"]
        return plat(p["name"] + " " + (p.get("summary") or "") + " " + p["description_html"])
    if "booth.pm" in url:  # de pagina herhaalt alles in het cadeauvenster
        ruw = ruw.split("「ギフトとして贈る」とは")[0]
    return plat(ruw) if len(ruw) > 5000 else None


def main():
    kies = sys.argv[1:] or [k for k in V if k not in ("06", "07")]
    for k in kies:
        if k not in V or k in ("06", "07"):
            print(f"{k}: met de hand in Chrome")
            continue
        t = pagina(V[k]["url"])
        print(f"\n{k} {V[k]['titel']}")
        if t is None:
            print("  NIET GELEZEN: pagina gaf geen tekst, probeer later")
            continue
        for v in V[k]["velden"]:
            if v["niet_openbaar"]:
                uit = "met de hand kijken"
            else:
                oud = sum(plat(o) in t for o in v["oud"])
                nw = plat(v["nieuw"]) if v["nieuw"] else None
                if nw and oud and any(nw in plat(o) for o in v["oud"]):
                    nw = "\0"  # de nieuwe tekst is een stuk van de oude, dus de oude staat er nog
                nieuw = nw in t if nw else None
                # een nieuwe tekst kan met de oude beginnen; dan telt de nieuwe
                if nieuw and (not oud or any(plat(o) in nw for o in v["oud"])):
                    uit = "GOED, nieuw staat er"
                elif nieuw is None and not oud:
                    uit = "GOED, oud is weg"
                elif nieuw and oud:
                    uit = "HALF: oud en nieuw staan er allebei"
                elif oud:
                    uit = "nog oud"
                elif not v["oud"]:
                    uit = "nieuw veld, staat er nog niet"
                else:
                    uit = "KIJKEN: oud en nieuw allebei niet gevonden"
            print(f"  {v['nr']:6} {WANNEER[v['wanneer']]:20} {uit}")
        for naam, z in (("zin over een koper", "buyer'sMixamo|購入者の方のMixamo"), ("Look between the legs", "Lookbetweenthelegs"),
                        ("kerstkorting (mag tot 27 dec 07:00)", r"30%off|December26"), ("gratis proefdemo (weg bij variant B)", "Prodemo|無料デモ")):
            n = len(re.findall(z, t))
            if n:
                print(f"  LET OP: {naam}: {n} keer")
        time.sleep(1.5)


main()
