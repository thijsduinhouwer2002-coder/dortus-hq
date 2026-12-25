# Keuring blender-gewrichten (Pro 1.2.31 kandidaat, benen vast), 25-12-2026, automatische keurder
Wat ik keurde: commits 97a609e..3fe877e (3fe877e1b), alleen de tekst van de diff
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De nieuwe controle `benen_vast.py` is in tekst een logische aanpak: de botten bepalen of beide onderbenen of voeten in het stuk onder de snede zitten, en dan volgt een weigering met uitleg. Place joint, Place hinge, de knop Hip en Figure from rig zijn eraan gekoppeld. | Feit (code gelezen) | hoog | Groene e2e-run van `toetsen_benen_vast.py` in 4.2, 5.2 en 5.3. |
| 2 | Of de toets `toetsen_benen_vast.py` in CI draait, is niet te zien. `test_betaald.py` of de workflow staan niet in de wijziging, terwijl andere toetsen "vanuit test_betaald" lopen. Er is ook geen run-id. | Vermoeden | midden | Een regel in `test_betaald.py` die hem aanroept en een groene run op 3fe877e. |
| 3 | De opdracht (ontwerp.md) bevat geen eis over benen die aan elkaar vastzitten. De wijziging volgt uit een melding van 25 dec (VRoid, 200 mm). Het gedrag "bewust door allebei" via de cursor midden tussen de benen is eigen ontwerp. | Feit | hoog | Een ja van Daan op dit gedrag. |
| 4 | `benen_vast.py` gebruikt privé-functies van andere modules: `een_lid._kant`, `_groepen`, `_binnen`, `_maat` en `heup_lijm._binnen`. Of ze bestaan met deze handtekening, blijkt niet uit de diff. | Vermoeden | midden | Groene run in de echte Blender. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De wijziging verwijdert `betaald/glad.py` helemaal. Dat is het gladde-gezicht-werk van "Pro 1.2.31". Het commitbericht en `architectuur.md` noemen dit niet. | Feit | hoog | Wijziging moet bij de opdracht passen en gedocumenteerd zijn. |
| 2 | Of er nog iets `glad` importeert of registreert (bijvoorbeeld `betaald/__init__.py`), is niet te zien. Is dat zo, dan laadt de Pro-add-on niet. | Vermoeden | midden | Groene installatie-run van de betaalde zip. |
| 3 | In het gratis `gesloten.py` zijn `schil_erbij`, `SCHIL_VOXELS` en de schilstap uit `dichte_kopie` verwijderd. Daarmee is ook de watertight-schilfix (16 dec) van de gratis build weg. Uitleg ontbreekt. | Feit | hoog | Gratis build blijft gelijk aan de gekeurde stand. |
| 4 | In `toets_zips.py` is de hash van `gesloten.py` aangepast en zijn de comment-regels over de schil weggehaald. Zonder uitleg is dit "de toets aangepast zodat hij slaagt". Het kan een terugzetten naar de eerder gekeurde stand zijn, maar dat staat nergens. | Feit (hash gewijzigd), oorzaak onbekend | midden | Tests niet aanpassen om te slagen. |
| 5 | `architectuur.md` is wel bijgewerkt voor `benen_vast.py`, met grens en toets. De verwijderde onderdelen ontbreken. Versie 1.2.31 staat in de tekst, maar `blender_manifest.toml` staat niet in de wijziging. | Feit | midden | architectuur.md bijgewerkt. |
| 6 | Bestandsgrootte: `benen_vast.py` is ±210 regels en de toets ±164, dus goed. `rig.py` is veel groter dan 400 regels, maar dat bestond al; er veranderen maar een paar regels. Persoonsgegevens, sleutels en AI-beeld: niet gezien. | Feit | hoog | Bestanden onder ±400 regels. |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De weigering is lang: drie stappen in Pose Mode, plus een zin over een lange jas. Dat leest zwaar in een Blender-paneel. | Eerst één korte zin, de stappen daarna in een uitklapbare regel of tooltip. | klein |
| 2 | Een koper met een wijde broek kan niets meer plaatsen zonder eerst de benen te openen. Dat is eerlijk, maar een knop die het been openzet of een voorbeeldbeeld zou frustratie verminderen. | Een knop "open legs" of een plaatje bij de uitleg. | groot |
| 3 | Beeld, scherm en gedrag zijn niet te zien. Of de weigering bij echte VRoid-figuren de juiste gevallen pakt (geen onterechte weigering bij losse benen), is alleen vast te stellen met een run. | Plaatjes en e2e-log van AvatarSample_A en HairSample_Male. | midden |

## Deel C: is het goed genoeg?
Geen beeld of speelbaar werk meegestuurd en geen blinde test. Ik geef geen cijfers: elk cijfer zou een gok zijn. Voor een klantbeeld geldt: zonder uitslag GESLAAGD is het akkoord nee.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. De verwijdering van `betaald/glad.py` en van de schil in het gratis `gesloten.py` hoort niet bij "benen vast" en is niet uitgelegd. Leg uit of zet het terug, en zet het in commit en `architectuur.md`.
2. De hash van `gesloten.py` in `toets_zips.py` is veranderd zonder onderbouwing. Laat zien dat de nieuwe stand de eerder gekeurde is, of herstel de wijziging. Gratis code mag niet stilletjes veranderen.
3. Bewijs dat de betaalde zip nog laadt zonder `glad`: groene e2e-run op 3fe877e met de run-id erbij. Zo'n run is er niet bij gestuurd.
4. Laat zien dat `toetsen_benen_vast.py` echt in CI draait (aanroep in `test_betaald.py` of de workflow) en groen is.

**Kan**
1. Versie in `blender_manifest.toml` verhogen naar 1.2.31 en in de wijziging meenemen.
2. De melding korter maken en de stappen apart zetten.
3. `rig.py` houdt `MELD_VOETEN` buiten `verder`. Leg uit of dat bewust is.
4. Niemand heeft het gevonden of gezien met een echte VRoid-figuur in deze wijziging (alleen zelfgemaakte figuren); voeg een log of plaatje toe.

---
Automatische keurder, model `claude-sonnet-5-5`, 42325 tokens in, 4708 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
