# Keuring blender-gewrichten VRoid-haar (#900), 05-12-2026, automatische keurder
Wat ik keurde: commits 541d663..4eca8f1 (8c9d5e575 en 4eca8f1a6), product `blender-gewrichten`
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De belofte is dat Figure from rig op AvatarSample_D met haar 9 van 9 gewrichten plaatst, zonder dat het geheugen vol loopt. KAART noemt 2,89 tot 2,99 GB en 199 tot 204 s. Die cijfers zijn "GEZIEN Bram lokaal 5.3.0". | Vermoeden. Ik kan alleen lezen dat het zo is gemeten, ik heb geen log gezien. | midden | Een groen e2e-log op 5.3.0 met `KLAAR 0 FOUT` en 10 delen. |
| 2 | De toets eist 9 van 9 en gesloten delen alleen vanaf Blender 5.3. Op 4.2 LTS en 5.2 staan die eisen alleen in het log ("alleen log, Blender < 5.3"). De changelog belooft het zonder versiebeperking. | Feit uit de tekst van `toetsen_vroid_haar.py` | hoog | Een run op 4.2.23 en 5.2.3 waarin de eisen wel streng zijn, of een beperking in de changelog. |
| 3 | De toets meet het geheugen niet. Het hele punt van de fix (van meer dan 6 GB naar ongeveer 3 GB) wordt dus niet bewaakt. Er kan alleen falen als het geheugen echt opraakt. | Feit | hoog | Een piekgeheugen-check, of een bewuste keuze om dit niet te meten. |
| 4 | In `_samen` slaat `for zelf in (() if groot else ...)` de hele loop over bij een groot lid. In de diff zie ik niet wat er daarna gebeurt: `h` is dan al aangemaakt, en de code moet doorvallen naar `_voxel`. | Vermoeden. De diff toont alleen de contextregels. | laag | De volledige functie lezen, en een toets met `groot` waar `_voxel` echt het resultaat levert. |
| 5 | De claim "bangs and strands keep their shape" rust alleen op `voor_na.png` en `hoofd_voor_na.png`. Die beelden zijn niet meegestuurd. | Vermoeden | laag | De beelden met Read bekijken (Daan of Iris). |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `CHANGELOG.md` is de changelog van de gratis versie en voedt de release notes op extensions.blender.org. De nieuwe regel noemt "Figure from rig", een betaalde functie (`betaald/`). | Feit | hoog | De gratis versie verwijst niet naar de betaalde (regels 3.3, 3.10, 6.1 extensions.blender.org, ontwerp.md). |
| 2 | In dezelfde changelog staat de naam van een testmodel (AvatarSample_D) en de maat "at 300 mm". Dat is meer testdetail dan een gebruiker nodig heeft, maar het is niet fout. | Feit | midden | Changelog "vanuit de gebruiker". Alleen smaak. |
| 3 | `architectuur.md`, `KAART.md` en de changelog zijn bijgewerkt. Er zijn nieuwe toetsen toegevoegd en geen bestaande toetsen aangepast. | Feit | hoog | Architectuur bijgewerkt, tests niet aangepast om te slagen: in orde. |
| 4 | De commit zegt "toets in de e2e", maar `.github/workflows` staat niet in de gewijzigde bestanden. Of `toetsen_vroid_haar.py` echt in CI draait, hangt af van een bestaande workflow of glob die ik niet zie. Het VRM-bestand komt ook ergens vandaan. | Vermoeden | midden | De workflow lezen, en een e2e-run waarin `[cj-vroid-haar]` voorkomt. |
| 5 | Bestandsgrootte (±400 regels) kan ik voor `een_lid.py` en `gesloten.py` niet nagaan, want de volledige bestanden zijn niet gestuurd. | Vermoeden | laag | `wc -l` op beide bestanden. |
| 6 | Cijfers in KAART hebben GEZIEN (Bram lokaal). Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK: in orde. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | 199 tot 204 s voor één klik op Figure from rig. Zonder voortgang voelt dat als een vastgelopen Blender. Of er voortgang is, zie ik niet in de diff. | Een voortgangsregel per gewricht ("joint 3 of 9"), en de verwachte duur in het paneel. | midden |
| 2 | Het haar wordt via een voxelvorm samengevoegd. Een gebruiker wil weten of dunne lokken en pony printbaar blijven. | Een melding of een kleine vergelijking in het paneel over de dikte van het haar. | midden |
| 3 | Het voor-en-na-beeld zit alleen in de proeven. Als dit een winkelbeeld moet worden, moet het eerst door de blinde test. | Eerst de blinde test, en een beeld dat de printbare delen in kleur toont. | klein |

## Deel C: is het goed genoeg?
Ik heb de twee beelden niet gezien, dus ik geef geen cijfers. Zonder cijfers is Akkoord hier nee. Dit zijn proefbeelden en geen hoofdbeeld, maar ze hebben een beoordeling door Daan of Iris nodig voordat iets ermee naar buiten gaat.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet beoordeeld | Beeld niet meegestuurd. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet beoordeeld | Beeld niet meegestuurd. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Beeld niet meegestuurd. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. `CHANGELOG.md` (gratis versie): haal de regel over "Figure from rig" weg of verplaats hem naar de Pro-changelog. De gratis release notes mogen niet verwijzen naar een betaalde functie (Deel B 1).

**Kan**
- Laat de toets op 4.2 LTS en 5.2 ook streng meetellen, of beperk de claim in de changelog tot wat getoetst is (Deel A 2).
- Voeg een geheugengrens toe aan de toets, want dat is waar de fix om draait (Deel A 3).
- Laat zien dat het pad `groot` in `_samen` echt bij `_voxel` uitkomt (Deel A 4).
- Bevestig dat de workflow de nieuwe toets draait, en tel de regels van `een_lid.py` en `gesloten.py` (Deel B 4 en 5).
- Laat Daan of Iris `voor_na.png` en `hoofd_voor_na.png` bekijken voordat ze buiten de proeven gebruikt worden.
- Voeg voortgang toe tijdens de ruim 3 minuten rekentijd (Deel C 1).

---
Automatische keurder, model `claude-sonnet-5-5`, 30392 tokens in, 5142 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
