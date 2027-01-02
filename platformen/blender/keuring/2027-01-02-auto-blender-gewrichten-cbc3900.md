# Keuring blender-gewrichten Pro 1.2.41 (nek_kaak), 02-01-2027, automatische keurder
Wat ik keurde: commit cbc3900ea (architectuur.md, nek_kaak.py, nek_taille.py, e2e/toetsen_nek_taille.py, keuring/1.2.41/keuring.md)
Akkoord: ja

Ik zie alleen tekst. Ik heb niets gedraaid en geen beelden gezien. Er is geen uitslag van een e2e-run meegestuurd.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De belofte "onderkaak gaat mee met het hoofd of er komt geen nek" staat in de code. Een kaak die aan de romp blijft geeft reden KAAK. Daarna volgen twee lagere sneden, en die tellen alleen bij minstens 90% van de kaak in het hoofd. Lukt dat niet, dan is er geen nek. | Feit (uit de code gelezen) | hoog | Een groene e2e-run op het log van `toetsen_nek_taille.py` in 5.x. |
| 2 | De nieuwe test kan slagen zonder dat de kaak meegaat. `aan_romp == 0` geldt ook als er helemaal geen nek is gesneden, want dan is `romp` leeg. Het pad "snijdt onder de kaak en de kaak gaat mee" wordt niet bewezen. Alleen `huid()` krijgt een eigen controle. | Feit | midden | Een extra eis in de test: óf geen nek, óf deel B bevat de kaakpunten. Ook de uitkomst van `knop()` zou erin kunnen. |
| 3 | `nek_kaak.hoogtes` rekent vanaf `midden` (de taille), terwijl `op_romp` vanaf `hart` (het midden van de snede) rekent. Of "hoger" in `probeer` ook vanaf `midden` telt, zie ik niet uit de diff. | Vermoeden | laag | Een proef met een kaak op bekende hoogte: komt de tweede snede echt net onder de kaak uit? |
| 4 | De Wendigo (de echte aanleiding) staat niet in de test. Alleen een kunstmatig figuur met een blok als kaak wordt getoetst. | Feit | midden | Een run op de Wendigo met een zijaanzicht van het resultaat. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is bijgewerkt met `nek_kaak.py` en klopt met de code (twee extra sneden, 90%, botgewichten). | Feit | hoog | architectuur.md bijgewerkt |
| 2 | Er is geen bestaande test aangepast om te slagen. Er zijn alleen nieuwe regels en een nieuwe figuurvariant bijgekomen. | Feit | hoog | tests niet aangepast om te slagen |
| 3 | `nek_taille.py` was al groot: de diff raakt regel 233 tot 330, dus het bestand is minstens ±330 regels. Met deze wijziging zit het dicht bij of boven 400. Het totale aantal regels staat niet in de diff. | Vermoeden | laag | bestanden onder ±400 regels (`wc -l` bevestigt of weerlegt dit) |
| 4 | Drempels als `KAAK` 0,03, `HEEL` 0,9 en `DICHTBIJ` 0,6 mm hebben geen label GEZIEN/DERDEN/GOK. Alleen de Wendigo en de sjaal zijn genoemd. | Feit | hoog | cijfers met GEZIEN/DERDEN/GOK |
| 5 | Geen persoonsgegevens of sleutels gezien. De wijziging is beperkt tot de genoemde bestanden. | Feit | hoog | geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een gebruiker ziet bij een gefaalde nek alleen de reden "a jaw or beard of the head stays on the body". Of dat duidelijk genoeg is (wat moet hij dan doen?) zie ik niet. | Een vervolgzin met een tip, bijvoorbeeld de 3D-cursor lager zetten of de kaak aan het hoofdbot koppelen. | klein |
| 2 | Een figuur met baard of kaak die onder een hoofdbot hangt kan voortaan helemaal geen nek meer krijgen. Dat is veiliger dan een verkeerde snede, maar voelt stroef. | Een knop of melding om de nek toch te forceren. | midden |

## Deel C: is het goed genoeg?
Dit is een testversie zonder beeld, niet uitgebracht, en ik kan uit tekst geen cijfer geven.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Geen beeld. Keuring door Daan of Iris bij uitbrengen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Geen winkelbeeld of tekst in deze wijziging. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Een echt zijaanzicht van de Wendigo met kaak en nek zou dit kunnen beantwoorden. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Maak de test sterker, zodat "geen nek" niet automatisch slaagt (Deel A2).
2. Voeg de Wendigo toe aan de e2e of laat een zijaanzicht zien (Deel A4).
3. Controleer de referentie van `hoogtes` (midden of hart) met een proef (Deel A3).
4. Label de drempels in `nek_kaak.py` met GEZIEN, DERDEN of GOK (Deel B4).
5. Controleer met `wc -l` dat `nek_taille.py` onder de ±400 regels blijft (Deel B3).
6. `huid()` bouwt Python-lijsten van alle punten en driehoeken. Op een zwaar figuur (±200K driehoeken of meer) kan dat tijd en geheugen kosten. Meet dat tegen de eis van onder de 5 seconden en de melding over geheugen bij zware modellen.
7. Voeg een vervolgtip toe aan de melding KAAK (Deel C1).

---
Automatische keurder, model `claude-sonnet-5-5`, 27160 tokens in, 5705 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
