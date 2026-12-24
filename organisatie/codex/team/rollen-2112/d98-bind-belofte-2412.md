# D98 · Click Bind: nieuwe belofte en volgorde · do 24 dec 2026
**Voor Thijs.** De pagina zegt nu eerst wat je krijgt (je figuur beweegt), dan of het bij jouw figuur past, en pas daarna alle cijfers. Alles is concept: niets live, niet gekeurd, en **niet in een browser gezien**. Of het meer verkoopt, weten we pas na plaatsen.
Register: bestaand product. GEZIEN = zelf gelezen of gedraaid, GOK = schatting.

## 1. De huidige pagina, gelezen door iemand met de foutmelding (oordeel, geen bezoekersmeting)
**In vijf seconden snapt hij:** dit gaat over mijn fout (kop en beeld), er is een knop, $14.99.
**Wat hem tegenhoudt:**
1. De kop belooft minder schilderen, niet een figuur dat beweegt.
2. "Werkt het bij mijn soort figuur?" staat pas in de vragen onderaan.
3. Tussen het bewijs en de koopknop staan drie dichte alinea's met cijfers, met "You do not pay for a closer match" erin.
4. De knop in Blender is nergens te zien; de stappen staan onder de prijs.
5. De tweede grote knop bovenaan is Japans; een gratis eerste stap ontbreekt daar.

## 2. De kop: niet letterlijk die van E45
Nieuw: **"Bone Heat Weighting failed? One click can get your character moving."**
- "One click, and your character moves" klopt nog niet: 45 van 98 bruikbaar. E45 legde zelf de grens op 54 van de 90 waar Automatic Weights faalt; 0.2.4 haalt er 39. Haalt een volgende versie die grens, dan mag "can get" weg.
- "Bone Heat Weighting" en niet "Automatic Weights", want die woorden staan op zijn scherm.

## 3. Nieuwe volgorde (`d98-bind.patch`, basis site f5670e1, nieuwer dan check-live; een bestand)
Kop, beeld, direct "It won't save every model" (45 van 98) met links naar de gratis check en de gids, een koopknop en "Will it work on mine?" > arm omhoog > stappen, met **kopie maken als stap 1** en voor het eerst het paneel in beeld > soorten figuren en wat het niet kan > prijs > gratis wegen > hele proef > games, bundel, vragen.
Alle cijfers van D56 staan er nog, ook die van de gratis wegen en de acht eigen figuren. BOOTH is een tekstlink geworden onder de koopknop, met dezelfde meetlink.

## 4. Winkels (concept, zelfde kop en volgorde)
- `ontwerp/winkelset/bind-hoofdbeeld/superhive-beschrijving-d98.html`; `superhive-faq.txt` blijft zoals hij is.
- `ontwerp/winkelset/teksten/gumroad-bind-klaar-d98.html`, gemaakt vanaf de live tekst. Vervangt nr 1 tot 12 en 14 van `d56-gumroad-2412.txt`; nr 13 (Summary) en de bundel blijven gelden. Kijk na het plakken of de twee beelden er nog staan.
- **Haast, los van dit voorstel:** Gumroad zegt nu nog "Yes: anime-style characters like VRoid avatars" (GEZIEN met curl, 24 dec). In onze proef was dat 4 van 13. De D56-teksten staan daar nog niet.

## 5. Zodra 0.2.5 uit is (oude gewichten in een kopie van de mesh)
Site: `d98-bind-025.patch`, bovenop d98-bind.patch (verkooppagina, hulppagina, perskit). Winkels: `d98-bind-025-winkels.txt`, zeven wissels en "wat is nieuw". **Pas na ALLES GOED van draai_025.py en met de nieuwe zip in de winkel.** BOOTH heeft 0.2.3 en houdt "maak een kopie". Kop en cijfers blijven gelijk.

## 6. Gecontroleerd
- `d57-controle.py links`, met en zonder 0.2.5: 174 pagina's, 5583 interne links, 0 fouten, testcijfers staan er nog. Beide patches passen na elkaar.
- Html van site en winkels sluit goed, geen gedachtestreepjes, geen "better than free" of "in seconds". Elk getal in de winkelteksten komt uit de D56-stukken, de vorige winkeltekst of de live Gumroad-tekst.
- Niet gedaan: browser, telefoon, keuring. Bekijk op 360 breed of de koopknop niet te ver zakt door het eerlijke blok erboven.

## 7. Voorstel voor de hoofdchat
Eerst Gumroad (daar staat iets wat niet klopt), dan de site. Meet per knop in Umami: `koop-gumroad-bind` met plek hero, prijs of onder.
