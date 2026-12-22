# Keuring docs-redacteur-v5 (Engelse handleiding), di 22 dec 2026, aparte keurder
Wat ik keurde: `docs-redacteur-v5.patch` op `click-joints/docs/index.html`, basis site a5294ef.
Akkoord: ja na nakeuring (eerste ronde: nee, zie onderaan)

Drie van de vier valkuilen zijn weg. Valkuil 4 (pasproef belandt tussen de figuur) is nog open: twee moet-punten, beide in de tekst op te lossen. De rest klopt met de proef en de code.

Niet gedaan: Blender gedraaid of een muisproef gedaan. Oordeel uit code, de zips, het log van Codex, het Blender-menu op schijf (5.3.0) en schermbeelden van de pagina.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Valkuil 1 weg.** 560 x 32 x 300 mm in een scène in meters: langste kant 560 mm, dus de waarschuwing verschijnt (grens 500). `beste_keuze` geeft 0,56 mm, 5,6 mm, 56 mm of 560 mm; 56 mm wint, eenheid 0,1. Hoogte wordt 30 mm, tien keer kleiner. "Height already right? Skip" voorkomt dit, en "can then make it ten times smaller" klopt. | Feit | hoog | `schaal.py` KEUZES, gelijk in beide zips |
| A2 | Figuur van 300 eenheden hoog in een scène in meters: 300 m, de knop maakt er 300 mm van, met en zonder rig, zolang geen kant boven 500 eenheden komt. Het voorbeeld "300 m instead of 300 mm" klopt dus. Grens: 560 eenheden breed en 300 hoog geeft geen passende eenheid; de knop weigert met "Scale the mesh yourself". De stap met S erboven vangt dat op. | Feit | hoog | zelfde code |
| A3 | **Valkuil 2 weg.** Zonder rig: mesh kiezen, S, Dimensions Z, daarna Shift + rechtsklik en een knop in Figure joints. De knop Figure from rig is dan inderdaad niet te zien, en het paneel Figure joints wel. Alles staat in de alinea "Pro"; gratis heeft een eigen regel. | Feit | hoog | `figuur.py` teken_boven en CLICK_JOINTS_PT_figuur |
| A4 | **Valkuil 3 weg.** De alinea staat vóór het plaatsen. Getallen kloppen: 96, 98 en 100% bij 0,20 mm; Opening standaard 0,98; de knop alleen bij type Ball; Opening zit ook in gratis. | Feit | hoog | `testkaart.py`, `eigenschappen.py`, `paneel.py` |
| A5 | **Valkuil 4 niet weg, deel 1.** Elke klik op een Fit test-knop maakt een nieuwe collectie. De snelstart zegt "make a fit test first to pick both" (Clearance en Opening): dat zijn minstens twee klikken, dus "Fit test" en "Fit test.001". De tekst laat er één verbergen. De tweede set gaat dan mee in de export van de figuur, precies de fout uit de proef. | Feit | hoog | `testkaart.py` `collections.new("Fit test")` zonder zoeken naar een bestaande; `e2e/scherm_testkaart.py` r158 noemt "Fit test.001" |
| A6 | **Valkuil 4 niet weg, deel 2.** In stap 4 staat eerst "click Export" en pas in de volgende alinea "Hide the Fit test collection first". Wie van boven naar beneden werkt, heeft dan al geëxporteerd. | Feit (volgorde op de pagina) | hoog | schermbeeld d-1280-3 en d-390-3 |
| A7 | Ctrl + Z: Convert to mm heeft UNDO, klopt. File > Save Copy bestaat (menutekst "Save Copy...") en laat het open bestand het werkbestand, dus de kopie blijft ongesneden. | Feit, uit code | hoog | `schaal.py` bl_options; Blender 5.3.0 `space_topbar.py` r181 |
| A8 | Het oog naast de collectie verbergt de delen en Export slaat ze dan over. "Export writes every visible joint part, even if you did not select it" klopt. Een lege map is nodig, want de proef ging eerder naar dezelfde map. | Feit, uit code en de proef van Codex | hoog | `exporteer.py` `delen`, `visible_get()` |
| A9 | Elders op de pagina: geen zin meer die zegt altijd te converteren. Wel stuurt "Too thin here: check the size line in step 1 first" iemand die ten onrechte converteerde de verkeerde kant op: die regel is bij 56 mm niet te zien (alleen onder 5 of boven 500 mm). Stond er al. Zie kan 1. | Feit | hoog | `paneel.py` buiten_bereik |
| A10 | Code gelijk: de genoemde bestanden zijn gelijk aan repo en beide zips. Alleen `gesloten.py`, `__init__.py` en de samengevoegde kern verschillen; die raken deze vier punten niet. | Feit | hoog | vergeleken met SHA256 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nergens staat dat wij printten of dat het klikt. "the ball goes in by hand and stays in" is een keuze voor de lezer, geen belofte. | Feit | hoog | harde regel 5, claimlijst C3 |
| B2 | Pro en gratis blijven duidelijk: "In Pro", "Made a fit test in Pro?", PRO-label op de sectie, en de zin dat de schuif ook gratis is. De gratis strip wordt niet aanbevolen. | Feit | hoog | claimlijst B3 |
| B3 | De slotzin "Results vary by model: some joints may be skipped, ..." staat er nog letterlijk. | Feit | hoog | claimlijst A2 |
| B4 | Geen nieuwe gedachtestreepjes. sale-xmas en sale-2212.js onaangeraakt (voor en na elk één keer). | Feit | hoog | opdracht |
| B5 | Patch gelijk aan de worktree, past op origin/main a5294ef, live is gelijk aan die basis. Geen fout genest element, geen dood anker, geen dubbele id. | Feit | hoog | opdracht |
| B6 | Alleen de vier punten en wat ermee botst. De zin over de gratis strip is uit stap 4 weg, maar staat nog bij Clearance en Fit test strip. Goed zo. | Feit | hoog | opdracht |

## Deel C: is het goed genoeg?
Bekeken op 1280 en 390 px, alle veertien beelden: niets loopt over, links en labels leesbaar, geen scriptfout.

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Opmaak ongewijzigd en rustig. Alleen de tekst van Cleave gelezen (https://v4ss3ur.gumroad.com/l/cleave), geen beelden naast elkaar gelegd: hun winkelpagina wijst voor de eerste snede naar een video van onder de vier minuten; wij leggen meer uit in tekst. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Een redacteur die de pasproef netjes doet, krijgt nu nog proefstukken tussen de figuur. Na de twee moet-punten een 8. |
| Zou Thijs er trots op zijn? | 7 | Zelfde reden. Na de twee moet-punten een 8. |

## Moet (blokkeert akkoord)
**Moet 1. Alle Fit test-collecties verbergen, niet één.** Drie plekken.

**Moet 2. De alinea over de pasproef vóór "click Export".**

Stap 4, vervang de alinea "Made a fit test in Pro?" en zet hem als eerste alinea onder de kop "Export STL or 3MF and print", dus vóór "Save your .blend file first":

```html
<p><strong>Made a fit test in Pro?</strong> Before you export your figure, hide every <em>Fit test</em> collection. Each test makes its own: <em>Fit test</em>, <em>Fit test.001</em> and so on. Click the eye next to each name, in the list at the top right. Then pick an empty <a href="#folder">Folder</a>. Export writes every visible joint part, even if you did not select it.</p>
```

`#fittest-buttons`, vervang "They go into their own collection <em>Fit test</em>; your model, cursor and selection are left as they were." door:

```html
Each click makes a new collection: <em>Fit test</em>, <em>Fit test.001</em> and so on. Your model, cursor and selection are left as they were.
```

`#fittest-order`, vervang de tweede alinea door:

```html
<p>Export the test pieces on their own, before you place joints on your figure. Then hide every <em>Fit test</em> collection and pick an empty folder before you export the figure: Export includes all visible joint parts, even if they are not selected.</p>
```

## Kan (mag later)
1. `#convert`, Typical problem. De regel met de maat staat er alleen onder 5 of boven 500 mm. Beter: "Every joint says <em>Too thin here</em>: check <em>Dimensions</em> Z first; a wrong unit is the most common cause."
2. Stap 4, laatste alinea noemt alleen Clearance, terwijl een kogel die er niet in gaat of eruit valt bij Opening hoort. Beter: "Print one joint of your figure before the rest. Stuck or loose? Go back to your saved copy, change <a href="#clearance">Clearance</a> and place the joints again. Ball does not go in, or falls out? Change <a href="#fittest-opening">Opening</a> the same way."
3. Stap 3, "make a fit test first to pick both": noem de knoppen. Beter: "In Pro, print <a href="#fittest">Fit test: ball</a> and <a href="#fittest-opening">Fit test: ball opening</a> first to pick both."
4. `#convert`, "picking the largest one that puts the mesh between 5 and 500 mm" geldt niet voor een mesh zonder rig: past 1 eenheid = 1 mm, dan wint mm. Stond er al. Beter: "picking one that puts the mesh between 5 and 500 mm".
5. `#fittest-order`, eerste alinea herhaalt de snelstart. Mag weg.
6. Vermoeden, laag: bij sommige FBX-bestanden staat de hoogte misschien niet onder Z maar onder Y, omdat Blender de eigen assen van de mesh toont. Stond er al, en de proef van Codex raakt dit niet. Eerst nagaan met een Mixamo-FBX, daarna pas tekst aanpassen.

Nakeuring: alleen moet 1 en moet 2.

## Nakeuring
Akkoord: ja

Gekeurd: de vernieuwde `docs-redacteur-v5.patch`, di 22 dec 2026, alleen de wijzigingen sinds de eerste ronde.

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Moet 1 opgelost: op alle drie de plekken staat nu "every Fit test collection" of "Each click makes a new collection", letterlijk zoals gevraagd. | Feit | hoog |
| N2 | Moet 2 opgelost: de alinea over de pasproef staat als eerste onder de kop van stap 4, vóór "click Export". Wie van boven naar beneden werkt, verbergt eerst en exporteert daarna. | Feit | hoog |
| N3 | Stap 3 noemt Fit test: ball en Fit test: ball opening. Knopnamen en ankers kloppen met `testkaart.py`. De volgorde (kopie, proef en instellen, dan plaatsen) loopt goed. | Feit | hoog |
| N4 | Stap 4, laatste alinea: Opening staat erbij en klopt met de beschrijving van de schuif (lager houdt vaster, hoger gaat makkelijker in). `#convert`, Typical problem verwijst nu naar Dimensions Z. | Feit | hoog |
| N5 | Verder is de patch gelijk aan de eerste ronde. Gelijk aan de worktree, past op origin/main a5294ef. Geen nestfout, dood anker, dubbele id of nieuw gedachtestreepje. Kerstregels onaangeraakt. | Feit | hoog |
| N6 | Stap 3, stap 4 en Fit test strip opnieuw bekeken op 1280 en 390 px: niets loopt over, geen scriptfout. | Feit | hoog |

De eerste alinea van `#fittest-order` laten staan is goed: punt 3 van Codex vraagt die waarschuwing ook daar.

Cijfers na de nakeuring: 8, 8 en 8. Valkuil 4 is nu ook weg.

Kan, blokkeert niet: stap 4 zegt eerst "pick an empty Folder" en daarna "in a folder click_joints next to your .blend". Duidelijker: "in a folder <code>click_joints</code> next to your .blend, or in the Folder you picked".
