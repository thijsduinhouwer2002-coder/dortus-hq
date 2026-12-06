# Keuring gratis Click Joints 0.1.5 zonder beoordeelregel, 6 dec 2026, Lotte
Wat ik keurde: `producten/blender-gewrichten/uitgave/click_joints-0.1.5.zip` (sha256 94d6d2da...4067, zelf nagerekend, klopt), issue 984 / 981
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `diff -r` van uitgepakte 0.1.4 en 0.1.5: alleen `meld.py` (BEOORDEEL_GRATIS leeg, vroege return False) en `version = "0.1.5"`. Niets anders. | Feit (GEZIEN) | hoog | |
| 2 | Eigen test met bpy 5.3.0, zip geladen, kubus met `cj_passing = groen` en een export: `BEOORDEEL []`, `vraag False`; paneel tekenen geeft alleen de knop "Report a problem", geen regel "Leave a rating". | Feit (GEZIEN) | hoog | |
| 3 | Afwijsreden Click Cuts Lite "intrusive pop-up asking for rating" staat echt op de approval-queue-pagina (curl). Live Click Joints staat op 0.1.4 (curl). | Feit (GEZIEN) | hoog | |
| 4 | `extension validate` niet zelf gedraaid (bpy-module heeft geen Blender-CLI); bouwer meldt groen. Wijziging is zo klein dat het manifest verder gelijk is aan de live 0.1.4. | Vermoeden | hoog | validate in Blender 4.2+ |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen link of tekst naar Pro of dortus.com in de UI; alleen het manifestveld website (mag) en "Report a problem". | Feit | hoog | Extensions-regels, geen reclame |
| 2 | Maintainer is het bedrijfsadres van Dortus, stond al zo in live 0.1.4. Geen persoonsgegevens. | Feit | hoog | harde regel 2 |
| 3 | Notes 0.1.5 eerlijk en kort, geen AI, geen printbewering. | Feit | hoog | harde regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Paneel is rustiger zonder de vraag. Nadeel: geen duwtje meer naar een review (0 reviews op Extensions). | Reviews via andere weg vragen (outreach, Gumroad-mail na aankoop), niet in de add-on. | klein |

## Deel C: is het goed genoeg?
Geen nieuw beeld of nieuwe winkeltekst; alleen een regel minder in het paneel. Lat (beste gratis add-ons op Extensions) vraagt nergens in de UI om een beoordeling, dus dit brengt hem op dat niveau.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Schoon paneel zoals de goedgekeurde add-ons; niets wat een reviewer als opdringerig kan zien. |
| Zou ik het zelf gebruiken? | 8 | Zelfde werking als 0.1.4, minder ruis. |
| Zou Thijs er trots op zijn? | 8 | Haalt een afwijsrisico weg zonder iets te breken. |

## Moet
Niets.

## Kan
- Dode code "Leave a rating" kan in de gratis build ooit weg; nu ongevaarlijk, wordt nooit getekend.
