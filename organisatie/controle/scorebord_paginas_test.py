"""Toets voor de meting per losse pagina en de groepen Click Bind, Japans en Koreaans (M51, 23 dec 2026).

python3 organisatie/controle/scorebord_paginas_test.py      Nagemaakte antwoorden, geen sleutel, geen netwerk.
"""
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scorebord_amami as a  # noqa: E402

HTML = 'x data-website-id="00000000-0000-0000-0000-000000000000"'
UITGEBREID = [{"name": "/click-bind/", "pageviews": "5", "visitors": 2, "visits": 3, "bounces": 0, "totaltime": 0},
              {"name": "/click-bind/index.html", "pageviews": 1, "visitors": 1, "visits": 1},
              {"name": "/", "pageviews": 4, "visitors": 3, "visits": 3},
              {"name": "/iemand@voorbeeld.nl", "pageviews": 1, "visitors": 1, "visits": 1}]
GEWOON = [{"x": "/click-bind/", "y": 2}, {"x": "/ko/click-joints/", "y": 1}]


def haal(url, json_=True):
    return HTML


class Paginas(unittest.TestCase):
    def setUp(self):
        self.map = tempfile.TemporaryDirectory()
        self.bestand = os.path.join(self.map.name, "paginas.csv")
        self.vragen = []

    def tearDown(self):
        self.map.cleanup()

    def draai(self, antwoord, **kw):
        def nep(pad, params, sleutel):
            self.vragen.append((pad.split("/", 3)[-1], params))
            return antwoord(pad)
        noten = []
        with patch.dict(os.environ, AMAMI_API_KEY="nep"), patch.object(a, "amami_get", nep):
            uit = a.dortus_paginas(haal, noten, bestand=self.bestand, **kw)
        return uit, noten

    def lees(self):
        with open(self.bestand, encoding="utf-8") as f:
            return f.read()

    def test_groepen(self):
        for pad, groep in (("/click-bind/", "Click Bind"), ("/click-bind/gids/x/?utm_source=y", "Click Bind"), ("/ja/click-bind/gids/x/", "Japans"),
                           ("/ko/click-joints/", "Koreaans"), ("/ja", "Japans"), ("/jaar/", "overig"), ("/click-joints/de/", "Click Joints"),
                           ("/zh-hans/avatar/", "overig"), ("/", "voorpagina")):
            self.assertEqual(a.pagina_van(pad), groep, pad)

    def test_oude_dag_niet_opnieuw(self):  # nieuwe groepen mogen oude cijfers niet herschrijven
        g = [{"datum": "2026-12-22", "platform": "dortus.com", "product": "free-kit", "maat": "pagina"}]
        self.assertEqual(a.met_alle_paginas({"2026-12-22"}, g), {"2026-12-22"})

    def test_pad_schoon(self):
        self.assertEqual(a.pad_schoon("/click-bind/gids/automatic-weights-alternatives/?email=a@b.c#x"), "/click-bind/gids/automatic-weights-alternatives")
        for vreemd in ("/iemand@voorbeeld.nl", "/06" + "12345678", "/%6a", "/Jan Jansen", "/ghp_" + "a" * 36, "/" + "a" * 30, "https://x"):
            self.assertEqual(a.pad_schoon(vreemd), "(anders)", vreemd)

    def test_tellen(self):
        r = {x["pad"]: (x["bezoekers"], x["bezoeken"], x["weergaven"]) for x in a.pagina_rijen("d", UITGEBREID)}
        self.assertEqual(r, {"/": (3, 3, 4), "/click-bind": (3, 4, 6), "(anders)": (1, 1, 1)})
        self.assertEqual(a.pagina_rijen("d", [])[0]["pad"], "(geen)")
        self.assertEqual(a.pagina_rijen("d", [{"vreemd": 1}]), [])

    def test_zes_dagen_en_niet_dubbel(self):
        uit, noten = self.draai(lambda p: UITGEBREID)
        self.assertEqual((len(self.vragen), len({r["datum"] for r in uit}), noten), (6, 6, []))
        eerst = self.lees()
        self.assertTrue(eerst.startswith("datum,pad,bezoekers,bezoeken,weergaven\n"))
        self.assertNotIn("@", eerst)
        self.vragen.clear()
        self.assertEqual(self.draai(lambda p: GEWOON)[0], [])
        self.assertEqual((self.vragen, self.lees()), ([], eerst))

    def test_oude_regels_blijven(self):
        with open(self.bestand, "w", encoding="utf-8", newline="") as f:
            f.write("datum,pad,bezoekers,bezoeken,weergaven\n2026-12-01,/oud,1,,\n")
        self.draai(lambda p: {"data": UITGEBREID})
        self.assertIn("\n2026-12-01,/oud,1,,\n", self.lees())

    def test_terugval_een_keer(self):  # expanded weigert: alleen bezoekers, en expanded niet elke dag opnieuw
        uit, noten = self.draai(lambda p: None if p.endswith("expanded") else GEWOON)
        self.assertEqual((len(self.vragen), len(noten)), (7, 1))
        self.assertEqual((uit[0]["pad"], uit[0]["bezoekers"], uit[0]["bezoeken"], uit[0]["weergaven"]), ("/click-bind", 2, "", ""))

    def test_alles_weigert(self):
        uit, noten = self.draai(lambda p: None)
        self.assertEqual((uit, len(self.vragen), os.path.exists(self.bestand)), ([], 2, False))
        self.assertIn("dag niet opgeslagen", noten[-1])

    def test_droog_schrijft_niet(self):
        self.assertTrue(self.draai(lambda p: UITGEBREID, droog=True)[0])
        self.assertFalse(os.path.exists(self.bestand))

    def test_zonder_sleutel(self):
        with patch.dict(os.environ, AMAMI_API_KEY=""):
            self.assertEqual(a.dortus_paginas(haal, [], bestand=self.bestand), [])


if __name__ == "__main__":
    unittest.main()
