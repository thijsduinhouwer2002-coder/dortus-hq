# Kapitein Vindbaarheid: dossier

## Meter
Onze plek in de zoekresultaten van elke winkel, op de termen waarop kopers zoeken. Bron: `meters/zoekplek.md` (elke ochtend vanzelf in de workflow Meters, `meters/zoekplek.py`), historie `meters/zoekplek.csv`. Termen staan in `TERMEN` bovenaan het script, gekozen uit `commercie/vindbaar/2026-12-08-*.md`.

## Stand (nulmeting di 8 dec 23:15 NL, GEZIEN, na de nieuwe teksten van die avond)
85 metingen in 10 winkels; wij gevonden bij 30, top 3 bij 14, onbekend bij 25.
- Goed: Blender Extensions 1 op ball joint, joints, figure; itch 1 op blender joints, ball joint blender, blender addon 3d print; Superhive 1 op action figure, 2 op ball joint; BOOTH 2 op 「blender アドオン 3Dプリント」 en 「VRoid 3Dプリント」; Printables 1 op vroid, 2 op ball joint tolerance.
- Slecht: itch Click Cuts niet in top 54 op split stl, stl splitter, 3d print too big; Superhive Pro niet in top 47 op 3d print; Superhive split-termen leeg (Click Cuts nog in review sinds 27 nov); BOOTH niet in top 60 op 可動フィギュア, Blender addon, 3Dプリント; Gumroad Discover nergens (dicht tot $100 saldo).
- Let op: Printables 'dummy 13 grip' zakte van 1 naar 4 na de nieuwe titel ("Tighter Joints" in plaats van "Grip Joints"); 'dummy 13 joints' bleef 10. Bewuste ruil, volgen.
- Onbekend: Thingiverse (zoek-API eist sleutel), Cults3D (Cloudflare), DuckDuckGo (202 op de HP; op de GitHub-runner misschien wel), Bing (geeft curl onzin-uitslagen; bron is Bing Webmaster Tools bij Thijs). Printables blokte de HP na een losse proef om ±23:30 (Cloudflare); de runner heeft een ander adres.

## Hypothese
Kopers vinden ons niet op de woorden die ze echt tikken, omdat die woorden niet in titel, korte tekst of beschrijving staan (itch: "STL"; Superhive: "3d print" als tag; BOOTH: "Blender addon", "球体関節"). Woord erbij zetten brengt ons in de set; daarna beslissen verkoop en ♡.

## Wat loopt
- Plaatsrij `commercie/plaatsrij/2026-12-09-vindbaar.md`: 3 kansen (itch Click Cuts, Superhive Pro, BOOTH Pro en gratis), GEKEURD door keurder-agent 8 dec. Wacht op de hoofdchat.

## Klaar
- 8 dec: `meters/zoekplek.py` gebouwd, in `.github/workflows/meters.yml` gehangen (na meet.py, faalt zonder de rest te stoppen), nulmeting gedraaid.

## Volgende 3 stappen
1. Na plaatsen: zoekplek van 10 dec naast de nulmeting leggen per geplaatst veld; terugval als een top-3-plek zakt (staat per item in de plaatsrij).
2. Gratis Click Cuts Lite / BedSplit Lite-patroon: BedSplit Lite staat op 1 bij drie Click Cuts-termen op itch. Een gratis Lite-pagina op itch is een nieuw product: voorstel aan de hoofdchat met de cijfers.
3. Split Pro buiten dortus.com vindbaar maken: geen itch-pagina (404), Gumroad Discover dicht. Meten of DuckDuckGo op de runner werkt; anders een andere openbare bron zoeken voor de plek van dortus.com/tools/split/.

## Overdracht aan de cloud-kapitein (8 dec 23:55 NL)
- Werkt alleen met curl. Lokaal draaien: `python3 meters/zoekplek.py --winkel "itch.io"` (droog, schrijft niets); de volle meting doet de workflow Meters elke ochtend. Hem niet vaker dan nodig volledig draaien: Printables en DuckDuckGo blokken bij veel verzoeken.
- Stap 1 hangt af van de hoofdchat: kijk onderaan `commercie/geplaatst.md` welke items uit `commercie/plaatsrij/2026-12-09-vindbaar.md` live staan, en vergelijk alleen die termen in `meters/zoekplek.csv` (nulmeting 2026-12-08 23:1x tegen de nieuwste datum).
- Werkers: hooguit 2 tegelijk, keurder apart (skill `keuren`).
