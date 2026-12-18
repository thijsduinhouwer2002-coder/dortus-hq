"""Controleer de rapportlezer met de oorspronkelijke Pro-uitvoer vanaf de repomap."""
import json
import unittest
from pathlib import Path

from gewrichten import controle, VERWACHT


class Rapport(unittest.TestCase):
    def test_bestaande_rapporten(self):
        held = Path("commercie/filmpjes/sjabloon/held")
        kits = Path("organisatie/codex/team/kits-eg-opnieuw")
        for pad, aantal, gemeld, stil in [
            (held / "CatPilot-240.json", 5, 2, ["left shoulder", "right shoulder"]),
            (held / "Knight0-240.json", 4, 5, []),
            (held / "Knight0-320.json", 4, 5, []),
            (kits / "E-uitslag.json", 8, 1, []),
            (kits / "G-uitslag.json", 7, 2, []),
        ]:
            with self.subTest(pad=pad):
                r = controle(json.loads(pad.read_text(encoding="utf-8-sig")))
                self.assertEqual((r["geplaatst"], r["gemeld"], r["stil"]), (aantal, gemeld, stil))
                if pad.name == "G-uitslag.json":
                    self.assertEqual(r["overgeslagen"], ["left shoulder", "neck"])

    def test_volledig_en_tegenstrijdig(self):
        d = {"gewrichten": [naam + " · Ball" for naam in VERWACHT], "overgeslagen": ""}
        self.assertEqual(controle(d)["stil"], [])
        for fout in ("Neck (blocked)", "Neck (broken", "Neck (x); Neck (y)"):
            with self.assertRaises(ValueError):
                controle(dict(d, overgeslagen=fout))


if __name__ == "__main__":
    unittest.main()
