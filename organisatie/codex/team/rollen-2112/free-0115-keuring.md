# Keuring tekstpatch gratis Click Joints 0.1.15, di 22 dec 2026 08:10 NL, aparte Claude-keurder

Wat ik keurde: `free-0115.patch` (commit e0736cdf07), naast `free-hulp-proef-2212.md`, `free-hulp-2212.md` en de broncode op origin/main.

**Akkoord: ja voor de patch zelf (tekst en code). Uitgeven: nog niet, eerst de drie moet-punten.**

Hoe: patch toegepast op een losse kopie, code gelezen, `eerste_paar` en `oefenhulp` gedraaid in gewone Python met nagemaakte objecten, Blender-bron van 4.2 en de platformregels gelezen met curl. **Geen Blender gedraaid en het paneel niet gezien.** De zip van Codex (23babf62...) heb ik niet gehad. Wat in Blender is getest, komt uit het verslag van Codex.

## Moet (voor uitgeven)
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| M1 | **Niet bouwen uit main.** `gesloten.py` op main verschilt van de gratis 0.1.14-zip (18.281 tegen 15.586 bytes): commit d6b13b70a0 van 16 dec wijzigde Make watertight. `maak_zip.sh` neemt main, dus dan gaat die wijziging ongemeld en buiten Codex' proef mee. Uitgeven: de zip van Codex op basis van de 0.1.14-zip, met hashcontrole en een vergelijking dat alleen paneel en manifest verschillen. Of Make watertight apart testen en melden. De andere bestanden zijn gelijk, op regeleinden na. | feit | hoog |
| M2 | `CHANGELOG.md` heeft geen kop 0.1.15. Volgens de kop van dat bestand haalt de uitgave daar de versietekst vandaan. | feit | hoog |
| M3 | Iemand moet het paneel zien, in 4.2 en 5.x, op gewone breedte: hulp dicht, hulp open, en elke tip. In het proefverslag staat geen schermbeeld van de nieuwe regels. De breedte is geschat op 8 pixels per teken. | feit dat het ontbreekt | hoog |

## 1. Platformregels
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | 6.1 verbiedt in de interface links naar winkels en financiering, donatieknoppen en tekst die tot kopen aanzet. De patch heeft geen link, prijs, winkel of oproep. Past. | feit | hoog |
| 2 | 6.2 gaat over beschrijving en beelden op het platform. De patch raakt die niet, en noemt alleen functies die in gratis zitten. Past. De Pro-alinea in de live beschrijving (A3 in `free-hulp-2212.md`) is een los punt en heb ik niet opnieuw bekeken. | feit | hoog |
| 3 | 6.3 verbiedt reclame voor updates, betaalde versies of andere extensies. "Pro" en een versienummer staan niet in de paneeltekst. Past. | feit | hoog |

## 2. Code
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Alleen `paneel.py` en het versienummer wijzigen. De nieuwe code leest objecten en tekent tekst, en schrijft niets. Sneden, passing, export en bestaande gewrichten blijven gelijk. De patch past schoon op main. | feit | hoog |
| 2 | Geen tip en geen fout bij: geen actief object, verborgen deel, verwijderd deel, verwijderde bron, twee gesneden modellen, na de tweede snede. Wel de tip bij een ongesneden tweede model ernaast. | feit, met nagemaakte objecten | hoog |
| 3 | `layout.panel` bestaat in 4.2 en geeft `None` als inhoud bij dicht; de code vangt dat af. Hij staat direct in het hoofdpaneel en niet in een box, zoals Blender eist. | feit, uit de bron | hoog |
| 4 | Lichte hertekening. Hulp dicht: 1 label. Hulp open: ongeveer 0,5 ms. Twee delen tussen 10.000 objecten: ongeveer 1,4 ms, in Python zonder Blender. Zonder actief deel stopt de zoektocht meteen. | feit; in Blender zelf vermoeden | midden |
| 5 | In `e2e` staat geen toets op de oude tiptekst, dus daar breekt niets op. Er komt ook geen toets bij. | feit | hoog |

## 3. Pro
| # | Bevinding | Feit of vermoeden | Zekerheid | Moet of kan |
|---|---|---|---|---|
| 1 | Pro wordt uit dezelfde `paneel.py` gebouwd. Pro 1.2.30 verandert niet; de eerstvolgende Pro-build krijgt hulp en tips vanzelf mee. Codex schreef zelf "C1 ja, alleen Free", maar de patch regelt dat niet. | feit | hoog | moet, voor de volgende Pro-build |
| 2 | Geen fout in Pro verwacht. Na een hele figuur zijn er meer dan twee delen, dus geen tip; na één gewricht wel. | feit uit de code | midden | - |
| 3 | De hulp leert de losse kogelroute. Wie Pro kocht, wil Figure from rig of scharnieren. Dat stuurt een koper de verkeerde kant op. Verbergen in Pro of een eigen Pro-tekst. | oordeel | hoog | zie 1 |

## 4. Hulpregels tegen de code
| # | Bevinding | Feit of vermoeden | Zekerheid | Moet of kan |
|---|---|---|---|---|
| 1 | Klopt: map `click_joints` naast het bestand, Exploded view standaard aan, onderbeen (deel A) blijft actief zonder selectie, knie op 26 van 117 mm, drie bestanden na twee knieën. | feit; onderbeen en drie bestanden uit Codex' proef | hoog | - |
| 2 | "Do not undo a refused cut" klopt. Na "Too close" is er geen eigen stap om terug te draaien, dus Ctrl + Z pakt dan iets eerders. | feit uit de code | hoog | - |
| 3 | Na "Too thin" blijft een draadbolletje staan. De hulp zegt daar niets over. Het gaat niet mee in de export. | feit | hoog | kan |
| 4 | Stap 1 (File > New) laadt een nieuw venster. De open stand hoort bij het oude venster, dus de hulp klapt waarschijnlijk dicht en de zijbalk kan verdwijnen, juist voor stap 2 en 3. Zet bovenaan: "Opening a new file closes this help. Press N and open it again." | opslag feit; dichtklappen vermoeden | midden tot hoog | kan, sterk aangeraden; meekijken bij M3 |
| 5 | Open is de hulp lang: 46 regels bij 280 pixels breed. Place joint en Export schuiven ver naar beneden. Alleen stap 9 noemt scrollen, stap 5 en 8 niet. | aantal feit (8 pixels per teken); hinder vermoeden | midden | kan, sterk aangeraden |
| 6 | De tip "Select the object in front, press H, then select the sample" verdwijnt zodra je de kubus aanklikt, want hij hoort bij het actieve voorbeeld. Je leest "press H" dan niet meer. | feit uit de code | hoog | kan |
| 7 | Wie het voorbeeld wel ziet, leest nu eerst een vraag die niet voor hem is. De oude tip begon met wat je moet doen. Zet de twee knie-regels boven "Can't see the sample?". | oordeel | midden | kan |
| 8 | "Click the chest" klopt na een knie of arm. Snijdt iemand het voorbeeld eerst door het middel, dan zitten de knieën aan het andere deel. | feit uit de maten | midden | kan |
| 9 | Gewone woorden, één handeling per zin, knopnamen gelijk aan het paneel. Voor een beginner te volgen. | oordeel | midden | - |

## 5. Regels van de repo
Geen gedachtestreepjes, persoonsgegevens of printbelofte in de patch. `paneel.py` blijft ruim onder 400 regels. `architectuur.md` noemt de nieuwe hulp nog niet (kan).

## Goed genoeg?
| | Cijfer | Waarom |
|---|---|---|
| Helpt het een beginner? | 8 | pakt de bewezen struikelplek aan: het verkeerde deel actief bij de tweede knie |
| Ziet het er goed uit? | geen cijfer | niet gezien, zie M3 |
| Veilig om uit te geven? | 8 voor de patch | pas na M1 tot en met M3; de eindkeuring blijft bij Thijs |

---

# Vervolgkeuring, di 22 dec 2026 08:38 NL, zelfde keurder

Wat ik keurde: `free-0115-controle/aanvulling.patch`, `42.png` en `53.png` (commit 5cf7affffb), als vervolg op `free-0115.patch`.

**Akkoord: ja voor de aanvulling (tekst en code). Uitgeven: nog niet. De zip met deze aanvulling bestaat nog niet, en Place joint, Export en de nieuwe H-tip staan op geen enkel beeld.**

Hoe: beide beelden zelf bekeken, ook vergroot. Beide patches na elkaar toegepast op de uitgepakte 0.1.14-zip: passen schoon. De nieuwe functie gedraaid in gewone Python met nagemaakte objecten. Geen Blender gedraaid.

## 1. De beelden
De beelden zijn uitsneden van de bovenste 350 pixels van het paneel, vijf toestanden naast elkaar. Ze tonen het vorige pakket, zonder de aanvulling (dat schrijft Codex ook).

| # | Bevinding | Feit of vermoeden | Zekerheid | Moet of kan |
|---|---|---|---|---|
| 1 | Leesbaar in 4.2 en 5.3. In het zichtbare deel valt geen regel van de nieuwe hulp of tips weg. | feit | hoog | - |
| 2 | Elke tip klopt bij zijn toestand: voorbeeld geladen, na de eerste snede met Exploded view aan, en daarna uit. | feit | hoog | - |
| 3 | **Place joint, Exploded view en Export staan op geen enkel beeld.** Of een beginner ze vindt, is dus niet aangetoond. | feit | hoog | moet, bij de eindzip |
| 4 | De open hulp past niet op het proefscherm van 950 hoog. Met de aanvulling is hij naar schatting 61 regels in 4.2 (ongeveer 1.340 pixels) en 53 in 5.3 (ongeveer 1.170). Je scrollt dus heen en weer tussen stap en knop. De tekst zegt dat nu wel. | berekend uit de beelden | midden | kan |
| 5 | De tekst gebruikt maar ongeveer twee derde van de breedte. Met 7 in plaats van 8 pixels per teken wordt de hulp korter. Dan wel opnieuw kijken of er niets wegvalt. | feit; winst vermoeden | midden | kan |
| 6 | In 4.2 valt "is the unit right?" weg in de rode melding bij de kubus. Dat zat er al, niet door deze patch. Die rode knop Convert to mm trekt wel de aandacht van een beginner. | feit | hoog | kan, later |

## 2. De aanvulling
| # | Bevinding | Feit of vermoeden | Zekerheid | Moet of kan |
|---|---|---|---|---|
| 1 | De H-tip blijft nu staan als je de kubus kiest en als je hem verbergt. Hij verdwijnt zodra het voorbeeld weer actief is. | feit, nagemaakt; Codex testte het in 4.2 en 5.3 | hoog | - |
| 2 | Geen fout zonder actief object, in een lege scène, met verborgen voorbeeld, na een snede of na "Too thin". | feit, nagemaakt | hoog | - |
| 3 | De functie leest alleen. Sneden, passing, export en gewrichten blijven gelijk. | feit | hoog | - |
| 4 | Kost bij 10.000 objecten 1,6 ms zonder voorbeeld en ongeveer 4,7 ms met, in Python zonder Blender. | feit; in Blender vermoeden | midden | - |
| 5 | Laat iemand het voorbeeld ongesneden staan en werkt hij aan een eigen model, dan blijft "Sample blocked? ... press H" in beeld. Volgt hij die raad op, dan kan hij zijn eigen model verbergen. Alt + H haalt het terug. | feit uit de code | hoog | kan, aangeraden: alleen tonen bij een verborgen actief object of een object rond het voorbeeld |
| 6 | Regels 6.1 tot en met 6.3: geen link, winkel, prijs, Pro of updatereclame. Past nog steeds. | feit | hoog | - |
| 7 | De changelogtekst klopt met de code, 232 tekens (grens 1.024). De uitgavestap vindt de kop. | feit | hoog | - |

## 3. Stand van de eerdere punten
| Punt | Opgelost? |
|---|---|
| M1 niet bouwen uit main | Ja als afspraak: alleen op de losse 0.1.14-kopie. Pas bewezen met de vergelijking hieronder. |
| M2 CHANGELOG-kop | Ja. Bij uitgave "(unreleased)" vervangen door de datum. |
| M3 paneel zien | Deels. Bovenkant en drie tips gezien. Place joint, Export en de H-tip nog niet. |
| Hulp sluit bij nieuw bestand | Ja. Codex zag in beide versies dat de zijbalk dan verdwijnt; de hulp zegt het nu vooraf. |
| Lange hulp, scrollen | Grotendeels. Stap 5, 8 en 9 noemen scrollen. De hulp zelf werd iets langer. |

## 4. Eisen aan de definitieve zip
1. **Basis:** `uitgave/click_joints-0.1.14.zip`, SHA256 `00280f6862d0847597abbfc20efaa12147f676ff31bea774411d66e1716f6f6c`. Niet `maak_zip.sh` op main.
2. **Zelfde 21 bestanden**, op de hoofdmap van de zip. Niets erbij: geen `betaald/`, `kern/`, `direct.py`, `__pycache__` of CHANGELOG.
3. **Precies twee bestanden mogen verschillen.** De andere 19 zijn bytegelijk, `gesloten.py` voorop (15.586 bytes).
   - `blender_manifest.toml`: alleen de versieregel, 0.1.14 wordt 0.1.15. 436 bytes, SHA256 `bb0c9334b0151e41b038b74dd12fab0de31943a41d52e91f14207fc723fe360d`.
   - `paneel.py`: 0.1.14 plus beide patches, verder niets. 13.195 bytes, SHA256 `96ac1c6f02bc6fb1a1b9662e7bda138a642d4f22a5be3acfbf39883c71f4b752`.
4. **Regeleinden LF.** Op Windows maakt `git apply` er CRLF van; dan kloppen de hashes niet. Verwerkt Codex nog een kan-punt, dan verandert de hash van `paneel.py` en is een korte nakeuring van dat verschil nodig.
5. **Nieuwe hash vastleggen.** De zip `23babf62...` mist de aanvulling en vervalt.
6. **Beelden van die zip in 4.2 en 5.3, volle paneelhoogte:** kubus gekozen, kubus verborgen, hulp open en gescrold tot Place joint, en Export zichtbaar na de tweede knie.
7. **De bestaande proef één keer op die zip:** twee knieën, drie STL's, geen foutregels in de console.
8. **Bij uitgave:** datum in de changelogkop, en TAG, ZIP en SHA in `click-joints-uitgave.yml` naar 0.1.15 (staan nu op 0.1.14).

Pro: de patches niet in de gedeelde bron zetten zolang hulp en tips in Pro niet verborgen of aangepast zijn. De eindkeuring blijft bij Thijs.

---

# Nakeuring eindpakket, di 22 dec 2026 09:00 NL, zelfde keurder

Wat ik keurde: `free-0115-controle/h-tip.patch`, de vier eindbeelden, en de nagebouwde bestanden op de HP.

**Akkoord: ja. Alle moet-punten aan het pakket zijn opgelost. Wat overblijft hoort bij de uitgave zelf.**

Hoe: het pakket zelf nog een keer opgebouwd uit de 0.1.14-zip plus de drie patches. Zelfde uitkomst als de HP-map: 21 bestanden, alleen `paneel.py` (13.769 bytes, `c9b1f2ca...`) en het manifest (436 bytes, `bb0c9334...`) verschillen, regeleinden LF. De vier beelden zelf bekeken. De tipcode gedraaid in gewone Python met nagemaakte objecten. Geen Blender gedraaid; twee knieën, drie STL's en geen add-onfout komen uit de proef van Codex. **De zip `fe18b52b...` zelf staat niet op de HP**, dus die hash heb ik niet nagerekend.

## 1. De H-tip
| # | Bevinding | Feit of vermoeden | Zekerheid | Moet of kan |
|---|---|---|---|---|
| 1 | Een eigen model naast het voorbeeld, of een kleiner of even groot model op dezelfde plek, krijgt de tip niet meer. | feit, nagemaakt | hoog | - |
| 2 | Een eigen model dat het voorbeeld helemaal omsluit (bijvoorbeeld 1,7 m hoog op dezelfde plek) krijgt hem nog wel. Dan kan het voorbeeld echt verstopt zijn, en de tekst is nu een vraag: "Press H only if it is." Goed zo. | feit, nagemaakt | hoog | - |
| 3 | Geen fout zonder actief object, met lamp of leeg object, lege scène, verborgen voorbeeld, gesneden deel, na "Too thin", mesh zonder punten, schaal 0 of gedraaide kubus. | feit, nagemaakt | hoog | - |
| 4 | Op het tweede paneel van beide eindbeelden staat "Mesh: select a mesh" en geen tip. Zo te zien is dat de stand na H: Blender heeft dan geen actief object en de code stopt daar. "Select the sample to continue" verschijnt dus juist na H niet. Het paneel zegt wel dat je een mesh moet kiezen, en de tip ervoor noemde de volgende stap al. | geen tip feit; dat dit de stand na H is vermoeden | midden tot hoog | kan, bij een volgende versie |
| 5 | Snelheid bij 10.000 objecten: 1,7 ms zonder en 4,9 ms met één voorbeeld. Met twintig ongesneden voorbeelden 78 ms, maar dat doet niemand. | feit, buiten Blender | midden | - |
| 6 | Regels 6.1 tot en met 6.3: geen link, winkel, prijs, Pro of updatereclame in de nieuwe tekst. | feit | hoog | - |

## 2. De eindbeelden
| # | Bevinding | Feit of vermoeden | Zekerheid | Moet of kan |
|---|---|---|---|---|
| 1 | Hulp dicht: Place joint staat in alle standen zonder scrollen in beeld. Export STL staat in beeld zolang er geen gewricht is, en na de tweede knie na scrollen. Stap 9 zegt dat. | feit | hoog | - |
| 2 | Hulp open: Place joint staat ruim een scherm lager. De tekst zegt op de juiste plek dat je moet scrollen. Omslachtig, wel te vinden. | feit | hoog | kan |
| 3 | De hele hulptekst en alle tips zijn leesbaar in 4.2 en 5.3. Niets nieuws valt weg. Alleen de oude rode regel "is the unit right?" is in 4.2 afgekapt. | feit | hoog | kan, later |
| 4 | Elke zichtbare tip klopt bij zijn stand: kubus gekozen, eerste snede met Exploded view aan, daarna uit. | feit | hoog | - |
| 5 | De rode knop "Convert to mm" bij de startkubus trekt nog steeds de aandacht. Bestond al. | feit | hoog | kan, later |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er goed uit? | 8 | rustig, past bij Blender zelf; de open hulp is lang |
| Helpt het een beginner? | 8 | van lege Blender tot drie STL's, met de struikelplek bij de tweede knie erin |

Niet vergeleken met de hulp van een concurrent.

## 3. Moet-punten
| Punt | Stand |
|---|---|
| M1 niet uit main bouwen | opgelost: 19 bestanden bytegelijk aan 0.1.14, ook `gesloten.py` |
| M2 changelog | tekst klaar in `aanvulling.patch`, staat terecht nog niet op main |
| M3 paneel zien | opgelost |

## 4. Over voor de uitgave na 26 december
1. **Eindkeuring door Thijs.** Zonder dat ja geen uitgave.
2. **De zip.** Komt `fe18b52b...` naar de HP: hash narekenen en de 21 bestanden vergelijken. Wordt de zip op de HP gemaakt: zelfde 21 bestanden op de hoofdmap, LF, en dan geldt de hash van die nieuwe zip.
3. **Changelog en workflow in één commit.** `CHANGELOG.md` met de datum in plaats van "(unreleased)", en TAG, ZIP en SHA in `click-joints-uitgave.yml` naar 0.1.15. Het changelog niet eerder pushen: dat start de workflow nog voor 0.1.14.
4. **Daarna pas** de proefdraai zonder upload (Blender valideert de zip dan), en als die groen is de tag.
5. **Pro:** de patches niet in de gedeelde bron zetten zolang hulp en tips in Pro niet verborgen of aangepast zijn. Main en de gratis uitgave lopen dan uiteen; leg vast welke bron bij 0.1.15 hoort.
6. **Beschrijving op extensions.blender.org:** de Pro-alinea (A3 in `free-hulp-2212.md`) botst met regel 6.2. Kijk of die weg is voordat een moderator de nieuwe versie bekijkt. Vandaag niet nagekeken.
