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

- Nieuw open in dezelfde plaatsrij (GEKEURD 9 dec 04:30 NL): kans 4 itch Click Joints Pro en kans 5 BOOTH Click Cuts.

## Blokkade cloud (wo 9 dec 00:15 NL, GEZIEN)
De cloudomgeving van deze geplande taak laat geen enkele winkel door: itch.io, superhivemarket.com, booth.pm, printables.com, gumroad.com, extensions.blender.org, dortus.com en duckduckgo.com geven "CONNECT tunnel failed, response 403" van de proxy. Alleen github.com gaat. Gevolg: deze kapitein kan in de cloud niet meten en geen live tekst lezen ("oud" in de plaatsrij moet met curl gezien zijn), en werkers en keurders ook niet. Melding naar Thijs gestuurd: netwerk van de omgeving op "full" of deze hosts toevoegen. `meters/zoekplek.py` stopt nu met code 2 en schrijft niets als 4 of meer winkels geen verbinding geven (eerder had hij 85 lege "onbekend"-regels in de csv gezet).

## Route om de cloud heen (wo 9 dec 02:50 NL)
De cloud blijft dicht (02:15 NL weer GEZIEN: curl 000 naar alle winkels). Nieuwe route: de cloud-kapitein meet via de GitHub-runner. Start met een opdrachtbestand (skill `actions`, workflow `meters.yml`, staat op TOEGESTAAN), lees de uitslag na ±13 min in `meters/zoekplek.csv`. Nieuw: `python3 meters/zoekplek.py --paginas` schrijft onze 16 winkelpagina's als tekst naar `meters/winkeltekst/<naam>.txt` (GEZIEN met tijd en url; reacties en reviews weggeknipt; regels die check.py weigert weggelaten). Dat is de "oud"-tekst voor nieuwe kansen, zonder dat de cloud zelf een winkel bereikt. Draait elke ochtend mee in Meters.
- Eerste run 48205319004 (02:30 NL) mat alles, maar de push faalde: check.py vond een gedachtestreepje in de tekst van Blender Extensions. Mijn fout; gerepareerd (vervangen door " - ", plus filter op alle check.py-regels). Daardoor staat er nog geen meting na het plaatsen in de csv. Nieuwe run gestart met `organisatie/opdrachten/2026-12-09-vindbaar-meters-2.json`.
- Tweede run 48207239997 groen (03:00 NL): meting 9 dec 02:4x en 14 winkelteksten op main. Eerste nameting na plaatsen (GEZIEN, 2 tot 3 uur na plaatsen, dus vroeg): Superhive "3d print" nog niet in top 47, "joints" nog 9; BOOTH "Blender addon" nog niet in top 60, ボールジョイント 16 naar 22; de rest gelijk. itch.io weigerde de GitHub-runner bij de eerste term: kans 1 (itch Click Cuts) is alleen vanaf de HP te meten. Vraag aan de hoofdchat: draai op de HP `python3 meters/zoekplek.py --winkel itch.io` en zet de uitslag in de csv, of laat de kapitein Click Cuts het doen.
- Superhive Click Cuts gaf 403 (nog in review) en Blender Click Cuts Lite 404 (nog niet goedgekeurd): geen tekst, normaal.

## Run wo 9 dec 04:15 NL (cloud)
- Cloud nog dicht (curl 000 naar itch en Blender, GEZIEN 04:16). Geen nieuwe meting sinds 02:45 NL; vergelijking na plaatsen staat hierboven, de echte volgt 06:30.
- Gevonden en gerepareerd: `zoekplek.py --paginas` gaf bij itch (5), Gumroad (3), Blender en Superhive alleen de kop, omdat knoppen bovenaan ("Comments", "Reviews") de lezer meteen lieten stoppen en Gumroad alles in JSON heeft. Nu: begin bij de tekst van de verkoper (itch `formatted_description`, of een class description), itch-tags uit de links, Gumroad naam, prijs, tags en beschrijving uit de ProductPage-JSON (nooit reviews), en een regel waar afgeknipt is. Getest met nagemaakte pagina's; proefrun Meters gestart (opdracht `2026-12-09-vindbaar-meters-3.json`).
- Twee nieuwe kansen GEKEURD in de plaatsrij: kans 4 itch Click Joints Pro ("action figure joints", "articulated figure") en kans 5 BOOTH Click Cuts (「Blender addon」 plus ♡-regel). Keuring: `commercie/plaatsrij/keuring-2026-12-09-vindbaar-kans4-5.md`.
- Les: op BOOTH brengt tekst ons alleen in de set; daarna beslist ♡. Bij Pro stond 「Blender addon」 2 uur na plaatsen nog niet in de top 60.

## Klaar
- 9 dec 04:30: winkeltekst-lezer gerepareerd (itch, Gumroad); kans 4 en 5 gekeurd in de plaatsrij.
- 9 dec 02:50: `zoekplek.py --paginas` en de stap in `meters.yml`; filter tegen check.py-weigeringen na de mislukte run.
- 9 dec 00:20: zoekplek.py netwerkcontrole vooraf (`net_dicht`), getest: stopt netjes in de dichte cloud. In de workflow vangt `|| echo` de code op.
- 8 dec: `meters/zoekplek.py` gebouwd, in `.github/workflows/meters.yml` gehangen (na meet.py, faalt zonder de rest te stoppen), nulmeting gedraaid.

## Volgende 3 stappen
0. Eerst: is Meters-run 48220181020 (of de run van 06:30) groen, en staan er nu volle teksten in `meters/winkeltekst/itch-*.txt`, `gumroad-*.txt`, `blender-*.txt`, `superhive-*.txt`? Kijk vooral: geen namen of tekst van kopers (reviews) erin. Rood of leeg: log lezen (`python3 organisatie/controle/actions.py <run> --log`) en repareren. Blender en Superhive kunnen nog kort zijn als hun class geen description heet: dan het begin daar apart zoeken.
1. Na 06:30: zoekplek van 9 dec ochtend naast de nulmeting leggen per geplaatst veld (kans 1 itch alleen met HP-meting, kans 2 Superhive, kans 3 BOOTH); terugval als een top-3-plek zakt.
2. Met de volle winkelteksten: kans Blender Extensions "3d print" (14 van 16) en "rig" (niet in top 16) voor Click Joints gratis: manifest-tags zijn nu Mesh, Modeling, Sculpt (repo); voorstel Rigging erbij gaat via een nieuwe versie, dus aan de maker van Click Joints. Daarna Gumroad-teksten (Discover dicht, maar Google leest ze).
3. Gratis Lite op itch (BedSplit Lite staat op 1 bij drie Click Cuts-termen) als voorstel aan de hoofdchat met cijfers; Split Pro buiten dortus.com vindbaar meten (DuckDuckGo op de runner).

## Overdracht aan de cloud-kapitein (8 dec 23:55 NL)
- Werkt alleen met curl. Lokaal draaien: `python3 meters/zoekplek.py --winkel "itch.io"` (droog, schrijft niets); de volle meting doet de workflow Meters elke ochtend. Hem niet vaker dan nodig volledig draaien: Printables en DuckDuckGo blokken bij veel verzoeken.
- Stap 1 hangt af van de hoofdchat: kijk onderaan `commercie/geplaatst.md` welke items uit `commercie/plaatsrij/2026-12-09-vindbaar.md` live staan, en vergelijk alleen die termen in `meters/zoekplek.csv` (nulmeting 2026-12-08 23:1x tegen de nieuwste datum).
- Werkers: hooguit 2 tegelijk, keurder apart (skill `keuren`).
