"""Meting per nieuwe bron (conversie, opdracht hoofdchat 10 dec 2026).

Per utm_source die op 10 dec live ging: bezoek op dortus.com en kliks naar Gumroad (Amami), en
verkopen (Gumroad /v2/sales, via organisatie/meten/verkopen.csv die scorebord.py in dezelfde stap
schrijft). Plus Superhive-verkopen uit organisatie/meten/verkopen-superhive.csv (met de hand).
Schrijft meters/bronnen.md en meters/bronnen.csv (datum, bron, maat, waarde, label).

Draait in de workflow Scorebord, direct na scorebord.py (zelfde stap, zelfde leessleutels).
Lokaal: python3 meters/bronnen.py --droog (schrijft niets; zonder AMAMI_API_KEY staat bezoek op onbekend).
Nooit gegevens van kopers: alleen datum, product, bedrag en utm_source.
"""
import csv
import datetime as dt
import os
import re
import sys
import urllib.request
from zoneinfo import ZoneInfo

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)
sys.path.insert(0, os.path.join(REPO, "organisatie", "controle"))
import scorebord_amami as amami  # noqa: E402

START = dt.date(2026, 12, 10)  # alle bronnen hieronder gingen op 10 dec live; nulmeting die avond
try:
    TZ = ZoneInfo("Europe/Amsterdam")
except Exception:  # noqa: BLE001  (Windows zonder tzdata; december = UTC+1)
    TZ = dt.timezone(dt.timedelta(hours=1))

# bron: (waar de link staat, waar hij heen gaat, plek van het koop-gumroad-pro-event op dortus.com of None,
#        komt de bezoeker eerst op dortus.com (dan telt Amami het bezoek)?)
BRONNEN = {
    "gumroad-free-gif": ("Gumroad gratis Click Joints, onder de GIF", "Gumroad Pro", None, False),
    "itch-free-gif": ("itch gratis Click Joints, onder de GIF", "Gumroad Pro", None, False),
    "docs-gif": ("dortus.com/click-joints/docs, onder de film", "Gumroad Pro", "docs-gif", False),
    "dortus-already-free": ("dortus.com/click-joints, regel voor wie de gratis al heeft", "Gumroad Pro", "already-free", False),
    "dortus-free-kit-top": ("dortus.com/avatar/free-kit, Pro-stap", "Gumroad Pro", "onder-download", False),
    "social-gif": ("TikTok en YouTube Shorts, staande film", "dortus.com/yt en /tt, dan Gumroad Pro", None, True),
    "outreach-mail": ("reply-first mails", "Gumroad Pro", None, False),
    "reddit-blender-film": ("r/blender, film gratis tegen Pro", "dortus.com/click-joints, dan Gumroad Pro", None, True),
    "pro-demo": ("antwoord op een Pro demo-mail (sinds 11 dec)", "Gumroad Pro", None, False),
    "itch-devlog": ("itch-devlogs van de gratis Click Joints (10 dec FREE2PRO, 11 dec Pro demo)", "Gumroad Pro", None, False),
    "gumroad-download": ("Gumroad gratis: bon en Content-pagina na de download (sinds 11 dec)", "Gumroad Pro", None, False),
    "itch-download": ("itch gratis: download- of bedanktekst, als die plek er is (sinds 11 dec)", "Gumroad Pro", None, False),
}
CSV = os.path.join(HIER, "bronnen.csv")
MD = os.path.join(HIER, "bronnen.md")
VERKOPEN = os.path.join(REPO, "organisatie", "meten", "verkopen.csv")
SUPERHIVE = os.path.join(REPO, "organisatie", "meten", "verkopen-superhive.csv")
UA = "Mozilla/5.0 (Dortus meters; 1 keer per dag)"


def site_id():
    req = urllib.request.Request("https://dortus.com/", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            html = r.read().decode("utf-8", "replace")
    except Exception:  # noqa: BLE001
        return None
    m = re.search(r'data-website-id="([0-9a-f-]{36})"', html)
    return m.group(1) if m else None


def amami_dagen(rijen, noten):
    """Per dag sinds START (Amami bewaart 7 dagen): bezoek per utm_source en kliks per plek."""
    sleutel = os.environ.get("AMAMI_API_KEY", "").strip()
    nu = dt.datetime.now(TZ)
    if not sleutel:
        noten.append("Bezoek en kliks: onbekend, geen AMAMI_API_KEY (alleen in de workflow Scorebord).")
        return
    site = site_id()
    if not site:
        noten.append("Bezoek en kliks: onbekend, website-id niet gevonden op dortus.com.")
        return
    dag = max(START, nu.date() - dt.timedelta(days=amami.AMAMI_DAGEN))
    while dag <= nu.date():
        begin = dt.datetime.combine(dag, dt.time(0), TZ)
        eind = min(begin + dt.timedelta(days=1), nu)
        bereik = {"startAt": int(begin.timestamp() * 1000), "endAt": int(eind.timestamp() * 1000) - 1}
        d = dag.isoformat()
        r = amami.amami_get(f"/websites/{site}/metrics", dict(bereik, type="query", limit=200), sleutel)
        q = r.get("data", []) if isinstance(r, dict) else r
        if isinstance(q, list):
            tel = {}
            for x in q:
                if isinstance(x, dict):
                    b = amami.utm_uit_query(x.get("x") or "")
                    tel[b] = tel.get(b, 0) + int(amami.getal_uit(x.get("y")) or 0)
            for b, (_, _, _, op_dortus) in BRONNEN.items():
                if op_dortus:
                    rijen[(d, b, "bezoek dortus.com")] = (tel.get(b, 0), "GEZIEN, Amami (bezoeken met deze utm_source)")
        else:
            noten.append(f"Bezoek {d}: Amami niet leesbaar.")
        r = amami.amami_get(f"/websites/{site}/event-data/values",
                            dict(bereik, eventName="koop-gumroad-pro", event="koop-gumroad-pro", propertyName="plek"), sleutel)
        e = r.get("data", []) if isinstance(r, dict) else r
        if isinstance(e, list):
            plek = {}
            for x in e:
                if isinstance(x, dict):
                    p = str(x.get("value") or x.get("x") or "")
                    plek[p] = plek.get(p, 0) + int(amami.getal_uit(x.get("total", x.get("y"))) or 0)
            for b, (_, _, p, _) in BRONNEN.items():
                if p:
                    rijen[(d, b, "kliks naar Gumroad")] = (plek.get(p, 0), f"GEZIEN, Amami event koop-gumroad-pro, plek {p}")
        else:
            noten.append(f"Kliks {d}: Amami niet leesbaar.")
        dag += dt.timedelta(days=1)


def gumroad_dagen(rijen, noten):
    """Verkopen per utm_source per dag uit verkopen.csv (scorebord.py, Gumroad /v2/sales)."""
    if not os.path.exists(VERKOPEN):
        noten.append("Verkopen Gumroad: onbekend, organisatie/meten/verkopen.csv ontbreekt.")
        return
    with open(VERKOPEN, encoding="utf-8", newline="") as f:
        alle = list(csv.DictReader(f))
    vandaag = dt.datetime.now(TZ).date()
    dag = START
    while dag <= vandaag:
        d = dag.isoformat()
        for b in BRONNEN:
            n, som = 0, 0.0
            for r in alle:
                if r.get("datum") == d and (r.get("utm_source") or "").strip().lower() == b and r.get("terug") != "ja":
                    try:
                        bedrag = float(r.get("bedrag") or 0)
                    except ValueError:
                        bedrag = 0.0
                    if bedrag > 0:
                        n, som = n + 1, som + bedrag
            rijen[(d, b, "verkopen Gumroad")] = (n, "GEZIEN, Gumroad /v2/sales (verkopen.csv), betaald, niet terugbetaald")
            rijen[(d, b, "omzet Gumroad USD")] = (round(som, 2), "GEZIEN, idem, bruto")
        dag += dt.timedelta(days=1)


def superhive_dagen(rijen, noten):
    if not os.path.exists(SUPERHIVE):
        noten.append("Superhive: onbekend, verkopen-superhive.csv ontbreekt.")
        return
    with open(SUPERHIVE, encoding="utf-8", newline="") as f:
        alle = list(csv.DictReader(f))
    vandaag = dt.datetime.now(TZ).date()
    dag = START
    while dag <= vandaag:
        d = dag.isoformat()
        z = [r for r in alle if r.get("datum") == d]
        som = 0.0
        for r in z:
            try:
                som += float(r.get("opbrengst_usd") or 0)
            except ValueError:
                pass
        rijen[(d, "superhive", "verkopen Superhive")] = (len(z), "GEZIEN, verkoopmeldingen (verkopen-superhive.csv, met de hand)")
        rijen[(d, "superhive", "opbrengst Superhive USD")] = (round(som, 2), "GEZIEN, idem, na kosten van Superhive")
        dag += dt.timedelta(days=1)


def lees_oud():
    oud = {}
    if os.path.exists(CSV):
        with open(CSV, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                oud[(r["datum"], r["bron"], r["maat"])] = (r["waarde"], r["label"])
    return oud


def getal(w):
    try:
        f = float(w)
        return int(f) if f == int(f) else f
    except (TypeError, ValueError):
        return 0


def maak_md(alles, noten, gemeten):
    dagen = sorted({k[0] for k in alles})
    maten = ["bezoek dortus.com", "kliks naar Gumroad", "verkopen Gumroad", "omzet Gumroad USD"]
    r = ["# Meting per nieuwe bron (sinds 10 dec 2026)", "",
         f"Gemeten {gemeten} (Amsterdamse tijd) met `meters/bronnen.py`, in de workflow Scorebord direct na `scorebord.py`. "
         "Nulmeting: de eerste run op 10 dec 's avonds. Alles GEZIEN tenzij er onbekend staat; de bron staat in `meters/bronnen.csv`. "
         "Bezoek telt alleen waar de link eerst op dortus.com landt; kliks alleen waar de knop een Amami-event heeft. "
         "Gumroad zelf geeft geen kliks of bezoek, daar telt alleen de verkoop. De utm gaat via `utm-door.js` van dortus.com mee naar Gumroad.", "",
         "## Opgeteld sinds 10 dec", "",
         "| Bron | Waar de link staat | Gaat naar | Bezoek dortus.com | Kliks naar Gumroad | Verkopen Gumroad | Omzet USD |",
         "|---|---|---|---|---|---|---|"]
    for b, (waar, naar, plek, op_dortus) in BRONNEN.items():
        cel = []
        for m in maten:
            ws = [alles[k][0] for k in alles if k[1] == b and k[2] == m]
            if not ws:
                cel.append("n.v.t." if (m == "bezoek dortus.com" and not op_dortus) or (m == "kliks naar Gumroad" and not plek) else "onbekend")
            else:
                s = sum(getal(w) for w in ws)
                cel.append(f"{s:.2f}" if "USD" in m else str(s))
        r.append(f"| {b} | {waar} | {naar} | " + " | ".join(cel) + " |")
    sv = [getal(alles[k][0]) for k in alles if k[1] == "superhive" and k[2] == "verkopen Superhive"]
    so = [getal(alles[k][0]) for k in alles if k[1] == "superhive" and k[2] == "opbrengst Superhive USD"]
    r.append(f"| Superhive (alle bronnen) | superhivemarket.com | Superhive | n.v.t. | n.v.t. | {sum(sv) if sv else 'onbekend'} (Superhive) | {sum(so):.2f} (na kosten) |")
    r += ["", "## Per dag", "", "| Dag | Bron | Maat | Waarde |", "|---|---|---|---|"]
    for d in dagen:
        for k in sorted(k for k in alles if k[0] == d):
            if getal(alles[k][0]) or k[2] in ("bezoek dortus.com", "kliks naar Gumroad", "verkopen Superhive"):
                r.append(f"| {d} | {k[1]} | {k[2]} | {alles[k][0]} |")
    r += ["", "Verkopen met waarde 0 per bron en dag staan alleen in de csv. Een dag die nog loopt, telt tot het meetmoment."]
    if noten:
        r += ["", "## Noten", ""] + [f"- {n}" for n in noten]
    return "\n".join(r) + "\n"


def main():
    droog = "--droog" in sys.argv
    nieuw, noten = {}, []
    amami_dagen(nieuw, noten)
    gumroad_dagen(nieuw, noten)
    superhive_dagen(nieuw, noten)
    alles = lees_oud()
    alles.update({k: (str(v[0]), v[1]) for k, v in nieuw.items()})
    gemeten = dt.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")
    md = maak_md(alles, noten, gemeten)
    if droog:
        print(md)
        return
    with open(CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["datum", "bron", "maat", "waarde", "label"])
        for k in sorted(alles):
            w.writerow([*k, *alles[k]])
    with open(MD, "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    print(f"bronnen: {len(nieuw)} metingen, {len(noten)} noten")


if __name__ == "__main__":
    main()
