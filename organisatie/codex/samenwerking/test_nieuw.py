import unittest
from nieuw import overdracht


class Controle(unittest.TestCase):
    def test_geen_ontvangst(self):
        uit = list(overdracht("HP-halfuurronde TIEN-2112 gestart", ""))
        self.assertIn("onbevestigd", uit[0])
        self.assertIn("N5", uit[-1])

    def test_open_blijft_zichtbaar(self):
        bord = """TIEN-2112 | V1 | afgekeurd | onscherp | maker herstelt
TIEN-2112 | V2 | live | intern | controle
TIEN-2112 | V3 | geleverd | bestand | -
TIEN-2112 | V4 | gekeurd | verslag | plaatser
TIEN-2112 | V5 | gestart | proef | controle
TIEN-2112 | V5 | gestart | proef | controle"""
        uit = " ".join(overdracht("TIEN-2112 ontvangen door hoofdchat", bord))
        self.assertNotIn("onbevestigd", uit)
        for tekst in ("V1 beslis herstel", "V2 openbare bestemming ontbreekt",
                      "V3 onvolledig", "V4 controleer overdracht", "V5 dubbele"):
            self.assertIn(tekst, uit)


if __name__ == "__main__":
    unittest.main()
