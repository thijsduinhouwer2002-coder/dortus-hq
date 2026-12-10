# Keuring blender-gewrichten (Click Joints stap 2, Pro-kogel schuin kijken), 10-12-2026, automatische keurder
Wat ik keurde: commit b2409236c (commits 4b8803e..b240923): `click_joints/betaald/kogel_lid.py` en `winkel/plak-gratis-0.1.9.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De Pro-kogel kantelt de lidas nu ook bij schuin kijken, met dezelfde `kantel` als de gratis Place joint. De code doet dat: `lid = kantel(...)`, en de tak `schuin` neemt de gekantelde as pas als die echt smaller is (factor 0,995, meer dan 5 graden afwijking). | Feit (uit de diff) | Hoog | Dat de code bestaat is gezien. Dat hij werkt volgt uit de e2e-run in deel 2. |
| 2 | De commit noemt e2e 48534072024 met "Geen terugval: huid schuin 20 en robotknie schuin boven". Ik zie de uitslag niet. | Vermoeden | Midden | De log van run 48534072024: groen op de Pro-zip in 4.2, 5.2 en 5.3 en de twee genoemde toetsen geslaagd. |
| 3 | `kantel` en `_gemiddelde_breedte` komen uit `cursor_lid.py`, dat niet in deze wijziging zit. Bestaan ze daar niet met deze vorm, dan faalt de import en start Pro niet op. | Vermoeden | Midden | Dezelfde groene run, of een grep in `cursor_lid.py`. |
| 4 | Bij een bol (hoofd) blijft de as zoals hij was dankzij de 0,995-regel. Of dat ook op een echt hoofd klopt, zie ik niet. | Vermoeden | Laag | Een toets of beeld van Place joint op een hoofd met schuine kijkrichting. |
| 5 | Het plakkaart zegt dat de Pro-kant van stap 2 in een latere build (1.2.22) komt en dat `PRO_VERSIE` nog op 1.2.21 staat. Deze Pro-wijziging hoort daarbij en is dus nog niet uitgebracht. | Feit (uit de tekst) | Hoog | De versie in `blender_manifest.toml` van Pro bij de volgende build. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast in deze wijziging. De toetsen die de commit noemt, staan er al en zijn niet versoepeld. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` is niet bijgewerkt. De nieuwe stap (kantelen en daarna de keuze `schuin`) in de Pro-kogel staat er niet in, voor zover ik in het getoonde stuk kan zien. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 3 | De bestandslengte van `kogel_lid.py` zie ik niet. Er komen ±11 regels bij. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 4 | Het plakkaart zet GEZIEN, GOK en "effect GOK" bij zijn claims. Het zegt "M5 = de groene e2e-run hieronder", maar er staat geen run-id in het plakkaart. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Het plakkaart noemt een lokaal pad met een gebruikersnaam (`C:\Users\...\dortus-uitgaven\`) in `winkel/plak-gratis-0.1.9.md`. Het is geen sleutel en geen wachtwoord. | Feit | Hoog | Geen persoonsgegevens (klein) |
| 6 | De changelog 0.1.9 zegt "no pop-up, no button", maar het plakkaart noemt in de direct-zip "een beoordeelknop" en de architectuur beschrijft sinds 0.1.6 één knop. Of de tekst klopt met de extensions-zip kan ik niet zien. | Vermoeden | Midden | Tekst die een gebruiker leest klopt met het gedrag |
| 7 | De extensions-zip zou geen hele woord "Pro" in de .py-bestanden hebben (regels 6.1 en 6.3 van extensions.blender.org). Ik kan dat niet nakijken; het plakkaart zegt het. | Vermoeden | Midden | Geen Pro-verwijzing in de gratis build |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Ik heb geen beeld of scherm gezien. Het voordeel voor de gebruiker is dat de kogel bij schuin kijken niet meer "Too thin" geeft op een robotknie. Of dat in beeld goed oogt, kan ik niet zeggen. | Een schermafbeelding van de robotknie schuin van boven, vóór en na, bij de volgende Pro-uitgave. | Klein |

## Deel C: is het goed genoeg?
Niet van toepassing op cijfers: deze wijziging bevat geen beeld, video of winkeltekst die een klant ziet. Het plakkaart is een interne instructie. Ik geef daarom geen cijfers 1 tot 10 en heb geen blinde test nodig. Bij de uitgave van Pro 1.2.22 en de winkeltekst van 0.1.9 horen die cijfers en Daan en Iris wel.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet het run-id van de groene e2e-run (48534072024 of nieuwer) in het plakkaart. Nu staat er "hieronder" zonder run. Doe dit vóór het plakken.
- Controleer dat `kantel` en `_gemiddelde_breedte` in `cursor_lid.py` bestaan met deze parameters. Dat bevestigt de groene run.
- Voeg de Pro-kantelstap kort toe aan `architectuur.md`.
- Laat de regel over de beoordeling in de changelog 0.1.9 ("no button") kloppen met wat de extensions-zip toont.
- Haal het lokale pad met gebruikersnaam uit het plakkaart, of laat het bij de gebruikersnaam weg.
- Voeg een toets toe voor een bol (hoofd) bij schuin kijken, zodat de 0,995-regel bewezen is.

---
Automatische keurder, model `claude-sonnet-5-5`, 22149 tokens in, 4965 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
