# Keuring blender-gewrichten, Blendkit Pro vierkant r1, 02-12-2026, automatische keurder
Wat ik keurde: commit 1f1f86da1 (a314e11..1f1f86d), bestand `producten/blender-gewrichten/winkel/blendkit/vierkant_pro.py`. De twee jpg's zijn niet meegestuurd en niet bekeken.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het script maakt een vierkant hoofdbeeld van 1200x1200 en 256x256 uit twee bestaande beelden. Het zet er de kop "Rig in. Joints out." en twee pillen bij. Dat past bij de titel van de commit. | Feit (uit de code) | hoog | Niet nodig. |
| 2 | Het onderschrift "Knee stops at 135°" moet kloppen met de gradenboog in de bron-knieafbeelding. Het script zegt dat dit zo is, maar het ontwerp noemt voor het scharnier elders 0 tot 115° als voorbeeld. | Vermoeden | midden | Een blik op `held-knie-r4` en op de eindstop van Figure from rig in 1.2.8. |
| 3 | De pillen "Hinges + end stops" en "Ball joints" zijn betaalde functies. Dat mag alleen als Blendkit niet onder de regels van extensions.blender.org valt (ToS 6.2). | Vermoeden | midden | Bevestiging dat dit beeld alleen op Blendkit en Superhive komt. |
| 4 | De lijn en stip naar de knie staan op vaste pixels, met "GOK ±8 px" in de code. De stip kan naast de knie landen. | Vermoeden | laag | Het uitvoerbeeld bekijken met Read. |
| 5 | Het script verwijst naar `held-vierkant.json` als bron van wat Figure from rig zette. Dat bestand zit niet in deze wijziging. | Vermoeden | midden | Controleren dat het bestand bestaat en "Hinges + end stops" en "Ball joints" bevat. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Het script is 111 regels. Geen tests aangepast, geen persoonsgegevens of sleutels. | Feit | hoog | Bestanden onder ±400 regels; tests niet aangepast. |
| 2 | Er staat geen uitslag van de blinde test in de wijziging, terwijl de commit hem noemt (tegen Printwright, BedSplit, RegoSplit). Dit is een hoofdbeeld dat een klant als eerste ziet. | Feit | hoog | Blinde test `organisatie/blindtest/`: zonder uitslag GESLAAGD is het akkoord nee. |
| 3 | De pixelposities in de code zijn eerlijk als GOK gemarkeerd. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK. |
| 4 | Het script gebruikt vaste paden naar lettertypen onder `/mnt/skills/...` en `/usr/share/fonts/...`. Op een andere machine draait het niet zonder aanpassing. | Feit | hoog | Reproduceerbaarheid; alleen een kan. |
| 5 | Het beeld is gemaakt uit een Blender-render (Cycles), niet met AI. | Vermoeden (zo staat het in de commentaar) | midden | Geen AI-beeld op Steam; Steam is hier niet aan de orde. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Ik kan niets zien. Uit de code leid ik af dat de kop groot is (112 px) en op 256 px leesbaar zou kunnen zijn. Dat is een vermoeden. | Het 256-bestand naast de concurrenten bekijken. | klein |
| 2 | De inzet is zo gemaakt dat hij dezelfde knie en hoek toont als de tekst. Dat is een goed idee voor duidelijkheid. Of het lukt, is niet te zien. | De uitsnede (±4 px) en de stip controleren. | klein |
| 3 | De tekst links is weggewerkt met inpaint en een donker verloop. Restanten of vlekken zijn mogelijk. | Het beeld 1:1 bekijken. | klein |

## Deel C: is het goed genoeg?
Er is geen blinde-testuitslag en ik kan de beelden niet zien. Daarom geef ik geen cijfers.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Beeld niet gezien. Het moet naast het beste concurrentbeeld worden gelegd (Read). |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Zelfde reden. |
| Zou Thijs er trots op zijn? | geen cijfer | Zelfde reden. Daan keurt het uiterlijk. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. De uitslag van de blinde test tegen Printwright, BedSplit en RegoSplit ontbreekt. Voeg hem toe (alleen GESLAAGD telt) en verwijs ernaar vanuit de keuring.
2. De drie cijfers uit deel C ontbreken. Elk cijfer onder 8 is nee. Een mens of agent met beeld moet ze invullen, met het beste concurrentbeeld ernaast.

**Kan**
1. Controleer dat 135° klopt met de eindstop van de add-on en met de bron-gradenboog.
2. Controleer dat de stip echt op de knie staat (vaste pixels, GOK ±8 px).
3. Bevestig dat Blendkit de betaalde functies op een hoofdbeeld toestaat.
4. Neem `held-vierkant.json` mee in de wijziging, of verwijs naar de plek ervan.
5. Maak de lettertypepaden instelbaar via een omgevingsvariabele.

---
Automatische keurder, model `claude-sonnet-5-5`, 21273 tokens in, 3027 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
