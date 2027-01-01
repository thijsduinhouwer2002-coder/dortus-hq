# Keuring Biped-namen en romp-snede (blender-gewrichten, Pro 1.2.38 testversie), 01-01-2027, automatische keurder
Wat ik keurde: commit 7be109e65 (ce3801a..7be109e): `rig.py`, `kern/botten.py`, `kern/tests/test_botnamen.py`
Akkoord: ja

Ik zie alleen de tekst. Ik heb niets gedraaid, dus alles over werking is vermoeden. Dit is een testversie, geen uitbrengbesluit.

## Deel A: doet het wat beloofd is?
(Getoetst tegen de commitboodschap. Een apart ontwerp voor 1.2.38 is er niet in de opdracht.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Biped-namen met elk nummer (Bip01, Bip001, Bip02, Bip) met spatie, streepje of _ worden herkend via `_BIPED`. Het streepje als kantscheiding ("l-thigh") is erbij gekomen. | Feit dat de code dit doet, vermoeden dat alles slaagt | Midden | Groene pytest-run van `test_biped_elk_nummer` en de bestaande botnaamtests. |
| 2 | `bipod_l` blijft onherkend, want `_BIPED` eist een scheidingsteken na de cijfers. Dat is in de test gedekt. | Feit (uit de regex en de test) | Hoog | Dezelfde pytest-run. |
| 3 | `_door_romp` weigert een schouder- of neksnede als romp-botten in beide delen liggen. Dat vangt het geval "arm met borst en hoofd eraan, als gelukt gemeld". | Vermoeden: er is geen test of beeld dat dit bewijst | Laag | Een e2e-run in Blender op het Rocketbox-figuur: schouder en nek geweigerd of goed gesneden, plus een gewoon figuur waar ze nog slagen. |
| 4 | De weigering kan ten onrechte op een goed gewricht komen. Een romp-bot kan in een dik of hol deel "binnen" liggen. Bij een nekkogel kan een sleutelbeenpunt vlak bij de kogel liggen. | Vermoeden | Laag | E2e op de drie testfiguren en de bestaande Pro-figuren: geen nieuwe foutmelding bij een goede plek. |
| 5 | De titel zegt "Pro 1.2.38", maar er is geen manifest of versie-bestand in de wijziging. | Vermoeden: versie staat elders of nog niet | Midden | `blender_manifest.toml` van de betaalde build, en de naam van de zip uit e2e. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De test is toegevoegd en geen bestaande test is aangepast. | Feit | Hoog | Tests niet aangepast om te slagen: ok. |
| 2 | `_door_romp` (nieuw gedrag) heeft geen eigen test. Alleen de naamherkenning is getoetst. | Feit | Hoog | Toetsbaar bewijs: kan, e2e of een Blender-test ontbreekt in deze wijziging. |
| 3 | `rig.py` is al ruim 1100 regels (hunknummer 1111) en groeit hier verder. | Feit | Hoog | Bestanden onder ±400 regels: bestaande overtreding, de bouwer maakt hem niet nieuw maar ook niet kleiner. |
| 4 | `architectuur.md` en de changelog zijn niet meegenomen voor de nieuwe weigering en de nieuwe naamregel. | Feit dat ze niet in de wijziging staan, vermoeden dat ze niet bijgewerkt zijn | Midden | architectuur.md bijgewerkt. |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. De foutmelding is Engels zoals in het paneel. | Feit | Hoog | Geen persoonsgegevens; zichtbare tekst Engels. |
| 6 | `VOORVOEGSELS` verliest "bip01 " en "bip ". Andere code die die lijst gebruikt zou anders kunnen reageren. | Vermoeden | Laag | Zoek naar andere gebruikers van `VOORVOEGSELS`, en een groene pytest-run. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De melding "the cut would go through the body here, place it by hand" zegt niet waar de gebruiker dan heen moet klikken. Dat is uit de tekst een vermoeden over de ervaring. | Een korte tip erbij, bijvoorbeeld "move the 3D cursor closer to the joint", of de bot noemen die in beide delen ligt. | Klein |
| 2 | Een figuur zonder herkenbaar skelet levert nog steeds 0 gewrichten op. Bij Bip-namen is dat nu beter. | De melding bij 0 gewrichten laat de gevonden botnamen zien, zodat de gebruiker ziet waarom. | Midden |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is geen beeld of winkeltekst voor klanten, en ik kan niets zien of spelen. Er is geen blinde test en geen cijfer, want dit is een testversie en geen klantbeeld. Vóór het uitbrengen is een keuring op beeld door Daan of Iris nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voeg een e2e-test toe voor de romp-weigering (schouder en nek) op het Rocketbox-figuur en op een gewoon figuur. Meet ook dat een goed gewricht niet ten onrechte wordt geweigerd (A3 en A4).
- Werk `architectuur.md` en de changelog bij met de nieuwe weigering en de Bip-naamregel (B4).
- Controleer of de versie 1.2.38 in het manifest staat voordat de zip wordt uitgebracht (A5).
- Zoek andere gebruikers van `VOORVOEGSELS` (B6).
- Verklein `rig.py` bij een volgende ronde (B3).
- Maak de melding helpender (C1).

---
Automatische keurder, model `claude-sonnet-5-5`, 21946 tokens in, 5971 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
