# Split Pro: plakkaart voor de hoofdchat (#1100)

Code: repo dortus, tak `webtool-split-pro` (gebaseerd op `webtool-meten-3mf`, dus die eerst of samen mergen).
Prijs: **$19 eenmalig** (Thijs 7 dec ±19:55, bord).

## Wat Pro nu doet (GEZIEN, eigen test 7 dec)
- Gaten voor schijfmagneten in plaats van pennen (diameter en hoogte zelf kiezen, standaard 6 x 2 mm; gat = magneet + 2x speling, diepte magneet + 0,2 mm, aan beide kanten van elke snede). Twee magneten per snijvlak waar ze passen (wand ertussen minstens 2,2 mm), zodat een deel niet kan draaien; past er maar één, dan meldt de pagina en de README dat die verbinding kan draaien (nakeuring #1106).
- Elk deel op zijn grootste vlakke kant gelegd (na een snede bijna altijd het snijvlak).
- Zwaard 1030 mm op A1: 5 delen, 4 magneetparen, alle STL's waterdicht (trimesh), bodemvlak deel 1 van 7 naar 976 mm2.
- Gratis rechte snede met pennen werkt als voorheen (5 delen, 5 pennen).
- Nog niet: nummers graveren, zelf naden kiezen. Die blijven "In Click Cuts for Blender".

## Stap 1: product aanmaken op Gumroad (alleen hoofdchat, account van Thijs)
- Naam: `Split Pro: STL splitter in your browser`
- URL-slug: `split-pro` (de koopknop wijst al naar duinhouwer8.gumroad.com/l/split-pro)
- Prijs: $19, geen "pay what you want".
- **Generate a unique license key per sale: AAN** (Content > License key).
- Inhoud (de koper krijgt geen bestand, alleen de code): een tekstje "Your license key is above. Open https://dortus.com/tools/split/?utm_source=gumroad-receipt, click 'I have a license key', paste it, done."
- Beschrijving (Engels):

  > Split Pro unlocks two extras in the free STL splitter on dortus.com/tools/split/:
  > - Holes for disc magnets instead of pins. Pick your magnet size; the tool puts matching holes on both sides of every cut, two per cut where they fit so parts cannot turn, and tells you how many magnets you need.
  > - Every part laid on its biggest flat face, ready for your slicer.
  >
  > Everything still runs in your browser. Your model is never uploaded. One payment, no subscription.
  > Every printer is different: print two small parts first and check that a magnet fits.
  > Want part numbers engraved on the cut faces and your own cut lines? That is Click Cuts for Blender.

## Stap 2: productId in de code
Na aanmaken: Gumroad toont bij License key een **product_id**. Zet die in `tools/split/pro.js`: `productIds: ["<id>"]`. Pas dan verschijnt het Pro-vak op de live pagina (zonder id blijft het verborgen, dus mergen kan veilig vóór het product bestaat). Daarna één keer testen met een echte code (100% korting-code voor Thijs zelf) en kijken met curl dat de pagina 200 geeft.

## Hoe het slot werkt
- De pagina vraagt Gumroad rechtstreeks: `POST https://api.gumroad.com/v2/licenses/verify` met product_id en licentiecode. Gumroad staat dat toe vanuit de browser (CORS `*`, GEZIEN met curl 7 dec). CSP van de pagina staat api.gumroad.com toe.
- Teruggestort, chargeback of dispuut: slot gaat weer dicht bij het volgende bezoek.
- De code wordt alleen in de browser van de koper bewaard (localStorage). Geen server, geen account.
- Op localhost werkt testcode `TEST-SPLIT-PRO` (alleen voor onze tests, werkt niet op dortus.com).
- **Eerlijk nadeel:** het slot zit in de browser. Iemand die JavaScript kan aanpassen, kan het omzeilen. Voor $19 vind ik dat acceptabel; een eigen server kost geld en onderhoud. Wil Thijs het dichter, dan is dat een aparte beslissing.

## Na live: twee teksten bijwerken (zelfde tak of later)
- FAQ "Can I choose where it cuts, or add magnets?" noemt magneten nu alleen bij Click Cuts; na live toevoegen: "Split Pro adds magnet holes in this tool."
- De printerpagina's (bambu-lab-a1-mini, creality-ender-3, prusa-mk4) hebben nog geen Pro-vak.

## Meten
- Koopknop: `utm_source=splittool&utm_medium=pro-koop&utm_campaign=tools-split` (Gumroad > Analytics > Links).
- Amami-events: `koop-gumroad-split-pro`, `pro-ontgrendeld`, `pro-code-fout`; `split-klaar` krijgt `pro` (uit, magneet, plat, magneetplat).
