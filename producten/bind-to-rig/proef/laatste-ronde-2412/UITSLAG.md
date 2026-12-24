# Laatste ronde Click Bind: grens niet gehaald, dus stoppen met bouwen · 24 dec 2026
**Click Bind herkent losse delen nu meestal zelf en wordt daar duidelijk beter van, maar haalt de vooraf vastgelegde grens niet.** Alles GEZIEN, zelf gedraaid in Blender 5.3.0. De grens (`GRENS.md`) stond vast voordat er iets gebouwd was. Code, maat en figurenlijst zijn bevroren voor de eerste meting (`BEVROREN.txt`). `maat.py` van M27 is niet veranderd.

| Grens vooraf | Nodig | Gehaald | Goed? |
|---|---|---|---|
| Genoeg stijve figuren en makers | 16 van 6 makers | 21 van 8 makers | ja |
| 1. Winst tegen Surface Heat | minstens 60% | **10 van 21 (48%)** | **nee** |
| 2. Verlies tegen Surface Heat | hooguit 15% | **4 van 21 (19%)** | **nee** |
| 3. Makers waar we vaker winnen dan verliezen | minstens twee derde | 6 van 8 | ja |
| 4. Andere figuren slechter dan 0.2.5 | hooguit 1 | 0 van 13 | ja |

Alle vier moesten kloppen. **Oordeel: stoppen.** Er komt geen tweede poging.

## Correctie van 01:00: de telregel was scheef
**Click Bind moest bruikbaar zijn om te winnen, Surface Heat niet.** Zo stond het in de grens van M27, en daar was het bedoeld als strenge drempel voor ons. Ik gebruikte dezelfde telling ook om te zeggen wie beter is. Dat was fout: het telde in ons nadeel. Een beoordelaar zonder voorgeschiedenis, met verborgen namen, kwam op hetzelfde uit.

Alle 98 figuren van 69 makers (Click Bind 0.2.4 tegen Surface Heat):

| Telling | Winst / gelijk / verlies | Waar is dit eerlijk voor? |
|---|---|---|
| Oude, scheve regel | 33 / 16 / 49 | alleen als strenge drempel, niet als vergelijking |
| **Wie zit dichter bij het origineel** | **44 / 5 / 49** | wie is beter, goed of slecht |
| **Winst telt alleen als de winnaar bruikbaar is** | **33 / 50 / 15** | hoe vaak heeft een klant er echt iets aan |

| Bruikbaar van de 98 | Aantal |
|---|---|
| Click Bind 0.2.4 / 0.2.5 / nieuwe code | 45 / 55 / 62 |
| Voxelkopie (met de hand) | 40 |
| Surface Heat | 30 |
| Automatic Weights | 8 |

Op 0.2.5 en de nieuwe code is deels bijgesteld met 64 van deze figuren. Eerlijk vergelijken kan alleen op de laatste 34: bruikbaar 13 / 16 / **18**, voxelkopie 12, Surface Heat 6.

**Wat dit betekent:** het is een ruil. Click Bind rekt de huid minder uit, Surface Heat zet meer punten op de goede plek. Tellen we uitrekken minder streng (20% in plaats van 10%), dan is het 48 tegen 48 voor 0.2.4. Met een stem per maker is het voordeel van 0.2.4 niet meer hard. "Beter dan gratis" mag dus niet, "slechter dan gratis" ook niet.

**Verandert het oordeel over de grens? Nee, maar het scheelt minder dan het leek.** De 21 stijve figuren met de nieuwe code:

| Telling | Uitslag | Winst minstens 60% | Verlies hooguit 15% |
|---|---|---|---|
| Vastgelegde regel | 10 / 7 / 4 | nee (48%) | nee (19%) |
| Zelfde regel voor allebei | 10 / 11 / 0 | nee (48%) | ja (0%) |
| Dichter bij het origineel | 17 / 0 / 4 | ja (81%) | nee (19%) |

Alle tellingen staan in `hertelling.txt` (script `hertel.py`).

## Tegen het gratis Surface Heat, per versie (oude, scheve regel)
| Winst / gelijk / verlies | 0.2.4 (nu te koop) | 0.2.5 (concept) | Nieuwe code |
|---|---|---|---|
| Losse, stijve delen (21) | 7 / 3 / 11 | 8 / 4 / 9 | **10 / 7 / 4** |
| Andere figuren (13) | 4 / 2 / 7 | 7 / 2 / 4 | 7 / 2 / 4 |

- **Nieuwe code tegen 0.2.5:** op de 21 stijve figuren 12 beter, 9 gelijk, 0 slechter. Op de 13 andere precies gelijk.
- **Bruikbaar resultaat bij de 21:** nieuwe code 10, 0.2.4 en 0.2.5 allebei 8, Surface Heat 3, de handmethode (voxelkopie) 4. "Gelijk" betekent hier dus vaak: allebei niet goed genoeg.
- **Surface Heat zonder hulpbotten:** zelfde stand bij de stijve figuren, 10 / 7 / 4.
- **Tegen de handmethode (voxelkopie):** 8 / 12 / 1 bij de stijve figuren, 4 / 6 / 3 bij de andere.
- **Tijd, middelste stijve figuur:** Surface Heat 0,3 s, nieuwe code 4,0 s.

## Wat de nieuwe code doet
1. **Herkennen:** na het beschermen van losse delen kijkt hij hoeveel gewicht van elk stuk aan een enkel bot hangt. Is dat gemiddeld minstens 70%, en zijn er minstens 8 stukken, dan is het een figuur uit losse delen.
2. **Stijf maken:** elk los stuk draait dan met precies een bot mee. Een bol om de schouder of heup volgt de arm of het been.

Hij herkende 17 van de 21 stijve figuren. Van de 13 andere zag hij er 1 ten onrechte als losse delen (kk-large). Dat maakte de uitslag daar niet slechter.

## Waar het misgaat
- **rl-atlas, rl-aether, rl-vanguard, rl-titan** (een maker): niet herkend. De waarde bleef tussen 24 en 30%. Drie van de vier zijn verlies. Oorzaak niet uitgezocht.
- **Verkeerde keuze van bot:** bij de vier robots van AngKaiJie, br-magician, br-hexweaver en br-golem herkent hij het wel, maar staat nog 24 tot 59% van de punten verkeerd. Stijf aan het verkeerde bot blijft fout.
- **neon-robot:** verlies, 19 tegen 12% verkeerd.

## Op de 64 oude figuren
Daar is op bijgesteld, dus dit is **geen bewijs**: 10 beter en 1 slechter (pc-knight) dan 0.2.5.

## Tests en wat niet getest is
- `herstel_025.py` met twee nieuwe proeven: nieuwe code 6 van 6, 0.2.5 haalt 5 van 6. `codex.py` 13 van 13, `fouten.py` goed. In Blender 5.3.0 en 4.2.0.
- **Niet getest met de nieuwe code:** het paneel als geïnstalleerde extensie, Ctrl+Z en F9 met venster, en de standaardimport van Blender.
- De nieuwe code zit **niet** in het product. Hij staat klaar in `herkenning.patch`, bovenop het concept 0.2.5.

## Kanttekeningen
- De figuren van een maker lijken op elkaar. De vier van AngKaiJie delen een lijf, de vier van LTroya een skelet.
- Een houding per figuur. Surface Heat is zelf gebouwd uit de openbare broncode, en gebruikt toeval: een tweede keer kan een figuur iets anders uitvallen.
- br-golem zat net boven de grens van "bruikbaar" (27,3% verkeerd, 25 mag). Zelfs met die erbij waren het 11 van 21, en 13 was nodig.
