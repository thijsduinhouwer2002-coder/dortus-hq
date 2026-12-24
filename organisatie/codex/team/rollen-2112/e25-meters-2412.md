# E25 · Hoeveel bezoek is echt? · do 24 dec 2026
1. In de laatste drie weken (2 t/m 22 dec) kwamen er 762 bezoekers op dortus.com; daarvan waren er waarschijnlijk 155 tot 522 echt, en sinds 9 dec 7 tot 17 per dag.
2. Het meeste nepbezoek is waarschijnlijk van automaten en niet van ons: van onszelf zien we er maar een paar per dag, dus E17 schoof te veel op onze eigen controles.
3. MoguLive, YouTube en zoekmachines brachten echte mensen; de tien bezoeken via vrm-dev vrijwel zeker niet.

GEZIEN = in onze bestanden of in broncode gelezen. De verdeling echt, wij, automaat is een GOK met vaste regels. Zonder teken = GEZIEN.
## 1. Wat er binnenkomt, en de patronen
- Amami geeft per dag: pagina, utm, verwijzer, land, browser, apparaat, schermmaat, taal en kliks. Wij gooiden schermmaat weg en bewaarden land en browser alleen in oude versies van `scorebord.md`. Daaruit heb ik 25 van de 26 dagen teruggehaald; 15 dec ontbreekt, en een schermmaat is van geen enkele oude dag te vinden.
- **VS t/m 8 dec: vooral automaten (GOK).** Bezoek uit de VS liep per dag gelijk op met "van bing.com" (samenhang over 25 dagen 0,95; zonder 8 dec 0,90) en met een oude Edge die sinds 2021 niet meer bestaat (0,93). Met het aantal commits van onze cloudsessies was er t/m 8 dec geen samenhang (0,04). Op 27 nov: 34 cloudcommits, 0 bezoekers uit de VS.
- **China, Hongkong, Singapore: automaten (GOK).** 171 van de 429 bezoekers sinds 9 dec, 38 van de 44 op 21 dec; bijna alles Chrome op een laptop.
- **vrm-dev:** onze GitHub-aanvraag stond er 22 dec om 03:35. Om 06:20 waren er tien bezoeken, daarna geen enkele meer, en geen verwijzer github.com. Dat zijn linkcontroleurs (GOK).
- **Wel van onszelf (GOK):** op 3 dec 18 bezoeken via `blender` (normaal 1 tot 3), de dag dat we dat blok live met Playwright testten. Op 8 dec 13 geladen bestanden in de knipper, rond onze eigen test en filmopname. Nederland: 42 bezoekers in drie weken.
## 2. Wat de patch doet (`e25-meters-2412.patch`)
- Nieuw `meters/echt.py`: vier bakken per dag, met acht zichtbare regels. Nederland telt als wij. De VS is "niet te zeggen" en telt alleen in de bovenkant. Bovenaan `bronnen.md` komt een blok met echt, wij en automaat.
- `meters/land.csv` bewaart land per bron, verwijzer en pagina. Geen losse bezoekers, steden of schermen in de repo; kleine landen heten samen "overig".
- Weigert Amami het landfilter of geeft het een half antwoord, dan slaat het script die dag niet op.
- 22 nieuwe toetsen slagen, ook op echte oude dagen; de 38 bestaande slagen ongewijzigd. **Niet getest met de echte sleutel:** die zit alleen in de workflow.
## 3. Voorkomen: stappen voor de hoofdchat
1. Patch plaatsen: `git apply organisatie/codex/team/rollen-2112/e25-meters-2412.patch`, dan `python meters/echt_test.py`. Vandaag nog: Amami bewaart 7 dagen, 18 dec valt als eerste weg.
2. Workflow Bronnen met de hand starten en `meters/echt.md` lezen. Goed als er dagen met methode "sessie" staan. Hij haalt twee dagen per run: start hem vandaag drie keer.
3. In Chrome op de HP en op de laptop, per profiel een keer: open https://dortus.com/ en voer uit `localStorage.setItem('umami.disabled','1'); localStorage.getItem('umami.disabled')`. Er moet '1' uitkomen. Het meetscript heeft deze schakelaar al; de site hoeft niet te veranderen. Getest met hun script in Node: zonder 2 berichten, met 0.
4. Regel 22 voor `agentregels.md`: "Open dortus.com nooit in een browser zonder schakelaar. curl telt niet mee. In Playwright eerst: `context.add_init_script("localStorage.setItem('umami.disabled','1')")`." Doe dit ook in `regisseur-70/webtool_opname.py` als die film ooit opnieuw draait.
Een telefoon of een privévenster zonder schakelaar blijft meetellen; dat vangt de regel voor Nederland op.
## 4. Opnieuw gerekend
| Periode | Bezoekers | Echt | Per dag | Wij | Automaat | Niet te zeggen |
|---|---|---|---|---|---|---|
| 2 t/m 8 dec | 333 | 59 tot 288 | 8 tot 41 | 18 | 27 | 232 |
| 9 t/m 22 dec | 429 | 96 tot 234 | 7 tot 17 | 24 | 171 | 154 |
| laatste 7 dagen, 16 t/m 22 dec | 229 | 32 tot 87 | 5 tot 12 | 9 | 133 | 58 |

**Drie echte bronnen sinds 9 dec:** YouTube 25 bezoeken, MoguLive 18 (met 17 Japanners op 14 dec), Google en DuckDuckGo samen 14. Bing telt niet mee.
## 5. Klopt E17 nog?
- **Blijft staan:** MoguLive als beste tip, BlenderNation in november (45 met verwijzer), winkels als plek waar gekocht wordt, en de Japanse Short van 5 dec die niet de beste was (24 bezoeken, 5 Japanners). De drie januaridoelen hoeven niet om.
- **Aanpassen:** "vooral onszelf" wordt "vooral automaten, en deels onszelf". "15 echte mensen per dag" (M42) ligt dicht bij de bovenkant.
- **Koopkliks lijken beter:** 10 Pro-kliks op 96 tot 234 echte mensen is 4 tot 10 per 100, niet 2,2. Alleen als die kliks zelf echt zijn; dat zien we niet.
- **Doe er iets mee:** beoordeel een bron pas als `land.csv` gewone landen laat zien, en tel bezoek in de eerste uren na het plaatsen van een link niet als succes.
