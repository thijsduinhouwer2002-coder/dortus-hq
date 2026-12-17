# SCHOEN-KORT-KEUR uitslag (halfuur, 17 dec 2026 14:50 NL)

Metingen gedraaid 13:09 tot 13:18 NL door de twee agents uit de ronde van 13:08 (scripts `beweging/beweging.py`, `losse-schoenen/losse_schoenen.py`). Ruwe uitvoer lokaal in dortus-lokaal/schoen-kort en schoen-kort-los. Alle cijfers GEZIEN in die uitvoer. Basis = Click Bind 0.2.3, kort = schoen-los + as.patch + kort.patch.

## Besluit: NIET vrijgeven in deze vorm

Twee nieuwe vervormingen die basis niet heeft.

### 1. Dij boven de knie wordt slechter bij stappen (D, E, F, beide kanten)
Op 35% hoogte (bot UpperLeg, net onder de rok) is rek bij kort steeds 21 tot 28 procentpunt hoger dan bij basis, in alle 12 combinaties (3 modellen, stap en zijstap, links en rechts).

| model | ergste pose | rek basis | rek kort | verschil |
|---|---|---|---|---|
| D | stap links | 62,4% | 87,0% | +24,6 pp |
| E | stap links | 56,3% | 79,5% | +23,1 pp |
| F | stap links | 74,6% | 102,6% | +28,0 pp |

Per pose 1 tot 4 randen meer dan 20 pp slechter, 28 tot 46 meer dan 5 pp. Ook het staande been: 9 tot 15 randen tot +10 pp. Beeld: `beweging/F-ergste-dij.png` (links basis, rechts kort, rood = meer dan 5 pp slechter).
Winst blijft groot: schoen 612 tot 1100% max naar 0, naad schoen/enkel naar 0, enkel naar onder 10%.

### 2. Schoen als eigen mesh per voet: correctie wordt overgeslagen en er komt een gat
D met Schoen_r en Schoen_l als aparte meshes: schoenrek blijft 407,8% (r) en 423,2% (l), dus gelijk aan basis; naad Body/Schoen gaapt 33,4 mm en 34,0 mm (2,1% van de hoogte). Beeld: `losse-schoenen/D-schoen-per-voet.png` (rechterkolom = kort, schoen nog gescheurd en los van het been).
Schoenen als één eigen mesh voor beide voeten (D-los) en schoen als apart materiaal werken wel: schoenrek 0, naad 0 mm.
F losse schoenen: alleen basis gedraaid, de kort-meting ontbreekt (run stopte na basis). Onbekend.

## Kleinste vervolg (GOK, niet getest)
- Dij: de kort-patch zet gewicht van het bovenbeen naar de knie of andersom te ver door; begrens de correctie tot de punten onder de knie en meet dezelfde 12 combinaties opnieuw.
- Per voet: de correctie kiest de mesh met beide kanten; laat hem per mesh per kant werken en meet D-pervoet en F opnieuw, plus de naad in mm.
