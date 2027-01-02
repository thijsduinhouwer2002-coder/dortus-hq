# Keuring blender-gewrichten Pro 1.2.40 (knie, heup, schouder), 02-01-2027, automatische keurder
Wat ik keurde: commits b842109..2f41575 (2f41575f9, 960e89aa1, e1c62b241, d6c6f619d), bestand `producten/blender-gewrichten/click_joints/betaald/rig.py`
Akkoord: ja

Dit akkoord geldt alleen voor samenvoegen als tussenstand ("in de maak"). Het is geen akkoord om 1.2.40 uit te brengen: daarvoor is een groene e2e-run en een keuring door Daan nodig.

## Deel A: doet het wat beloofd is?
De opdracht voor 1.2.40 staat niet in `ontwerp.md`, dus ik toets tegen de commitberichten.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Knie ook net boven een scheenplaat: extra kandidaten boven de knie (hooguit 30% van de dij en 3,5% van de figuurlengte), alleen de plekken met `mm < 0`. | Feit (uit de diff) | Hoog | Een e2e-run op het KayKit-skelet die een knie oplevert. |
| 2 | Knie net onder een rokzoom: plekken op 0,27 en 0,34 van het been, met scharnier 0 tot 60 graden via `zoom_vanaf`. Alleen als `stop is None`. | Feit | Hoog | Een run op het Rocketbox-figuur met kokerrok. |
| 3 | Heup en schouder midden in het lid stoppen eerder: in de laatste ronde is één te kleine kogel genoeg als geen plek op de afstand strandt. | Feit | Hoog | Een run op Noel Garland waarvan de looptijd in het log staat. |
| 4 | Midden in het lid worden alleen elke derde kleinere maat geprobeerd (`[::3]`). Dat is sneller, maar een maat die net paste kan worden overgeslagen. | Vermoeden | Midden | Een vergelijking van oude en nieuwe run op de figuren waar dit eerder slaagde. |
| 5 | Mogelijke zijwerking: `zoom_vanaf` wordt `len(kandidaten)` gezet vóór het vangnet. Vangnetkandidaten met een index vanaf daar nemen dan ook de 60-gradenroute (`i >= min(schuin_vanaf, zoom_vanaf)`). Dat lijkt niet de bedoeling. | Vermoeden | Midden | De code van het vangnet en `eigen_n` (niet in de diff), of een run waarin een vangnetknie 0 tot 60 graden krijgt. |
| 6 | `plekken_klein` telt nu ook `KLEIN_TEKST`-fouten uit de andere tak, terwijl `plekken_n` daar mogelijk niet meetelt. Dan klopt de gelijkheid `plekken_klein == plekken_n` niet meer. | Vermoeden | Laag | Controle of `plekken_n` in die tak ook omhooggaat. |
| 7 | `scharnier_plekken` krijgt een vijfde argument (tuple met offsets). De signatuur staat niet in de diff. | Vermoeden | Midden | De functiedefinitie, of een groene run. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen testbestand gewijzigd, dus er is niets aangepast om te slagen. Er is ook geen nieuwe test voor de kniekandidaten boven en onder. | Feit | Hoog | Tests niet aanpassen om te slagen (voldaan). Nieuwe test ontbreekt: kan. |
| 2 | `rig.py` is ruim boven de 400 regels (de wijziging begint bij regel 1731) en groeit hier verder. Het probleem bestond al eerder. | Feit | Hoog | Bestanden onder ±400 regels (al overschreden, kan). |
| 3 | `architectuur.md` en het Pro-changelog staan niet in deze wijziging. Het nieuwe zoekgedrag (knie boven en onder, zwaairuimte, maten overslaan) is daar dus nog niet beschreven. | Vermoeden | Midden | architectuur.md bijgewerkt. Moet vóór uitbrengen, niet voor samenvoegen. |
| 4 | De opmerkingen in de code noemen GEZIEN voor KayKit, Rocketbox en Noel Garland (twintig minuten). Er staat geen run-id of logverwijzing bij. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK (kan: voeg de run toe). |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. Geen spelerstekst van Hats, geen AI-beeld of -geluid. | Feit | Hoog | Geen persoonsgegevens (voldaan). |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De gebruiker merkt hiervan alleen dat knieën, heupen en schouders op meer figuren slagen en minder lang duren. Ik kan dat niet zien. | Een voor-en-na-beeld van de drie figuren in de release-notes. | Klein |
| 2 | Op een rokfiguur buigt de knie maar tot 60 graden. Dat kan de gebruiker als beperkt ervaren. | Laat het bereik in het paneel staan (dat gebeurt al via het scharnierbereik) en noem de reden in de uitleg. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Alleen tekst, geen beeld of schermafbeelding. Het is geen beeld dat een klant als eerste ziet, dus de blinde test is niet van toepassing. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Een interne zoeklogica, zonder eigen winkelbeeld. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Dit vraagt beelden van de geplaatste knieën, die nu ontbreken. Daan keurt die vóór het uitbrengen. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer vóór uitbrengen of vangnetkandidaten ongewild de 60-gradenroute nemen (A5) en of `plekken_n` en `plekken_klein` gelijk tellen (A6).
- Bevestig dat `scharnier_plekken` het vijfde argument accepteert (A7), met een groene e2e in 4.2.23, 5.2.3 en 5.3.0.
- Werk vóór uitbrengen `architectuur.md` en het Pro-changelog bij (B3).
- Voeg een test toe voor de kniekandidaten boven de knie en onder de rokzoom (B1).
- Zet run-id's bij de GEZIEN-opmerkingen (B4).
- Vergelijk oude en nieuwe run op figuren die al slaagden, omdat `[::3]` een maat kan overslaan (A4).
- Plan een keuring door Daan op beeld van de knieën voor het uitbrengen.

---
Automatische keurder, model `claude-sonnet-5-5`, 22066 tokens in, 6104 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
