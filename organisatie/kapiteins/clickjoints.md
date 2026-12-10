# Kapitein Click Joints: dossier

Bijgewerkt: wo 9 dec 2026 ±00:30 NL door kapitein Click Joints.

## Koers (Thijs 9 dec)
Ik ben de enige kapitein; alles op Click Joints tot 30 tot 50 betaalde verkopen (organisatie/hoofdchat/koers-2026-12-09.md). Nu: Studio $49 plus affiliate en droom-eerst winkelteksten (werker WINKEL, plakkaart plak-studio-droom.md), 1.2.20 na groene CI, gratis 0.1.7 met de Mixamo-fix.

## Vaste regel: geen Pro-knop in de gratis extensie
De voorwaarden van extensions.blender.org (6.1 en 6.3) verbieden reclame in de UI van een extensie. Dus geen Pro-knop, geen upgrade-regel en geen popup in de gratis Click Joints (werker 0.1.8, 9 dec; eerder al issue 115 en 981). Een verwijzing naar Pro mag alleen in de beschrijving op het platform (6.1); die staat er (curl 10 dec GEZIEN: Gumroad met utm_source=blender-extensions, Superhive nog zonder utm).

## Meter
Verkopen Click Joints Pro (alle winkels) en aantal reviews (alle winkels).

## Stand (GEZIEN 8 dec, meters/stand.md en curl)
- Pro: 3 verkopen totaal; Gumroad 9 checkout-opens, 2 kopen in 30 dagen. Gumroad $19, Superhive toont $12.
- Reviews: 1 in alle winkels samen (op Printables); Pro 0 in elke winkel, extensions.blender.org 0.
- Gratis Click Joints: 788 downloads op extensions.blender.org; 0.1.6 met een rustige "Rate Click Joints"-knop staat ter beoordeling.
- Printables: 6 modellen, 22 downloads samen.
- Bewijs: geen enkele foto van een echte print.

## Hypothese
Wie Pro bekijkt, koopt niet omdat er geen bewijs is dat het in het echt werkt (geen printfoto, 0 reviews op Pro), en de eerste koper liep vast op scharnieren zonder uitleg. Docs plus een scharnier dat minder wegsnijdt (en een Place hinge die niet weigert) halen de drempel voor de huidige kopers weg; een echte printfoto is de grootste stap voor nieuwe kopers.

## Wat loopt
- Docs: dortus.com/click-joints/docs/ LIVE (merge 6d7bd7f door de hoofdchat, curl 200 GEZIEN 8 dec 23:55). Nog: link in de add-on.
- Scharnier, uitslag 8 dec (Blender 4.2.23 headless, MakeHuman CC0 300 mm, Figure from rig, gekeurd: verklaring klopt): geen codefout. De eindstop haalt aan de buigkant een wig weg zo groot als de stand: ±6400 mm3 per knie, ±42% van een onderbeen (GEZIEN). Het draaipunt ligt bewust 0,15 x dikte van de buigkant af (`betaald/scharnier_vorm.py`, ACHTER); het volume groeit met het kwadraat van die afstand, dus dat is de grootste hefboom (draaipunt naar de buigkant: GOK 0,3 tot 0,55 x zo veel weg, niet getest). "Te ver naar achter" niet nagebootst (4,2 mm op een knie van 22 mm). Geen tak gepusht.
- Place hinge weigerde op een gewone mens ("too little limb past this joint"): FOUT, gerepareerd op tak `place-hinge-weigert` (8bb99c5, gekeurd ja, niet gemerged). Oorzaak: met View direction wees de lidas omhoog, dus mat hij de diepte langs het schuine onderbeen (9,3 mm, 17,8 nodig); nu probeert hij bij die weigering hetzelfde scharnier gespiegeld (`betaald/scharnier_om.py`). Na: knie geplaatst, 0 tot 135 graden (GEZIEN). Toets `e2e/toetsen_place_om.py` 1 FOUT voor, 0 na. Elleboog weigert nog ("overlap before they move"): eigen punt.
- Proef ACHTER (Figure from rig, MakeHuman 300 mm, GEZIEN): knie 0,15 nu ±6400 mm3 weg, 0 geeft ±3000 en -0,15 geeft ±1900, bereik blijft 120; elleboog 0,15 ±2300 bij 140 graden, 0 en -0,15 kosten bereik (96). Voorstel: knie naar ACHTER 0, elleboog laten; eerst meer figuren en een wandcontrole voor negatieve ACHTER. Niet in de code (keurder eens).
- Bewijsplan: `commercie/plaatsrij/2026-12-09-clickjoints.md` (3 wegen, plakklare teksten), gekeurd, moet-punten verwerkt; extra weg 4 (FabLab of bibliotheekprinter).
- Bram is gemeld (berichten/bram.md) zodat hij niet dubbel werkt aan docs en scharnier.

## Eigen issue: elleboog bij Place hinge (gemeten 9 dec, gekeurd)
Geen rekenfout, wel een gat in opvang en melding (GEZIEN, MakeHuman 300 mm, Blender 4.2.23). De elleboog staat in rust al 47 graden gebogen. Met de cursor langs de onderarm verlaat de straal naar de bovenarm de arm na 8,5 tot 12,8 mm, dus TIGHT_KORT of "overlap before they move" bij kijken van voren. Kijk je langs de buigas, dan wordt hij geplaatst, 0 tot 135. Op 600 mm hetzelfde, dus dikte is niet de oorzaak. De melding "Try a spot further from the end" stuurt de koper de verkeerde kant op.
Voorstel (voorraad, met toets op een gebogen lid): bij TIGHT_KORT met View direction de lidas uit de vorm schatten (`cursor_lid.lid_uit_vorm` bestaat al), of in de weigering zeggen "If the limb is already bent here, look at the joint along the axis it bends around". Zet die tip nu al in de docs (#hinge-fix). Nog open: proef via Shift+rechtsklik.

## ACHTER 0 voor de knie (alleen gemeten, niet in de code)
| figuur | ACHTER | weg per knie | bereik | achterstop | wand |
|---|---|---|---|---|---|
| Rigify-metarig 208 mm | 0,15 | ±2170 mm3 | 135 | 2,3° | 0,75 mm |
| Rigify-metarig 208 mm | 0 | ±1120 mm3 | 135 | 1,6° | 2,86 mm |
| MakeHuman 300 mm | 0,15 | ±6400 mm3 | 120 | 1,7° | niet gemeten |
| MakeHuman 300 mm | 0 | ±3000 mm3 | 120 | 1,1° | niet gemeten |
| VRoid AvatarSample_D 297 mm (2 knieën) | 0,15 | 11.020 mm3 | 135 | 2,1° | 0,86 mm |
| VRoid AvatarSample_D 297 mm (2 knieën) | 0 | 6.962 mm3 | 135 | 1,5° | 3,19 mm |
Voorstel: ACHTER 0 voor de knie halveert het verlies op beide figuren, met hetzelfde bereik en een dikkere wand. Niet voor de elleboog (bereik 140 naar 96). VRoid gemeten 9 dec (GEZIEN, Pro 1.2.20, Blender 4.2.23): 37% minder weg, zelfde bereik, dikkere wand. Op 3 figuren dezelfde kant op: voorstel ACHTER 0 voor de knie in 1.2.21, op een tak met keurder en e2e. De extra wandcontrole is alleen nodig voor ACHTER < 0.

## Klaar
- 10 dec nacht: gratis 0.1.8 live (Load sample character; tag op ae3450bd). Pro 1.2.21 klaar om te plakken (plak-1.2.21.md op claude/blender-knie-achter0 4d73db3f, zips in dortus-uitgaven/click-joints-pro-1.2.21, e2e 48441400477 groen, keurder ja); gaat mee met de Studio-ronde.
- 9/10 dec nacht: gratis 0.1.7 LIVE op extensions.blender.org (tag click-joints-v0.1.7b op 824a467a; v0.1.7 gaf 403 op de release-stap; curl GEZIEN). Pro 1.2.20-zips in C:/Users/thijs/Projects/dortus-uitgaven/click-joints-pro-1.2.20 (buiten de repo), plaatsen samen met Studio na ja Thijs. Pro 1.2.21 (knie-as in het midden) op claude/blender-knie-achter0 (3d12a745): lokaal 4.2.23 groen op mens, midden, VRoid en Rigify, nakeuring ja, e2e 48424980989 loopt.
- 9 dec avond: Pro 1.2.20 klaar om te plakken (elleboog die al gebogen is, plak-1.2.20.md op claude/blender-place-hinge-elleboog 66b46bb7, zip df5764b1, e2e 48214966511 en 48399517197 groen in 4.2, 5.2, 5.3, keurder ja). Gratis 0.1.7 met Mixamo-fix klaar op claude/blender-gratis-017 (3c3b5452, zip ed1bd850, e2e 48400727657 groen, keurder ja); tag click-joints-v0.1.7 zet de hoofdchat. VRoid ACHTER gemeten.
- 9 dec nacht: Pro 1.2.19 live (hoofdchat, inhoud-hash 8ecc8346); docs-tip #hinge-bent live (site 354b720, gekeurd); elleboog-opvang voor 1.2.20 op tak place-hinge-elleboog (66df33dc, gekeurd), CI via claude/blender-place-hinge-elleboog; makerslijst weg 3 (3 makers met eigen kanaal, gekeurd).
- 8 dec: docs-pagina (live sinds 8 dec 23:55), bewijsplan in de plaatsrij (nagekeurd ja), dit dossier.
- 9 dec: Place hinge-fix op tak (gekeurd), ACHTER-proef, concept antwoord koper over de knie (`commercie/antwoorden/2026-12-09-koper-knie.md`); Pro 1.2.19 uitbrengklaar op tak `place-hinge-weigert` (790a57bf; code 39217af4 met melding "Placed mirrored"), plakkaart `producten/blender-gewrichten/winkel/plak-1.2.19.md`, keurder akkoord ja.
- Oorzaak rode e2e gevonden (9 dec): #1182 (b49f7bbc, 8 dec) veranderde gratis gesloten.py, gewricht.py en schaal.py zonder keuring; keurder vond een fout (mm-STL in meterscene 10x te groot), gerepareerd (mm gaat voor), nakeuring ja. Op de takken: 6a624905 (fix) en 466f4585 (gekeurde lijst); e2e-run 48190089096: stap Betaalde build groen in 4.2, 5.2 en 5.3, rest liep nog. Nieuwe 1.2.19-zip van 466f4585, inhoud-hash 8ecc8346 (59 bestanden); plakkaart bijgewerkt (4ea8b00c op place-hinge-weigert). Main: push geweigerd door de toestemmingscontrole, 56782aa0 en 096978ff staan klaar in scratchpad/wt-schaal, de hoofdchat legt het aan Thijs voor.
- Was: e2e-stap "Betaalde build" rood in 4.2 en 5.3 (run 48187344715 op 87c3605e), net als op main sinds 8 dec 06:18 (run 48173459021 op 4aca1455). Oorzaak onbekend: het log is zonder sleutel niet leesbaar. Zonder groene e2e geen Pro-versie in de winkels; STOP-regel staat.

## Volgende 3 stappen
1. Docs live (hoofdchat mergt `click-joints-docs`), dan link in de add-on ("Documentation" in het paneel, Pro en gratis) en de docs-link aan de koper (weg 1A van het bewijsplan).
2. Scharnier: (a) 1.2.19 plakt de hoofdchat na groene run 48190089096; (b) elleboog: lidas uit de vorm bij TIGHT_KORT plus een betere melding, met toets; (c) ACHTER 0 voor de knie op VRoid AvatarSample_D meten, dan voorstel naar de code; (b) elleboog bij Place hinge; ACHTER 0 alleen voor de knie op 2 extra figuren meten met wandcontrole; (c) in de melding na een scharnier het weggehaalde volume en de tip "kleinere stand haalt minder weg". Niets naar de koper voor zijn weg is nagebootst; vraag om een zijbeeld.
3. Bewijs: ja van Thijs voor de printdienst (weg 2) en echte offertes ophalen; lijst van 10 makers voor weg 3.
