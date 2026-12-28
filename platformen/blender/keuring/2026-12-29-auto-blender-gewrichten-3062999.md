# Keuring blender-gewrichten heel_bereik (heup neemt onderbeen mee), 29-12-2026, automatische keurder
Wat ik keurde: commit 306299958 (22e5838..3062999), bestanden `click_joints/betaald/heel_bereik.py` en `e2e/toetsen_meer_figuren.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
(De opdracht is de commitbeschrijving. `ontwerp.md` noemt dit niet apart. Wel geldt de belofte "hoe ver het buigt voor het ergens tegenaan komt".)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `_mee` zoekt de delen onder een lid (dij: scheen en voet; bovenarm: onderarm en hand) en voegt ze samen met het bewegende deel. Die delen tellen dan niet meer als obstakel. | Feit (uit de diff) | Hoog | n.v.t. |
| 2 | De opmerking "heup raakte op 0° zijn eigen onderbeen (AvatarSample_D)" is niet te toetsen. De test gebruikt blokken, niet dat figuur. | Vermoeden dat de fix daar werkt | Midden | Een e2e-run op AvatarSample_D met een heupbereik boven 0° en zonder vals "raakt". |
| 3 | De nieuwe testscheen zit verder van de heup dan de dij. Zonder de fix zou hij eerder tegen de muur komen en dus een lager bereik geven. De test lijkt dus het verschil te meten. | Vermoeden (de rest van `raakt` en de blokmaten staan niet in de diff) | Midden | De test groen met de fix en rood zonder de fix. |
| 4 | Een lid dat in twee stukken is gesneden (onderste dijstuk bij de knie, ook `cj_lid` "thigh") staat niet in `_mee`. Het kan bij het heupbereik als vast obstakel blijven meetellen. | Vermoeden | Laag tot midden | Een run met een dij die ook een kniegewricht heeft: raakt de heup dan op een dijstuk? |
| 5 | Nieuwe drempel `MELDEN` = 10°. Kleinere dalingen worden nog wel in het bereik van het gewricht gezet, maar komen niet meer in het bericht. | Feit | Hoog | n.v.t. (een keuze die niet in het ontwerp staat, zie Kan) |
| 6 | Alleen de test voor dij en scheen is toegevoegd. Bovenarm, onderarm, voet en een lid zonder kant ("spine") zijn niet getoetst. | Feit | Hoog | n.v.t. |
| 7 | Er is geen uitslag van een draaiende run meegestuurd. Of de test slaagt, blijft dus onbekend. | Feit | Hoog | De groene run van `toetsen_meer_figuren.py` voor deze commit. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De test is uitgebreid, niet versoepeld. De eis `max(kreeg) == min(kreeg)` en de grens van 4° zijn gelijk gebleven. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `toetsen_meer_figuren.py` is na deze wijziging ±385 regels (afgeleid uit de hunknummers), dicht bij de grens. De lengte van `heel_bereik.py` is niet te zien. | Vermoeden | Midden | Bestanden onder ±400 regels |
| 3 | `architectuur.md` zit niet in de wijziging. Als daar staat hoe `heel_bereik` het bereik meet, is dat nu verouderd. Het stuk dat ik zag is afgekapt. | Vermoeden | Laag | architectuur.md bijgewerkt |
| 4 | Geen persoonsgegevens, sleutels, beelden of geluid in de wijziging. | Feit | Hoog | Geen persoonsgegevens, geen AI-beeld of -geluid |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Niets zichtbaars gewijzigd, ik kan hier niets zien of spelen. Voor de koper is het wel beter als het bereik van heup en schouder niet meer te laag uitvalt. Dat moet op een echt figuur gezien worden. | Een schermafbeelding van heup en schouder met het nieuwe bereik, door Daan of Iris. | klein |
| 2 | Wie een daling van minder dan 10° mist in het bericht, ziet die alleen als getal in het paneel. | Een korte regel in het paneel als het bereik lager is dan beloofd. | klein |

## Deel C: is het goed genoeg?
Alleen een rekenstap, geen beeld, tekst of spel voor een klant. Cijfers 1 tot 10 en een vergelijking met een concurrent zijn niet van toepassing, en de blinde test geldt niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Draai de run `toetsen_meer_figuren.py` en meld de uitslag. Dat is de enige echte bevestiging van punt 3 en 7. Zonder groene run niet uitbrengen.
- Controleer op AvatarSample_D dat de heup nu een bereik boven 0° haalt (punt 2).
- Neem het onderste dijstuk of bovenste scheenstuk van een lid dat in twee stukken is gesneden mee in `_mee`, of toets dat (punt 4).
- Voeg een testgeval toe voor bovenarm en onderarm (punt 6).
- Leg de keuze van 10° vast in `ontwerp.md` of `architectuur.md` en werk `architectuur.md` bij als het meetgedrag daar staat (punt 5 en B3).
- Hou `toetsen_meer_figuren.py` in de gaten, zodat het niet over de 400 regels gaat.

---
Automatische keurder, model `claude-sonnet-5-5`, 21577 tokens in, 6020 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
