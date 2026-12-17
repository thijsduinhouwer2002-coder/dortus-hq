"""Onderzoek hervatten zonder de gewone meldingen op te halen."""
import unittest
from unittest.mock import patch
import nieuw

RIJ = "| ONDERZOEK-01 | Codex cloud | Eerste proef | Bewijs |"
BORD = "## Werk per eigenaar\n" + RIJ + "\n---\n## Archief\n"


class TestOnderzoek(unittest.TestCase):
    def test_geen_log(self):
        with patch("sys.argv", ["nieuw.py", "--onderzoek"]), patch.object(
            nieuw, "git", side_effect=["tip", BORD]
        ) as git:
            nieuw.main()
            self.assertEqual(git.call_count, 2)
            git.assert_called_with("show", "tip:" + nieuw.BORD)

    def test_archief_en_crlf(self):
        tekst = (BORD + "\n" + RIJ).replace("\n", "\r\n")
        self.assertEqual(nieuw.onderzoek(tekst), RIJ.strip("| "))

    def test_stop_bij_rommelig_bord(self):
        for fout in ("", RIJ + "\n" + RIJ, RIJ.replace("Codex cloud", "Codex HP"),
                     RIJ + " extra |", RIJ.replace("ONDERZOEK-", "GEWOON-")):
            with self.subTest(fout=fout), self.assertRaises(SystemExit):
                nieuw.onderzoek(BORD.replace(RIJ, fout))
        with self.assertRaises(SystemExit):
            nieuw.onderzoek(BORD.replace("\n---\n", "\n"))

    def test_normale_route(self):
        basis = "a" * 40
        bord = "sinds [dit controlepunt](x/blob/" + basis + "/log)"
        with patch("sys.argv", ["nieuw.py"]), patch.object(
            nieuw, "git", side_effect=["tip", bord, "", "oud", "oud nieuw", ""]
        ), patch("builtins.print") as toon:
            nieuw.main()
            toon.assert_any_call("nieuw")


if __name__ == "__main__":
    unittest.main()
