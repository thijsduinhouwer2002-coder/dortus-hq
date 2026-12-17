import unittest
from padcontrole import verschillen


class Controle(unittest.TestCase):
    def test_selectie(self):
        for raw, paden, ok in [
            (b"A\0a\0M\0b\0", {"a","b"}, True),
            (b"M\0map/a b\0", {"map/a b"}, True),
            (b"M\0a\0D\0keuring.md\0", {"a"}, False),
            (b"D\0a\0", {"a"}, False),
            (b"T\0a\0", {"a"}, False),
            (b"M\0a\0M\0b\0", {"a"}, False),
            (b"M\0a\0", {"a","b"}, False),
            (b"A\0map/a\0", {"map"}, False),
            (b"", {"a"}, False),
        ]:
            with self.subTest(raw=raw, paden=paden):
                self.assertEqual(not verschillen(raw, paden), ok)


if __name__ == "__main__":
    unittest.main()
