"""python3 meters/netjes_test.py      Geen netwerk: curl en urlopen zijn nagemaakt.

Bewaakt twee regels: nooit een site opvragen die automaten weert, en nooit een browsernaam meesturen.
Faalt deze toets, haal dan het verzoek weg. Haal nooit een site uit GEWEIGERD zonder robots.txt opnieuw te lezen."""
import contextlib
import csv
import glob
import io
import os
import re
import subprocess
import sys
import tempfile
import unittest
import urllib.parse
import urllib.request
from unittest.mock import patch

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import bronnen  # noqa: E402
import meet  # noqa: E402
import zoekplek  # noqa: E402

NAAM = "dortus-meter/1.0"
# (site met alles eronder, begin van het pad); robots.txt gelezen op 23 en 24 dec 2026
GEWEIGERD = [("extensions.blender.org", "/"), ("docs.blender.org", "/"), ("projects.blender.org", "/"),
             ("itch.io", "/search"), ("bing.com", "/search"),
             ("cults3d.com", "/"), ("thingiverse.com", "/")]  # deze twee geven curl 403, ook op robots.txt
BROWSER = re.compile(r"mozilla|applewebkit|gecko|chrome/|safari/|firefox/|edg/|opera", re.I)


def geweigerd(url):
    u = urllib.parse.urlsplit(url)
    host = (u.hostname or "").lower()
    return any((host == h or host.endswith("." + h)) and (u.path or "/").lower().startswith(p) for h, p in GEWEIGERD)


class Net:
    """Vangt elk verzoek op: (adres, meegestuurde naam)."""
    def __init__(self, antwoord="", code="404"):
        self.verzoeken, self.antwoord, self.code = [], antwoord, code

    def run(self, cmd, **_):
        naam = [cmd[i + 1] for i, c in enumerate(cmd) if c in ("-A", "--user-agent")]
        naam += [c.split(":", 1)[1].strip() for c in cmd if c.lower().startswith("user-agent:")]
        for c in cmd:
            if c.startswith(("http://", "https://")):
                self.verzoeken.append((c, naam))
        return subprocess.CompletedProcess(cmd, 0, stdout=f"{self.antwoord}\n{self.code}", stderr="")

    def urlopen(self, req, *_, **__):
        if isinstance(req, str):
            req = urllib.request.Request(req)
        self.verzoeken.append((req.full_url, [req.get_header("User-agent")]))
        raise OSError("nagemaakt: geen netwerk")

    @contextlib.contextmanager
    def aan(self):
        with patch("subprocess.run", self.run), patch("urllib.request.urlopen", self.urlopen), patch("time.sleep"), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            yield self


class Verzoeken(unittest.TestCase):
    def keur(self, net, minstens):
        self.assertGreaterEqual(len(net.verzoeken), minstens)
        for url, naam in net.verzoeken:
            self.assertFalse(geweigerd(url), f"deze site weert automaten: {url}")
            self.assertEqual(naam, [NAAM], f"verkeerde of geen naam bij {url}")

    def test_meet(self):
        for code in ("404", "200"):
            with self.subTest(code=code), Net("{}", code).aan() as net, patch.object(meet, "METINGEN", []), \
                    patch.object(sys, "argv", ["meet.py", "--droog"]), patch.dict(os.environ, GUMROAD_ACCESS_TOKEN="nep"):
                meet.main()
                self.assertFalse([m["sleutel"] for m in meet.METINGEN if m["sleutel"].startswith("fout|")])
                self.keur(net, 20)

    def test_zoekplek(self):
        for code in ("404", "200"):
            with self.subTest(code=code), Net("<html></html>", code).aan() as net:
                rijen = zoekplek.meten()
                self.keur(net, 40)
                self.assertFalse([r for r in rijen if "fout in script" in r["ons"]])

    def test_net_dicht_en_paginas(self):
        with tempfile.TemporaryDirectory() as m, Net().aan() as net, patch.object(zoekplek, "HIER", m):
            zoekplek.net_dicht()
            zoekplek.paginas()
        self.keur(net, 5 + len(zoekplek.PAGINAS))

    def test_bronnen_naam(self):
        self.assertEqual(bronnen.UA, NAAM)

    def test_de_keuring_zelf(self):
        for u in ("https://extensions.blender.org/api/v1/extensions/", "https://itch.io/search?q=x", "https://www.bing.com/search?q=x",
                  "https://cults3d.com/en/search?q=x"):
            self.assertTrue(geweigerd(u), u)
        for u in ("https://thijs-dortus.itch.io/click-joints", "https://itch.io/", "https://booth.pm/ja/items?q=x"):
            self.assertFalse(geweigerd(u), u)


class Broncode(unittest.TestCase):
    """Ook voor scripts die hierboven niet draaien en voor nieuwe scripts in meters/."""
    def regels(self):
        for pad in sorted(glob.glob(os.path.join(HIER, "*.py"))):
            if os.path.basename(pad) != os.path.basename(__file__):
                with open(pad, encoding="utf-8") as f:
                    for nr, regel in enumerate(f, 1):
                        yield f"{os.path.basename(pad)}:{nr}", regel

    def test_geen_browsernaam(self):
        self.assertEqual([p for p, r in self.regels() if BROWSER.search(r)], [])

    def test_geen_adres_van_geweigerde_site(self):
        # alleen als tekst voor een mens: de link naast het handgetal en de bron naast "onbekend"
        mag = ("BLENDER_PAGINA = ", '"Thingiverse": "https://www.thingiverse.com/search?q="',
               '"Cults3D": "https://cults3d.com/en/search?q="', 'url = "https://www.thingiverse.com/search?q="')
        fout = [p for p, r in self.regels() if not any(m in r for m in mag)
                and any(geweigerd(u) for u in re.findall(r"https?://[^\s\"'`)]+", r))]
        self.assertEqual(fout, [])


class BlenderMetDeHand(unittest.TestCase):
    OUD = "2026-12-21,downloads|Blender|Click Joints (gratis),1262\n2026-12-23,downloads|Blender|Click Joints (gratis),1317\n"

    def stand(self, hand, oud=OUD, keer=1):
        """Schrijft echt een stand.md en geschiedenis.csv in een kladmap; NU is 26 dec 2026."""
        with tempfile.TemporaryDirectory() as m:
            pad = {n: os.path.join(m, f) for n, f in (("GESCHIEDENIS", "g.csv"), ("STAND", "s.md"), ("BLENDER_HAND", "h.csv"))}
            with open(pad["GESCHIEDENIS"], "w", encoding="utf-8") as f:
                f.write("datum,sleutel,waarde\n" + oud)
            if hand is not None:
                with open(pad["BLENDER_HAND"], "w", encoding="utf-8") as f:
                    f.write("datum,getal\n" + hand)
            with patch.multiple(meet, NU=meet.dt.datetime(2026, 12, 26, 9, tzinfo=meet.dt.timezone.utc), **pad), \
                    contextlib.redirect_stdout(io.StringIO()):
                for _ in range(keer):
                    with patch.object(meet, "METINGEN", []):
                        meet.blender_met_de_hand()
                        meet.meet("downloads", "downloads|Printables|totaal", "Printables", 45, "GEZIEN", "-")
                        meet.schrijf(False)
            with open(pad["STAND"], encoding="utf-8") as f:
                tekst = f.read()
            with open(pad["GESCHIEDENIS"], encoding="utf-8") as f:
                rijen = [tuple(r.values()) for r in csv.DictReader(f)]
        kop = next(r for r in tekst.splitlines() if r.startswith("| Blender gratis downloads"))
        return kop, tekst, [(d, w) for d, s, w in rijen if s == meet.BLENDER_SLEUTEL]

    def test_leeg_bestand_toont_laatste_oude_getal_met_datum(self):
        for hand in ("", None):
            kop, _, _ = self.stand(hand)
            self.assertEqual(kop, "| Blender gratis downloads | 1317 (stand van 2026-12-23) | +55 sinds 2026-12-21 |")

    def test_handgetal_wint_en_oude_cijfers_blijven(self):
        kop, tekst, rijen = self.stand("2026-12-25,1350\n", keer=2)
        self.assertEqual(kop, "| Blender gratis downloads | 1350 (stand van 2026-12-25) | +33 sinds 2026-12-23 |")
        self.assertIn("met de hand gezien in Chrome", tekst)
        self.assertEqual(rijen, [("2026-12-21", "1262"), ("2026-12-23", "1317")])  # niets weg, niets onder een verkeerde datum

    def test_meting_van_vandaag_blijft_staan(self):
        _, _, rijen = self.stand("", self.OUD + "2026-12-26,downloads|Blender|Click Joints (gratis),1360\n", keer=2)
        self.assertEqual(rijen[-1], ("2026-12-26", "1360"))

    def test_foute_regel_telt_niet_en_wordt_gemeld(self):
        for fout in ("2026-12-25,1,350", "2026-12-25,1.350", "25-12-2026,1350", "2026-12-25", "2027-12-25,1350", "2026-13-01,5"):
            with self.subTest(fout):
                kop, tekst, _ = self.stand(fout + "\n")
                self.assertIn("1317 (stand van 2026-12-23)", kop)
                self.assertIn("LET OP: regel 2 in blender-downloads.csv", tekst)

    def test_zonder_enig_getal_onbekend(self):
        kop, _, rijen = self.stand("", "")
        self.assertIn("onbekend", kop)
        self.assertEqual(rijen, [])

    def test_het_echte_handbestand_is_leesbaar(self):
        with patch.object(meet, "METINGEN", []):
            meet.blender_met_de_hand()
            self.assertNotIn("LET OP", meet.METINGEN[0]["toel"])


if __name__ == "__main__":
    unittest.main()
