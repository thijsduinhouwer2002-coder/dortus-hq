# Keuring blender-gewrichten: kom en pengat vrij, Ubuntu zonder Manifold, 24-12-2026, automatische keurder
Wat ik keurde: commits 0c2b4a6..dc2dfce (dc2dfcee4), zes bestanden in `producten/blender-gewrichten/`
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `een_lid_diep.py` (Pro) krijgt dezelfde kraag-, kom- en huidpunten-aanpak als `een_lid.py`. De belofte "ook in Pro" is dus bedoeld ingebouwd. | Feit dat het is aangepast, vermoeden dat het werkt | midden | Groene e2e-run met Pro in 4.2, 5.2 en 5.3 |
| 2 | Geen enkele nieuwe toets raakt `een_lid_diep.py`. De nieuwe toetsen draaien alleen op het gratis pad met een kogel. | Feit | hoog | Een Pro-toets met twee gladde benen |
| 3 | Voor de pen is nieuw: een gat-zone (`KOM`), `pen_in_b` en `MELD_PEN`. De toets "twee gladde benen" controleert de kogel (`cj_kogel_r`, `kogel_in_b`), niet de pen. | Feit | midden | Dezelfde opstelling met `soort = "PEN"` |
| 4 | `manifold_werkt` slaat de proef over als het paneel getekend wordt, en `NIET_GESNEDEN` meldt een Boolean die niets deed. Er is geen toets die een solver nabootst die niets doet. | Feit | midden | Een toets die de solver op een lege uitkomst dwingt en de melding verwacht |
| 5 | In `een_lid_diep.py` komen `_l._kraag_om_lus`, `andere_kant` en `eigen_kant` voor. Geen van drie wordt in deze wijziging gedefinieerd. | Vermoeden dat ze al bestaan, anders een NameError | laag | Een Pro-run die door `bereid_diep` komt |
| 6 | `los_stuk.ruim` telt een kruimel uit het model niet meer als lichaam. De toets dekt dat, maar vergelijkt met `== [13.8]`. | Feit, met vermoeden dat de afronding broos is | midden | Run in 4.2 en 5.2 |
| 7 | `drie_mf.py` schrijft nu in de renderstand van modifiers. Het commitbericht noemt dit niet en de toets kijkt alleen naar STL. | Feit dat 3MF niet getoetst is, vermoeden dat het werkt | midden | Dezelfde toets met `formaat = "3MF"` en een driehoeken-telling |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` staat niet in de gewijzigde bestanden. Toch zijn er nieuwe functies en gedrag bij: `_huid_punten`, `_eigen_huid`, `pen_in_b`, `NIET_GESNEDEN`, de renderstand in 3MF en `KOM` voor de pen. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | Bestaande toetsen zijn niet aangepast, alleen toegevoegd. | Feit | hoog | Tests niet aangepast om te slagen: goed |
| 3 | `gewricht.py` en `een_lid.py` zijn volgens de regelnummers in de diff ruim boven de 400 regels en groeien nog. Dit was al zo. | Feit | midden | Bestanden onder ±400 regels (kan, geen nieuwe schending) |
| 4 | Geen persoonsgegevens of sleutels gezien. | Feit | hoog | Geen persoonsgegevens: goed |
| 5 | `CHANGELOG.md` is niet bijgewerkt, terwijl de gebruiker nieuwe meldingen en een andere 3MF-uitvoer ziet. | Feit | hoog | Changelog per versie (kan) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een eerlijke fout ("Nothing was cut ... model is unchanged") is veel beter dan stil "Joint placed". | Niets, dit is goed. | klein |
| 2 | De melding noemt Linux en blender.org zonder uitleg. Een Windows-gebruiker met dezelfde foutmelding wordt daar niet wijzer van. | Een tweede zin voor andere systemen, of de verwijzing alleen op Linux tonen. | klein |
| 3 | De meldingen voor "loose piece", "ball inside other part" en "pin hole" zeggen steeds: probeer een andere plek. Een knop of voorstel voor een betere plek ontbreekt. | Later: de dichtstbijzijnde werkende plek voorstellen. | groot |

## Deel C: is het goed genoeg?
Uit tekst alleen niet te beoordelen: er is geen beeld, geen schermafdruk en geen blindtest in deze wijziging. Daarom geef ik geen cijfers. Daan en Iris keuren dit nog op beeld en gebruik, bijvoorbeeld op een figuur met twee gladde benen, in Free en in Pro.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij voor de nieuwe onderdelen (Deel B, rij 1).

**Kan**
1. Voeg een Pro-toets toe voor `een_lid_diep` met twee gladde benen (Deel A, rij 2).
2. Voeg een toets toe met een pen en `pen_in_b` (Deel A, rij 3).
3. Voeg een toets toe met 3MF en Subdivision, en noem de 3MF-wijziging in het commitbericht (Deel A, rij 7).
4. Toets de `NIET_GESNEDEN`-melding.
5. Laat een groene e2e-run in 4.2, 5.2 en 5.3 zien en controleer `_kraag_om_lus`, `andere_kant` en `eigen_kant` in `een_lid_diep.py`. De groene run is er niet bij en moet er zijn voor uitbrengen.
6. Maak de `[13.8]`-vergelijking minder broos, met een marge.
7. Zet een regel in `CHANGELOG.md`.
8. Splits `gewricht.py` en `een_lid.py` ooit onder de 400 regels.

---
Automatische keurder, model `claude-sonnet-5-5`, 30722 tokens in, 7246 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
