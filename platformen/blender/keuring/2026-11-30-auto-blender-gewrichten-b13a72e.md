# Keuring kopersreis Blender Extensions (#581), 30-11-2026 00:45 NL, automatische keurder
Wat ik keurde: commit b13a72e3f, bestand `producten/blender-gewrichten/keuring-iris/2026-12-01-kopersreis-blender-extensions.md`
Akkoord: ja

Dit is een onderzoeksverslag, geen productwijziging. Er is geen code, add-on, beeld of winkeltekst veranderd. Ik kan de curl-uitslagen niet nalopen, dus ik toets op samenhang en op de regels.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het verslag doet wat de titel belooft: vindbaarheid op site en in Blender, de pagina, de stappen tot een koopknop, en drie drempels met issuenummers. | Feit (uit de tekst) | Hoog | n.v.t. |
| 2 | De klikaantallen kloppen met de eigen tabel: 3 via de zoekuitslag, 4 via Website, 3 plus browser in Blender. | Feit | Hoog | n.v.t. |
| 3 | De zoekuitslagen, downloads (467) en de Gumroad-prijs zijn niet uit de tekst te controleren. Het verslag zegt zelf GEZIEN. | Vermoeden dat ze kloppen | Midden | Zelf `curl` op de zoekpagina en `/api/v1/extensions/` |
| 4 | De Blender-tabel berust op een aanname over hoe het zoekvak filtert en sorteert. Het verslag noemt dit zelf GOK. | Vermoeden | Midden | Een keer in Blender zelf zoeken op "articulated" en "3d print" |
| 5 | De pagina toont versie 0.1.1, maar `CHANGELOG.md` heeft 0.1.2 van 26 nov. Het verslag zegt niet of 0.1.2 nog in beoordeling is. | Vermoeden | Midden | Een regel over de stand van 0.1.2 op Extensions |
| 6 | Titel en bestandsnaam zeggen 1 dec ±00:45, maar de keuringsdatum is 30-11 00:45. Eén van de twee is fout. Dat raakt ook de opmerking dat de actie "na vandaag verouderd" is. | Feit dat ze verschillen | Hoog | De datum rechtzetten |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Cijfers hebben bijna overal GEZIEN, DERDEN of GOK. De Blender-tabel heeft geen label per rij, alleen één zin erboven. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK (kan) |
| 2 | De scores 7, 8 en 0 staan als GOK en zijn dus eerlijk gemarkeerd. | Feit | Hoog | Idem |
| 3 | Er staat een e-mailadres van support in het bestand, en een Gumroad-link met kortingscode. Dat zijn publieke zakelijke gegevens van de pagina. Ik schrijf ze niet over. | Feit | Hoog | Geen persoonsgegevens: waarschijnlijk geen probleem, hooguit het adres weglaten |
| 4 | Er is geen test of code aangepast, het bestand is 58 regels, en er is geen spelerstekst van Hats of AI-beeld. `architectuur.md` hoeft niet bij. | Feit | Hoog | Tests, ±400 regels, architectuur |
| 5 | Het verslag meldt een mogelijke overtreding van ToS 6.2 (Pro-blok in de beschrijving) en maakt er issue #584 van. Dat is goed werk, en een open risico voor het product. | Feit | Hoog | Ontwerp: alleen gratis functies op Extensions |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen in deze wijziging. Wat de koper zou merken staat in het verslag zelf.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Wie "articulated" of "action figure" zoekt, vindt ons in Blender niet. | Tagline met die woorden (#585) | Klein |
| 2 | Er is geen weg van Click Joints naar Click Cuts. | Een link of regel op dortus.com/click-joints/ (#586) | Klein |
| 3 | De Pro-prijs op Gumroad is $19, het ontwerp zegt nog $12 (lanceerprijs $9). | `ontwerp.md` bijwerken zodat prijs en tekst gelijk lopen | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing: dit is een intern verslag zonder beeld, video, winkeltekst, spel of site, en de blindtest is er niet voor nodig. Ik geef geen cijfers, en dat blokkeert niets.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet de datum recht (30-11 of 1-12) in titel, bestandsnaam en de opmerking over de actie die "na vandaag verouderd" is.
- Zet bij de Blender-tabel per rij GOK of GEZIEN.
- Voeg één regel toe over de stand van 0.1.2 (nog in beoordeling of niet), omdat de pagina nog 0.1.1 toont.
- Haal het support-adres uit het verslag, of laat het staan omdat het publiek is.
- Werk de prijs in `ontwerp.md` bij ten opzichte van Gumroad.
- Check de drie issues #584, #585 en #586 op eigenaar en volgorde. #584 weegt het zwaarst, want het raakt het enige groeiende kanaal.

---
Automatische keurder, model `claude-sonnet-5-5`, 20114 tokens in, 4167 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
