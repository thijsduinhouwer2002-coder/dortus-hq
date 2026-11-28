# Keuring blender-gewrichten leesbare maat (Pro 1.2.10, issue 412), 28-11-2026 20:37 NL, automatische keurder
Wat ik keurde: commits 09efcde..17e665a (17e665a6f, Bram #412), alleen de tekst van de wijziging
Akkoord: ja

Ik zie alleen tekst. Er is geen testlog en geen beeld bijgevoegd. Dat de e2e slaagt en hoe het paneel er uitziet is dus vermoeden. De keuring geldt voor deze wijziging op de tak, niet als akkoord om Pro 1.2.10 uit te brengen (zie kan 1).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | In Pro leest de maat in stap 1 als "Mesh is 238,000 mm in size" in plaats van "2.38e+05". `Maat.__format__` vangt de `:.4g` van `paneel.py` op en `leesbaar()` rekent zonder e-notatie. | Feit voor de code, vermoeden dat het draait | Hoog voor de code, midden voor het draaien | Groene e2e Pro in 4.2.23, 5.2.3 en 5.3.0 met de regel "paneel zegt de maat zonder e+". |
| 2 | Convert to mm zegt "(was 238,000 mm)" en "now measures 238.0 mm". De operator roept `maat_mm` aan via de module, dus de omhulling werkt ook daar. | Feit voor de code | Midden | Bij Convert to mm slaat de operator een `Maat` op in `scene["cj_schaal_omgezet"]`. Of Blender een float-subklasse als eigenschap accepteert blijkt uit de toets, die `len == 2` eist. |
| 3 | De gratis build toont bij dezelfde STL nog steeds "2.38e+05 mm". Dat is bewust, want paneel en schaal gaan terug naar de gekeurde stand. | Feit | Hoog | Alleen te weerleggen als de opdracht #412 ook de gratis versie noemde. Dat staat niet in de aangeleverde tekst. |
| 4 | De as-toets loopt nu ook op Elbow en Ankle, met dezelfde punten als de knie op het laagpoly been. Dat past bij de commitbeschrijving. | Feit dat de toets er staat, vermoeden dat hij slaagt | Laag | Regels "elbow/ankle met de cursor op de as ... Hinge placed" groen in het log. |
| 5 | De commit noemt Pro 1.2.10, maar `blender_manifest.toml` zit niet in de wijziging. | Vermoeden dat hij al 1.2.10 is sinds #410 | Midden | `version` in het Pro-manifest op de tak. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `paneel.py` en `schaal.py` (gratis) zijn teruggezet en de Pro-code omhult `schaal.maat_mm` zonder de gratis code aan te raken. | Feit voor de diff, vermoeden dat ze byte voor byte gelijk zijn aan de gekeurde stand | Midden | Gratis zip gelijk aan de gekeurde stand. Bevestigen met `toets_zips` groen of een lege `git diff` tegen de gekeurde commit. |
| 2 | Er is geen test versoepeld. De gratis toets op `leesbaar_mm` is weg omdat de functie weg is. Er staat een strengere toets voor in de plaats, inclusief een echte run van Convert to mm. | Feit | Hoog | Tests niet aangepast om te slagen. |
| 3 | De nieuwe bestanden zijn 49 en 46 regels en `test_betaald.py` blijft klein. | Feit | Hoog | Bestanden onder ±400 regels. |
| 4 | `architectuur.md` is bijgewerkt met een punt voor `leesbare_maat.py`. De bestaande beschrijving van `schaal.py` staat niet in de diff. Als die `leesbaar_mm` noemt, klopt hij niet meer. | Vermoeden | Midden | Zoek in `architectuur.md` naar `leesbaar_mm`. Geen treffer betekent dat het klopt. |
| 5 | De toets rekent de opmaak na met een eigen kopie van de regel uit `paneel.py` ("zelfde opmaak als paneel.py regel 84"). Als het paneel later anders formatteert, merkt de toets dat niet. | Feit | Hoog | Toetsen moeten het echte gedrag meten. Zie kan 2. |
| 6 | Er staan geen persoonsgegevens, sleutels of nieuwe cijfers zonder bron in de wijziging. Beeld en spelertekst zijn niet aan de orde. | Feit | Hoog | Persoonsgegevens, cijfers met GEZIEN/DERDEN/GOK. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Wie een STL in mm in een meterscene laadt, ziet nu een getal dat hij kan lezen. Dat is een duidelijke verbetering ten opzichte van "2.38e+05". | Niets nodig. | klein |
| 2 | "238,000 mm" kan voor Nederlandse lezers als 238 komma nul klinken. De oude tekst zei erbij "(about 238 m)" en liet daarmee zien wat er mis was. Die hint is nu weg. | Toevoegen "(about 238 m)" bij maten boven 1000 mm. | klein |
| 3 | Bij een maat onder 0,0001 mm staat "Mesh is less than 0.0001 mm in size". Dat is bruikbaar. | Niets nodig. | klein |

## Deel C: is het goed genoeg?
Dit is een tekstwijziging in het paneel, geen beeld dat een klant als eerste ziet, dus de blinde test is niet aan de orde. Ik kan het paneel niet zien en heb geen voorbeeld van een concurrent naast het resultaat. Daarom geef ik geen cijfers. Wat het zou bevestigen: een schermafbeelding van stap 1 met de nieuwe tekst uit de e2e op tak `schermen`, beoordeeld door Daan of Iris.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Geen beeld, geen vergelijking met een concurrent. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Een klein tekstdetail, geen koopreden. |
| Zou Thijs er trots op zijn? | niet te geven | Zie het beeld hierboven. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Het ja in `ontwerp.md` geldt voor Pro 1.2.8. Voor 1.2.10 (deze wijziging plus #410) is nog een keuring door een agent nodig, en Daan of Iris op beeld, voor het live gaat.
2. Laat de toets het echte paneel tekenen, of lees de tekst uit het paneel, in plaats van de opmaakregel te kopiëren.
3. Zet "(about 238 m)" terug bij grote maten (deel C punt 2).
4. Controleer of het manifest op 1.2.10 staat en of `architectuur.md` nergens meer `leesbaar_mm` noemt.
5. Overweeg of de gratis versie dezelfde leesbare maat moet krijgen bij een volgende gratis uitgave. Nu blijft die "2.38e+05" tonen.

---
Automatische keurder, model `claude-sonnet-5-5`, 28761 tokens in, 8045 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
