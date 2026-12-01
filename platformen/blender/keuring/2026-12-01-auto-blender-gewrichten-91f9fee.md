# Keuring Haar en kleren mee in Make watertight en Figure from rig (#675), 01-12-2026 12:56 NL, automatische keurder
Wat ik keurde: commit 91f9fee34 (f7ece54..91f9fee), producten/blender-gewrichten
Akkoord: nee

## Deel A: doet het wat beloofd is?
Getoetst tegen de commitbelofte (#675). Het stuk van ontwerp.md over deze functie kreeg ik niet mee.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Make watertight voegt alle zichtbare meshes op dezelfde rig samen in één voxel-remesh, zonder rig de geselecteerde meshes. De originelen worden verborgen, niet verwijderd. | Feit (uit de code) | hoog | Bevestigd als `toetsen_delen.py` in het log OK geeft voor de punten "haar zit erin" en "broek zit erin". |
| 2 | Figure from rig doet dezelfde join voor het plaatsen. KAART zegt dat de broek bij de linkerknie mee gesneden is (1859 punten, alle delen gesloten). | Vermoeden (ik zie alleen de KAART-tekst, niet het log) | midden | Het e2e-log met de regels "broek onder de linkerknie" en "alle delen gesloten". |
| 3 | De commit en de KAART zeggen: e2e groen in 4.2.23, 5.2.3 en 5.3.0. De KAART noemt run 46635773298 op 19a3c8c, maar de gekeurde commit is 91f9fee. | Vermoeden | midden | Een groene run op 91f9fee zelf, of het bewijs dat 19a3c8c en 91f9fee dezelfde bestanden hebben. |
| 4 | Het commentaar "Eén mesh: precies zoals voor 675" klopt niet voor één mesh op een rig. Make watertight zet dan voortaan een Armature-modifier op de kopie. | Feit (uit de code) | hoog | Toets 5 test alleen één mesh zonder rig. Een toets met één mesh op een rig bevestigt dat dit onschadelijk is. |
| 5 | Bij de join wordt elke mesh met `me.transform(...)` in wereldcoördinaten gezet. Een deel met negatieve schaal (gespiegeld kledingstuk) krijgt zo omgekeerde vlakken in de remesh-invoer. | Vermoeden | laag | Een toets met een gespiegeld deel (schaal -1 op x): gesloten, met volume groter dan 0. |
| 6 | Bij één mesh plus een buitengelaten mesh zegt de melding "pop + 0 parts, 1 left out" en Pro zegt "(one mesh from ...)", terwijl er niets samengevoegd is. | Feit (uit de code) | hoog | Een kleine toets op `delen_tekst` met `mee` van lengte 1 en één buitengelaten mesh. |
| 7 | Zonder rig worden voortaan alle geselecteerde zichtbare meshes samengevoegd en verborgen. Dat is een gedragswijziging voor gratis gebruikers, maar het paneel toont het vooraf in stap 1. | Feit | hoog | Geen actie nodig als de paneelregel getoetst is. Dat zie ik niet in de toets. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` staat niet bij de gewijzigde bestanden. Er komen wel nieuwe functies (`figuur_delen`, `samen_mesh`, `dichte_kopie`, `rig_van`, `delen_tekst`), een nieuwe paneelregel en een gewijzigd gedrag van Make watertight en Figure from rig bij. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | In `toets_zips.py` zijn de hashes van `gesloten.py` en `paneel.py` door de maker zelf vervangen, met uitleg in een commentaarregel. Dat is het bestaande werkwoord van dit bestand. Ik kan niet zien of de nieuwe hashes kloppen. | Vermoeden | midden | tests niet aangepast om te slagen |
| 3 | `rig.py` is veel groter dan 400 regels (het wijzigingsblok staat rond regel 740 en het bestand loopt tot voorbij 940). De commit maakt het nog 23 regels langer. | Feit (regelnummers in de diff) | hoog | bestanden onder ±400 regels |
| 4 | De nieuwe testbestanden zijn klein (191 en 117 regels). In `toetsen_delen.py` zijn twee checks verzwakt met een `or`: de volgorde van de delen en `len(...) == 3` bij `cj_delen`. | Feit | hoog | bestanden onder ±400 regels, toetsen die echt iets toetsen |
| 5 | Ik zie geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | geen persoonsgegevens |
| 6 | De gratis CHANGELOG noemt geen Pro. Wel noemt het docstring van `figuur_delen` in de gratis `gesloten.py` "een figuur uit een rig" (code, geen gebruikerstekst). | Feit | midden | geen Pro-verwijzing in de gratis versie (6.1, 6.3) |
| 7 | De cijfers in de KAART hebben labels, zoals "1859 punten" en "(GEZIEN)". Ik kan niet nagaan of die kloppen. Spelerstekst Hats en AI-beeld of -geluid zijn hier niet aan de orde. | Vermoeden | midden | cijfers met GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie geen beelden. Plaatje 30 en 30a staan op de schermtak en zijn niet meegestuurd. Alles hieronder is gelezen uit de tekst.

| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De regel "+ 2 parts on this rig, joined into one" vóór de knop is helder en voorkomt verrassingen. | Behouden. Toon bij de uitleg ook de namen van de delen, bijvoorbeeld bij zweven. | klein |
| 2 | Na de remesh hebben haar, kleren en lichaam één kleur. Dat staat alleen in de KAART, niet in het paneel of de changelog. | Eén zin in het paneel of de changelog dat kleuren samenvallen. | klein |
| 3 | Een voxel-remesh kan dunne stukken zoals haarlokken of dunne stof dichtsmeren of laten verdwijnen als de voxel te groot is. | Waarschuwing als de voxel groter is dan de dunste gewone wand, of een voorbeeld met haar in de uitleg. | midden |
| 4 | "Left out: naam (no faces)" is voor een gebruiker kort en technisch. | Bijvoorbeeld "no faces, nothing to join". | klein |
| 5 | `figuur_delen` loopt bij elke hertekening van het paneel over alle objecten in de scene. In een grote scene kan dat traag aanvoelen. | Het resultaat onthouden totdat de selectie of rig verandert. | klein |

## Deel C: is het goed genoeg?
Geen cijfers gegeven. Ik kan beeld en spel niet zien en heb geen concurrentvoorbeeld om naast te leggen. Het is geen eerste-klantbeeld, dus geen blinde test nodig. De oordelen over plezier en beeld horen bij Daan (#745).

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen | Uit tekst niet te zien. Plaatje 30 moet naast een concurrentvoorbeeld gelegd worden. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen | Idem. |
| Zou Thijs er trots op zijn? | geen | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij met de nieuwe functies in `gesloten.py`, de join bij Make watertight en Figure from rig, de rig op de kopie en de nieuwe paneelregel (Deel B 1).

**Kan**
1. Toon een groene run op 91f9fee zelf of leg uit waarom 19a3c8c gelijkwaardig is (Deel A 3).
2. Voeg een toets toe voor één mesh op een rig (Armature op de kopie) en voor een gespiegeld deel (Deel A 4 en 5).
3. Maak de tekst "pop + 0 parts" en "one mesh from ..." juist als er niets is samengevoegd (Deel A 6).
4. Splits het join-blok uit `rig.py` in een helper, zodat het bestand niet nog verder groeit (Deel B 3).
5. Vervang de zwakke `or`-checks in `toetsen_delen.py` door één harde check (Deel B 4).
6. Haal "figuur uit een rig" uit het docstring van de gratis `gesloten.py` (Deel B 6).
7. Leg in paneel of changelog uit dat kleuren samenvallen, en waarschuw bij een te grote voxel (Deel C 2 en 3).

---
Automatische keurder, model `claude-sonnet-5-5`, 33919 tokens in, 12955 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
