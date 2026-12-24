"""Toets voor meters/echt.py (E25, 24 dec 2026). Nagemaakte antwoorden plus echte oude dagen; geen sleutel, geen netwerk.

python3 meters/echt_test.py
"""
import datetime as dt
import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bronnen  # noqa: E402
import echt  # noqa: E402


def sessie(land, browser="chrome", apparaat="laptop", scherm="1536x864", events=0, **kw):
    return dict(country=land, browser=browser, device=apparaat, screen=scherm, events=events, **kw)


class NepAmami:
    """Bezoekers als (sessie, pad, query, verwijzer); beantwoordt metrics en sessions zoals Umami."""
    def __init__(self, bezoek, filter_werkt=True, sessies=True, stuk=()):
        self.bezoek, self.filter_werkt, self.sessies, self.stuk = bezoek, filter_werkt, sessies, stuk
        self.vragen = []

    def __call__(self, pad, p):
        self.vragen.append((pad, dict(p)))
        if pad == "sessions":
            blad = [dict(s, id=f"geheim-{i}", city="Geheimstad") for i, (s, *_) in enumerate(self.bezoek)]
            begin = (p["page"] - 1) * p["pageSize"]
            return {"data": blad[begin:begin + p["pageSize"]]} if self.sessies else None
        if p["type"] in self.stuk:
            return None
        tel = {}
        for s, pagina, query, verwijzer in self.bezoek:
            if self.filter_werkt and p.get("country") and s["country"] != p["country"]:
                continue
            x = {"country": s["country"], "path": pagina, "query": query, "referrer": verwijzer}[p["type"]]
            tel[x] = tel.get(x, 0) + 1
        return [{"x": k, "y": n} for k, n in tel.items()]


BEZOEK = [(sessie("CN"), "/", "", ""), (sessie("CN", events=1), "/avatar/", "", ""), (sessie("US"), "/avatar/", "utm_source=vrm-dev", ""),
          (sessie("US", browser="edge"), "/", "", "bing.com"), (sessie("NL"), "/click-joints/", "", ""),
          (sessie("JP", "ios", "mobile", "390x844"), "/click-joints/press/", "", "www.moguravr.com"),
          (sessie("BR"), "/yt/", "utm_source=yt-knie-2312&utm_medium=social", "youtube.com")]


class Regels(unittest.TestCase):
    def test_elke_regel(self):
        for s, code in ((sessie("DE", browser="edge"), "A1"), (sessie("DE", browser="edge-chromium"), "E1"),
                        (sessie("FR", scherm=""), "A2"), (sessie("FR", scherm="0x0"), "A2"), (sessie("FR", scherm="800x600"), "A2"),
                        (sessie("NL"), "W1"), (sessie("CN"), "A3"), (sessie("SG", apparaat="desktop"), "A3"),
                        (sessie("CN", events=2), "O1"), (sessie("HK", "ios", "mobile", "390x844"), "O1"),
                        (sessie("US"), "O2"), (sessie("US", events=3), "O2"), (sessie(None), "O3"), (sessie("JP"), "E1")):
            self.assertEqual(echt.regel_van(s), code, s)

    def test_gewone_laptop_met_vergroting_is_geen_automaat(self):  # 1920x1080 op 150% geeft 1280x720
        self.assertEqual(echt.regel_van(sessie("DE", scherm="1280x720")), "E1")

    def test_elke_regel_staat_in_het_overzicht(self):
        md = echt.maak_md([], [], [])
        for code, bak, wanneer in echt.REGELS:
            self.assertIn(f"| {code} | {bak} | {wanneer} |", md)

    def test_onderkant_nooit_boven_bovenkant(self):
        r = echt.met_grenzen("2026-12-30", 5, dict(echt=1, wij=3, automaat=0, onzeker=1), 9, "land")
        self.assertEqual((r["echt_onder"], r["echt_boven"]), (2, 2))

    def test_bing_bewijst_niets(self):
        self.assertEqual(echt.bewezen_bezoek({"bing.com": 15, "gumroad.com": 6, "moguravr.com": 11, "geen": 0}), 11)


class Meten(unittest.TestCase):
    def test_dag_met_sessies(self):
        noten = []
        rijen, dag = echt.meet_dag("2026-12-24", NepAmami(BEZOEK), noten)
        self.assertEqual(noten, [])
        self.assertEqual({k: dag[k] for k in ("bezoekers", "echt", "wij", "automaat", "onzeker", "echt_onder", "echt_boven", "methode")},
                         dict(bezoekers=7, echt=2, wij=1, automaat=2, onzeker=2, echt_onder=2, echt_boven=4, methode="sessie"))
        tel = {(r["soort"], r["naam"], r["land"]): r["bezoekers"] for r in rijen}
        self.assertEqual(tel[("bron", "vrm-dev", "US")], 1)
        self.assertEqual(tel[("bron", "yt-knie-2312", "overig")], 1)
        self.assertEqual(tel[("verwijzer", "moguravr.com", "JP")], 1)
        self.assertEqual(tel[("pagina", "/avatar", "CN")], 1)
        self.assertEqual(tel[("pagina", "/avatar", "US")], 1)
        self.assertNotIn(("pagina", "/avatar", "overig"), tel)

    def test_niets_over_losse_bezoekers(self):
        rijen, dag = echt.meet_dag("2026-12-24", NepAmami(BEZOEK), [])
        tekst = str(rijen) + str(dag)
        for geheim in ("geheim", "Geheimstad", "390x844", "1536x864", "BR"):
            self.assertNotIn(geheim, tekst)

    def test_verzonnen_utm_komt_niet_in_de_repo(self):
        nep = [(sessie("DE"), "/", "utm_source=iemand%40voorbeeld.nl", ""), (sessie("DE"), "/iemand@voorbeeld.nl", "", "")]
        rijen, _ = echt.meet_dag("2026-12-24", NepAmami(nep), [])
        self.assertNotIn("voorbeeld", str(rijen))
        self.assertIn("(anders)", str(rijen))

    def test_landfilter_dat_niets_doet_wordt_geweigerd(self):
        noten = []
        self.assertIsNone(echt.meet_dag("2026-12-24", NepAmami(BEZOEK, filter_werkt=False), noten))
        self.assertIn("filtert niet op land", noten[0])

    def test_halve_meting_wordt_niet_bewaard(self):
        for stuk in ("country", "query", "referrer", "path"):
            self.assertIsNone(echt.meet_dag("2026-12-24", NepAmami(BEZOEK, stuk=(stuk,)), []), stuk)

    def test_zonder_sessies_telt_het_land(self):
        noten = []
        _, dag = echt.meet_dag("2026-12-24", NepAmami(BEZOEK, sessies=False), noten)
        self.assertEqual((dag["methode"], dag["echt"], dag["wij"], dag["automaat"], dag["onzeker"]), ("land", 2, 1, 2, 2))
        self.assertEqual(len(noten), 1)

    def test_meer_dan_een_bladzijde(self):
        nep = NepAmami([(sessie("DE"), "/", "", "")] * 450)
        self.assertEqual(len(echt.haal_sessies(nep)), 450)
        self.assertEqual(len(nep.vragen), 3)

    def test_hooguit_twee_dagen_per_run_en_nooit_dubbel(self):
        nep = NepAmami(BEZOEK)
        klaar = [dict(datum="2026-12-18", soort="pagina", naam="/", land="US", bezoekers=1)]
        with patch.dict(os.environ, AMAMI_API_KEY="nep"), patch.object(bronnen, "site_id", lambda: "x"), \
                patch.object(echt.amami, "amami_get", lambda pad, p, s: nep(pad.split("/")[-1], p)):
            land, dagen = echt.meet(klaar, [], [], vandaag=dt.date(2026, 12, 24))
        self.assertEqual([d["datum"] for d in dagen], ["2026-12-19", "2026-12-20"])
        self.assertEqual(land[0], klaar[0])

    def sessies(self, nep, oud):
        noten = []
        with patch.dict(os.environ, AMAMI_API_KEY="nep"), patch.object(bronnen, "site_id", lambda: "x"), \
                patch.object(echt.amami, "amami_get", lambda pad, p, s: nep(pad.split("/")[-1], p)):
            return {r["datum"]: r for r in echt.meet_sessies(oud, noten, vandaag=dt.date(2026, 12, 24))}, noten

    def test_alle_dagen_krijgen_in_een_run_de_methode_sessie(self):  # D92: 20 tot en met 22 dec bleven op "land" staan
        nep = NepAmami(BEZOEK)
        oud = [dict(datum="2026-12-18", methode="sessie"), dict(datum="2026-12-22", methode="land")]
        dagen, noten = self.sessies(nep, oud)
        self.assertEqual({d: r["methode"] for d, r in dagen.items()}, {f"2026-12-{x}": "sessie" for x in range(18, 24)})
        self.assertEqual((dagen["2026-12-22"]["echt_onder"], dagen["2026-12-22"]["echt_boven"]), (2, 4))
        self.assertEqual((noten, len(nep.vragen)), ([], 10))  # vijf dagen, twee vragen per dag

    def test_weigert_amami_dan_blijft_de_oude_dag(self):
        nep = NepAmami(BEZOEK, sessies=False)
        oud = [dict(datum="2026-12-22", methode="land")]
        dagen, noten = self.sessies(nep, oud)
        self.assertEqual((list(dagen.values()), len(noten), len(nep.vragen)), (oud, 1, 1))

    def test_zonder_sleutel_blijft_alles_staan(self):
        with patch.dict(os.environ, AMAMI_API_KEY=""):
            self.assertEqual(echt.meet([1], [2], []), ([1], [2]))


class OudeDagen(unittest.TestCase):
    """Echte dagen, uit land.csv en scorebord-data.csv."""
    @classmethod
    def setUpClass(cls):
        land = [r for r in echt.lees(echt.LAND) if r["datum"] <= "2026-12-22"]
        cls.dagen = {r["datum"]: r for r in echt.oude_dagen(land, [], *echt.uit_scorebord())}

    def test_bakken_tellen_op_tot_alle_bezoekers(self):
        for d, r in self.dagen.items():
            self.assertEqual(r["echt"] + r["wij"] + r["automaat"] + r["onzeker"], r["bezoekers"], d)
            self.assertLessEqual(r["echt_onder"], r["echt_boven"], d)

    def test_8_december_is_vooral_niet_te_zeggen(self):  # 92 bezoekers, 76 uit de VS, 8 uit Nederland
        r = self.dagen["2026-12-08"]
        self.assertEqual((r["bezoekers"], r["echt"], r["wij"], r["automaat"], r["onzeker"]), (92, 5, 8, 2, 77))

    def test_14_december_mogura_blijft_echt(self):  # 17 uit Japan, artikel op MoguLive
        self.assertGreaterEqual(self.dagen["2026-12-14"]["echt_onder"], 17)

    def test_21_december_is_vooral_automaat(self):  # 38 van 44 uit China, Hongkong en Singapore
        self.assertEqual((self.dagen["2026-12-21"]["automaat"], self.dagen["2026-12-21"]["echt_boven"]), (38, 5))

    def test_dag_zonder_land_is_eerlijk(self):
        r = self.dagen["2026-12-15"]
        self.assertEqual((r["methode"], r["echt_onder"], r["echt_boven"]), ("geen land", 10, 40))

    def test_gemeten_dag_verdwijnt_niet_zonder_scorebord(self):  # D92: KeyError 2026-12-15 in een kopie van de repo
        land = [r for r in echt.lees(echt.LAND) if r["datum"] <= "2026-12-22"]
        dagen = {r["datum"]: r for r in echt.oude_dagen(land, [], *echt.uit_scorebord("bestaat-niet.csv"))}
        self.assertEqual(dagen["2026-12-15"], self.dagen["2026-12-15"])

    def test_gemeten_sessiedag_wordt_niet_overschreven(self):
        s = dict(datum="2026-12-14", bezoekers=1, methode="sessie")
        uit = echt.oude_dagen(echt.lees(echt.LAND), [s], *echt.uit_scorebord())
        self.assertEqual([r for r in uit if r["datum"] == "2026-12-14"], [s])


class Blok(unittest.TestCase):
    def test_blok_staat_in_bronnen_md(self):
        with patch.object(echt, "lees", lambda b: [echt.met_grenzen("2026-12-22", 61, dict(echt=5, wij=3, automaat=34, onzeker=19), 0, "land")]):
            md = bronnen.maak_md({}, [], "nu")
        self.assertIn("| **Waarschijnlijk echt** | 5 tot 24 |", md)
        self.assertIn("| Waarschijnlijk wij | 3 |", md)

    def test_zonder_cijfers_geen_blok(self):
        self.assertEqual(echt.blok([]), [])


if __name__ == "__main__":
    unittest.main()
