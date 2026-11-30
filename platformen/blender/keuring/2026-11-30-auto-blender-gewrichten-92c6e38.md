# Keuring blender-gewrichten, KAART-notitie cursor op de huid, 30-11-2026, automatische keurder
Wat ik keurde: commit 92c6e3866 (alleen `producten/blender-gewrichten/KAART.md`, +2 regels)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging is alleen een kaartnotitie. De code van #593 (tak `claude/blender-593` 63717a7) zit niet in deze diff, dus ik kan niet zien dat Place joint de cursor naar het midden van het lid schuift. | Feit | Hoog | De codediff van 63717a7 en de test in e2e 46358218315. |
| 2 | De notitie zegt dat een robotknie eerst rood was en nu Good fit geeft met kogel 11,5 mm, en dat de staaf 0,000 mm van de as ligt. Dat past bij het doel van #593 (cursor op de huid gaf "Too thin"). | Vermoeden | Midden | Het log van e2e 46358218315 in 4.2.23, 5.2.3 en 5.3.0. |
| 3 | De notitie belooft dat het in de eerstvolgende gratis versie en in Pro 1.2.10 komt, niet vóór de plak van 1.2.9. Dat is consistent met de rest van de kaart (0.1.3, plak 1.2.9). | Feit | Midden | Nee, de planning klopt met de tekst die ik zie. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Cijfers in de notitie zijn gemarkeerd met GEZIEN (Regisseur, e2e, 11,5 mm, 0,000 mm). Er staat geen GOK of DERDEN zonder bron. | Feit | Hoog | Cijfers met GEZIEN, DERDEN of GOK |
| 2 | `architectuur.md` is in deze diff niet bijgewerkt, terwijl het gedrag van Place joint verandert (cursor schuift, lidas). Dat kan op de code-tak gebeurd zijn. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 4 | De notitie zegt dat de tests niet zijn aangepast of juist wel; dat blijkt niet uit deze diff. | Vermoeden | Laag | Tests niet aangepast om te slagen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een cursor die vanzelf verschuift, kan verrassen: de speler zette hem zelf op de huid. | Eén korte melding in het paneel ("Cursor moved to the middle of the limb"). | Klein |
| 2 | Het vangt een veelgemaakte fout af (Shift + rechtsklik op de huid), dus waarschijnlijk minder frustratie bij de eerste klik. | Een screenshot van voor en na in de winkelplaatjes of changelog, als Daan dat wil. | Klein |

## Deel C: is het goed genoeg?
Er is geen beeld, video of winkeltekst om te beoordelen, alleen een interne notitie. Cijfers geef ik daarom niet. Dit telt niet als reden voor nee. Wel moet Daan (keuring #614) het gedrag in de echte Blender zelf bekijken.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets.

**Kan:**
- Controleer bij de codewijziging van 63717a7 dat `architectuur.md` is bijgewerkt.
- Controleer dat de tests niet zijn aangepast om te slagen.
- Voeg bij Place joint een melding toe als de cursor verschuift.
- Laat Daan het gedrag in de echte Blender bekijken (#614) voor het in 0.1.3 of Pro 1.2.10 gaat.

---
Automatische keurder, model `claude-sonnet-5-5`, 18564 tokens in, 2413 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
