"""python3 meters/nieuwe_paginas_test.py      Nagemaakte cijfers, geen sleutel, geen netwerk."""
import datetime as dt
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bronnen  # noqa: E402
import nieuwe_paginas as p  # noqa: E402

A, B = "2026-12-24", "2026-12-25"
VANDAAG = dt.date(2026, 12, 25)


class Meten(unittest.TestCase):
    def meet(self, tel, antwoord=None, dag=A, oud=(), vandaag=VANDAAG):
        rijen, noten, vragen = {}, [], []

        def haal(ev):
            vragen.append(ev)
            return antwoord
        p.meet_dag(rijen, noten, dag, tel, oud, vandaag, haal)
        return rijen, noten, vragen

    def test_nul_kliks_kost_geen_vraag(self):
        rijen, noten, vragen = self.meet({"naar-gratis": 0})
        self.assertEqual((vragen, noten), ([], []))
        self.assertEqual(rijen[p.sleutel(A, "naar-gratis", "joint-check")][0], 0)

    def test_kliks_van_andere_paginas_tellen_niet_mee(self):
        rijen, _, vragen = self.meet({"naar-gratis": 9}, [{"value": "click-joints", "total": 7}, {"value": "joint-check", "total": 2}])
        self.assertEqual(vragen, ["naar-gratis"])
        self.assertEqual([rijen[p.sleutel(A, "naar-gratis", n)][0] for n in ("joint-check", "click-joints-try")], [2, 0])

    def test_niet_leesbaar_is_geen_nul(self):
        rijen, noten, _ = self.meet({"naar-gratis": 9}, None)
        self.assertNotIn(p.sleutel(A, "naar-gratis", "joint-check"), rijen)
        self.assertEqual(len(noten), 1)

    def test_oude_dag_niet_opnieuw(self):
        oud = {p.sleutel(A, "naar-gratis", v[0]) for v in p.PAGINAS.values()}
        self.assertEqual(self.meet({"naar-gratis": 9}, [], oud=oud, vandaag=dt.date(2026, 12, 27))[2], [])
        self.assertEqual(self.meet({"naar-gratis": 9}, [], oud=oud)[2], ["naar-gratis"])  # gisteren wel: die dag was nog niet om

    def test_voor_de_start_niets(self):
        self.assertEqual(self.meet({"naar-gratis": 9}, [], dag="2026-12-23"), ({}, [], []))


class Tabel(unittest.TestCase):
    def tabel(self, bezoek, alles):
        with tempfile.TemporaryDirectory() as m:
            f = os.path.join(m, "paginas.csv")
            with open(f, "w", encoding="utf-8") as h:
                h.write("datum,pad,bezoekers,bezoeken,weergaven\n" + bezoek)
            t = p.tabel(alles, f)
        return {r.split(" | ")[0][2:]: [c.strip(" |") for c in r.split(" | ")[1:]] for r in t.splitlines() if r.startswith("| /")}, t

    def test_zonder_dagen_leeg(self):
        rij, t = self.tabel(f"2026-12-23,/click-joints/try,9,9,9\n", {})
        self.assertEqual(rij["/click-joints/try/"], ["", "", "", ""])
        self.assertIn("De eerste is 2026-12-24", t)

    def test_echte_cijfers(self):
        alles = {(A, "knop:proef-start", "kliks"): ("2", ""), (A, "knop:koop-gumroad-pro", "kliks"): ("6", "")}
        for ev, n in (("naar-gratis", 1), ("koop-gumroad-pro", 3), ("koop-gumroad-studio", 0), ("naar-click-joints", 1)):
            alles[p.sleutel(A, ev, "click-joints-try")] = (str(n), "")
        rij, t = self.tabel(f"{A},/click-joints/try,4,5,6\n", alles)
        self.assertEqual(rij["/click-joints/try/"], ["5", "2", "1", "4"])
        self.assertEqual(rij["/tools/maze-puzzle-box/"][:3], ["0", "0", "n.v.t."])  # gemeten dag, niemand geweest

    def test_dag_zonder_kliks_wordt_gemeld(self):
        rij, t = self.tabel(f"{A},/click-joints/try,4,5,6\n", {})
        self.assertEqual(rij["/click-joints/try/"], ["5", "", "", ""])
        self.assertIn("van 1 van de 1 dagen", t)


class InBronnen(unittest.TestCase):
    def test_elk_event_heeft_een_naam(self):
        for _, gebruik, gratis, pro in p.PAGINAS.values():
            for ev in (*gebruik, *gratis, *pro):
                self.assertIn(ev, bronnen.KNOPPEN)

    def test_bronnen_vraagt_kliks_per_pagina(self):
        def nep(pad, params, sleutel):
            if pad.endswith("/event-data/values"):
                return [{"value": "joint-check", "total": 2}] if params["propertyName"] == "pagina" else []
            return [{"x": "naar-gratis", "y": 5}] if params.get("type") == "event" else []
        rijen, noten = {}, []
        with patch.dict(os.environ, AMAMI_API_KEY="nep"), patch.object(bronnen, "site_id", lambda: "x"), \
                patch.object(bronnen.amami, "amami_get", nep), patch.object(bronnen, "dagen", lambda: iter([dt.date(2026, 12, 24)])), \
                patch.object(bronnen.amami, "AMAMI_DAGEN", 100000):
            bronnen.amami_dagen(rijen, noten)
        self.assertEqual(noten, [])
        self.assertEqual(rijen[p.sleutel(A, "naar-gratis", "joint-check")][0], 2)
        self.assertEqual(rijen[(A, "knop:naar-gratis", "kliks")][0], 5)


if __name__ == "__main__":
    unittest.main()
