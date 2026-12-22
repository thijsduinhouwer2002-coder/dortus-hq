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
