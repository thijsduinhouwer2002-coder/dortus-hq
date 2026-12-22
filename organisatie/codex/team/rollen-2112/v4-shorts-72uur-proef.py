"""Toets bij v4-shorts-72uur.patch met verzonnen bezoeken: geen sleutel, geen netwerk, schrijft alleen in een tijdelijke map.
python3 v4-shorts-72uur-proef.py <map met de gepatchte meters/ en organisatie/controle/>
Zonder de patch draait alleen de oude telling, en die geeft hier de verkeerde winnaar.
"""
import contextlib
import datetime as dt
import io
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "meters"))
import bronnen  # noqa: E402

EN, JA, PROFIEL = "yt-schaal-2412", "yt-schaal-ja", "yt-ja-scale"
UTC = dt.timezone.utc
P_EN = dt.datetime(2026, 12, 24, 15, 2, 30, tzinfo=UTC)  # 16:02:30 NL, bewust niet stipt
P_JA = dt.datetime(2026, 12, 27, 11, 1, 10, tzinfo=UTC)  # 12:01:10 NL
UUR = dt.timedelta(hours=1)
# (tijd, code): Engels 4 binnen en 5 na 72 uur, Japans 5 binnen en 3 na 72 uur; het profiel telt nergens mee
BEZOEK = [(P_EN + UUR * u, EN) for u in (0.1, 20, 40, 71.99)] + [(P_EN + UUR * u, EN) for u in (72, 73, 74, 75, 76)]
BEZOEK += [(P_JA + UUR * u, JA) for u in (0.2, 10, 30, 50, 71.99)] + [(P_JA + UUR * u, JA) for u in (72, 73, 74)]
BEZOEK += [(P_JA + UUR * u, PROFIEL) for u in (1, 2, 3, 4, 5, 6)]
fouten = 0


def toets(naam, waarde, doel):
    global fouten
    fouten += waarde != doel
    print("goed" if waarde == doel else "FOUT", naam, waarde, "" if waarde == doel else f"verwacht {doel}")


def nep_amami(uurvakken=False):
    def haal(pad, params, sleutel):
        if params.get("type") != "query":
            return []
        tel = {}
        for t, code in BEZOEK:
            if uurvakken:  # Umami op ClickHouse kan per heel uur tellen: elk bezoek krijgt het begin van zijn uur
                t = t.replace(minute=0, second=0, microsecond=0)
            if params["startAt"] <= t.timestamp() * 1000 <= params["endAt"]:
                tel[code] = tel.get(code, 0) + 1
        return [{"x": f"utm_source={c}&utm_medium=short", "y": n} for c, n in tel.items()]
    return haal


def rss(films):
    kop = '<feed xmlns:media="http://search.yahoo.com/mrss/" xmlns="http://www.w3.org/2005/Atom">'
    return (kop + "".join(
        f"<entry><published>{p.isoformat()}</published><media:group><media:description>https://dortus.com/?utm_source={c}&amp;utm_medium=short"
        f'</media:description><media:community><media:statistics views="{w}"/></media:community></media:group></entry>'
        for p, c, w in films) + "</feed>").encode()


@contextlib.contextmanager
def wereld(nu, films=((P_EN, EN, 1000), (P_JA, JA, 1000), (P_JA, PROFIEL, 9)), uurvakken=False, map_=None):
    class Klok(dt.datetime):
        @classmethod
        def now(cls, tz=None):
            return nu.astimezone(tz)
    nep_dt = SimpleNamespace(datetime=Klok, date=dt.date, time=dt.time, timedelta=dt.timedelta, timezone=dt.timezone)
    with patch.dict(os.environ, {"AMAMI_API_KEY": "nep"}), patch.object(bronnen, "dt", nep_dt), \
            patch.object(bronnen, "site_id", lambda: "nep"), patch.object(bronnen.amami, "amami_get", nep_amami(uurvakken)), \
            patch.object(bronnen.urllib.request, "urlopen", lambda *a, **k: io.BytesIO(rss(films))), \
            patch.object(bronnen, "WEERGAVEN", os.path.join(map_ or "/bestaat-niet", "w.csv"), create=True):
        yield


def som(rijen, bron, maat):
    w = [v[0] for k, v in rijen.items() if k[1:] == (bron, maat)]
    return sum(w) if w else None


NA = P_JA + UUR * 80
with wereld(NA):
    oud = {}
    bronnen.amami_dagen(oud, [])
o = [som(oud, b, "bezoek dortus.com") for b in (EN, JA)]
toets("oude telling per dag, Engels en Japans", o, [9, 8])
toets("oude telling wijst de verkeerde aan (Engels)", o[0] > o[1], True)
if not hasattr(bronnen, "shorts_72uur"):
    print("De patch zit niet in deze map: nieuwe telling niet getoetst.")
    sys.exit(1)

with TemporaryDirectory() as tmp:
    for t in (P_EN + UUR * 72.1, P_JA + UUR * 71.9):  # de twee standen die de hoofdchat vastlegt
        with wereld(t, map_=tmp):
            bronnen.bewaar_weergaven([])
    for uurvakken in (False, True):
        nieuw, noten = {}, []
        with wereld(NA, uurvakken=uurvakken, map_=tmp):
            bronnen.shorts_72uur(nieuw, {}, noten)
        n = [som(nieuw, b, "bezoek 72 uur") for b in (EN, JA)]
        if not uurvakken:
            toets("nieuwe telling exact 72 uur", n, [4, 5])
            toets("nieuwe telling draait de volgorde om (Japans)", n[1] > n[0], True)
            toets("weergaven binnen een uur rond 72 uur", [som(nieuw, b, "weergaven 72 uur") for b in (EN, JA)], [1000, 1000])
            toets("profielcode niet meegeteld", [k for k in nieuw if k[1] == PROFIEL], [])
            toets("geen noten", noten, [])
            eerste = nieuw
        else:  # hooguit het laatste uurvak te veel, het eerste uur valt niet weg
            toets("Amami per uurvak: hooguit het laatste uurvak erbij", n, [5, 6])
    tekst = "\n".join(bronnen.shorts_md(eerste))
    toets("tabel per 1.000 weergaven", ["| 1000 | 4.0 |" in tekst, "| 1000 | 5.0 |" in tekst], [True, True])
    toets("4 tegen 5 is geen winnaar", "geen winnaar noemen" in tekst, True)
    nieuw = {}
    with wereld(NA, map_=tmp), patch.object(bronnen.amami, "amami_get", side_effect=AssertionError("opnieuw gemeten")):
        bronnen.shorts_72uur(nieuw, eerste, [])
    toets("dicht venster wordt niet opnieuw gemeten", som(nieuw, EN, "bezoek 72 uur"), None)

nieuw, noten = {}, []
with wereld(P_JA + UUR * 71.9):
    bronnen.shorts_72uur(nieuw, {}, noten)
toets("venster nog open: alleen Engels", [som(nieuw, b, "bezoek 72 uur") for b in (EN, JA)], [4, None])
toets("te late of geen stand: weergaven onbekend", som(nieuw, EN, "weergaven 72 uur"), None)
toets("zonder weergaven geen vergelijking", "Nog geen vergelijking" in "\n".join(bronnen.shorts_md(nieuw)), True)
with wereld(NA, films=((P_EN, EN, 1), (P_JA, EN, 1))):
    toets("zelfde code in twee films: niet gemeten", bronnen.shorts_rss([]), {})
toets("kans 0 tegen 5 en 0 tegen 6 bij gelijke weergaven",
      [round(bronnen.kans_toeval(0, n, 800, 800), 3) for n in (5, 6)], [0.062, 0.031])
print("fouten:", fouten)
sys.exit(int(bool(fouten)))
