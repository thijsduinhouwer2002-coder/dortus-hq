# Keuring Gumroad-koperteksten Click Joints Pro, di 22 dec 2026, 02:23 tot 02:31 NL, aparte keurder
Wat ik keurde: `gumroad-koperteksten-2212.md`, sectie 3 (a) tot (d), bewijs in sectie 1 en 2, som in sectie 4.

**Akkoord: nee** (alleen door tekst (a), één zin). De teksten (b), (c) en (d) mogen los geplaatst worden.

| Tekst | Oordeel | Kort |
|---|---|---|
| (a) beweging, nieuwe FAQ-vraag | **nee** | hoeken kloppen, maar de slotzin over de lijst van Pro klopt niet |
| (b) optie Personal | **ja** | |
| (c) bundelzin | **ja** | |
| (d) kenmerk Blender | **ja** | |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle oude teksten staan letterlijk live: Oud 2 van (a) op Gumroad Pro en itch Pro, (b) in optie Personal, (c) op de bundel, (d) als kenmerk. | Feit | hoog | eigen curl 22 dec 02:23, tekst en paginadata |
| A2 | Prijzen kloppen: Personal 1900 cent, Studio 3000 cent erbij, XMAS30 30% op beide, verloopt 2026-12-27T05:59Z. Bundel 2700 cent zonder code. Click Bind 1499. | Feit | hoog | paginadata Gumroad |
| A3 | De hoeken van figuur D kloppen met beide metingen van de verkochte zip (17 dec, 30 cm, 5.3.0): nek 20, schouders 20, heupen 56 en 60, knieën 135. De 15 van de nek komt uit de kit met nieuwere code. E en F kloppen ook met het bewijs. | Feit | hoog | `bron-controle.json`, `werk/d`, `e`, `f/bouw.json`, `verslag.md` |
| A4 | De uitspraak over de zip klopt. In de zip is `gesloten.py` gelijk aan `bacb2b21eb` en anders dan `d6b13b70a0`; `glad.py` zit er niet in; `rig.py`, `figuur.py`, `maat.py`, `nek_ruim.py` zijn gelijk aan beide. `d6b13b70a0` is een voorouder van `eb48e31528`. Alleen `__init__.py` en `kern/` heb ik niet kunnen vergelijken (anders gebouwd of ander pad). | Feit | hoog | zip per bestand naast git gelegd |
| A5 | **De zin "Pro lists how far each joint bends on your model, so check that list before you print" klopt niet.** Voor de ellebogen van D geeft de lijst van 1.2.30 0 tot 135, terwijl dezelfde FAQ "about 130" zegt. De lijst ziet dus niet waar een arm of been tegen de rest van het lichaam komt. Bij E is het verschil groter: de lijst zegt knieën 135, de hoekmeting op de openbare kit vindt het eerste contact bij 108 graden (G: 109). | Feit voor D. Voor E en G een aanwijzing: het is een kit, en die meting noemt zichzelf geen bewezen bereik | hoog (D), midden (E, G) | `bouw.json` d en e; `week-1218/A1/bron.md`; `hoekmeting-2026-12-17/LEESMIJ.md` |
| A6 | De uitspraak over de armen klopt: bovenarm van D staat 2,67 graden onder horizontaal. Met 20 graden kantelen wordt dat ongeveer 23, dus hangen kan niet. Terecht dat de A-houding niet als tip genoemd wordt. | Feit (alleen D zelf uitgelezen) | hoog | `AvatarSample_D.vrm`, posities schouder en elleboog |
| A7 | "Standing and walking poses" staat al live op /avatar/. In `d-4-pose.mp4` zag ik een staande houding met zwaaiende hand, hangende onderarm en gebogen knie. Een loophouding zag ik daar niet. | Feit | midden | beelden van een loophouding op D |
| A8 | "30 degrees at most" klopt: de docs noemen 30, 25 en 20 als standen en nooit meer dan de gekozen stand. | Feit | hoog | docs, live |
| A9 | De som in sectie 4 klopt op de cent: 22,72, 15,66, 10,78 en 23,04; verschillen 8,10, 7,06, 1,29, 9,39, 4,88 en 7,38. Ook $34.30, $13.30, $21 en $9 kloppen. In één mandje houden we bij los kopen ongeveer $23.34 over (één keer kaartkosten), dat verandert het advies niet. De kaartkosten staan zo in de genoemde bron. | Feit | hoog | nagerekend, checkoutpage.com |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen gedachtestreepjes, geen persoonsgegevens, geen indruk dat wij printten ("measured in Blender" staat erbij). `check.py`: OK. Geen patroon uit `claimzinnen.json` gevonden bij het lezen. | Feit | hoog | 2, 5, 8 |
| B2 | De lijstzin (A5) belooft meer dan getest is. "Each joint" leest ook als elk gewricht, terwijl een niet herkend bot nooit in de lijst komt. | Feit | hoog | 5, claimlijst A2 |
| B3 | "15 to 20" voor de nek mengt twee versies. Het staat er als uitslag van ons voorbeeld en is voorzichtig, dus geen fout. Claimlijst A4 laat 20 alleen toe bij 1.2.30, D, 30 cm, 5.3.0. | Feit | midden | claimlijst A4 |
| B4 | Verder geen tegenspraak met wat blijft staan. "About 130", "end stop of 90, 115 or 135", "at the hips where a ball fits" en "upgrade for $30" passen erbij. "Swing an arm" bovenaan is ruimer dan 20 graden, zie de tweede vraag. | Feit | hoog | hele pagina gelezen met de nieuwe teksten op hun plek |

## Deel C: als koper
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | (a) is 137 woorden in één blok met zeven getallen. | Eerst wat kan, dan de grens, in twee korte alinea's. | klein |
| C2 | (a) zegt wat de armen niet doen, maar niet wat wel kan. In onze eigen opname wijst een onderarm omlaag en zwaait de andere hand. | Dat noemen, het is in Blender te zien. | klein |
| C3 | "Often less" is zacht: bij figuur F (25 cm) was de nek 4 graden. | Zeggen dat het op een kleiner figuur veel minder kan zijn. | klein |

| Vraag | (a) | (b) | (c) | (d) | Waarom, en waarmee vergeleken |
|---|---|---|---|---|---|
| Op het niveau van de beste in de winkel? | 7 | 8 | 8 | 8 | Naast Cleave (https://v4ss3ur.gumroad.com/l/cleave, curl 200): daar lees ik bij de kogel geen graden. Cleave geeft ook geen geld terug ("All sales are final, no refunds"), wij 14 dagen. Wij zijn eerlijker, Cleave leest korter en laat meer zien. |
| Zou ik het zelf kopen op basis hiervan? | 7 | 8 | 8 | 8 | (a): de lijst die ik moet vertrouwen spreekt het getal erboven tegen. (b) wijst mij op tijd op de betere koop. |
| Zou Thijs er trots op zijn? | 7 | 8 | 8 | 8 | (a) is na de moet-wijziging goed genoeg. |

## De twee vragen over (a)
1. **Jaagt (a) een serieuze koper weg?** Nee, hij wekt eerder vertrouwen. Dit is mijn oordeel, niet gemeten. Wie armen langs het lichaam wil, haakt af, maar die had anders zijn geld teruggevraagd. De anderen zien echte getallen en wat wel kan. Voorwaarde is dat het getal in Blender hetzelfde zegt; daarom is A5 een moet.
2. **Is alleen de FAQ genoeg?** Nee. De FAQ staat onderaan, terwijl bovenaan "Swing an arm" staat en de lijst "Not yet" alleen vingers, staarten en vleugels noemt. Wie daar stopt met lezen, mist de grens. Mijn advies is één korte regel in "Not yet": bij een figuur in T-houding hangen de bovenarmen niet langs het lichaam, met verwijzing naar de FAQ. De getallen blijven in de FAQ.

## Moet (blokkeert alleen (a))
1. Zin: `Pro lists how far each joint bends on your model, so check that list before you print.` Fout omdat de lijst bij de ellebogen 135 zegt waar de tekst zelf 130 noemt, en niet laat zien waar een arm of been het lichaam raakt. Zeg dat de lijst de stand per geplaatst gewricht geeft en dat het echte bereik kleiner kan zijn, en stuur de koper naar Bend in Blender. Kijk eerst na of Bend in 1.2.30 ook rood wordt als de onderarm de bovenarm raakt; dat heb ik niet getest. Nakeuring: alleen deze zin.

## Kan
1. Regel in "Not yet" (vraag 2). Het zwaarste kan-punt, want het doel is dat niemand het pas na het printen ontdekt.
2. (a) korter, met wat de armen wel kunnen (C1, C2).
3. "Often less" scherper (C3).
4. Nek: "about 20" zoals op /avatar/, of 15 to 20 laten staan (B3).
5. (b): zet 27 dec 07:00 als taak met eigenaar klaar, anders blijft een verlopen prijs staan.

## Niet gecontroleerd
Superhive (403, niet omzeild), hoe Gumroad de nieuwe teksten toont na plaatsen, en E en G in T-houding.

# Nakeuring tekst (a), di 22 dec 2026, 02:31 NL, dezelfde keurder
Wat ik keurde: Nieuw 1 en Nieuw 3 in sectie 3 (a). Oud 2 en Nieuw 2 waren al in orde.

**Akkoord: ja.** Daarmee zijn (a), (b), (c) en (d) alle vier akkoord.

| # | Bevinding | Feit of vermoeden | Zekerheid | Bron |
|---|---|---|---|---|
| N1 | Het moet-punt is opgelost. "Pro lists a range for each joint it placed" belooft geen gemeten eindbereik en niet elk gewricht meer. "A limb or clothing can get in the way sooner" is precies wat bij de ellebogen van D gebeurt. | Feit | hoog | `bouw.json` d, `week-1218/A1/bron.md` |
| N2 | Het bewijs over Bend klopt, zelf gelezen in de verkochte zip: `pose` in `scharnier_beweeg.py` stopt zonder kleuren zolang de stand niet voorbij `cj_bereik_graden` is. De proef meet ook alleen binnen een bol rond het gewricht. Een elleboog op 132 graden wordt dus niet rood. "Look at every joint" belooft terecht geen rood. | Feit (code, niet in Blender bekeken) | hoog | `click_joints_pro-1.2.30.zip` |
| N3 | De getallen kloppen: knieën 135, ellebogen ongeveer 130, heupen 56 en 60 ("about 55" is voorzichtig), schouders 20, nek 15 (kit) tot 20 (verkocht). "Sometimes only a few" klopt met de nek van F: 4 graden. | Feit | hoog | `bouw.json` d, e, f, `verslag.md` |
| N4 | Nieuw 3 klopt ook algemeen: een kogel kantelt hooguit 30 graden, dus vanuit een T-houding hangt de bovenarm bij geen enkel model langs het lichaam. | Feit, uit de standen afgeleid | hoog | docs, 30, 25 en 20 graden |
| N5 | Geen tegenspraak met de live pagina, opnieuw opgehaald en ongewijzigd. Quick Start stap 5 ("Past the stop, the parts turn red. Check every joint") past erbij. "Swing an arm" blijft ruim, maar Nieuw 3 zet de grens nu hoog op de pagina. | Feit | hoog | curl 22 dec 02:30 |
| N6 | Geen gedachtestreepjes, geen patroon uit `claimzinnen.json`, geen indruk dat wij printten. | Feit | hoog | nagelopen met script |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Cleave noemt bij de kogel geen graden. Wij geven getallen en de grens. |
| Zou ik het zelf kopen op basis hiervan? | 8 | Ik weet voor het betalen wat de armen niet doen en hoe ik mijn eigen model nakijk. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk en in gewone woorden. Het blijft één blok tekst. |

**Superhive:** Nieuw 1 zonder HTML is te gebruiken. Voorwaarden: de vraag als titel en het antwoord als tekst, en eerst in Chrome kijken of er al een zin over graden staat (ik zag de pagina niet, 403). Nieuw 3 niet letterlijk overnemen: "see the FAQ below" klopt daar niet, want de FAQ is een eigen tab.

**Moet:** niets.
**Kan:** itch Pro heeft dezelfde lijst "Not yet" met dezelfde eerste regel; Nieuw 3 past daar ook, de FAQ staat er lager op dezelfde pagina.

# Keuring plek beperking, di 22 dec 2026, 02:36 NL, dezelfde keurder
Wat ik keurde: Nieuw 3, Nieuw 4, de Superhive-variant en de bundelzin in sectie 3 (a), samen met de FAQ (Nieuw 1 en 2, ongewijzigd). De eerdere regel in "Not yet" is vervallen; mijn oordeel en kan-punt daarover in de nakeuring gelden niet meer.

**Akkoord: ja**, geen moet-punten.

| Onderdeel | Oordeel | Waarom |
|---|---|---|
| Nieuw 3, "Bend an arm." (Gumroad, itch) | **ja** | "Swing an arm" is terecht weg: een schouder kantelt ongeveer 20 graden, dat leest niet als zwaaien. Een elleboog buigt tot ongeveer 130, dus de nieuwe zin is waar. |
| Nieuw 4, slot van "Not a split tool" (Gumroad) | **ja** | Elke zin klopt met de metingen van D: knieën, ellebogen, hoofd en benen naar voren. De T-houding heb ik eerder zelf uitgelezen (2,67 graden onder horizontaal). |
| Superhive-variant | **ja, met voorwaarde** | De FAQ is daar een eigen tab, dus "on the FAQ tab" klopt. Alleen plaatsen als de oude zinnen er in Chrome echt staan. Volgens `geplaatst.md` stonden ze er op 15 dec; daarna is de pagina op 21 dec veranderd. |
| Bundel, "with knees and elbows that bend." | **ja** | Waar, en even kort als de oude zin. |

| # | Bevinding | Feit of vermoeden | Zekerheid | Bron |
|---|---|---|---|---|
| P1 | De oude zinnen staan letterlijk live, elk precies één keer: Oud 2, 3 en 4 op Gumroad Pro, Oud 3 op itch, de bundelzin op de bundel. | Feit | hoog | eigen curl, 02:34 |
| P2 | Van boven naar beneden gelezen spreekt niets elkaar tegen. De alinea zegt wat beweegt en wat niet, de FAQ geeft de graden. De T-houding komt twee keer voor, kort en daarna met getallen. Dat is de bedoeling. | Feit | hoog | hele beschrijving met de nieuwe zinnen op hun plek |
| P3 | De pagina blijft verkopen. De droom en de gratis demo staan nog voor de beperking, en de beperking begint met wat wel beweegt. | Oordeel | midden | zelf gelezen |
| P4 | Nergens een A-houding genoemd, geen gedachtestreepjes, geen patroon uit `claimzinnen.json`. | Feit | hoog | script |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Cleave noemt bij de kogel geen graden of grens. Wij zeggen het bij de eerste uitleg. |
| Zou ik het zelf kopen op basis hiervan? | 8 | Ik weet het voor het betalen en hoef er niet naar te zoeken. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, kort en zonder de droom weg te halen. |

**Moet:** niets.
**Kan:**
1. Nieuw 4 noemt bij wat beweegt de schouders niet. Een koper kan denken dat de bovenarmen vastzitten, terwijl ze ongeveer 20 graden kantelen. "The shoulders tilt a little" erbij lost dat op.
2. itch krijgt alleen Nieuw 3 en de FAQ. Het einde van Oud 4 staat daar ook, dus Nieuw 4 past er ook; de FAQ staat lager op dezelfde pagina.
3. De alinea "Not a split tool" wordt 130 woorden. Een nieuwe alinea voor "On our VRoid sample" leest makkelijker.
