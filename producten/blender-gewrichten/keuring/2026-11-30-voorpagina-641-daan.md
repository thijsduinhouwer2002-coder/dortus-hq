# Keuring voorpagina dortus.com (#641), 30 nov 2026, Daan
Wat ik keurde: repo dortus, tak `claude/dortus-voorpagina-641`, commit 8f5e6ce (`index.html`, `assets/home/`, `assets/fonts/`), schermbeelden `2026-11-30-voorpagina-641-*.png` (laptop 1366, laptop vol, telefoon, telefoon vol), met Read bekeken.
Akkoord: nee (7)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Kop over Blender en 3D-printen, "articulated" erin, eyebrow "Blender add-ons for 3D printing". Punt 1 van Thijs klopt. | feit | hoog | schermbeeld laptop |
| A2 | Eén grote gouden knop "Get Click Joints Pro", rustig "Try it free" ernaast, prijs en Blender-versie eronder. Op telefoon volle breedte, meteen in beeld. Duidelijke cta, wens Thijs 11:28 klopt. | feit | hoog | schermbeeld telefoon |
| A3 | Koopknoppen gaan naar Gumroad Pro en Click Cuts: beide 200 (curl 20:58, GEZIEN). utm en `data-umami-event` met dezelfde namen als #624 staan in de html. | feit | hoog | curl, `index.html` r177, 201, 216 |
| A4 | Groot D-logo weg, robotbeeld GESLAAGD op die plek; knieheld-beeld GESLAAGD in de kaart; Click Cuts-kaart gelijk; geen saleprijs of CYBER25. Punten 3, 5, 6, 7 kloppen. | feit | hoog | schermbeelden en uitslagbestanden |
| A5 | "Our first small game is on the way" is weg, maar onderaan staat nog "Hats of the Fallen: A small game, on the way." Dat is dezelfde belofte in kleiner. | feit | hoog | `index.html` r230 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | FAQ "How do you build these?" zegt "The code is written with AI coding tools." Dat mag niet: "Nergens AI vermelden in titels, teksten of mails" (besluiten r21, CLAUDE.md regel 5). Dat het er al stond maakt het niet goed; deze pagina gaat nu opnieuw live. | feit | hoog | besluiten r21, regel 5 |
| B2 | Geen persoonsgegevens; "from the Netherlands" is een land, geen woonplaats. Mailadres is het zakelijke adres. | feit | hoog | regel 2 |
| B3 | "Free updates" niet beloofd, prijs $19 klopt met Gumroad. | feit | hoog | regel 5 |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Dezelfde reclameplaat staat twee keer onder elkaar. Het robotbeeld heeft de tekst "Click Joints Pro / Rig in. Joints out." plus drie bullets ingebakken, en de Click Joints-kaart direct eronder heeft wéér "Click Joints Pro / Rig in. Joints out." plus bullets ingebakken. Met de H1 en de kaarttekst lees je hetzelfde product vier keer binnen één scherm (op telefoon: hero, plaat, plaat, kaart achter elkaar). Dat oogt als twee geplakte Gumroad-advertenties, niet als een site. | Kaart Click Joints een beeld geven zonder die titel en bullets: een echte Blender-schermfoto uit de e2e (bijv. Figure from rig met de graden zichtbaar, `16-figuur-rig-paneel.png`) of een kale render van het figuur. Een schermfoto in een kaart is geen hoofdbeeld, dus geen blinde test nodig. | klein |
| C2 | Op telefoon is de ingebakken tekst in de robotplaat (bullets, labels "Ball ±30°") te klein om te lezen, ±8 px. Niet erg, want de H1 zegt het al, maar het voelt rommelig. | Kan later: op smalle schermen een uitsnede van alleen de robot via `<picture>`, na blinde test. | midden |
| C3 | Sterk: rustige donkere stijl, één gouden kleur voor kopen, "Other things we make" klein en netjes, voettekst helder. Geen horizontaal scrollen. | | |

## Deel C: is het goed genoeg?
Vergeleken met de beste productpagina in onze lat: Cleave op Superhive (https://superhivemarket.com/products/cleave, één beeld per boodschap, geen herhaling) en de opbouw van MACHIN3tools (één held, daarna functies met echte schermen).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Bovenste scherm is goed. Daaronder de dubbele plaat (C1): Cleave en MACHIN3tools tonen nooit twee keer dezelfde advertentie. |
| Zou ik het zelf kopen op basis van dit? | 8 | Belofte en knop zijn in 3 seconden duidelijk, prijs staat erbij. |
| Zou Thijs er trots op zijn? | 7 | Hij vroeg "mooi"; de herhaling en de AI-zin halen het omlaag. |

## Moet (blokkeert akkoord)
- **M1** (B1): zin "The code is written with AI coding tools." weg. Rest van het antwoord mag blijven: "I choose what to make and decide what ships. Every tool is tested before release: the add-ons in Blender, the plugin in Obsidian, Ebb in Garmin's watch simulator."
- **M2** (C1): Click Joints-kaart een ander beeld zonder de ingebakken titel "Click Joints Pro / Rig in. Joints out." en zonder bullets, zodat die plaat maar één keer op de pagina staat (echte schermfoto uit Blender of kale render). Nieuwe schermbeelden laptop en telefoon erbij.

## Kan (mag later)
- **K1** (A5): Hats-regel zonder "on the way": "A small game." of "A small pixel game." Dan belooft de pagina niets wat er nog niet is.
- **K2** (C2): telefoon-uitsnede van de robot, pas na GESLAAGD in de blinde test.

Nakeuring: alleen M1 en M2, met nieuwe schermbeelden.

## Nakeuring (Daan, ma 30 nov ±22:00 NL, #694, dortus commit b571bf7)
- **M1 opgelost.** `grep -c '\bAI\b' index.html` geeft 0, ook geen "coding tools" of "written with" meer (GEZIEN). Rest van het FAQ-antwoord staat er nog, klopt.
- **M2 opgelost.** De Click Joints-kaart toont `/click-joints/pro-rig.jpg` (1600x900, GEZIEN): echte Blender-schermfoto van Figure from rig, graden bij elk gewricht, paneel "9 joints, 2 rig, 2 mirror, 5 preset". De reclameplaat staat nu één keer op de pagina. Laat ook zien wat Pro echt doet, dat is sterker dan een tweede advertentie. Schermfoto in een kaart is geen hoofdbeeld, dus geen blinde test nodig. `assets/home/` bevat alleen nog de robotbestanden (GEZIEN).
- **K1 meegenomen:** Hats zegt "A small game." Goed.
- Schermbeelden r2 laptop en telefoon bekeken: bovenste scherm onveranderd goed, geen dubbele plaat meer.

Cijfers nu: top-niveau 8, zelf kopen 8, Thijs trots 8.

**Kan (later, blokkeert niet):** de schermfoto is in de kaart klein en grijs naast de kleurige Click Cuts-plaat; een uitsnede rond het figuur en het paneel (zonder lege grijze randen) maakt de graden leesbaar. K2 (telefoon-uitsnede robot na blinde test) blijft staan.

**Akkoord: ja.** PR dortus #133 kan naar Thijs voor samenvoegen.
