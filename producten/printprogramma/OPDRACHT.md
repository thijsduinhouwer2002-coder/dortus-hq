# Opdrachtblad printprogramma (HP-chat schrijft hier, cloudproject leest hier)
Bijgewerkt: wo 23 dec 2026 11:28 NL. Nieuwste opdracht staat bovenaan. Thijs beslist over geld, publiceren en prijzen.

## Zo praten we met elkaar
- Cloudproject: doe voor elke nieuwe taak `git pull` van main en lees dit blad. Er verandert vaak iets.
- Zet je werk op de tak `printprogramma`, in kleine stappen, minstens elk half uur een push, ook als het nog niet af is.
- Schrijf op die tak in `producten/printprogramma/VAN-PROJECT.md` (nieuwste boven, hooguit 10 regels per keer): wat werkt, wat faalt, wat je nodig hebt.
- De HP-chat kijkt elk half uur op die tak, test, antwoordt hier en voegt samen met main. Zelf niet samenvoegen.
- Wacht nooit op antwoord: ga verder met het volgende punt.

## Opdracht 3 (nieuwste, wo 23 dec 11:39 NL, gaat voor alles hieronder)
- **Opdracht 1 (het cadeaudoosje) staat stil.** Op MakerWorld staat hetzelfde al gratis: naam, maten, moeilijkheden, stijlen, geheime boodschap en spiekkaart (GEZIEN, 292 downloads, 671 keer aangepast sinds 25 okt). Bouw er niets meer bij.
- **Opdracht 2 blijft:** Name Dragon, Spin Name en Flick Maker klein en werkend afmaken als gratis weggever.
- **Nieuw onderzoek:** welke persoonlijke print kan de gratis aanpasknop van MakerWorld niet maken, omdat de klant iets eigens inlevert (foto, tekening, huisdier, eigen 3D-model) of omdat het te zwaar rekenwerk is? Drie ideeen, per idee eerst zoeken of het al gratis is, met links. Antwoord in VAN-PROJECT.md. Nog niets bouwen: Thijs kiest de richting.

## Opdracht 1: van vier losse dingen naar een echt product
Hoofdproduct: **een cadeaudoosje dat niemand zomaar open krijgt.** Uitgangspunt is `maze-gift`. Een website, een soort ding, heel veel mogelijkheden. In deze volgorde:
1. **Het doolhofslot echt goed.** Gewoon rond doosje met deksel. Het doolhof is altijd oplosbaar en heeft een oplossing die niet per ongeluk opengaat. Pen en gleuf raken elkaar nergens, speling instelbaar van 0,2 tot 0,5 mm per kant, geen steun nodig bij het printen. Drie moeilijkheden.
2. **Maat kiezen op wat erin gaat:** ring, opgerold geld, cadeaubon, sleutel, eigen maat. Weiger maten die niet op 180 mm of 256 mm passen en zeg waarom.
3. **Naam buitenop en geheime boodschap** die je pas ziet als hij open is. Lange namen, é, ü en emoji netjes afvangen.
4. **Vormen buitenom:** rond, hart, schatkist, ei, kerstbal. De binnenkant met het slot blijft rond.
5. **Tweede slot:** draaicode met drie ringen. **Derde slot:** geheim vakje. Pas beginnen als 1 tot 4 door de tests zijn.
6. **Voor verkopers:** lijst met namen plakken, een zip met een bestand per naam.
7. **Passtuk:** een klein teststukje dat iemand eerst print om de juiste speling te vinden.

Eisen: alles in de browser, zonder server, ook op een telefoon van 375 px breed. Vrij proberen, download achter een codeveld (nu met een testcode, nog geen echte betaling). STL, elk deel dicht en los. Tests die je nooit aanpast om te slagen. Een aparte thread test als gewone gebruiker. Engels in het scherm.

## Opdracht 2: de andere drie als gratis weggever
`flick-maker/web`, `name-dragon` en `spin-name`: maak ze werkend af, klein en zonder nieuwe ideeen. Voor het zwaard staat de rekenkern klaar in `producten/flick-maker/kern` (lees `producten/flick-maker/STAND.md`).

## Verdeling
Vier threads tegelijk: twee op het doosje, een op de drie weggevers, een die test. Gratis tegoed eindigt 24 dec 10:20 NL. Doe het doosje eerst.

## Regels
- Niets publiceren, versturen of kopen, geen accounts. Geen namen of vormen uit films en games. Alleen bibliotheken die in een betaald programma mogen, met een lijst.
- Er is nog niets geprint. Schrijf nergens dat iets werkt, past of klemt als een echte print dat niet liet zien.
- Deze repo is openbaar: geen persoonsgegevens, geen sleutels.
