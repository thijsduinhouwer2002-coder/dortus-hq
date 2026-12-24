# Click Bind 0.2.4 tegen gratis Surface Heat · wo 23 dec 2026
> **Correctie 24 dec, 01:00:** de telling hieronder was scheef. Click Bind moest bruikbaar zijn om te winnen, Surface Heat niet. Met een regel voor allebei: 0.2.4 zit op deze 30 figuren 13 keer dichter bij het origineel, 3 gelijk, 14 niet; bruikbaar 19 tegen 12. "Slechter dan gratis" klopt dus niet, "beter dan gratis" ook niet: het is een ruil. Zie `../laatste-ronde-2412/UITSLAG.md`.

> **Correctie, later dezelfde avond:** de winst bij losse, stijve delen houdt geen stand op nieuwe figuren van andere makers (1 winst, 2 gelijk, 7 verlies). Zie `../examen-025-2312/UITSLAG.md`.

**Uitslag: nee, Click Bind is in het algemeen niet beter dan gratis.** Op 22 figuren die niet in de proeven van Click Bind zaten: 6 winst, 3 gelijk, 13 verlies tegen Surface Heat. Wel beter bij figuren uit losse, stijve delen en bij robots.

Alles hier is GEZIEN: zelf gedraaid in Blender 5.3.0 op Linux, met dezelfde maat en grenzen als M27 (`maat.py`, niet veranderd). Op de elf figuren die M27 ook had, komen de cijfers van Click Bind overeen. Een aparte controleur rekende alles na met eigen code en vond geen fout die de uitslag omdraait.

## Tegen Surface Heat
| Soort figuur | Winst | Gelijk | Verlies |
|---|---|---|---|
| Losse, stijve delen (5) | 5 | 0 | 0 |
| Robots (3) | 3 | 0 | 0 |
| Gladde huid (6) | 3 | 2 | 1 |
| VRoid en anime (7) | 1 | 2 | 4 |
| Kleding in lagen (6) | 0 | 0 | 6 |
| Wezens (3) | 0 | 0 | 3 |
| **Alle 30** | **12** | **4** | **14** |
| waarvan nieuw (22) | 6 | 3 | 13 |
| waarvan bekend (8) | 6 | 1 | 1 |

Van de 8 winsten bij losse delen en robots zijn er 4 groot (minder punten op de verkeerde plek: drie KayKit-figuren en Gobot). De andere 4 winnen alleen doordat de huid minder uitrekt.

| Gemiddeld | Surface Heat | Met de hand (voxelkopie) | Click Bind |
|---|---|---|---|
| Goede bot gekozen, alle 30 | 59,4% | 57,3% | 54,9% |
| Goede bot gekozen, 22 nieuwe | 55,1% | 56,7% | 49,2% |
| Extra uitrekken, middelste figuur | 10,7% | 4,9% | 2,4% |
| Meer dan 1% punten zonder gewicht | 0 figuren | 0 figuren | 3 figuren |
| Tijd, middelste figuur | 0,26 s | 3,6 s | 3,5 s |

- Tegen de handmethode uit onze eigen gids (voxelkopie) wint Click Bind op de nieuwe figuren 3 keer, 8 gelijk, 11 verlies.
- Tegen Blenders gewone Automatic Weights: 17 winst, 11 gelijk, 2 verlies van 30. Bij 24 van de 30 liet Automatic Weights meer dan 1% van de punten leeg. "Beter dan de standaardknop" klopt dus wel.
- De tijd is op de cloudcomputer, een figuur tegelijk. De laptop van Thijs is trager (M27: 17 s).

## Waar het misgaat (gemeten, product niet veranderd)
1. **Twee VRoid-figuren (vroid-a, vroid-victoria): meer dan 90% van de punten krijgt geen gewicht.** Blenders berekening mislukt op de grove huid. Voor handen probeert Click Bind dan andere maten, voor het lijf niet. Met een blokje van 12 mm: 0 lege punten, en fout van 66 naar 16% en van 60 naar 9%.
2. **Separate parts gaat vanzelf aan waar het schaadt.** Uitgezet: seed-san van 44 naar 8% fout, mix-clown van 48 naar 19%, mix-zombie van 18 naar 9%, pc-knight van 54 naar 39%. Bij mix-goblin hielp het niet.
Dit is achteraf gezocht op deze figuren. Of een reparatie Click Bind echt beter maakt, moet op andere figuren blijken.

## Hoe hard is dit
- Surface Heat gebruikt toeval. Vier herhalingen gaven op de nieuwe figuren steeds 12 of 13 verlies.
- Met de standaardimport van Blender: 5 winst, 4 gelijk, 13 verlies op de nieuwe. Dan laat Click Bind bij vroid-a en o3de-rin alle punten leeg.
- **Zonder de 7 Mixamo-figuren is het 6 winst, 3 gelijk, 6 verlies.** Daar kan de "maker" Mixamo's eigen automaat zijn (GOK).
- Met een ruimere grens (5% ernaast in plaats van 2) schuift het naar 8 winst, 5 gelijk, 9 verlies. Statistisch is 6 tegen 13 geen hard bewijs. Zeker is alleen: een duidelijk voordeel boven gratis is er niet.
- De winstregel is iets strenger voor Click Bind. Gelijk behandeld wordt het 7, 2, 13 op de nieuwe.
- De maat `tv` in `maat.py` telt een leeg punt als half goed. Niet gebruikt voor het oordeel, cijfer niet overnemen.
- Een houding per figuur. Niet helemaal los van eerder werk: andere VRoid- en Quaternius-figuren zijn wel gebruikt bij het bouwen.

## Waarom de oude cijfers niet te vergelijken waren
75,7% kwam van drie Mixamo-figuren, 75,0% van 102 andere. Op de drie die wij wel op dezelfde manier draaiden (Michelle, Soldier, Xbot): Click Bind 75,7%, Surface Heat 74,0%. Op alle tien figuren met Mixamo-skelet: Click Bind 60,9%, Surface Heat 70,6%.

## Niet gedaan
- De kant-en-klare Surface Heat van de maker: zijn site is hier geblokkeerd. Zelf gebouwd uit zijn openbare broncode (MIT), standaardinstellingen. De knop in een Blender-venster is niet geprobeerd.
- Betaalde hulpmiddelen (Adaptive Auto Skinning, Voxel Heat). SkinReady Lite (gratis tot 15.000 punten) is niet geprobeerd.
- VRoid D en F en de figuren van OpenGameArt: site geblokkeerd. Vervangen door 19 andere.

## Bestanden
`tabel.txt` (alle figuren), `uitslag/` (cijfers per figuur), `figuren.json` (bron en licentie), `meting.py`, `diag.py`, `tel.py` (paden wijzen naar /tmp/w op de cloudcomputer). Modellen staan niet in de repo. Mixamo-figuren en figuren met onbekende licentie: geen beeld naar buiten.
