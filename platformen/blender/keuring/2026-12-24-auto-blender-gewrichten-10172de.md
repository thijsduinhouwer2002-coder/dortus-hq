# Keuring blender-gewrichten tijdelijke schermproef 0.1.15 (faa7955..10172de), 24-12-2026, automatische keurder
Wat ik keurde: commit 10172de, bestand `producten/blender-gewrichten/e2e/nabouw-0115.patch`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging haalt in de patch de voorvoegsels `a/a/` en `b/b/` weg, zodat de paden `a/blender_manifest.toml` en `a/paneel.py` worden. Dat past bij de commitregel "paden in de patch goed". | Feit | Hoog | De diff zelf. |
| 2 | De add-on en het productgedrag veranderen niet. Er is geen opdracht voor de add-on in deze wijziging, dus er valt geen belofte te toetsen. | Feit | Hoog | Er is alleen één patchbestand veranderd. |
| 3 | Of de patch nu schoon toepast (bijvoorbeeld `git apply` of `patch -p1` in de e2e-werkflow) kan ik niet zien. Ik zie niet welk `-p`-niveau de werkflow gebruikt. | Vermoeden | Midden | Een groene e2e-run waarin de patch zonder foutmelding wordt toegepast. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast. Alleen een patchbestand voor een tijdelijke schermproef is gewijzigd. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | De wijziging is klein, ruim onder 400 regels. De totale grootte van het patchbestand zie ik niet. | Feit voor de diff, vermoeden voor het hele bestand | Midden | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt. Dat is hier niet nodig, want er is geen structuur- of gedragswijziging. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | In de zichtbare regels staan geen persoonsgegevens, sleutels of wachtwoorden. | Feit | Hoog | Geen persoonsgegevens |
| 5 | Er zijn geen cijfers, spelerstekst of AI-beeld en -geluid in deze wijziging. | Feit | Hoog | Cijfers, Hats-tekst, Steam-regel |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een gebruiker ziet hier niets van. Het is een tijdelijke patch voor een schermproef en er is geen beeld of spel om te beoordelen. | Niet van toepassing. Zodra de proef schermen oplevert, moeten Daan en Iris die bekijken. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Geen klantzichtbaar beeld, video, winkeltekst of site in deze wijziging. Geen blinde test nodig. |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Idem. |
| Zou Thijs er trots op zijn? | n.v.t. | Idem. Het is een intern hulpbestand. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer in de e2e-run dat de patch zonder fouten wordt toegepast (deel A, punt 3).
- Haal de patch weg zodra 0.1.15 is uitgebracht, want het is een tijdelijk hulpmiddel.
- Dit akkoord geldt alleen voor deze patchwijziging. Het is geen akkoord voor uitbrengen of voor het product.

---
Automatische keurder, model `claude-sonnet-5-5`, 19461 tokens in, 1557 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
