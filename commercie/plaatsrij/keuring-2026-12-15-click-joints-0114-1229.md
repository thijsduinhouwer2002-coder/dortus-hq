# Keuring plakkaart Click Joints Pro 1.2.29 en gratis 0.1.14 (kraag-naad), 15 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-15-click-joints-0114-1229.md` en de sectie `## 0.1.14` van `producten/blender-gewrichten/CHANGELOG.md` (niet gecommit, werkmap agent-adc7dc57).
Gelezen: eigenschappen.py (kraag), paneel.py, maat.py (KRAAG_*, zet_kraag, beste_maat), gewricht.py (kraag_profielen), keuring/2026-12-14-kraag-naad.md (keuring en nakeuringen), plak-1.2.28.md, skill update-tekst, de runpagina van meetrun 49546427251 (curl, annotaties "kogelmaat"), de vier zips (pro-zip-vast.sh inhoud, sha256, manifest in de zip), click-joints-uitgave.yml (notes-stap nagedaan met awk).
Akkoord: **nee** (twee kleine moet-punten in de tekst, plus de e2e-uitslag; daarna alleen die punten nakeuren)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Zips kloppen: inhoud-hash Pro 0a78ccd1 (66), Blendkit 0333e2d6 (66), gratis 786fd72a (21), direct ff6ca3c7 (22), precies als op de kaart. sha256 van de gratis zip begint met 00280f68, gelijk aan de repo-zip en aan SHA in click-joints-uitgave.yml. Manifest in de zips: Pro `click_joints` / "Click Joints Pro" / 1.2.29, Blendkit `click_joints_pro` / 1.2.29, gratis en direct `click_joints` / "Click Joints" / 0.1.14. Geen `betaald`-bestanden in de gratis en direct zip. | feit (zelf nagelezen) | hoog | |
| A2 | Meetcijfers op de kaart kloppen met de runpagina 49546427251: D-na rechts kogel 11, nek 8,8, vrije steel 3,22, wand 1,814, rand A 1,506, kegels 20,75/2,75; links 10,5, 8,38, 3,19, 1,793, 1,637; G-na beide nek 6,7, vrije steel 3,09, wand 2,0, rand A 1,78 en 1,9; D-na nek kraag -1, nek 5,66, vrije steel 14,22. D-voor 12,14 en 10,67, G-voor 8,45 en 10,12. | feit | hoog | |
| A3 | **"where it was 8.5 to 12.1 mm" (Gumroad regel 2) vergelijkt met de verkeerde versie.** De "voor" in deze meetrun is de vorm van voor 14 dec (opening_x_kogel 0,85 in de annotaties), dus 1.2.27, niet 1.2.28. Een koper leest "was" als: in de versie die ik nu heb (1.2.28). In 1.2.28 was de vrije steel aan de schouders 8,59 tot 12,11 mm (nakeuring kraag-naad, meetrun 49413329240, waar de nek van D al 5,66 was, de 1.2.28-waarde). Ook zichtbaar in deze run: nek D voor 14,07, na (= 1.2.28) 14,22. Het verschil is klein, maar het cijfer hoort bij een andere versie dan de zin suggereert. | feit | hoog | |
| A4 | **Minder buighoek wordt niet genoemd.** Met de kraag kiest `beste_maat` de dikste steel met Good fit over alle standen (30, 25, 20). In de meetrun haalde D rechts stand 30 al met Good fit (poging `30/0.98:g1.81/n7.41`) maar werd stand 20 gekozen (`k20 ... n8.80`); G idem (`30/0.98:g2.00` naar `k20`). Een schouder kan dus van ±30 naar ±20 graden gaan ten opzichte van 1.2.28/0.1.13. De tekst zegt alleen "so the joint can still bend". Bij 0.1.13 stond eerlijk "sometimes with a little less bend (the panel shows the range)". | feit (code en pogingen), vermoeden (stand in 1.2.28 was 30) | hoog (code), midden (vergelijking met 1.2.28) | meetrun met de 1.2.28-zip op D en G: stand per schouder |
| A5 | Nek van D eerlijk: Gumroad regel 3 en de free-regel 2 zeggen dat smalle delen de bolnaad van voor houden en gelijk uitkomen. Klopt met de run (kraag -1, 5,66 / 14,22) en met de nakeuring ("precies als op main"). Nergens "stronger" of "strong" in de winkeltekst. | feit | hoog | |
| A6 | "Collar gap (short neck)", standaard aan, onder Clearance: eigenschappen.kraag default True; paneel.py toont het direct onder Opening in blok 2 (onder de schuif Clearance, alleen bij Ball). "Under Clearance" is dus juist, zoals bij Opening in 0.1.13. Uitzetten geeft de bolnaad: zet_kraag doet niets zonder kraag_aan, en het kraagblok in beste_maat draait dan niet. | feit | hoog | |
| A7 | "comes out as in 0.1.13" voor smalle delen: zonder kraag_r loopt beste_maat dezelfde weg als 0.1.13 (NEK_EERST alleen Pro/rig). | feit (code) | midden | e2e-toets kraag uit tegen 0.1.13 (bestaat: "kraag uit tegen kraag aan", toetsen_kraag) |
| A8 | Free-regel 2 noemt als voorbeeld "a thin neck". Bij D valt de nek terug omdat de rand van deel A onder Good fit blijft, niet omdat de nek dun is (naad 17,6 mm). Voor een gebruiker is "not enough room around the joint" juister. Klein. | feit | midden | |
| A9 | Tekenlimiet: notes 0.1.14 zoals de workflow ze knipt (awk plus strip) = 565 tekens, ruim onder 1024. | feit | hoog | |
| A10 | Free-tekst noemt geen Pro en geen Figure from rig (regel 6.1/6.3 extensions.blender.org). De direct-zip met Pro-knoppen staat alleen voor eigen winkels genoemd. | feit | hoog | |
| A11 | Versies en bestandsnamen per winkel kloppen (1.2.28 naar 1.2.29, 0.1.13 naar 0.1.14, blendkit-naam, tag click-joints-v0.1.14 gelijk aan TAG in de yml). | feit | hoog | |
| A12 | UITSLAG_E2E nog open. De nieuwe opmerking in click-joints-uitgave.yml zegt al "e2e groen op main aaeff872"; dat is pas waar als run 49546427132 groen eindigt. | feit | hoog | runpagina 49546427132 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen belofte over klikken, passen, printen of breken. "Wij printen niet" staat in het waarom; "Niet beweren"-lijst is volledig (ook nek van D, "strong", kits). | feit | hoog | harde regel 5 |
| B2 | Cijfers met bron (GEZIEN, runnummers). Behalve A3: het "was"-cijfer heeft wel een bron, maar van een andere versie. | feit | hoog | regel 5, cijfers exact |
| B3 | Geen AI, geen persoonsgegevens, geen gedachtestreepjes in de klanttekst. | feit | hoog | regels 2, 5, 8 |
| B4 | **Product zelf (geen deel van deze tekst):** de tooltip van het vinkje in de zip zegt "on a short, strong neck". Dat is precies wat de kaart onder "Niet beweren" zet. Het staat in de gratis en Pro-zip die naar de winkels gaat. Niet blokkerend voor deze kaart (wijzigen verandert de hashes en vraagt een nieuwe e2e), wel voor de volgende versie. | feit | hoog | regel 5 (beloof niet meer dan getest) |
| B5 | Stijl volgens update-tekst: hooguit 5 regels, vanuit de gebruiker, geen uitroeptekens. | feit | hoog | skill update-tekst |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Gumroad begint goed met de droom ("Your figures can now look like a real ball-jointed doll"). De gratis regel begint met techniek ("Ball joints with a collar gap"). | free-regel 1 ook met de droom beginnen: "Your figures can look like a real ball-jointed doll: ..." | klein |
| C2 | Regel 1 is lang (één zin van 40+ woorden). Een BJD-koper wil het beeld, niet de meetkunde. | knippen na "short neck": "...a short neck and a small V-shaped gap between the parts, like on a real BJD." | klein |
| C3 | Een beeld zegt hier meer dan tekst: een doorsnede of render van een schouder met de V-spleet (render nek-D-voor-doorsnede bestaat al in de schermen-tak). | als Daan of Lotte het goedkeuren, later een plaatje bij de update-post | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Even zakelijk en concreet als de update-logs van gevestigde add-ons op Superhive (één regel per wijziging, cijfers erbij); vergeleken met onze eigen 1.2.28-kaart, die als goed gold. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | "Look like a real ball-jointed doll" is wat een BJD- of VRoid-maker zoekt; het eerlijke "neck keeps the round seam" wekt vertrouwen. |
| Zou Thijs er trots op zijn? | 8 | Droom eerst op Gumroad, eerlijk over de nek; met de twee moet-punten erin ook eerlijk over de buighoek. |

## Moet (blokkeert akkoord)
1. **A3:** Gumroad regel 2: vergelijk met 1.2.28, niet met de vorm van voor 14 dec. Bijvoorbeeld "...is now about 3 mm (3.09 to 3.22 mm), where it was 8.6 to 12.1 mm in 1.2.28" (bron nakeuring kraag-naad, meetrun 49413329240), of laat "where it was ..." weg. Pas ook de bronregel en de Tests-regel op de kaart aan.
2. **A4:** noem eerlijk dat de buighoek soms kleiner wordt, zoals bij 0.1.13: in CHANGELOG 0.1.14 regel 1, Gumroad regel 1 en de Superhive-regel iets als "sometimes with a little less bend (the panel shows the range)". Blijft ruim onder 1024 tekens.
3. **A12:** UITSLAG_E2E invullen met de echte uitslag van run 49546427132 op alle drie de Blenders; is die niet groen, dan geen tag en niet plakken, en de opmerking "e2e groen op main aaeff872" in click-joints-uitgave.yml weghalen of verbeteren.

## Kan (mag later)
- A8: "for example a thin neck" wordt "where there is not enough room around the joint, for example the neck of some figures".
- C1, C2: free-regel 1 met de droom laten beginnen en korter.
- B4: tooltip van `kraag` zonder "strong" in de volgende versie ("on a short, thick neck" of alleen "short neck").

# Nakeuring moet 1 tot 3, 15 dec 2026, dezelfde aparte keurder
Wat ik keurde: dezelfde kaart en CHANGELOG 0.1.14 na verwerking (niet gecommit), het log blender-gewrichten-e2e-49546427132.txt (raw, actions-logs-tak, curl) en de runpagina 49546427132 (curl).
Akkoord: **ja**

| # | Moet-punt | Uitslag | Zekerheid |
|---|---|---|---|
| 1 | Gumroad regel 2 | Opgelost: alleen "now about 3 mm (3.09 to 3.22 mm)", geen vergelijking meer met een versie. Bronregel aangepast. De Tests-regel noemt "voor = vorm van voor 14 dec" eerlijk; dat is intern. | hoog |
| 2 | Minder buighoek | Opgelost in CHANGELOG 0.1.14 regel 1, Gumroad regel 1 en de Superhive-regel, met bronregel (beste_maat, pogingen stand 30 tegen 20). Notes zoals de workflow ze knipt: ruim onder 1024 tekens (sectie 666 bytes met witregels). Kan-punt "not enough room around the joint ... neck of some figures" ook verwerkt. | hoog |
| 3 | UITSLAG_E2E | Opgelost. Het log zegt als enige mislukte stap "beeldbericht" (berichten/bram.md 60319 tekens, grens 60000, exit 1); de runpagina toont "3 jobs completed" groen. De e2e-jobs zelf zijn dus groen; de rode run komt van administratie, niet van een toets. De opmerking "e2e groen op main aaeff872" in click-joints-uitgave.yml klopt daarmee. | hoog (log), midden (per Blender-job heb ik alleen het groene blok gezien, niet elke stap) |

Kan: regel 1 zegt nu "so the joint can still bend, sometimes with a little less bend" (twee keer "bend" achter elkaar); mooier is "...between the two parts so the joint can still bend (sometimes a little less than before; the panel shows the range)". De tooltip "strong neck" (B4) blijft een punt voor de volgende versie. bram.md inkorten doet de hoofdchat.
