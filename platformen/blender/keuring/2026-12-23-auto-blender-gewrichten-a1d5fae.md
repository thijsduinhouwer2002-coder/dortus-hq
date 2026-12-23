# Keuring Click Joints gratis 0.1.16 (tips voor een eigen model), 23-12-2026, automatische keurder
Wat ik keurde: commit a1d5fae7d (aeb8cdf..a1d5fae), product `blender-gewrichten`
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De tekst in `wegwijs.py` noemt Pro, prijs of winkel nergens. De toets `toetsen_wegwijs.py` controleert dat ook. | Feit | hoog | Een groene toetsrun; de code zelf geeft geen aanleiding tot twijfel. |
| 2 | De logica voor "nothing was cut" klopt bij lezing: de vlag gaat aan bij de start van Place joint en uit na een echte snede. De weigering krijgt daardoor een eigen melding in stap 3. | Vermoeden | midden | Log van `toetsen_wegwijs` met "geweigerde snede" en "weigering niet bij een ander deel" op OK. |
| 3 | "Join into one" gebruikt Make watertight op een model dat al gesloten is. De toets bouwt hiervoor twee losse stukken. | Vermoeden | midden | Uitslag van de toets "twee stukken" en "samengevoegd maar los van elkaar". |
| 4 | De Unit Scale-tip rondt af op 2 cijfers. De toets accepteert 265 tot 295 mm, dus de tip is bruikbaar. | Vermoeden | midden | Uitslag van de maat-toetsen in 4.2.23 en 5.3.0. |
| 5 | De LEESMIJ noemt uitkomsten als "16 van 16 geweigerd, daarna 9 van 9 goed" en "160 mm: knie geweigerd, 280 mm: goed". Er staat geen log of run-id bij. | Vermoeden | laag | Run-id of logregels van die metingen. |
| 6 | Het paneel kreeg tipvakken, een extra knop "Join into one" en een voxelschuif in stap 1. Dat past maar half bij het ontwerp van Daan: "per stap één grote knop, geen muur van instellingen". | Vermoeden | midden | Een schermbeeld van stap 1 met zo'n tipvak, en Daans oordeel. |
| 7 | De CHANGELOG heeft 5 regels, geschreven vanuit de gebruiker. Naar schatting blijft hij onder 1024 tekens. | Feit | midden | Tekens tellen van de sectie 0.1.16. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | In `toets_zips.py` zijn de hashes van `gesloten.py`, `gewricht.py` en `paneel.py` vervangen en is `wegwijs.py` toegevoegd. In het commentaar staat "Keuring in de pull request van 23 dec", terwijl die keuring nu pas loopt. | Feit | hoog | Tests niet aanpassen om te slagen. Bij "nee" moet de bouwer de hashes terugzetten. |
| 2 | De nieuwe toets `toetsen_wegwijs.py` is aan `test_achtergrond.py` gehangen. Er is geen bestaande toets versoepeld. | Feit | hoog | Tests niet aangepast om te slagen. |
| 3 | `wegwijs.py` (147 regels) en de toets (140 regels) zijn klein. De lengte van `paneel.py`, `gesloten.py` en `gewricht.py` na de wijziging is uit de diff niet te zien. | Vermoeden | laag | Bestanden onder ±400 regels. Bevestigen met `wc -l`. |
| 4 | `architectuur.md` heeft een regel voor `wegwijs.py` gekregen. De hernoeming naar "_watertight" en `cj_stukken` staan niet in de `gesloten.py`-regel. | Feit | midden | architectuur.md bijgewerkt. |
| 5 | De hernoeming naar "_watertight" en `init_betaald.py` raken ook de betaalde build. De LEESMIJ zegt zelf dat de code gedeeld is. Het commentaar in `toets_zips.py` zegt toch "Nergens de betaalde versie". Er is geen Pro-run genoemd. | Vermoeden | midden | Zoek `_gesloten` in de hele repo en run de Pro-e2e. |
| 6 | De README noemt "8 on another" en "7 of 9 on a test figure with a Mixamo rig". Er staat geen label bij en geen bron in deze wijziging. De "9 of 9" op VRoid staat wel in architectuur.md. | Feit | midden | Cijfers met GEZIEN, DERDEN of GOK. Zie ook de nog niet gelegde link met `#yours`. |
| 7 | Persoonsgegevens, sleutels of wachtwoorden staan in geen van de gewijzigde bestanden. AI-beeld of -geluid is er niet. | Feit | hoog | Geen persoonsgegevens. |
| 8 | De nieuwe site-alinea zegt "See what Pro placed on ours". Dat staat op een pagina waar het manifest naar linkt. Daarvoor stond daar al een Pro-alinea. | Vermoeden | laag | Platformregels 6.1 en 6.3: Blender-gebruikers mogen niet naar commerciële versies gestuurd worden. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Idee: de tips gaan in de goede richting, zoals skelet gekozen, te klein en losse stukken. Dat zijn echte valkuilen van beginners. Of ze in een zijbalk van 35 tekens prettig lezen, kan ik niet zien. | Schermbeeld van alle tipvakken in een echte zijbalk bekijken. | klein |
| 2 | Idee: een tipvak van 3 tot 5 regels met een icoon kan een tekstmuur worden als er twee tegelijk staan. Bijvoorbeeld de rode melding over mm plus de tip. | Eén vak per keer, of de regels korter. | klein |
| 3 | Idee: "Next joint: ..." blijft staan zolang er een deel gekozen is en er drie of meer delen zijn. Dat wordt vervelend bij een figuur met tien gewrichten. | Alleen tonen bij de eerste paar gewrichten, of met een kruisje weg te klikken. | klein |
| 4 | Idee: "Show the original with Alt + H, move them together, then join it" is lang en wat onduidelijk. Het is niet gezegd welk object bedoeld wordt. | Een kortere zin met de objectnaam. | klein |
| 5 | Idee: de tip na het exporteren ("Print one joint first, to test the fit on your printer") is nuttig en verkoopt niets. Dat is goed voor de gratis versie. | Niets nodig. | klein |
| 6 | Idee: er is nog steeds geen proef met een echt geprint gewricht, zoals de LEESMIJ zelf zegt. Daarmee is "klikt het" nog niet bewezen. | Eén echte print van een gewricht dat met deze tips is gemaakt. | midden |

## Deel C: is het goed genoeg?
Er is geen hoofdbeeld, omslag of thumbnail gewijzigd (alleen een bijschrift in de README), dus de blinde test geldt hier niet. Ik zie geen scherm, dus ik geef geen cijfers. Een cijfer zonder beeld zou verzonnen zijn.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Niet te zien uit tekst. Vergelijk met de zijbalk van Cleave of Cut Flex op Superhive. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Niet te zien uit tekst. |
| Zou Thijs er trots op zijn? | geen cijfer | Niet te zien uit tekst. Daan beoordeelt het uiterlijk. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Er is geen groene e2e-run met run-id genoemd voor deze wijziging op 4.2.23, 5.2.3 en 5.3.0. De LEESMIJ noemt alleen een meting zonder venster op 5.3.0 en de nieuwe toets op 4.2.0. De combinatie met de echte 0.1.15 is niet geprobeerd. Pro krijgt dezelfde bestanden en heeft ook een run nodig.
2. Het uiterlijk is niet bekeken, en Daan heeft het niet goedgekeurd. De LEESMIJ zegt zelf dat het schermbeeld niet is bekeken. Zet schermafbeeldingen van de nieuwe tipvakken en de knop "Join into one" op tak `schermen`, voor Daan.

**Kan**
1. Zet de hashes in `toets_zips.py` pas definitief na een "ja". Bij "nee" moeten ze terug. Pas het commentaar "Nergens de betaalde versie" aan, want de code is gedeeld.
2. Zoek `_gesloten` in de hele repo, ook in Pro-toetsen en in code die op de naam let.
3. Pak de aanroepen van `wegwijs` in `paneel.py` in een try/except, zoals de uitbreidingslijsten. Een fout in een bijzondere mesh mag niet het hele paneel laten verdwijnen.
4. Meet `losse_stukken` op een mesh van 1 miljoen driehoeken. De numpy-lus met `np.minimum.at` kan traag zijn en loopt binnen Check mesh.
5. Label de cijfers in de README (8 en 7 van 9) met GEZIEN, DERDEN of GOK en geef een bron. Controleer dat `#yours` en "in 9 steps" echt kloppen.
6. Combineer deze wijziging met 0.1.15 voor het uitbrengen. CHANGELOG en hashes staan nu op 0.1.14.
7. Maak de tip "Next joint" korter zichtbaar of met een kruisje.

---
Automatische keurder, model `claude-sonnet-5-5`, 39431 tokens in, 20128 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
