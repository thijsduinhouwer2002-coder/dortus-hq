# Keuring blender-gewrichten, kaartregel Pro 1.2.11 (#419), 29-11-2026, automatische keurder
Wat ik keurde: commit f13e9e338, bestand producten/blender-gewrichten/KAART.md (alleen tekst, geen code)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging voegt één alinea toe aan de kaart over #419 (preset binnen het lid). De opdracht (ontwerp.md) vraagt niets over een kaart, dus er is niets om tegen te toetsen behalve of de tekst eerlijk is. | Feit | hoog | n.v.t. |
| 2 | De tekst zegt eerlijk dat 4.2.23 en 5.3.0 alleen de stap "Betaalde build" groen hebben en dat de beelden nog liepen. Alleen 5.2.3 is helemaal groen. Dat is geen volledige groene run. | Feit (uit de tekst) | hoog | Een afgeronde run 46200779897 met alle drie de versies groen. |
| 3 | De bewering dat de fout (hele figuur in een voor- en achterhelft, met Good fit) is opgelost, staat alleen in de kaart. De code staat niet in deze wijziging. | Vermoeden | midden | De code op tak `claude/blender-419` (cdfc28a) en de toetsuitslag in het log van run 46200779897. |
| 4 | De ontwerp-akkoorden lopen tot Pro 1.2.8. Voor 1.2.11 is hier nog geen akkoord van Daan, alleen "Keuring #454" genoemd. Dat is geen blokkade voor een kaartregel, wel voor uitbrengen. | Feit | hoog | Een "Akkoord: ja" voor 1.2.11 in ontwerp.md. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Cijfers en uitslagen hebben een bronlabel (GEZIEN bij de e2e-uitslag en de maten van arm A en B). | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 2 | Geen persoonsgegevens, sleutels of wachtwoorden in de toegevoegde regels. | Feit | hoog | Geen persoonsgegevens |
| 3 | Er zijn geen tests aangepast en er is geen code gewijzigd. Het bestand is maar ±52 regels, ruim onder 400. | Feit | hoog | Tests niet aangepast, bestandsgrootte |
| 4 | architectuur.md is niet bijgewerkt. Dat hoeft hier niet, want er is geen codewijziging. Bij het samenvoegen van de code voor #419 moet het wel. | Vermoeden | midden | architectuur.md bijgewerkt |
| 5 | De regel is lang en dicht, maar leesbaar als werkkaart. | Feit | hoog | n.v.t. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Niet van toepassing: alleen een interne werkkaart, geen beeld, spel of winkeltekst.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Geen. Niets wat een klant ziet. | n.v.t. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: geen beeld, video, winkeltekst, spel of site voor klanten, dus geen blinde test en geen cijfers nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet in de kaart wanneer 4.2.23 en 5.3.0 volledig groen zijn, zodat de stand niet blijft hangen op "beelden liepen nog".
- Keur de code van #419 zelf (tak `claude/blender-419`, cdfc28a) apart en op de uitslag van het log. Deze kaartregel bewijst dat niet.
- Vraag voor uitbrengen van 1.2.11 een akkoord van Daan in ontwerp.md, want dat loopt nu tot 1.2.8.
- Werk architectuur.md bij zodra de preset-as langs het lid in de code samengevoegd wordt.

---
Automatische keurder, model `claude-sonnet-5-5`, 18644 tokens in, 2456 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
