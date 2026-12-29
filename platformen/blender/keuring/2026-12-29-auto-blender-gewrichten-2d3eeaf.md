# Keuring blender-gewrichten (Click Joints gratis 0.1.15, Pro 1.2.34 en 1.2.35), 29-12-2026, automatische keurder
Wat ik keurde: commits 43eef1e..2d3eeaf (alleen de tekst en de diff, niets gedraaid)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De rem in `zwaar.py` is logisch opgebouwd. `bewaak` staat in `bak`, `TeZwaar` wordt in `snij_heel`, `plaats` en `scharnier.py` opgevangen. In `scharnier.py` staat de `except TeZwaar` vóór `except RuntimeError`, dus de volgorde klopt. Het opruimen gebeurt via `ruim_op` en het verwijderen van meshes. | feit (code gelezen) | midden | groene run van `toetsen_zwaar.py` op 2d3eeaf |
| A2 | De nieuwe grenzen zijn aanwezig: `MAX_UNION_EXACT` in `een_lid.py` en de controle op de echte huid in `omhulsel.voxel_h`. Dat past bij de beschreven oorzaak. | feit (code gelezen) | midden | toets "hulpvorm goed als de echte huid erin ligt" groen |
| A3 | De keuring `keuring/1.2.34/keuring.md` (Akkoord: ja) draaide op 191849045, vóór de merge met main en vóór de hernummering. Daarna zijn nog de meldingstekst en het scharnierpad aangepast. Die aanpassing is door de bouwer zelf getoetst, niet opnieuw onafhankelijk gekeurd. | feit | hoog | korte nakeuring van alleen deze twee punten |
| A4 | De stand op 2d3eeaf is nu "1.2.35 met de crashfix 1.2.34 erin". Voor het 1.2.35-werk (meer figuren bruikbaar) staat alleen een afspraak vooraf, geen uitslag en geen keuring. De combinatie van beide is nergens gekeurd of met een run-id genoemd. | feit | hoog | run-id en keuring op 2d3eeaf |
| A5 | De changelog van gratis 0.1.15 belooft "First steps: two knees", tips en een fix voor de tweede snede. In deze diff staat geen code daarvoor, ook geen manifest met versie 0.1.15. De zip is niet meegestuurd. | vermoeden | laag | zip uitpakken en de paneeltekst en het manifest lezen |
| A6 | De Pro-versie 1.2.35 en de gratis 0.1.15 staan niet in de gewijzigde bestanden (geen manifest). De versienummers zijn dus niet te controleren. | vermoeden | laag | inhoud van `blender_manifest.toml` in beide builds |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De tests zijn niet versoepeld. `toets_zips.py` kreeg alleen nieuwe hashes en een nieuwe regel voor `zwaar.py`. Er is een aparte toets `toetsen_zwaar.py` bijgekomen. | feit | hoog | tests niet aangepast om te slagen |
| B2 | `gewricht.py` (±644 regels) en `een_lid.py` (±546) zijn al over de 400 regels en groeien nog. De nieuwe logica staat wel in een eigen bestand van 78 regels. De regelaantallen komen uit de vorige keuring, niet uit de diff. | feit (uit keuring) | midden | bestanden onder ±400 regels |
| B3 | `architectuur.md` is bijgewerkt met `zwaar.py`. Het stuk over `terugval.py` en 1.2.35 is niet bijgewerkt, alleen een commentaarregel. | feit | midden | architectuur.md bijgewerkt |
| B4 | Cijfers in de nieuwe tekst dragen GEZIEN. Ik zie geen persoonsgegevens of sleutels in de diff. | feit | midden | cijfers met GEZIEN, geen persoonsgegevens |
| B5 | De map `keuring/1.2.34/` heeft een keuring. Voor gratis 0.1.15 (zip toegevoegd, datum 29 dec in de changelog) zie ik in deze diff geen keuringsbestand. | vermoeden | midden | uitbrengen alleen na keuring |

## Deel C: is het goed genoeg?
Er is niets visueels om te keuren. Het gaat om rem-logica en een foutmelding, dus ik geef geen cijfers en de blinde test geldt niet. De meldingstekst "This cut would need about N GB ... nothing was cut. Try a spot a little further along the limb..." is duidelijk en geeft een uitweg. De zip is niet meegestuurd en het paneel is niet te zien, dus "First steps: two knees" kan ik niet beoordelen. Daan en Iris keuren dat nog.

## Moet (blokkeert akkoord) / Kan (mag later)
Moet: geen.

Kan:
1. Eerst een nieuwe keuring en een groene run (met run-id) op 2d3eeaf voordat Pro 1.2.35 uitgebracht wordt. De gemergde stand is nog nergens als geheel gekeurd (A3, A4).
2. Gratis 0.1.15 niet uitbrengen zonder een verwijzing naar de keuring, en controleren dat het manifest en de paneelcode in de zip bij de changelog passen (A5, A6, B5).
3. `architectuur.md` aanvullen over wat 1.2.35 in `terugval.py` precies doet (B3).
4. De bestanden `gewricht.py` en `een_lid.py` bij de volgende ronde opsplitsen (B2).

---
Automatische keurder, model `claude-sonnet-5-5`, 38057 tokens in, 6850 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
