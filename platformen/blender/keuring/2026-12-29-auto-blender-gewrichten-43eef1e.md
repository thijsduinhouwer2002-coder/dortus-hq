# Keuring blender-gewrichten, import in toets meer figuren, 29-12-2026, automatische keurder
Wat ik keurde: commit 43eef1ee2 (0bdb019..43eef1e), bestand `producten/blender-gewrichten/e2e/toetsen_meer_figuren.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging voegt in blok 10 één regel toe: `fig = importlib.import_module(P + "figuur")`. Het is dezelfde schrijfwijze als de regel erboven voor `heel_bereik`, dus `P` en `importlib` bestaan daar al. | Feit | hoog | Staat in de diff. |
| 2 | De commit zegt dat `fig` in blok 10 ontbrak en terugkomt. Of blok 10 `fig` echt gebruikt, kan ik uit de diff niet zien. | Vermoeden | midden | Een groene e2e-run met blok 10 in 4.2.23, 5.2.3 en 5.3.0, of een zoekactie naar `fig.` onder regel 398. |
| 3 | De wijziging raakt geen add-on-code, alleen een proefscript. Voor de gebruiker verandert niets. De opdracht (Pro 1.2.8 en verder) wordt er niet door aangetast. | Feit | hoog | Alleen dit ene bestand is gewijzigd. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De toets wordt niet versoepeld. Er komt alleen een ontbrekende import bij, geen drempel of controle verandert. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | Het bestand loopt al tot voorbij regel 395 in `main()`, dus het zit vermoedelijk al rond of boven de 400 regels. Deze ene regel verandert daar weinig aan. | Vermoeden | midden | Bestanden onder ±400 regels. Het `wc -l` van het bestand zou het bevestigen. |
| 3 | `architectuur.md` hoeft niet mee: er is geen gedrag of onderdeel veranderd. | Feit | hoog | architectuur.md bijgewerkt |
| 4 | Geen persoonsgegevens, sleutels, cijfers of spelerstekst in de diff. | Feit | hoog | Persoonsgegevens, cijfers, Hats-tekst |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Niet van toepassing: er is niets wat een speler of koper ziet of speelt. | Niets nodig. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing, want er is geen beeld, winkeltekst, spel of site veranderd en dus ook geen blinde test nodig. Er zijn geen cijfers gegeven en er is geen reden voor Akkoord: nee uit deze lat.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Laat de volgende e2e-run (`toetsen_meer_figuren.py`, blok 10) groen zijn in alle drie de Blender-versies voor je op deze commit bouwt. Dat is het enige bewijs dat de import het gat echt dicht.
- Kijk of het bestand boven de 400 regels is gekomen. Zo ja, splits blok 10 later af in een eigen toetsbestand.

---
Automatische keurder, model `claude-sonnet-5-5`, 19197 tokens in, 1851 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
