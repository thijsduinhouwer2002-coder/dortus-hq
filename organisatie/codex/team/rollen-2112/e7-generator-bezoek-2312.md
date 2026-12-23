# E7 · Welk van de vier programma's trekt vanzelf bezoek? · wo 23 dec 2026 · CONCEPT, niets geplaatst
Register: Maze Gift, Name Dragon en Spin Name gevonden als betaald product afgekeurd of wachtend; "mag weggever zijn". Dit stuk gaat alleen over gratis bezoek, dat besluit blijft staan.
**Uitslag: het doolhofdoosje (Maze Gift) heeft de beste kans, maar die kans is klein.** Verwachting na drie maanden 1 tot 5 bezoekers per dag extra (GOK). Geen van de vier lost ons bezoekgat alleen op. Reden voor nummer 1: het is het enige van de vier waarbij mensen naar het programma zelf zoeken én een makkelijke webpagina met 3D-beeld niet te vinden was.

GEZIEN = zelf opgehaald 23 dec. DERDEN = zoekfragment of cijfer van een ander. GOK = schatting. Google-suggesties (en, us) tonen dat een zin wordt ingetikt, niet hoe vaak. Google zelf niet geopend (robots.txt sluit zoeken uit); "bovenaan" komt uit WebSearch en is dus niet de echte Google-volgorde. Zoekvragen: 14 van 15.

## Rangorde
| # | Programma | Wat men intikt (GEZIEN) | Wie er nu staat | Vraag | Kans (GOK) |
|---|---|---|---|---|---|
| **1** | **Maze Gift** | puzzle box generator, maze puzzle box generator, maze box generator, maze box maker, cylinder maze generator, money maze puzzle box 3d print, 3d printed puzzle box for money | [me.uk](https://www.me.uk/puzzlebox/): gratis en compleet, lastig scherm. Verder vooral losse modellen | hieronder | **5 op 10** |
| 2 | Name Dragon | articulated dragon generator, articulated dragon maker, articulated name generator, flexi maker free, flexi animal generator. "Dragon with name": 0 | CuteFlexiMaker (betaald) en [PrintPal](https://printpal.io/tools/flexi-model-creator): zegt gratis, maar het eigen blog noemt een abonnement voor de download (DERDEN) | draken: 504.660 downloads bij 50 modellen (GEZIEN) | 4 op 10 |
| 3 | Flick Maker, met roos | collapsible sword 3d print (ook: free, stuck, settings), collapsible sword stl free. "Sword generator", "sword stl generator", "collapsible rose 3d print": 0 | Printables, Thangs, MyMiniFactory: honderden kant en klare bestanden, veel gratis | zwaarden: 252.138 downloads bij 46 modellen (GEZIEN) | 3 op 10 |
| 4 | Spin Name | "spinning name 3d print", "spinning name keychain", "name gears 3d print": alle 0. "Spinning name" gaat over draairaden | [gratis naamhanger die draait](https://www.printables.com/model/437653) | die naamhanger haalde 4.811 downloads sinds 2023 (GEZIEN door C1); geen verse vraag gevonden | 1 op 10 |

**Waarom niet het zwaard, met veel meer downloads dan het doosje?** Daar zoekt men een bestand, en dat vindt men op Printables. Het zwaard hoort dus eerst als gratis bestand dáár. Op onze site past wel een hulppagina bij "collapsible sword 3d print stuck": dat wordt ingetikt, en de antwoorden staan nu verspreid in reacties op [Thangs](https://thangs.com/designer/3dprintingworld/3d-model/Sword-Saber%20Test%20Print-23601/discussions) (DERDEN). Pas doen met een oplossing die een tester bevestigt.
**Waarom niet de draak?** De zoekwoorden zijn groter, maar de bezoeker verwacht een mooie draak of een dier naar keuze. "Flexi maker" is bovendien sterk gekoppeld aan de naam van een ander. Wint onze draak de blinde proef, dan schuift hij naar 1.

## Doolhofdoosje: bewijs voor en tegen
- **Voor, gebruik:** het gratis model [3489644](https://makerworld.com/en/models/3489644) op MakerWorld werd 671 keer aangepast sinds 25 okt, ruim 11 keer per dag (GEZIEN door de hoofdchat, `onderzoek-doosje.md`). De maker van me.uk schreef in december 2018 dat om de een à twee minuten iemand een eigen doolhof maakte ([bron](https://www.revk.uk/2018/12/amazing.html), eigen opgave, oud en rond kerst).
- **Voor, wat gebruikers missen:** me.uk heeft rond 40 invulvelden, waarvan de namen losse letters zijn, en geen 3D-beeld (GEZIEN). Ik haalde er één doosje met EMMA op: STL van 5,8 MB in 4 seconden, dus het werkt gewoon. Een [gebruiker](https://www.apalrd.net/posts/2021/christmas_mazes/) vond de standaardmaat te smal voor vingers, moest zelf uitzoeken welke hoogte bij dollarbiljetten past, en zette een doosje verkeerd in elkaar (GEZIEN). Ons scherm toont de route.
- **Voor, verkooprecht:** me.uk eist naamsvermelding of £10 per verkochte print (GEZIEN). Dat is de enige duidelijke haak naar een betaalde versie.
- **Tegen, vraag is oud:** "maze gift" op Printables: 39 modellen, 5.869 downloads, waarvan 28 uit de laatste twaalf maanden met samen maar 851 (GEZIEN). Het aanbod groeit sneller dan de vraag.
- **Tegen, seizoen:** kerst is voorbij. Verjaardag, diploma en geldcadeau blijven; november is de grote kans.
- **Tegen, tempo:** [madegooddesigns.com](https://madegooddesigns.com/tools/) heeft 111 gratis pagina's met "3d" in het adres, ook een [plat doolhof](https://madegooddesigns.com/tools/3d-printed-maze/) en een cadeaudoos, geen doolhofdoosje (GEZIEN). Die kunnen het zo toevoegen.
- **Tegen, wij:** dortus.com heeft al negen gratis printhulpjes onder `/tools/` en toch rond 15 bezoekers per dag. Een pagina alleen is dus niet genoeg; er moet een gratis model op Printables en MakerWorld naar wijzen.

## Eerst repareren
1. De pagina geeft nu een bestand zonder dat precies die naam is nagekeken: `checkModel` draait alleen in de tests (gevonden door E6). Eerst inbouwen.
2. Niet beperken zoals `verdienmodel.md` voorstelt (één maat, één makkelijk doolhof): gratis is elders al compleet, dan verliest onze gratis versie. Advies: één doosje tegelijk helemaal gratis. Betaald is pas verkooprecht en wat elders niet kan.
3. Het doolhofnummer staat nu niet in beeld, er is alleen een knop "New maze" (GEZIEN in `src/ui/app.ts`). Laat het zien en maak het in te vullen, anders klopt het kopje "They can't open it" hieronder niet.

## Paginaconcept (nog keuren) · adres `/tools/maze-puzzle-box/`
**Titel:** Maze Puzzle Box Generator: Free STL With Your Name
**Beschrijving:** Type a name, pick how hard the maze is, and download a puzzle gift box for your 3D printer. Free, in your browser, no account.
**H1:** Make a gift box they have to solve
**Intro:** Type their name and put cash, a gift card or a small present inside. The lid only comes off when they find the way through the maze.
**[het programma, meteen in beeld, met EMMA ingevuld]** Knop: **Download free STL**
**H2: What you get for free** · The box and the lid in one STL file · Their name on the box, up to 20 characters · A short message on top · Easy, medium or hard, and a new maze whenever you want one · Your own size · No account and no watermark
**H2: How it works** · 1. Type a name and choose a maze. 2. Watch the lid move through the maze in the preview. 3. Download, print both parts, put the gift in and close it.
**H2: What size do I need for money?** · A US bill is 66 mm wide, so rolled up it goes in a box with an inside height of 70 mm or more. A 50 euro note is 77 mm wide: choose 80 mm or more. For a flat gift card (54 x 86 mm), set the width to 56 mm and the height to 90 mm.
**H2: Will the lid fit on my printer?** · Every printer is a little different. Make a short box first, with the height at 40 mm. Lid too tight? Raise "Gap between parts" by 0.05 mm. Too loose? Lower it. Don't scale the file in your slicer, because that changes the gap too.
**H2: They can't open it. Now what?** · Keep the maze number. Enter it here again with the same size and difficulty, and the preview shows the way out.
**H2: Can I sell the boxes I print?** · The free version is for yourself and for gifts. Want to sell your prints? **[knop: See the seller version, `utm_source=maze-tool`; geen prijs, Thijs beslist; pas tonen als het product en de licentie bestaan, tot die tijd dit hele kopje weglaten]**
**Onderaan:** links naar Hinge box en Fit test op `/tools/`. Geen printfoto en geen zin over printen door ons zolang die er niet is.

## Meten en stoppen (GOK)
Tel bezoek en klikken op Download met eigen `utm_source` per plek, en kijk in Search Console naar vertoningen op "puzzle box generator". **Na 28 dagen:** 100 downloads of 300 vertoningen = door, en in oktober klaarzetten voor kerst. Onder 20 downloads én 50 vertoningen = laten staan en niets meer bijbouwen.
**Niet gekeken:** echte Google-volgorde, zoekaantallen, MakerWorld en Thingiverse zelf, Printables-reacties (403, gestopt). E4, E5 en E8 hadden bij het schrijven nog geen uitslag op het prikbord.
