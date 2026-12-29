# Keuring blender-gewrichten schouderplekken Pro 1.2.33, 28-12-2026, automatische keurder
Wat ik keurde: commit 59673fc52 (81ca769..59673fc), bestanden `click_joints/betaald/rig.py` en `e2e/toetsen_reis_vroid.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
(De opdracht is hier de commitbeschrijving: extra schouderplekken als laatste proberen, en als die niet lukken telt de uitslag van daarvoor. Het ontwerp zegt niets over dit geval.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De plekken van een half zo lang bot staan nu na de `nek_ruim`-plekken in de lijst. Ze krijgen een eigen beginpunt (`extra_vanaf`). | Feit (diff) | hoog | n.v.t. |
| 2 | Lukt geen enkele extra plek, dan worden melding, vangnet, geblokkeerd en de Auto-kogelmaat (`d_gewoon`) teruggezet naar de stand van vóór de extra plekken. Dat is wat de commit belooft. | Feit uit de code, werking niet gezien | midden | Een groene e2e-run met VRoid op 4.2, 5.2 en 5.3, met een geval waarin de extra plekken falen en de oude melding blijft staan. |
| 3 | In de kleinere-kogelronde (`kleiner > 0`) worden de extra plekken overgeslagen. De extra plekken lopen dus alleen met de gewone kogelmaat. | Feit (diff) | hoog | n.v.t. |
| 4 | Extra plekken met `mm <= 0.5` zijn uitgesloten, zodat de kogel niet in de romp belandt. Dat past bij de uitleg in de commentaar. | Vermoeden | midden | Een VRoid-run waarbij de schouderkogel buiten de romp blijft. |
| 5 | Springt de lus met `sla_tot` over `extra_vanaf` heen, dan blijft `voor_extra` leeg en wordt er niets teruggezet. Of dat kan gebeuren, kan ik uit dit stuk niet zien. | Vermoeden | laag | Het deel van de lus waar `sla_tot` wordt gezet (niet meegestuurd). |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | In `toetsen_reis_vroid.py` neemt `armen_lang` nu een bot zonder `_LowerArm`-kind mee (`J_Sec_L_UpperArm`). De eis `n == 2` is niet versoepeld. Dit is een herstel van de testopzet, geen aanpassing om te slagen. | Feit (diff) | hoog | Tests niet aangepast om te slagen: ok |
| 2 | De diff bevat geen nieuwe toets voor "extra plekken falen, oude uitslag blijft". Het nieuwe gedrag wordt alleen indirect door de bestaande VRoid-reis gedekt. | Feit | midden | Eisen toetsbaar maken |
| 3 | `rig.py` is veel langer dan ±400 regels (de wijziging zit rond regel 1362 tot 1580). Dat was al zo en deze wijziging maakt het niet merkbaar erger. | Feit | hoog | Bestanden onder ±400 regels |
| 4 | `architectuur.md`, `CHANGELOG.md` en het manifest staan niet in deze wijziging, terwijl de commit "Pro 1.2.33" noemt. Een eerdere commit in de reeks kan het versienummer al hebben bijgewerkt. | Vermoeden | laag | architectuur.md bijgewerkt |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze tekst. Het effect is dat een schouder op VRoid-figuren vaker een gewricht krijgt in plaats van een weigering. Dat is een voordeel voor de gebruiker, maar geen vermoeden over het uiterlijk. | Een schermafbeelding van de VRoid-schouder na de run (Daan). | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Het is interne zoeklogica. Er is geen beeld, geen winkeltekst en geen klantbeeld meegestuurd, dus er is niets om naast een concurrent te leggen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Zelfde reden. |
| Zou Thijs er trots op zijn? | geen cijfer | Zelfde reden. Beeld en speelplezier keuren Daan en Iris. |

Er is geen blinde test of winkelbeeld in deze wijziging, dus de cijferregel (onder 8 is nee) is hier niet van toepassing.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voeg een toets toe voor het geval "extra schouderplekken falen, de oude melding en Auto-maat blijven gelden". Zo wordt de terugzetlogica (`voor_extra`, `d_gewoon`) niet alleen indirect gedekt.
- Controleer of `sla_tot` over `extra_vanaf` kan springen (zie A5). Zo ja, zet `voor_extra` dan ook in dat pad.
- Zorg dat de e2e-run groen is in 4.2.23, 5.2.3 en 5.3.0 voordat 1.2.33 wordt uitgebracht. De uitslag zit niet in deze tekst.
- Controleer dat versie, `CHANGELOG.md` en `architectuur.md` bij 1.2.33 kloppen (zie B4).
- Het akkoord van Daan in `ontwerp.md` loopt in de zichtbare tekst tot Pro 1.2.8. Voor uitbrengen van 1.2.33 is een eigen keuring door een agent nodig.
- `rig.py` hoort uiteindelijk te worden opgesplitst (bestaand, niet door deze wijziging).

---
Automatische keurder, model `claude-sonnet-5-5`, 22052 tokens in, 4307 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
