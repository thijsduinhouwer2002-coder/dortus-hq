"""python3 meters/proef_hulppagina_test.py      Nagemaakte cijfers, geen sleutel, geen netwerk."""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proef_hulppagina as p  # noqa: E402

A, B, C = "2026-12-24", "2026-12-25", "2026-12-26"


class Oordeel(unittest.TestCase):
    def uitslag(self, bezoek, kliks):
        return p.oordeel(bezoek, kliks)[0].split(":")[0]

    def test_grenzen_bij_60(self):
        for k, wat in ((0, "STOPPEN"), (1, "STOPPEN"), (2, "loopt nog"), (3, "loopt nog"), (4, "DOORGAAN")):
            self.assertEqual(self.uitslag({A: 60}, {A: k}), wat, k)

    def test_onder_60_nog_geen_oordeel(self):
        self.assertEqual(self.uitslag({A: 59}, {A: 9}), "loopt nog")

    def test_einddatum(self):
        self.assertEqual(self.uitslag({p.EIND: 29}, {p.EIND: 9}), "GEEN UITSLAG")
        self.assertEqual(self.uitslag({p.EIND: 30}, {p.EIND: 0}), "STOPPEN")
        self.assertEqual(self.uitslag({p.EIND: 30}, {p.EIND: 4}), "DOORGAAN")

    def test_doormeten_tot_120(self):
        self.assertEqual(self.uitslag({A: 60, B: 59}, {A: 2}), "loopt nog")
        self.assertEqual(self.uitslag({A: 60, B: 60}, {A: 2}), "GRENS NIET GEHAALD")
        self.assertEqual(self.uitslag({A: 60, B: 10}, {A: 2, B: 2}), "DOORGAAN")

    def test_uitslag_blijft_staan(self):
        self.assertEqual(p.oordeel({A: 60, B: 5}, {A: 1, B: 9}), ("STOPPEN", A, 60, 1))


class Blok(unittest.TestCase):
    def blok(self, tekst, alles):
        with tempfile.TemporaryDirectory() as m:
            f = os.path.join(m, "paginas.csv")
            with open(f, "w", encoding="utf-8") as h:
                h.write("datum,pad,bezoekers,bezoeken,weergaven\n" + tekst)
            return p.lees_bezoek(f), "\n".join(p.regels(alles, f))

    def test_telt_alleen_deze_pagina_vanaf_start(self):
        bezoek, tekst = self.blok(f"2026-12-23,{p.PAD},9,9,9\n{A},{p.PAD},2,3,4\n{A},/click-joints,8,8,8\n"
                                  f"{B},/,5,5,5\n{C},{p.PAD},2,,\n",
                                  {(d, p.KNOP, "kliks"): ("1", "") for d in ("2026-12-23", A, B, C)})
        self.assertEqual(bezoek, {A: 3, B: 0, C: 2})
        self.assertIn("5 bezoeken en 3 kliks", tekst)
        self.assertNotIn("Let op", tekst)

    def test_dag_zonder_klikmeting_wordt_gemeld(self):
        self.assertIn("van 1 dagen", self.blok(f"{A},{p.PAD},2,3,4\n", {})[1])

    def test_nog_geen_dagen(self):
        self.assertIn("Eerste hele dag is 2026-12-24", self.blok("", {})[1])


if __name__ == "__main__":
    unittest.main()
