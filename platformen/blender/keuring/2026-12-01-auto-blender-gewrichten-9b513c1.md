# Keuring plakkaart Pro-link met voorkeuze (#671), 01-12-2026, automatische keurder
Wat ik keurde: commit 9b513c136 (7a8fb97..9b513c1), bestand `producten/blender-gewrichten/vindbaar/teststrip-links-671.md`. De afbeelding `teststrip-671-addon.png` kreeg ik niet te zien.
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Getoetst aan de commitregel van #671. Het bericht met de opdracht zelf zag ik niet.)
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commitregel belooft drie dingen: Pro-link met voorkeuze, oud en nieuw per plek, en de gratis add-on op Printables. Alle drie staan erin (plek 1 tot 4, elk met Oud en Nieuw). | Feit | hoog | Niet nodig. |
| 2 | De voorkeurslink (`option=...`, `utm_source`, `utm_medium`) is in alle nieuwe links gelijk opgebouwd. `utm_medium` is `teststrip` of `addon`, zodat de bronnen in de Meter apart blijven. | Feit | hoog | Niet nodig. |
| 3 | De kaart zegt dat de koopknop met de nieuwe link meteen "I want this!" toont (prijs $19) en met de oude link "Choose an option". Dat staat in de tekst als zelf gezien. Ik kan het niet nakijken. | Vermoeden | midden | Een eigen run op 390 px, of een blik op `teststrip-671-met-optie.png` en `teststrip-671-nu.png`. |
| 4 | Plek 3 (gratis add-on) wordt terecht vastgehouden tot Daan ja zegt. Dat Daan ja zei op plek 1, 2 en 4 ("#701, 8 van 10") kan ik niet nagaan. | Vermoeden | midden | Het keuringsbestand van #701 met `Akkoord: ja`. |
| 5 | Plek 2 (Thingiverse): de oude tekst is niet gezien (Cloudflare 403) en staat daarom als GOK. De kaart zegt zelf: kijk bij het plakken of de oude regel er zo staat. | Feit | hoog | Een kijk door de plaatser bij het plakken. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Bronnen zijn gemerkt: GEZIEN (API, curl, Chromium) en GOK (Thingiverse). Alleen "Daan ja ... 8 van 10" heeft geen label of bestandsverwijzing. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 2 | Het bestand is ruim onder 400 regels. Er zijn geen tests of code aangepast, dus `architectuur.md` hoeft niet bij. | Feit | hoog | Bestandsgrootte, architectuur |
| 3 | Geen persoonsgegevens, sleutels of wachtwoorden. De optiecode in de link is een openbare productoptie van Gumroad. | Feit | hoog | Geen persoonsgegevens |
| 4 | De kaart noemt de prijs ($19) alleen in de controle, niet in de plaktekst. Zo klopt de tekst ook na het einde van CYBER25. Het is niet gecontroleerd of de optiecode en "prijsverschil 0" na 2 dec nog gelden. | Vermoeden | midden | Cijfers met GEZIEN |
| 5 | Plek 3 laat de regel met `click_joints_direct-0.1.2.zip` bewust staan, met uitleg waarom. Dat is een bekende rest, geen fout in deze wijziging. | Feit | hoog | Eerlijke afbakening |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Op Thingiverse kan de lange link met `%3D` er kaal en rommelig uitzien als het veld geen verborgen link toelaat. | Een korte eigen omleidingslink op dortus.com, of controleren of het veld een link met korte tekst toestaat. | klein |
| 2 | "(paid add-on)" bij Pro is eerlijk en voorkomt een misverstand op de gratis pagina. Het kost wel een paar woorden in een korte zin. | Zo laten. | klein |

## Deel C: is het goed genoeg?
Het enige wat een klant ziet is een tekstregel met een link. Er is geen beeld, hoofdbeeld of thumbnail veranderd, dus de blinde test is niet van toepassing. Cijfers kan ik uit tekst niet eerlijk geven, want ik zag de live pagina's niet.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Alleen tekst gezien, geen live pagina of vergelijking met een concurrent. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Idem. |
| Zou Thijs er trots op zijn? | niet te geven | Idem. De wijziging is een kleine, nuttige verbetering van de koopstap. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Na het plakken ook een controle voor Thingiverse noteren. De kaart heeft alleen een controle voor de Printables-API, en Thingiverse is niet te lezen via curl.
- Bij "Daan ja ... (#701, 8 van 10)" het keuringsbestand noemen, zodat de bron toetsbaar is.
- Na 2 dec 00:00 kort nagaan dat de optiecode `1mHrvgaPRTHFGYM4QWZSCA==` nog "Personal" met prijsverschil 0 is.
- Plek 3 pas plakken na Daans ja, zoals de kaart al zegt.

---
Automatische keurder, model `claude-sonnet-5-5`, 21609 tokens in, 4550 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
