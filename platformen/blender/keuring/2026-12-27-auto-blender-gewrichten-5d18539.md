# Keuring blender-gewrichten (Click Joints Pro 1.2.31 en 1.2.32, gratis 0.1.16), 27-12-2026, automatische keurder
Wat ik keurde: commits 92f9664..5d18539, alleen de tekst van de diff. rig.py, architectuur.md, alle e2e-toetsen en de keuringsbestanden kreeg ik niet te zien.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `los_stuk.py` (kruimels weg, losse brokken weigeren, kogel of pen die in deel B vastzit, figuur dat verdwijnt) en `snij_heel` zijn aanwezig. Ze maken van "Good fit zonder snede of met los stuk" een weigering met uitleg. | Feit (code) | Hoog | Of de toetsen dit echt aantonen: toetsen_fouten.py en toetsen_rig.py zaten niet in mijn tekst. |
| 2 | Het bereik van het buigen telt niet meer mee als verlies (`verlies.BEREIK`, `STRENG`). `bereid_smal` valt terug op het smalle omhulsel van 1.2.31. Dat past bij de belofte dat een arm dicht langs het lijf niet onterecht geweigerd wordt. | Vermoeden | Midden | Een run met 8 van de 12 eerder geweigerde plekken op de robot. `STRENG` en `RIG` worden in rig.py gezet, dat zag ik niet. |
| 3 | Een tweede gewricht op een deel dat in beeld verschoven staat (Exploded view) rekent nu terug naar de echte plek (`in_echt`, `NAAR_ECHT`), alleen via de knop. Scripts en Figure from rig behouden de echte plek. | Feit (code) | Hoog | toetsen_pro_in_beeld.py staat in test_betaald.py, maar de inhoud zag ik niet. |
| 4 | Het changelog van 0.1.16 zegt: "Make watertight keeps more of figures built from separate or flipped pieces". `SCHIL_VOXELS` staat nu op 0,0. Daardoor zijn `zet_naar_buiten` en de spiegelcorrectie in `dichte_kopie` niet meer actief, want `open_delen` blijft leeg. Alleen `remove_doubles` in `dicht_gaten` en de schaalfix blijven werken. | Vermoeden | Midden | Een toets op een figuur met omgekeerde delen op de gratis build. Anders de regel in het changelog aanpassen. |
| 5 | Export: de eigen binaire STL-schrijver (`schrijf_stl`) en unieke bestandsnamen. Het formaat klopt: 50 bytes per driehoek, 80 bytes kop. | Feit (code) | Hoog | Een toets die de STL's opnieuw inleest met dezelfde maat en nul dubbele randen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Tests niet aangepast om te slagen: `toetsen_knie_eind.py` verwijdert `TERUG[0] = solver != "EXACT"`, dus de toets is strenger (de melding hoort er nooit te zijn). De hashes in `toets_zips.GEKEURD` zijn bijgewerkt, wat bij dit proces hoort. Het commentaar noemt alleen 1.2.31, niet 1.2.32. | Feit | Hoog | Tests niet aangepast |
| 2 | Bestandsgrootte: `gesloten.py` kreeg ±200 regels erbij, `gewricht.py` en `een_lid.py` ook ruim. Het zijn zeker grote bestanden, maar de totale regels zag ik niet. | Vermoeden | Midden | Bestanden onder ±400 regels (`wc -l` bevestigt of weerlegt dit) |
| 3 | `verlies.py` staat als volledige herschrijving in de diff, waarschijnlijk door regeleindes (CRLF naar LF). Dat maakt de echte wijziging (STRENG, BEREIK, VER) moeilijk te zien. | Vermoeden | Midden | Leesbare commits |
| 4 | architectuur.md staat bij de gewijzigde bestanden. Of `los_stuk.py`, de eigen STL-schrijver en `in_echt` erin staan, zag ik niet. | Vermoeden | Laag | architectuur.md bijgewerkt |
| 5 | Nieuwe cijfers in commentaar zonder label, bijvoorbeeld "4 van 74 plekken, 421 tot 925 mm3" en "12 van 75 plekken". Sommige hebben wel GEZIEN. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | Geen persoonsgegevens, sleutels of wachtwoorden gezien in de getoonde delen. | Feit | Midden | Geen persoonsgegevens |
| 7 | ontwerp.md zegt STL via Blender en Self Intersection uit. De code schrijft nu eigen STL en zet Self Intersection als laatste redmiddel aan (`snij_heel`). ontwerp.md is niet bijgewerkt. | Feit | Hoog | Afwijkingen vastleggen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De uitleg voor "benen vast" staat nu als kader in het paneel, in korte regels. Dat is beter dan een popup of een afgekapte statusbalk. Of het in de echte zijbalk past, kan ik niet zien (vermoeden). | Een schermafbeelding in 4.2 laten zien. | klein |
| 2 | Weigeringen zijn nu leesbaar ("the ball would be stuck in the other part here"). De gebruiker moet zelf een plek zoeken en krijgt geen "probeer hier" aangewezen. | De add-on stelt een plek voor, of toont een pijl. | midden |
| 3 | Een nieuw label "Knee, elbow, ankle: look from the side" waarschuwt vóór de klik. Goed, want het voorkomt een gewricht dat zijwaarts buigt. | Geen wijziging nodig. | klein |
| 4 | Place joint op een groot figuur kan nu zonder melding minuten duren door herpogingen met Exact, soms met Self Intersection (gemeten 12 tot 112 s). De voortgang telt maar 4 stappen. | Per poging een stap tonen in de voortgang. | klein |

## Deel C: is het goed genoeg?
Dit is paneeltekst en geometrie. Er is geen beeld, hoofdbeeld of winkelplaatje gewijzigd, dus de blinde test geldt hier niet. Cijfers geef ik niet, want ik kan niets zien of spelen. Elk cijfer zou een gok zijn. Daan en Iris keuren beeld en gevoel nog.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Het changelog van 0.1.16 (regel "flipped pieces") controleren tegen de code, nu `SCHIL_VOXELS` op 0 staat. Pas aan of toets het (A4).
2. De totale regels van `gesloten.py`, `gewricht.py` en `een_lid.py` controleren en zo nodig splitsen (B2).
3. De afwijkingen (eigen STL, Self Intersection als laatste poging) in ontwerp.md zetten, en het commentaar bij `GEKEURD` ook 1.2.32 laten noemen (B1, B7).
4. `verlies.py` met de oorspronkelijke regeleindes terugzetten, zodat de echte wijziging zichtbaar is (B3).
5. Op 5.2 en hoger wordt bij export de renderstand van modifiers gebruikt, terwijl de passing op de schermstand is gecontroleerd. Eén toets met een modifier die op scherm en render verschilt maakt duidelijk of de gebruiker dat merkt.
6. De gratis 0.1.16 apart keuren voor uitgave. Dat zegt het commentaar in toets_zips.py zelf ook.

---
Automatische keurder, model `claude-sonnet-5-5`, 78858 tokens in, 12749 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
