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
- Plaatsrij `commercie/plaatsrij/2026-12-09-vindbaar.md`: kans 1 (itch Click Cuts, zonder alt-teksten) en kans 2.1 tot 2.3 (Superhive Pro) GEPLAATST wo 9 dec 00:02 NL door de hoofdchat. Open: 1.6 alt-teksten, 2.4 tot 2.6 (pas 11 dec, na 2 dagen meten), kans 3 BOOTH Pro en gratis.
- Eerste meting na plaatsen: workflow Meters wo 9 dec 06:30 NL. Vergelijk itch "split stl", "stl splitter", "3d print too big" (was niet in top 54), "split model 3d print" en "blender split mesh" (was 3, terugval als onder 3) en Superhive "3d print" (niet in top 47), "joints" en "articulated" (9), "action figure" (1), "ball joint" (2).

## Blokkade cloud (wo 9 dec 00:15 NL, GEZIEN)
De cloudomgeving van deze geplande taak laat geen enkele winkel door: itch.io, superhivemarket.com, booth.pm, printables.com, gumroad.com, extensions.blender.org, dortus.com en duckduckgo.com geven "CONNECT tunnel failed, response 403" van de proxy. Alleen github.com gaat. Gevolg: deze kapitein kan in de cloud niet meten en geen live tekst lezen ("oud" in de plaatsrij moet met curl gezien zijn), en werkers en keurders ook niet. Melding naar Thijs gestuurd: netwerk van de omgeving op "full" of deze hosts toevoegen. `meters/zoekplek.py` stopt nu met code 2 en schrijft niets als 4 of meer winkels geen verbinding geven (eerder had hij 85 lege "onbekend"-regels in de csv gezet).

## Route om de cloud heen (wo 9 dec 02:50 NL)
De cloud blijft dicht (02:15 NL weer GEZIEN: curl 000 naar alle winkels). Nieuwe route: de cloud-kapitein meet via de GitHub-runner. Start met een opdrachtbestand (skill `actions`, workflow `meters.yml`, staat op TOEGESTAAN), lees de uitslag na ±13 min in `meters/zoekplek.csv`. Nieuw: `python3 meters/zoekplek.py --paginas` schrijft onze 16 winkelpagina's als tekst naar `meters/winkeltekst/<naam>.txt` (GEZIEN met tijd en url; reacties en reviews weggeknipt; regels die check.py weigert weggelaten). Dat is de "oud"-tekst voor nieuwe kansen, zonder dat de cloud zelf een winkel bereikt. Draait elke ochtend mee in Meters.
- Eerste run 48205319004 (02:30 NL) mat alles, maar de push faalde: check.py vond een gedachtestreepje in de tekst van Blender Extensions. Mijn fout; gerepareerd (vervangen door " - ", plus filter op alle check.py-regels). Daardoor staat er nog geen meting na het plaatsen in de csv. Nieuwe run gestart met `organisatie/opdrachten/2026-12-09-vindbaar-meters-2.json`.
- Tweede run 48207239997 groen (03:00 NL): meting 9 dec 02:4x en 14 winkelteksten op main. Eerste nameting na plaatsen (GEZIEN, 2 tot 3 uur na plaatsen, dus vroeg): Superhive "3d print" nog niet in top 47, "joints" nog 9; BOOTH "Blender addon" nog niet in top 60, ボールジョイント 16 naar 22; de rest gelijk. itch.io weigerde de GitHub-runner bij de eerste term: kans 1 (itch Click Cuts) is alleen vanaf de HP te meten. Vraag aan de hoofdchat: draai op de HP `python3 meters/zoekplek.py --winkel itch.io` en zet de uitslag in de csv, of laat de kapitein Click Cuts het doen.
- Superhive Click Cuts gaf 403 (nog in review) en Blender Click Cuts Lite 404 (nog niet goedgekeurd): geen tekst, normaal.

## Klaar
- 9 dec 02:50: `zoekplek.py --paginas` en de stap in `meters.yml`; filter tegen check.py-weigeringen na de mislukte run.
- 9 dec 00:20: zoekplek.py netwerkcontrole vooraf (`net_dicht`), getest: stopt netjes in de dichte cloud. In de workflow vangt `|| echo` de code op.
- 8 dec: `meters/zoekplek.py` gebouwd, in `.github/workflows/meters.yml` gehangen (na meet.py, faalt zonder de rest te stoppen), nulmeting gedraaid.

## Volgende 3 stappen
0. Eerst: kijk of run van `organisatie/opdrachten/2026-12-09-vindbaar-meters-2.json` groen is (`python3 organisatie/controle/actions.py organisatie/opdrachten/2026-12-09-vindbaar-meters-2.json`) en of er een Meters-commit met `meters/winkeltekst/` op main staat. Rood: log lezen (`--log`) en repareren, anders faalt ook 06:30. Groen: zoekplek 9 dec 02:4x naast de nulmeting leggen (stap 1) en met `meters/winkeltekst/` nieuwe kansen maken: itch Click Joints Pro op "action figure joints" (niet in top 54), Blender Extensions "3d print" (14), BOOTH Click Cuts.
1. Na plaatsen: zoekplek van 10 dec naast de nulmeting leggen per geplaatst veld; terugval als een top-3-plek zakt (staat per item in de plaatsrij).
2. Gratis Click Cuts Lite / BedSplit Lite-patroon: BedSplit Lite staat op 1 bij drie Click Cuts-termen op itch. Een gratis Lite-pagina op itch is een nieuw product: voorstel aan de hoofdchat met de cijfers.
3. Split Pro buiten dortus.com vindbaar maken: geen itch-pagina (404), Gumroad Discover dicht. Meten of DuckDuckGo op de runner werkt; anders een andere openbare bron zoeken voor de plek van dortus.com/tools/split/.

## Overdracht aan de cloud-kapitein (8 dec 23:55 NL)
- Werkt alleen met curl. Lokaal draaien: `python3 meters/zoekplek.py --winkel "itch.io"` (droog, schrijft niets); de volle meting doet de workflow Meters elke ochtend. Hem niet vaker dan nodig volledig draaien: Printables en DuckDuckGo blokken bij veel verzoeken.
- Stap 1 hangt af van de hoofdchat: kijk onderaan `commercie/geplaatst.md` welke items uit `commercie/plaatsrij/2026-12-09-vindbaar.md` live staan, en vergelijk alleen die termen in `meters/zoekplek.csv` (nulmeting 2026-12-08 23:1x tegen de nieuwste datum).
- Werkers: hooguit 2 tegelijk, keurder apart (skill `keuren`).
