# Keuring demo boven prijs, di 15 dec 2026 18:38 NL, keurder-demo-boven-prijs (als Daan)
Wat ik keurde: `commercie/plaatsrij/2026-12-15-demo-boven-prijs.md` (blok en "Not yet" voor Gumroad, Superhive, itch Pro) en de niet gecommitte wijziging in dortus-site (`click-joints/index.html`, `dortus.css`: band `.demo-line` in de hero), met desk.png, phone.png, de.png en de-live.png.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Gumroad Pro (curl 18:36 NL): anker "Finally something you can hold, for yourself or as a gift." bestaat en wordt direct gevolgd door "Not a split tool. ...". Plek klopt. | feit | hoog | curl |
| A2 | Superhive Pro: "Click Joints Pro turns your VRoid, VRChat or Mixamo character ... No Blender experience needed." bestaat, direct gevolgd door "Beginner guide · FAQ · Try it free · Version history". Plek klopt. Prijs en koopknop staan in de zijbalk, dus het blok staat in de beschrijving zo hoog als kan. | feit | hoog | curl |
| A3 | itch Pro: "Finally something ..." gevolgd door "For anyone with a 3D character with two arms and two legs, and a 3D printer." Plek klopt. "Buy Now $19.00 USD or more" staat boven de beschrijving en blijft daar; "boven de koopknop" kan op itch niet letterlijk, de kaart zegt dat eerlijk. | feit | hoog | curl |
| A4 | De oude "Not yet"-regel ("Not sure? Try the free version first, or send us your model for a free Pro demo.") staat op alle drie; de nieuwe verwijst naar "above", en op alle drie staat het blok inderdaad boven "Not yet". | feit | hoog | curl, volgorde in de tekst |
| A5 | Geld terug 14 dagen staat al op alle drie (Gumroad "Gumroad's 14-day money back guarantee applies.", Superhive en itch "Within 14 days of buying ..."). Het blok belooft dus niets nieuws. | feit | hoog | curl |
| A6 | Geen reactietijd beloofd. Demo, bestandssoorten, "your model stays yours" en de eerlijke noot staan al in `2026-12-11-pro-demo.md`. | feit | hoog | kaart 11 dec |
| A7 | dortus.com: band staat tussen lead en knoppen; mailto met onderwerp "Pro demo" en dezelfde body, `&amp;` goed, Umami `pro-demo-mail` met plek `hero`. Op desktop staan de koopknoppen nog ruim boven de vouw (y ±650 bij 1400 breed). | feit | hoog | diff, desk.png |
| A8 | Gedeelde grid: de taalpagina's de, es, fr, id, pt hebben geen `.demo-line` en geen `.droom` (zij gebruiken `.demo`); rij 3 blijft leeg en hoogte 0. de.png (lokaal) en de-live.png (live) zijn pixel voor pixel hetzelfde beeld. Geen schade. | feit (de), vermoeden (es/fr/id/pt, zelfde klassen, niet bekeken) | hoog / midden | schermafdruk es of fr lokaal |
| A9 | Afkijk-claim FLIP Fluids klopt: na "What is the FLIP Fluids Addon?", de uitleg en "one of the best selling products on Superhive" komt "Try our free FLIP Fluids Demo addon!", voor "Key Features". | feit | hoog | curl 18:36 NL |
| A10 | Afkijk-claim Auto-Rig Pro klopt letterlijk ("Useful links:", eerste is "Rig Features Demo"), maar die link is een YouTube-filmpje (youtu.be/BXO0uGx7ugQ), geen proef op je eigen werk. De les "de proef staat bij beide bovenaan" geldt dus eigenlijk alleen voor FLIP. Interne kaart, geen klanttekst. | feit | hoog | href in de pagina |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Alleen thijs@dortus.com, geen andere persoonsgegevens. `check.py` op de kaart: OK. | feit | hoog | regel 2 |
| B2 | Geen AI-claim, niet "we printed", niet "it clicks", niets over v1.3. "poseable figure" is de vaste productbelofte. | feit | hoog | regel 5 |
| B3 | Cijfers: "9 of 9" en "only the two elbows" staan al live; effect op verkoop als GOK gemerkt. | feit | hoog | regel 5 |
| B4 | Droom eerst: kop "See your own character as a poseable figure, before you pay." is droom plus twijfel weg, niet techniek. Gewone woorden. Geen gedachtestreepjes. | feit | hoog | CLAUDE.md teksten |
| B5 | Meten: Umami plek `hero`, mailonderwerp, utm `pro-demo`. | feit | hoog | meten |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Naast FLIP: zij doen één regel met een link, omdat hun demo een download is. Ons blok is een dienst en heeft dus meer uitleg nodig; drie korte alinea's is te verdedigen. De tweede zin is wel lang met haakjes ("(FBX, GLB, .blend or VRM, or a download link)") en leest zwaar bovenaan. | De bestandssoorten mogen weg uit het blok (staan al in de FAQ en het mailtje vraagt ernaar): "Email your rigged model to thijs@dortus.com with the subject "Pro demo"." | klein |
| C2 | Telefoon (phone.png): de band staat links uitgelijnd terwijl kop en lead gecentreerd staan. Werkt, maar oogt een tikje los. | `text-align: center` onder 980px, of zo laten. | klein |
| C3 | Desktop: de band is rustig, gouden lijn links past bij de stijl, en hij staat naast het hoofdbeeld zonder het te verdringen. De link "Email my character" is een gewone paarse link, kleiner dan de knoppen: goed, de koopknop blijft de hoofdzaak. | niets | |
| C4 | Superhive: het demo-blok wordt drie keer genoemd (blok, Not yet, FAQ). Dat is niet storend; FAQ is ver weg. | niets | |
| C5 | Als er veel demo-mails komen, moet de hoofdchat elke mail met Blender draaien. Geen reactietijd beloofd, dus geen klantprobleem, wel werk. | Bijhouden in `geplaatst.md` hoeveel er komen. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Naast FLIP Fluids (superhivemarket.com/products/flipfluids): zelfde plek, net na de belofte en voor de functies. Desktop-band oogt verzorgd (desk.png). Iets langer dan FLIP, maar onze proef is persoonlijk, dat is sterker dan een demo-download. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | "Before you pay" plus "your model stays yours" plus geld terug haalt precies de twijfel weg die in "Not yet" ontstaat. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, niets beloofd wat niet geregeld is, droom bovenaan. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Blok: bestandssoorten tussen haakjes weghalen of naar een eigen korte zin, zodat de tweede zin lichter leest (C1).
2. dortus.com op telefoon: band centreren onder 980px, of bewust links laten (C2).
3. Kaart: de Auto-Rig Pro-claim nuanceren ("Rig Features Demo" is een filmpje, geen proef); de les leunt op FLIP (A10).
4. Voor het live zetten één blik op /click-joints/es/ of /fr/ lokaal, zelfde check als de.png (A8).
