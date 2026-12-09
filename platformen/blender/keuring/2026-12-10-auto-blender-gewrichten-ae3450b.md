# Keuring Click Joints gratis 0.1.8 nakeuring (voorbeeldfiguur in uitgesloten collectie), 10-12-2026, automatische keurder
Wat ik keurde: commit ae3450bdf (250e9d0..ae3450b), bestanden `voorbeeld.py`, `toets_zips.py`, `toetsen_voorbeeld.py` en de zip `click_joints-0.1.8.zip` (de zip kreeg ik niet te zien)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Is de actieve collectie uitgesloten of verborgen, dan komt het voorbeeldfiguur nu in de scene zelf. De remesh telt dan mee en het figuur is te zien. | Feit (uit de diff) | hoog | Een groene e2e-run met de nieuwe stap "voorbeeld uitgesloten collectie". |
| 2 | De controle dekt het oog van de laag, het scherm van de collectie en uitsluiten. Verborgen via het oogje (`hide_viewport` op de laag) zit er ook in. | Feit | hoog | Geen actie nodig. |
| 3 | De test zet de uitgesloten collectie nog een keer als actieve laag nadat `exclude = True` is gezet. Blender kan dat negeren. Dan test de stap niet wat hij belooft. | Vermoeden | laag | Het testlog van de run: staat `extra` echt in `scene.collection.objects` terwijl de uitgesloten collectie actief was? |
| 4 | De knoptekst zegt nu "Works in Object Mode". Dat klopt alleen als de poll dat ook eist. | Vermoeden | midden | Het poll-gedeelte van de operator (niet meegestuurd). |
| 5 | In `CHANGELOG.md` staat de nakeuring niet. Dat hoeft ook niet, want het is een fix vóór de eerste uitgave van 0.1.8. | Feit | hoog | Geen actie nodig. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De test is aangevuld, niet verzwakt of aangepast om te slagen. Er is een nieuwe stap bij. | Feit | hoog | Tests niet aanpassen om te slagen |
| 2 | De hash van `voorbeeld.py` in `GEKEURD` is nieuw en de zip is opnieuw gebouwd. Dat de twee kloppen kan ik niet zien, want de zip kreeg ik niet. | Vermoeden | midden | `toets_zips.py` in een groene run |
| 3 | De wijziging is klein. Over de bestandsgrootte (±400 regels) kan ik niets zeggen, want alleen de diff is zichtbaar. | Vermoeden | laag | Regelaantal van `voorbeeld.py` |
| 4 | Een Pro-link of verwijzing naar betaald in de gratis build zit er niet bij. | Feit | hoog | extensions.blender.org 6.1 en 6.3 |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | hoog | Geen persoonsgegevens |
| 6 | Of `architectuur.md` is bijgewerkt voor dit gedrag staat niet in de wijziging. Het is een klein detail. | Vermoeden | midden | `architectuur.md`, paragraaf over `voorbeeld.py` |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Wie in een uitgesloten collectie zit, kreeg eerder een onzichtbaar of onbruikbaar figuur. Nu staat het er gewoon, dat scheelt een verwarrend eerste moment. Dit leid ik alleen uit de code af. | Een scherm van de proef als bewijs. | klein |
| 2 | Het tooltipje "Works in Object Mode" helpt. Het is nog beter als de knop in een andere modus grijs staat met uitleg. | Een duidelijke reden in de tooltip van de knop. | klein |
| 3 | Elk voorbeeldfiguur is dezelfde pop. Na enkele keren is dat saai. | Eventueel later een tweede vorm, zoals een viervoeter. | midden |

## Deel C: is het goed genoeg?
Er is geen beeld of uitslag van de blinde test. Dit is geen hoofdbeeld, omslag of thumbnail, dus de blinde test geldt hier niet. Cijfers kan ik uit alleen tekst niet geven.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Alleen tekst. Een scherm uit de run of een speelproef door Iris of Daan kan dit bevestigen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Het is een foutfix, geen winkelbeeld. |
| Zou Thijs er trots op zijn? | niet te geven | Zelfde reden. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer in het log van de e2e-run dat de nieuwe stap "voorbeeld uitgesloten collectie" echt slaagt (vermoeden 3 in deel A), en dat `toets_zips.py` groen is op de nieuwe hash van `voorbeeld.py`. Zonder die groene run is mijn "ja" een vermoeden.
2. Controleer of de poll van de operator ook in andere modi dan Object Mode de knop uitzet, passend bij de nieuwe tooltip.
3. Check of `architectuur.md` de collectieregel bij `voorbeeld.py` noemt.
4. Eventueel een extra voorbeeldfiguur, zodat niet iedereen dezelfde pop ziet.

---
Automatische keurder, model `claude-sonnet-5-5`, 20858 tokens in, 3258 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
