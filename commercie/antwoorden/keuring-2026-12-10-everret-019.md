# Keuring vervolgmail Mixamo-koper (0.1.9 en CJT[code staat bij Thijs]), 10 dec 2026, aparte keurder (niet de maker)
Wat ik keurde: `commercie/antwoorden/2026-12-10-everret-019.md` (concept, niet gecommit), getoetst aan keuring en nakeuringen `keuring/2026-12-10-stap2.md`, CHANGELOG 0.1.9, `winkel/plak-gratis-0.1.9.md` en `click_joints/paneel.py` en `gewricht.py` op `origin/claude/blender-stap2` (f520778fc), `organisatie/voorraad/bevindingen-mixamo-2026-12-10.md`, de verzonden mail en keuring in `dortus-uitgaven/klanten/everret/`, `commercie/geplaatst.md`, de Gumroad-kortingslink (curl) en extensions.blender.org (curl).
Akkoord: nee (twee moet-punten, kleine tekstwijzigingen; daarna nakeuring van alleen die punten)

## Deel A: doet het wat beloofd is?
(opdracht hoofdchat: bedanken voor het geduld; zeggen wat gratis 0.1.9 oplost voor zijn model, alleen wat getest is; CJT[code staat bij Thijs] 25% op Pro, 1 keer; pas na de tag; alleen voornaam)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Bedankt voor het geduld en het model, begin en slot ("As a thank you for the time you put into this"). Kort (239 woorden), warm, ondertekend "Thijs, Dortus". | feit | hoog | |
| A2 | **"Your test changed the free version ... two things that came straight from your report."** Hij testte niet; wij testten zijn model. Van de twee punten komt alleen de kogelplek uit zijn melding ("de bal kwam net naast de 3D-cursor", bevindingen punt 2). Het trage model (punt 5) is onze proef: gratis Place joint 60 tot 260 s op 233.892 vlakken. In de verzonden mail staat alleen "Figure from rig takes a while: about 12 minutes here" (Pro), niets over de gratis Place joint. | feit | hoog | bevindingen punt 2 en 5; antwoord.md |
| A3 | **"Your model has over 200,000 faces, and a joint took minutes with nothing on screen."** Leest alsof hij dat zelf meemaakte. Het cijfer klopt (233.892 na Make watertight, GEZIEN in onze proef), en 0.1.8 had geen voortgang, maar het was onze proef. Zie Moet 1. | feit | hoog | bevindingen punt 5 |
| A4 | "Ball centre 6 mm past cursor": letterlijk op het schermbeeld van nakeuring 2 (8 mm kogel) en in `paneel.py` regel 77. Als voorbeeld juist. Kanttekening: hij gebruikte Auto; dan staat er "Ball centre 0.7 x size past cursor" (regel 75), niet op een beeld gezien. "for example" dekt het. | feit | hoog | paneel.py, nakeuring 2 |
| A5 | "After placing, the message says it again": `gewricht.py` regel 315 tot 317: zonder bijstelling "Ball centre N mm past the cursor, along the axis.", met Shift + rechtsklik "Ball centre N mm from the cursor." In het tweede geval is het een ander getal dan vooraf. "says it again" is net te stellig. | feit | midden | Place joint met en zonder huidcursor |
| A6 | "the panel now says up front that each joint can take minutes": `GROOT_VLAKKEN = 150_000`, label "Each joint can take minutes", schermbeeld nakeuring 2. Zijn model (233.892) zit erboven. Klopt. | feit | hoog | paneel.py regel 65, 138 tot 139 |
| A7 | "Blender shows a progress counter while it works": code (`progress_begin`, getal op de muiswijzer) en toets met nep-WM; op het scherm niet gezien (keuring A6). De CHANGELOG zegt hetzelfde. Standaard Blender-API, dus waarschijnlijk juist, maar niet met eigen ogen gezien. | feit (code), zichtbaarheid vermoeden | midden | schermopname tijdens een lange Place joint |
| A8 | "not solved yet: the knees and hips that Figure from rig in Pro skipped ... and the neck at its base": eerlijk, klopt met de verzonden mail en plakkaart punt 4 (Pro 1.2.22 niet uit, kopermodel niet opnieuw geprobeerd). Nektip gelijk aan de verzonden mail (Good fit 13,5 mm op 200 mm). Schouders worden niet genoemd; dat mag, hij heeft het al gelezen. | feit | hoog | antwoord.md |
| A9 | **"or download it again from the page where you got it"**: hij is een itch-klant (geplaatst.md 10 dec 09:19). De plakkaart 0.1.9 noemt als plekken voor de nieuwe zip extensions.blender.org, dortus.com, Gumroad gratis, Printables en Superhive, maar **niet itch** (https://thijs-dortus.itch.io/click-joints, curl 200). Haalde hij de gratis versie op itch, dan krijgt hij daar 0.1.8 en ziet hij niets van wat de mail belooft. De verzendvoorwaarde in het concept noemt alleen de tag en extensions.blender.org. Zie Moet 2. | feit (plakkaart), herkomst van zijn download vermoeden | hoog | waar hij de gratis versie haalde; itch-pagina na de release |
| A10 | CJT[code staat bij Thijs]: curl op de link met code geeft HTTP 200 en in de pagina `"percents":25`, één product, `expires_at` null. Een verzonnen code geeft geen discount-blok, dus de code is echt actief. "one time" komt uit geplaatst.md 18:50 (1 gebruik), niet op de pagina te zien. Link heeft een eigen `utm_source=mail-mixamo-019`. Geen nieuwe prijs genoemd. | feit | hoog | curl 10 dec |
| A11 | Verzendvoorwaarde staat bovenaan: pas na de tag `click-joints-v0.1.9` en 0.1.9 op extensions.blender.org. Nu: geen tag op origin (alleen v0.1.8), extensions.blender.org toont 0.1.8 (curl). De keuring van 0.1.9 is ook nog niet volledig akkoord (M5 groene suite, M6 direct-paneel open). "Click Joints 0.1.9 is out now" mag dus pas als dat allemaal rond is. | feit | hoog | ls-remote, curl |
| A12 | Onderwerp "Re: Click Joints Pro" en draad "Click Joints Pro" in het concept; de verzonden mail had "Re: Click Joints and your Mixamo rig". Als het antwoord in de bestaande draad gaat neemt Gmail het onderwerp van de draad; geen klant ziet het verschil, maar de hoofdchat moet de goede draad vinden. | feit | midden | Gmail-draad |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "printed", "clicks", "snaps", "not print tested". Geen belofte over de print. | feit | hoog | regel 5 |
| B2 | Geen v1.3- of Pro 1.2.22-functies. De losse-stukmelding uit Pro wordt bewust niet genoemd. | feit | hoog | regel 5, masterplan |
| B3 | Alleen de voornaam in mail en bestandsnaam; geen achternaam, adres of mailadres. `check.py`: "Controle openbare repo: OK". Of "Everret" de naam is die hij zelf gebruikt kon ik niet zien (de verzonden mail begon met "Hi,"); de opdracht zegt van wel. | feit (check), naam vermoeden | midden | regel 2 |
| B4 | Bronnen per zin staan erbij, met GEZIEN en waar nodig de grens (voortgang niet op het scherm gezien). Netjes. Uitzondering: de bron bij A3 noemt onze proef, de mailzin maakt er zijn ervaring van. | feit | hoog | regel 5 |
| B5 | CONCEPT, verzending door de hoofdchat in de bestaande draad, mail 1 in deze draad sinds de verzonden mail van vandaag: geen spam. Geen gedachtestreepjes in de mail. | feit | hoog | regel 4, 8 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Een koper die ziet dat zijn melding tot een update leidde, en eerlijk hoort wat nog niet werkt: dat bouwt vertrouwen. De korting voelt als dank, niet als verkoop. | | |
| C2 | Hij kreeg eerder een itch-link voor Pro, nu een Gumroad-link. Kan even verwarren ("waar moet ik nu kopen?"). | Eén bijzin: "(the code works on Gumroad)". Staat er al half; prima zo. | klein |
| C3 | De kogelplek-uitleg zegt dat het paneel het getal toont, maar niet wat hij ermee doet. | "so you can put the cursor a bit before the spot where you want the ball" maakt het bruikbaar. Alleen als dat zo klopt met de as (1,4 r langs de as, ja). | klein |
| C4 | Studio niet genoemd; eerder wel ("if you plan to sell printed figures"). Hoeft niet opnieuw. | | |

## Deel C: is het goed genoeg?
Geen winkelbeeld, dus geen blinde test. Vergeleken met de verzonden mail van 10 dec (zelfde draad) en `2026-12-10-koper-knie-v2.md`.
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Kort, persoonlijk, concreet ("Ball centre 6 mm past cursor"), eerlijk over wat open blijft. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja: zichtbare zorg plus 25% korting zonder druk. |
| Zou Thijs er trots op zijn? | 7 | Nog niet: "your test" en "a joint took minutes" maken van onze proef zijn ervaring, en de update-weg kan bij itch op 0.1.8 uitkomen. Na Moet 1 en 2: 8. |

## Moet (blokkeert akkoord)
1. **A2/A3: niet doen alsof hij testte of het trage model meemaakte.** Bijvoorbeeld: "Thanks to your model, the free version changed: Click Joints 0.1.9 is out now, with two things we found while testing it." En bij Large models: "Your model has over 200,000 faces, and in our test a joint took minutes with nothing on screen." Bronregel "came straight from your report" mee aanpassen (alleen punt 2 kwam uit zijn melding).
2. **A9: de update-weg moet hem op 0.1.9 brengen.** Of in de mail een vaste link naar een plek die zeker 0.1.9 heeft (de pagina op extensions.blender.org, of dortus.com/click-joints, met eigen utm), in plaats van "the page where you got it"; of de verzendvoorwaarde bovenaan uitbreiden met "en de gratis versie op itch is ook 0.1.9" en itch in de plakkaart laten opnemen (hoofdchat, kapitein). Hoe dan ook pas versturen als de plek waar hij heen gaat 0.1.9 geeft (curl).

## Kan (mag later)
1. A5: "After placing, the message says it again" wordt "After placing, the message tells you where it landed." (klopt voor beide meldingen).
2. A7: "a progress counter shows while it works" is gelijk aan de CHANGELOG; mag blijven. Wie het één keer op het scherm ziet tijdens een lange Place joint, maakt het GEZIEN.
3. A11: bij versturen ook nagaan dat de keuring van 0.1.9 volledig akkoord is (M5 en M6 direct-paneel), en dat de paneeltekst "Ball centre N mm past cursor" daarbij niet meer veranderde; anders het voorbeeld in de mail nakijken.
4. A12: onderwerp en draadnaam in het concept gelijk trekken met de echte draad ("Re: Click Joints and your Mixamo rig"), zodat de hoofdchat de goede draad pakt.
5. C3: één bijzin wat hij met het getal doet.

## Nakeuring (10 dec, zelfde keurder, alleen Moet 1 en 2 en Kan 1, 4, 5)
| Punt | Oordeel | Wat ik zag |
|---|---|---|
| Moet 1 | bijna | "Thanks to your model, the free version changed ... two things we found while testing it" en "in our test a joint took minutes" kloppen. **Maar één restje:** "Two things from your test are not solved yet" (alinea 4) zegt nog steeds dat hij testte. |
| Moet 2 | opgelost | Vaste link https://extensions.blender.org/add-ons/click-joints/ (curl 200; toont nu 0.1.8). Verzendvoorwaarde: pas als die pagina 0.1.9 toont en de keuring van 0.1.9 volledig akkoord is (M5, M6 direct), paneeltekst ongewijzigd. Goed. |
| Kan 1 | opgelost | "the message tells you where it landed": klopt voor beide meldingen. |
| Kan 4 | opgelost | Onderwerp "Re: Click Joints and your Mixamo rig", gelijk aan de verzonden mail. |
| Kan 5 | opgelost | "so you can put the cursor a little before the spot where you want the ball": klopt, het kogelmidden ligt 1,4 r voorbij de cursor langs de as. |
| Overig | kan | Bronregel noemt nog "the message says it again" (oude zin), bijwerken. "Thanks again ... Thanks to your model" twee keer thanks achter elkaar; mag. Statusregel zegt GEKEURD terwijl de nakeuring liep; na deze nakeuring wel juist. check.py: OK. |

Akkoord na nakeuring: **ja, mits** in alinea 4 "Two things from your test are not solved yet" wordt "Two things from testing your model are not solved yet" (of "Two things are not solved yet"). Alleen die woorden wijzigen; dan geen nieuwe keuring nodig. Verzenden blijft gebonden aan de verzendvoorwaarde bovenaan het concept.
