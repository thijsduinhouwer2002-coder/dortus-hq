# Keuring blender-gewrichten (Click Joints 1.2.31 en 1.2.32, niet uitgebracht), 26-12-2026, automatische keurder
Wat ik keurde: commits 8bc87a4..ff2c876 (alleen tekst gelezen; rig.py, architectuur.md, zes testbestanden en de vier keuringsbestanden in keuring/1.2.31 kwamen niet mee)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Place joint weigert nu in plaats van "Good fit" bij een los brok (`los_stuk.ruim`), een kogel of pen die in deel B vastzit, of een stuk dat verdwijnt (`los_stuk.kwijt`). Bij verlies probeert hij eerst Exact en dan Self Intersection (`snij_heel`). De code hangt logisch aan elkaar. | Feit voor de code, vermoeden voor de werking | midden | Een groene e2e met de vos, vis en het figuur met 220 losse knoopjes in 4.2.23, 5.2.3 en 5.3.0. |
| 2 | Een tweede gewricht op een deel dat in beeld verschoven staat (Exploded view, Bend) rekent cursor en kijkrichting terug via `NAAR_ECHT`. Op Blender 5.0.1 van Ubuntu kiest `manifold_werkt()` voortaan Exact. | Feit voor de code, vermoeden voor de werking | midden | `toetsen_pro_in_beeld` groen (staat in test_betaald.py), plus een run op de Ubuntu-build. |
| 3 | Check mesh en een "Too thin" zetten `cj_gesloten` nu ook op False voor een figuur zonder gaten waarvan dichte delen door elkaar lopen. Dat zijn oogbollen of kleren in het lichaam, wat heel gewoon is. Het paneel toont dan "N parts run through each other" en bij `cj_gesloten` False de knop Make watertight. Dat is een voxel-remesh die detail kost. | Vermoeden (de else-tak van het paneel is niet te zien) | midden | Op een figuur met oogbollen: Check mesh, en kijken of Place joint nog bereikbaar is. |
| 4 | `in_elkaar` doet een `overlap(boom, boom)` op de hele mesh zodra die uit meer dan één dicht lichaam bestaat. Daar zitten alle buurvlakken bij, dus bij ±250K driehoeken zijn dat miljoenen paren. Het draait bij elke "Too thin" en bij Check mesh. | Vermoeden | laag | De tijd van Check mesh op een Mixamo-figuur met kleren (±234K vlakken). |
| 5 | De export van STL gaat nu via een eigen schrijver (`schrijf_stl`) in plaats van de exporter van Blender, zoals het ontwerp zegt. Vanaf Blender 5.2 zet `_renderstand` ook de render-instellingen van modifiers aan voor 3MF en STL. Zo kan het bestand afwijken van wat de passingcontrole op het scherm mat. | Vermoeden | laag | Een toets die de STL en 3MF opnieuw inleest en vergelijkt (ontwerpeis 7), en een figuur met Subdivision op scherm 1 en render 2. |
| 6 | De changelog 0.1.16 zegt "Make watertight keeps more of figures built from separate or flipped pieces". `SCHIL_VOXELS = 0.0` maakt `open_delen` leeg, dus `zet_naar_buiten` draait in de gratis Make watertight nergens meer. Alleen de dubbele punten en het scheefheidsherstel blijven over. | Feit voor de code, vermoeden voor de claim | midden | De zin laten staan alleen als een toets met een omgekeerd deel in Make watertight slaagt. |
| 7 | De laatste commit (1.2.32, "niet uitgebracht") staat ná de slotkeuring van 1.2.31. Er is geen eigen keuring van te zien. In `ontwerp.md` staat als laatste akkoord nog Pro 1.2.8. | Vermoeden | midden | Een keuringsbestand voor 1.2.32 en een akkoord van Daan voor het uiterlijk. |
| 8 | Er staat geen run-id van een groene e2e bij de commits. Eerdere akkoorden in ontwerp.md noemen er wel een. | Feit (niet in de aangeleverde tekst) | hoog | Een run-id met groen in 4.2.23, 5.2.3 en 5.3.0. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Zes testbestanden kwamen niet mee, waaronder het gewijzigde `toetsen_knie_eind.py`. Of een toets is verruimd om te slagen kan ik niet zien. | Vermoeden | laag | Tests niet aangepast om te slagen |
| 2 | `gewricht.py` (nieuwe regelnummers tot ±570) en `gesloten.py` (tot ±540) zijn ruim boven ±400 regels en groeien nog. `rig.py` is zo groot dat de diff niet meekwam. | Feit | midden | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is gewijzigd maar niet te lezen. Daarin horen `los_stuk.py`, de eigen STL-schrijver, KOM en KRAAG, `manifold_werkt` en het uitlegvak van `benen_vast`. | Vermoeden | midden | architectuur.md bijgewerkt |
| 4 | `verlies.py` staat als hele bestand verwijderd en opnieuw toegevoegd, waarschijnlijk door veranderde regeleinden. De echte wijziging (STRENG, BEREIK, VER) is daardoor moeilijk na te lezen. | Vermoeden | midden | Reviewbaarheid van de wijziging |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden gezien in de zichtbare diffs. | Feit voor wat ik las | midden | Geen persoonsgegevens |
| 6 | Bijna elke meting in de commentaren heeft GEZIEN. De bewering dat de STL-export van Blender 5.2 de renderstand van modifiers volgt (`drie_mf._renderstand`) heeft geen label. | Feit | hoog | Cijfers met GEZIEN, DERDEN of GOK |
| 7 | De hashlijst `GEKEURD` in `toets_zips.py` is mee vernieuwd en `los_stuk.py` is erbij gekomen. Ik kan de hashes niet narekenen. De opmerking zegt zelf dat de gratis 0.1.16 een eigen keuring nodig heeft. | Vermoeden | midden | Keuring vóór uitbrengen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Alleen uit code gelezen, niets gezien of gespeeld.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Het uitlegvak "The legs are joined" bovenaan het paneel is een kader van ±12 regels met handmatig afgebroken tekst. Dat kan in een smalle zijbalk worden afgekapt en duwt alle knoppen naar beneden. | Op een scherm in 4.2 en 5.x bekijken. Zo nodig inklappen, of de stappen in een Blender-tooltip. | klein |
| 2 | "Knee, elbow, ankle: look from the side" staat vast in het paneel zolang de as op View direction staat, dus ook voor wie het al weet. | Alleen tonen vóór de eerste figuurknop, of als hint bij het aanwijzen van de knop. | klein |
| 3 | De nieuwe weigeringen zijn lang ("...so nothing was cut. Try a spot a little further along the limb..."). De statusbalk van Blender knipt lange regels in het midden af. | Een korte zin in de statusbalk, de uitleg in het paneel, zoals nu bij de benen. | klein |
| 4 | De gebruiker krijgt nu een reden en een tip bij een mislukte snede in plaats van een stil "Good fit" met een brok los. Dat is voor de koper duidelijk beter. | Een scherm van een weigering zou dat bevestigen. | n.v.t. |

## Deel C: is het goed genoeg?
Er is geen hoofdbeeld, omslag of thumbnail in deze wijziging, dus de blinde test is niet van toepassing. Cijfers geef ik niet: ik heb niets gezien om mee te vergelijken. Daan en Iris keuren het uiterlijk van het paneel.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet beoordeeld | Geen beeld ontvangen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet beoordeeld | Geen beeld ontvangen. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Geen beeld ontvangen. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen op wat ik kon lezen. Dit akkoord geeft geen vrijgave voor uitbrengen: bij live zetten blijft een keuring met bewijs nodig (groene e2e, Daan voor het uiterlijk).

**Kan:**
- Vóór het uitbrengen van 1.2.32: een eigen keuring, een run-id en een akkoord van Daan voor het uiterlijk in `ontwerp.md` (A7, A8).
- Vóór het uitbrengen van gratis 0.1.16: de changelog-zin over "flipped pieces" laten kloppen met de code of schrappen (A6).
- Controleren dat Check mesh en "Too thin" een figuur met normaal overlappende dichte delen niet in de Make watertight-stand zetten (A3). Het volume en de tijd van `in_elkaar` begrenzen (A4).
- Bewijzen dat de eigen STL en de renderstand de maat in mm behouden en overeenkomen met wat de passingcontrole mat (A5).
- `gewricht.py`, `gesloten.py` en `rig.py` splitsen (B2). Het label op de claim over de Blender 5.2-export zetten (B6). De regeleinden van `verlies.py` herstellen (B4).
- `architectuur.md` nalopen op de nieuwe onderdelen (B3).

---
Automatische keurder, model `claude-sonnet-5-5`, 77781 tokens in, 25780 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
