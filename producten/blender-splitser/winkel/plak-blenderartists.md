# Plakkaart Blender Artists: eigen draad voor Click Cuts (Productbouwer, ma 7 dec 2026, issue #1010)

**Alleen Thijs: de tekst van de draad moet hij zelf schrijven, in zijn eigen woorden.** Blender Artists: "This site is for humans to share artwork ideated and made by humans using words ideated and written by humans ... majority AI generation is a no-go" en "Using AI to write a reply is not [fine]" (https://blenderartists.org/t/1598841, staf, GEZIEN curl 7 dec). Daarom besloot de hoofdchat op 3 dec 11:12: geen door ons geschreven posts op Blender Artists (`organisatie/besluiten.md` r. 91). Deze kaart geeft dus **geen plaktekst**, alleen de velden, de links, het beeld en de feiten waar Thijs uit kan kiezen. Plaatsen op zijn account doet hij zelf of de hoofdchat met zijn eigen tekst.

**Waarom (geld):** de enige splitser-draad die zoeken in de rubriek vindt is Bed Fit Splitter (t/1653313, tag `commercial`, 105 weergaven, 3 posts sinds 21 sep; GEZIEN curl 7 dec). Zoeken op "split 3d print", "bed fit" en "split to fit printer" in de rubriek geeft verder niets over splitsen voor print (GEZIEN). Zoeken op "cleave addon" geeft 0 (GEZIEN); Split 3D Print en SnapSplit niet apart gezocht. Verwachting: 50 tot 300 weergaven, 0 tot 1 verkoop (GOK, op basis van Bed Fit Splitter en de twee SlicerJoint-draden, 323 en 252 weergaven, GEZIEN 2 dec in `producten/blender-gewrichten/winkel/plak-blender-artists.md`).

## Regels van de rubriek (GEZIEN curl 7 dec)
- **Rubriek:** Resources > Released Add-ons and Extensions (slug `released-scripts-and-themes`): "Must be tagged free or commercial", minstens 1 tag (`/c/50/show.json`).
- **Commercieel: één commerciële post per maand**, en je moet "give back" als gewone forumgebruiker (helpen, eigen werk delen). Release-updates en support-antwoorden mogen "as needed", geen dagelijkse truc (https://blenderartists.org/t/1131607, bijgewerkt 10 jan 2025).
- **Zelfpromotie: gemiddeld één per week**; een draad in deze rubriek telt, en reacties in je eigen draad tellen ook (https://blenderartists.org/t/1416473, bijgewerkt 29 jul 2026).
- **Botsing met Pro:** Click Cuts is betaald en heeft geen gratis versie (Lite afgewezen, KAART), dus dit is dé commerciële post van december. De Pro-draad (`commercie/verspreiden/2026-11-26-blenderartists-pro.md`) kan dan pas in januari, of andersom. **Keuze voor de hoofdchat**; advies: Click Cuts, omdat Pro al op 6 winkels staat en Click Cuts hier geen concurrent met bereik heeft.

## Velden
- **Titel** (voorstel, Thijs mag hem in eigen woorden zetten; woorden uit de live Gumroad-titel):
  `Click Cuts: split a model into parts that fit your printer bed, with pins or magnets [Commercial]`
- **Rubriek:** Released Add-ons and Extensions
- **Tags:** `commercial`, `add-ons`, `3d-printing`, `modeling` (bestaan alle vier, GEZIEN 2 dec in de Pro-kaart en 7 dec bij t/1653313 en t/1632368)
- **Beeld (1, trust level van het account onbekend, dus één):** `ontwerp/cuts-galerij/beelden/tekenen-1920x1080.jpg` (Draw cut onder de kin van het paard, met paneel en drie stappen; blinde test GESLAAGD, `organisatie/blindtest/uitslag/click-cuts-galerij-tekenen-2026-11-27-1355.md`; live op Gumroad en itch.io). Reden: Blender-gebruikers willen zien wat er in Blender gebeurt, niet een winkelplaatje. Raw: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/cuts-galerij/beelden/tekenen-1920x1080.jpg
  Mag er een tweede bij: `ontwerp/cuts-galerij/beelden/bed-1920x1080.jpg` (3MF op de bedden, GESLAAGD, Daan ja 8 #836).
- **Links (2, elk met `utm_source=blenderartists`, beide geven 200, GEZIEN curl 7 dec):**
  - Kopen: `https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=blenderartists&utm_medium=forum&utm_campaign=click-cuts-thread`
  - Gids (installeren, eerste split, fit test, elke knop): `https://dortus.com/click-cuts/?utm_source=blenderartists&utm_medium=forum&utm_campaign=click-cuts-thread`
- **Openheid:** zeggen dat hij de maker is (Bed Fit Splitter schrijft "I am the developer", GEZIEN 2 dec).

## Feiten waar Thijs uit kan kiezen (alle uit de live Gumroad-pagina, curl ma 7 dec 11:22, GEZIEN)
Wat het doet:
- Split to fit: één knop snijdt het gekozen model in delen die op je printbed passen, met pennen, pengaten en gegraveerde deelnummers op de snijvlakken.
- Printer kiezen: 9 printers met hun bruikbare bedmaat, of eigen maat intypen.
- Fit test: één klein blok met je eigen pen op vier spelingen; de passende speling onthoudt het per printer en materiaal. Startwaarde per materiaal, van 0.10 mm (hars) tot 0.30 mm (TPU).
- Check: elk deel groen (past, waterdicht, genoeg wand rond de gaten), oranje of rood met de reden.
- Draw cut: na Split to fit een deel aanklikken, een lijn trekken waar je wilt snijden (onder de kin, bij de schouder); het deel dat eraf gaat licht eerst wit op.
- Pennen of magneetgaten (5x2, 6x2, 6x3, 8x3, 10x3 mm, minstens 1.2 mm wand); magneten zitten er niet bij.
- Lay parts flat bij export; één 3MF met alle delen al op de bedden, of één STL/3MF per deel; altijd in millimeters.
- Make watertight op een kopie als het model gaten heeft.
- Werkt op scans en op GLB/OBJ uit Meshy of Tripo (getest op twee Meshy-modellen en één Tripo-model in 4.2 en 5.3). Let op: niet in de titel, en zo zeggen dat niet lijkt dat de add-on met AI gemaakt is (CLAUDE.md regel 5).

Wat het niet doet (eerlijk vooraf, werkt op dit forum):
- Snijdt langs X, Y en Z; vindt een nek of schouder niet zelf (daarvoor Draw cut).
- Geen zwaluwstaarten of snap keys, alleen ronde pennen of magneetgaten.
- Dunne of holle modellen: soms geen plek voor een pen; dan zegt het welke naad je lijmt.
- Blender 4.2 en nieuwer; bij elke wijziging getest in 4.2 en 5.3.
- 1 miljoen vlakken: ±40 s in 5.3, ±3 min in 4.2 tot 4.4 (2-core testmachine).

Prijs: $19 (Standard, GEZIEN `price_cents 1900`). Een vraag aan de lezers werkt hier (Bed Fit Splitter en de Click Joints-kaart deden het), bijvoorbeeld wat zij nu gebruiken om grote prints te splitsen.

**Nooit in de tekst:** dat wij printten of dat het klikt, "print tested", AI in de titel, de oude introprijs.

## Na plaatsen
1. Regel onderaan `commercie/geplaatst.md` met de link van de draad.
2. Meten: `curl -s https://blenderartists.org/t/<id>.json` (velden `views`, `posts_count`), kliks en verkopen met `utm_source=blenderartists` in Gumroad > Analytics.
3. Vragen in de draad: Thijs antwoordt zelf (support mag "as needed"); technische vragen naar mij via `berichten/productbouwer.md`.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
