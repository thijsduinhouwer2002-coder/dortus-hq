# Keuring blender-gewrichten (tijdcorrecties en stand blinde test), 28-11-2026, automatische keurder
Wat ik keurde: commits f442306..17a1fdb (17a1fdb85), vier tekstbestanden onder `producten/blender-gewrichten/` (KAART.md en drie plakkaarten)
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is de commitbeschrijving: tijden rechtzetten en de stand van de blinde test vastleggen (#417, #418). Er is geen code of winkeltekst veranderd.
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | In de diff staan de tijden in alle vier de bestanden aangepast: KAART en plak-bovenkant van 22:00 naar 21:25, plak-superhive-free en plak-gratis van 21:45 naar 21:15, en "curl 21:55" naar "21:25". | Feit | hoog | Staat zo in de diff. |
| 2 | De commit zegt "40 minuten te vroeg", maar de correcties zijn 30 of 35 minuten. De tekst klopt dus niet precies met de wijziging. Alle tijden zijn "±", dus het is klein. | Feit | hoog | Een tijdstempel van de oorspronkelijke edits of de commit zelf. |
| 3 | De nieuwe regel "Stand 28 nov 21:35" meldt dat de blinde test zonder uitslag bleef door Gemini HTTP 429. Dat past bij "Nog niet plakken" bovenaan het bestand. | Feit (wat er staat), vermoeden (of het klopt) | midden | Het log van run 46185348896 moet 429 tonen. Dat kan ik uit de tekst niet zien. |
| 4 | Er staat dat kandidaat C letterlijk in de set staat (derde item van `ons`). De set zelf zit niet in de wijziging. | Vermoeden | laag | `organisatie/blindtest/sets/click-joints-pro-bovenkant.json` openen en het derde item van `ons` lezen. |
| 5 | Er staat dat schouder en heup op de huid pas met 1.2.10 komen. De KAART-regel over 1.2.10 noemt Neck, Knee, Elbow en Ankle, maar niet schouder of heup. | Vermoeden | midden | De changelog of toetsen van Pro 1.2.10 nalezen voor schouder en heup. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen code of test aangepast en geen bestand dicht bij 400 regels geraakt. | Feit | hoog | Tests en bestandsgrootte |
| 2 | In de diff zie ik geen persoonsgegevens, sleutels of wachtwoorden. | Feit | hoog | Geen persoonsgegevens |
| 3 | De nieuwe bewering heeft een bron: "GEZIEN run 46185348896". Oude cijfers behouden hun labels. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De tekst blijft CONCEPT met "Nog niet plakken", en er komt geen AI-beeld of -geluid bij. | Feit | hoog | Alleen CONCEPT, geen AI op Steam |
| 5 | `architectuur.md` hoeft niet bijgewerkt: er is geen code veranderd. | Feit | hoog | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Geen klantzichtbaar beeld of tekst veranderd, dus niets om te spelen of zien. Ik beoordeel hier niets. | Geen actie. Het plakken blijft wachten op de blinde test en keuring Daan. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: dit zijn interne plakkaarten en notities, geen beeld, video, winkeltekst die al live staat, spel of site. Ik geef daarom geen cijfers en er is geen blinde test nodig voor deze wijziging. De blinde test en de keuring door Daan gelden pas voor de winkeltekst zelf, voor het plakken.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet in de commit of op de KAART dat de correctie 30 tot 35 minuten was, of laat "40 minuten" weg. Nu klopt het getal niet met de wijziging.
- Controleer of Pro 1.2.10 schouder en heup op de huid echt bevat, voordat die zin in de winkeltekst komt (deel A, punt 5).
- Controleer in de set dat kandidaat C letterlijk is zoals genoteerd, en lees het 429-log van run 46185348896 (deel A, punt 3 en 4). Doe dit voor de blinde test opnieuw start.

---
Automatische keurder, model `claude-sonnet-5-5`, 22244 tokens in, 3378 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
