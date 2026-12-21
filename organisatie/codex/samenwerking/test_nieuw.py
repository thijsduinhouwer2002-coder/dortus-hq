import unittest
from nieuw import overdracht


class Controle(unittest.TestCase):
    def test_geen_ontvangst(self):
        uit = list(overdracht("HP-halfuurronde TIEN-2112 gestart", ""))
        self.assertIn("onbevestigd", uit[0])
        self.assertIn("N5", uit[-1])

    def test_vrije_ontvangst(self):
        regel = "Hoofdchat (interactief, HP, Chrome) geladen revisie 15b9936d09. TIEN-2112 ontvangen."
        uit = list(overdracht(regel, ""))
        self.assertIn("ontvangst hoofdchat gemeld", uit[0])
        self.assertIn("Geen rolregel", uit[-1])
        self.assertIn("onbevestigd", next(overdracht(regel.replace("Hoofdchat", "Halfuur"), "")))

    def test_retourroute(self):
        for status in ("gereserveerd", "bezorgd", "vastgehouden", "geblokkeerd"):
            log = "R2112 " + status
            uit = " ".join(overdracht(log, ""))
            self.assertIn("onbevestigd", uit)
            self.assertIn("Geen herhaling", uit)
            self.assertNotIn("zonder bewijs", uit)
        uit = " ".join(overdracht(log + "\nTIEN-2112 ontvangen door hoofdchat", ""))
        self.assertIn("Geen herhaling", uit)
        self.assertIn("HP-retour", " ".join(overdracht("TIEN-2112 ontvangen door hoofdchat", "")))
        start = "TIEN-2112 | N1 | gestart | proef | controle"
        self.assertNotIn("R2112", " ".join(overdracht(log, start)))
        self.assertIn("Geen rolregel", uit)

    def test_gedeelde_start_geen_dubbel_signaal(self):
        uit = " ".join(overdracht("", "| V1+V2 | gestart | bezig |"))
        self.assertIn("Vrije startmeldingen", uit)
        self.assertIn("Geen rolregel", uit)
        self.assertNotIn("R2112", uit)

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
