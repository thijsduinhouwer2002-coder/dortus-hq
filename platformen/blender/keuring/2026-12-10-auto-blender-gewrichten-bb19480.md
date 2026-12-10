# Keuring brug gratis kit naar Studio (statusregel plakkaart), 10-12-2026 07:20 NL, automatische keurder
Wat ik keurde: commit bb19480bb, bestand `producten/blender-gewrichten/winkel/plak-brug-gratis-kit.md` (alleen de statusregel)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging zet de status van GEKEURD naar GEPLAATST 10 dec. Dat is de enige wijziging in het bestand. | Feit | hoog | Het diff zelf. |
| 2 | Of de brug echt op 4 plekken live staat (Printables, Gumroad, BOOTH, dortus.com/avatar/free-kit/) kan ik niet zien. De commit past alleen de statusregel aan en voegt geen bewijs toe. | Vermoeden | midden | De live pagina's met de Pro- en Studio-links en de UTM-tags uit de kaart, of een regel per plek in `commercie/geplaatst.md`. |
| 3 | In de kaart staat dat Studio $49 live is sinds 10 dec 08:15. De keuring is van 07:20 NL, dus dat tijdstip ligt na nu. Misschien is het een tikfout of een ander tijdstip. | Vermoeden | laag | De tijdstempel in `commercie/geplaatst.md` en of de Studio-pagina nu bereikbaar is. |
| 4 | De regel "Onderaan staat nu alleen Click Joints Pro" in "Waarom" beschrijft nu de oude situatie. | Feit | hoog | Dezelfde kaart, regel "Waarom (geld)". |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen code en geen tests aangepast, het bestand is kort. | Feit | hoog | Tests niet aangepast om te slagen, bestanden onder ±400 regels |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de gewijzigde regel. | Feit | hoog | Geen persoonsgegevens |
| 3 | Het verkoopeffect is als GOK gemarkeerd. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De architectuur verandert niet, dus `architectuur.md` hoeft niet bij. | Feit | hoog | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | In de wijziging zit niets wat een speler of koper ziet. De plaatsingen zelf zitten niet in de tekst, dus ik kan ze niet beoordelen. | Iris of Daan kijken naar de vier live pagina's: is de brug naar Studio na 30 seconden duidelijk en staat de prijs erbij? | klein |

## Deel C: is het goed genoeg?
Niet van toepassing op deze wijziging: er is geen beeld, video, winkeltekst of site meegestuurd, en dus geen blinde test of vergelijking met een concurrent. Ik geef daarom geen cijfers. De vier live plaatsingen moeten nog door een mens of agent met oog worden bekeken.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Zet bij de status een verwijzing naar het bewijs, bijvoorbeeld de regel in `commercie/geplaatst.md` met tijd en vier links, zodat GEPLAATST toetsbaar is.
2. Controleer het tijdstip "Studio live sinds 10 dec 08:15" tegen deze keuring van 07:20. Eén van de twee klopt niet, of het is een andere tijdzone.
3. Pas "Waarom (geld)" aan naar de nieuwe stand, of zet "was" erbij.
4. Laat de vier live pagina's apart keuren op uiterlijk en duidelijkheid, want dat valt buiten wat ik uit deze tekst kan zien.

---
Automatische keurder, model `claude-sonnet-5-5`, 19190 tokens in, 2821 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
