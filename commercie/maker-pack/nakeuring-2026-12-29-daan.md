# Nakeuring Maker Pack ($99), 29 dec 2026, Daan
Wat ik keurde: `dortus/maker-pack/index.html` (niet live, niet gecommit) en `commercie/maker-pack/gumroad.md`, stand 29 dec 10:04
Akkoord: nee

Tekst, prijs en inhoud zijn goed. Het hoofdbeeld op Gumroad en het beeld op de pagina nog niet.

Bekeken: schermen op 1280 en 390 breed met de vragen open (lokale server, Playwright), het hoofdbeeld, de uitslag van de blinde test, de tegel van Cleave (curl), en de teksten van `click-joints/`, `click-joints/merch/` en `click-cuts/`.
Niet gekeurd: de koopknop (Gumroad niet opgevraagd) en of 5 werkdagen haalbaar is.

## De 8 moet-punten van de eerste keuring
| # | Punt | Stand |
|---|---|---|
| 1 | Alleen STL | Weg, in beide teksten |
| 2 | Blender 4.5 of nieuwer | Weg, in beide teksten |
| 3 | Eerst zeggen wat de koper krijgt, anders geld terug | Weg, in beide teksten |
| 4 | Verlies van detail noemen | Weg, in beide teksten |
| 5 | Beginpunt van de 5 werkdagen | Weg, in beide teksten |
| 6 | Stap 1: na het kopen, adres, bestelnummer | Weg |
| 7 | Hoofdbeeld en uitslag noemen | Genoemd, en de uitslag klopt (GESLAAGD, Gemini 1,0). Maar die test ging over een ander product, zie A1 |
| 8 | Keuring door Daan of Lotte | Dit is die keuring |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Op het hoofdbeeld staat groot "Click Joints Pro". Het pakket bevat Studio, Click Cuts en ons werk. De blinde test vroeg naar een betaalde add-on voor gewrichten, tussen add-ons van ongeveer $20. Voor dit pakket van $99 is dus niets getest | Feit | hoog | het beeld en de rol bovenaan de uitslag |
| A2 | Hetzelfde beeld staat al bij Pro van $19. Op ons Gumroad-profiel staan dan twee gelijke tegels, voor $19 en $99 | Feit (zelfde bestand), vermoeden (verwarring) | hoog | profiel bekijken na plaatsen |
| A3 | Het linkerbeeld op de pagina toont een gekleurd figuur met ogen. De koper krijgt delen zonder kleur en met blanco ogen. Dat staat pas veel lager, onder "Not included"; in het beeld staat alleen klein "STL files, no color" | Feit | hoog | beeld naast `click-joints/media/results/vroid-exploded.jpg` |
| A4 | De prijs klopt: $49 + $19 + $31 = $99, en $68 los staat erbij. De reeks 9, 8, 6, 3, 3, 2, 0 klopt met `click-joints/` | Feit | hoog | bestaande pagina's |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering dat wij printten, beelden heten renders, geen gedachtestreepjes, geen persoonsgegevens. `check.py` geeft OK voor de openbare repo | Feit | hoog | harde regels 2, 5 en 8 |
| B2 | Voor een hoofdbeeld van dit product is er geen uitslag GESLAAGD | Feit | hoog | hoofdbeeld door de blinde test |
| B3 | Geen zijwaarts schuiven op 390, geen kapotte beelden, `#compare` en `#pro-demo` bestaan | Feit | hoog | |

## Prijs en product
- **Prijs: akkoord voor de proef.** $31 voor ons werk is laag en eerlijk uitgelegd. Wie alleen de software wil, ziet meteen dat dat $68 kost.
- **Product: akkoord voor de proef.** Eerst een plan, dan ja van de koper, anders geld terug: dat vangt de grootste teleurstelling op.
- **Risico:** er staat geen grens aan het aantal bestellingen. Bij veel kopers tegelijk komt de belofte van 5 werkdagen in gevaar.

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Rustig en goed leesbaar, ook mobiel. Maar rechts naast de kop is het leeg, tussen de blokken zitten grote lege stroken en boven Questions staat een losse lijn. De [tegel van Cleave](https://public-files.gumroad.com/0n5agf225mklkftij1et90ma2h7e) laat in één beeld de losse delen zien; deze pagina doet dat niet voor de gewrichten |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | De tekst neemt twijfel weg (eerste keuring: 6). Maar ik zie niet wat ik voor $99 terugkrijg, en de tegel lijkt het product van $19 |
| Zou Thijs er trots op zijn? | 7 | Wel op de eerlijke tekst, niet op een geleende tegel met de verkeerde naam |

## Moet
1. **Gumroad, hoofdbeeld.** Maak een eigen tegel in dezelfde stijl en haal "Click Joints Pro" eraf. Tekst op de tegel: "Maker Pack", daaronder "2 Blender add-ons + your first model prepared", rechtsboven "Render". Toon links figuurdelen met gewrichten en rechts het paard in delen. Daarna een blinde test met de rol van iemand die 3D-printbestanden verkoopt, en de uitslag GESLAAGD in `gumroad.md`.
2. **Pagina, linkerbeeld bovenaan.** Vervang `vroid-pose.jpg` door `/click-joints/media/results/vroid-exploded.jpg` (800 x 1000, bestaat al).
   - Bijschrift: "Joints: a sample character in parts, 9 of 9 joints placed. Many characters get fewer. The colors only show the parts: STL files have no color. Render, not a photo of a print."
   - Alt: "Render: a VRoid sample character in parts, pulled apart at the neck, shoulders and hips."
3. **Pagina, leegte op breed scherm.** Haal de losse lijn boven Questions weg en maak de ruimte boven en onder "How it works" en "Questions" ongeveer de helft kleiner.

## Kan
1. Zet de regel "Some detail can get lost..." niet onder "Not included" maar onder een eigen kopje "Good to know", zoals op Gumroad.
2. Vraag erbij: "Who does the work?" met "Dortus, the small company in the Netherlands that makes both add-ons."
3. "A good fit", helm: "A statue, prop or helmet that is too big for the bed, for cuts. A helmet needs a wall thickness". Zonder wand kan hij massief worden (click-cuts FAQ).
4. Gumroad noemt de korting voor wie al een add-on heeft niet. Voorstel: "Already have one of the add-ons? Email us your order number before you buy, and we take what you paid for it off the price."
5. Het adres in stap 1 op de pagina is geen link. Maak er een mailknop van met het bestelnummer in de tekst.
6. Het deelbeeld (og:image) toont alleen Click Cuts. Gebruik later de nieuwe tegel.
7. Keuze voor Thijs: de 14 dagen tellen vanaf de koopdag, dus wie laat mailt krijgt de bestanden daarna. Ook een grens aan het aantal open bestellingen is aan Thijs.
