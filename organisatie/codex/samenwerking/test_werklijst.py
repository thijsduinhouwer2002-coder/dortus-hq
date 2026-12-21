import unittest
from nieuw import BORD, ROOT, werklijst, onderzoek


class Werklijst(unittest.TestCase):
    def setUp(self):
        self.bord = (ROOT / BORD).read_text(encoding="utf-8")

    def test_tien_unieke_taken(self):
        taken = werklijst(self.bord)
        self.assertEqual(len(taken), 10)
        self.assertEqual(taken, werklijst(self.bord.replace("\n", "\r\n")))

    def test_archief_is_geen_opdracht(self):
        actief = self.bord.split("\n---\n", 1)[0]
        self.assertEqual(werklijst(self.bord), werklijst(actief + "\n---\n" + actief))

    def test_fouten_blokkeren(self):
        for fout in ("V1", "V6", ""):
            with self.subTest(fout=fout), self.assertRaises(SystemExit):
                werklijst(self.bord.replace("| V2 ", "| " + fout + " ", 1))
        with self.assertRaises(SystemExit):
            werklijst(self.bord.split("\n---\n", 1)[0])

    def test_onderzoek_afgesloten(self):
        self.assertIn("afgesloten", onderzoek(self.bord))


if __name__ == "__main__":
    unittest.main()
