Akkoord: nee

# Keuring Quick Start Click Joints Pro (Engelse delen), 14 dec 2026, aparte keurder (Claude, niet de maker)
Wat ik keurde: commercie/plaatsrij/2026-12-14-quick-start.md (Engelse tekst, Gumroad-HTML, Superhive, itch, HTML voor dortus.com/click-joints/ en docs, plekken, wat weg kan, utm_source, beeldvoorstellen). Japans niet gekeurd (andere keurder).
Getoetst aan: code 1.2.25 (git show 4566f2f6f: paneel.py, eigenschappen.py, exporteer.py, betaald/__init__.py, figuur.py, rig.py, testkaart.py, scharnier_boog.py, dun.py), live pagina's met curl op 14 dec (Gumroad, Superhive, itch, dortus.com/click-joints/, docs, voorbeeld Simple Deform Helper), bron dortus-site/click-joints/, alle voorgestelde beelden bekeken met Read. Geen Blender gestart.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Knopnamen kloppen met 1.2.25: "Fit test: ball" en "Fit test: hinge" (testkaart.teken_knop, in stap 2 onder Clearance), "Clearance (mm)" standaard 0.20, "Check mesh" / "Make watertight" (stap 1 Place), "Figure from rig" bovenaan onder "Rig found" (figuur.teken_boven), "Bend" (kogel: pose_graden; scharnier: cj_scharnier_pose), knop "Export STL" / keuze 3MF (paneel stap 3). | feit | hoog | paneel.py en betaald/__init__.py regel 170 |
| A2 | Proefstrook vóór Figure from rig is terecht: speling_mm heeft geen update-callback, dus de speling geldt bij het snijden. De afwijking van de opdracht is goed uitgelegd. | feit | hoog | eigenschappen.py regel 27 |
| A3 | Export STL in stap 2 schrijft de proefstaafjes: exporteer.delen() neemt elk zichtbaar object met cj_deel, en de testkaart-delen hebben cj_deel. Klopt. | feit | hoog | exporteer.py, testkaart._snijd |
| A4 | "then delete the Fit test collection": in Blender houdt Outliner > Delete op een collectie de objecten (ze gaan naar de bovenliggende collectie); alleen "Delete Hierarchy" haalt ze weg. Een beginner die "Delete" kiest, krijgt in stap 6 tien Fit-bestanden tussen zijn figuurdelen. Exporteer neemt alles wat zichtbaar is met cj_deel. | feit (exporter), vermoeden (Blender-menu, niet in Blender bekeken) | midden tot hoog | In Blender 4.2: rechtsklik op een collectie in de Outliner, Delete, kijk of de objecten blijven |
| A5 | Stap 2 vóór het opslaan: zonder opgeslagen .blend gaat Export naar een tijdelijke map ("Saves to a temporary folder"; de melding noemt het pad). Een beginner vindt die STL's moeilijk terug. Stap 6 zegt pas "Save your .blend". | feit | hoog | exporteer.exportmap / hint |
| A6 | Lengte: het voorbeeld (Simple Deform Helper, met curl gelezen) heeft per stap één korte zin (Install, Open, Add, Control, Animate, Bake; ±10 tot 25 woorden). Onze stappen 2, 3 en 4 zijn 3 tot 4 zinnen (stap 4 ±65 woorden, geheel ±330 woorden). De opdracht vroeg "kort, één regel per stap"; in 10 seconden leest een beginner dit niet. | feit | hoog | woorden tellen naast de SDH-pagina |
| A7 | "Click the body ... then click Figure from rig": de knop staat alleen in beeld als het actieve mesh een rig heeft (teken_boven). Na het aanklikken van het lichaam klopt dat. | feit | hoog | figuur.teken_boven |
| A8 | Hinges bij ellebogen en knieën, kogel bij schouders en nek, heup kogel of scharnier: klopt met de bl_description van Figure from rig. | feit | hoog | rig.py regel 992 |
| A9 | "A skirt gets a little thickness": klopt, standaard KEEP ("Add thickness") sinds 1.2.25. | feit | hoog | dun.py KEUZES, default KEEP |
| A10 | "Select a part and drag Bend: past the stop ... turns red": tooltips zeggen dit (kogel: "Past the measured range, the parts that collide turn red"; scharnier: "Past the end stop, touching faces turn red"). Dat de schuif op elk figuurdeel verschijnt (kogel alleen bij cj_buig_graden en niet rood) heb ik niet in Blender gezien. | feit (tekst), vermoeden (op elk figuurdeel) | midden | Figure from rig op de VRoid-avatar, onderarm kiezen, schuif zoeken |
| A11 | "One click, a few minutes": de docs zeggen hetzelfde, maar het paneel zegt zelf bij meer dan 150.000 vlakken "Each joint can take minutes" (Mixamo-proef: 60 tot 260 s per gewricht, dus bij 9 gewrichten mogelijk een half uur). | feit | hoog | paneel.py GROOT_VLAKKEN |
| A12 | Niets uit v1.3 genoemd; geen "snap", "click together", geen "wij printten". Goed. | feit | hoog | grep op het bestand |
| A13 | Plekken: de ankerregels bestaan echt. Gumroad, itch en Superhive: "Featured in Digital Production ..." direct gevolgd door "15 free updates since 19 Nov 2026". Gumroad en itch hebben "Guide: from VRM to STL" (5 stappen) en "Every setting explained: Click Joints docs."; Superhive niet (dus "Weg: niets" klopt). "The guide below shows every click." (Gumroad, itch) en "The Documentation tab shows every click." (Superhive) bestaan. Site: section id="pro", de kop-div en daarna "Featured in Digital Production" bestaan. Docs: section id="first-figure", ol.guide-steps met 4 stappen, regels 126, 135, 151, 222, gids/index.html 49 en prints/index.html 162 noemen "4 steps". | feit | hoog | curl 14 dec, grep in dortus-site |
| A14 | "Beginner guide springt naar de nieuwe kop / de Quick Start": op Gumroad, itch en Superhive is "Beginner guide" nu een link naar dortus.com/click-joints/docs/#first-figure met eigen utm (gumroad-pro-docs, itch-docs, superhive-docs). Een sprong binnen de winkelbeschrijving kan de editor van Gumroad en Superhive niet maken. Zoals het er staat kan de hoofdchat dit niet uitvoeren, en hij zou een werkende meetlink weghalen. | feit (huidige links), vermoeden (editors kunnen geen anker) | midden | Gumroad-editor openen en een kop een id proberen te geven |
| A15 | Docs: ook de meta description (regel 9) en JSON-LD description (regel 83) zeggen "in 4 steps"; die ontbreken in de lijst "Ook aanpassen". | feit | hoog | grep "4 steps" docs/index.html |
| A16 | Docs-blok laat iets vallen: de link naar Blender Extensions verliest data-umami-event="gratis-extensions" (meting), en "search for joints and press Install" voor de gratis versie verdwijnt. | feit | hoog | vergelijk oude stap 1 met het nieuwe blok |
| A17 | Wat "weg" kan is echt dubbel: het Gumroad/itch-blok "Guide: from VRM to STL" zit volledig in stap 1, 3, 4 en 6 (alleen de tip "read Dimensions Z in the Item tab" en "check the list" vallen weg in de winkels). De docs houden die tip. | feit | hoog | tekst naast elkaar |
| A18 | Site-HTML: alle beeldpaden bestaan (1-rig-panel.jpg 292x260, vroid-front/-exploded/-pose 800x1000, pro-rig.jpg 1600x900; width/height kloppen), ankers #fit-test (site) en #fittest, #clearance, #convert, #check, #from-rig, #presets, #place, #bend-range, #format, #first-figure (docs) bestaan, var(--ink), var(--line), var(--violet-deep), .eyebrow, .small, .btn-primary bestaan in styles.css. Een <style> midden in de body werkt in elke browser maar hoort in styles.css. | feit | hoog | ls en grep in dortus-site |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | check.py: "Controle openbare repo: OK". Geen persoonsgegevens behalve het openbare winkeladres dat al op de pagina's staat. | feit | hoog | regel 2 |
| B2 | Geen gedachtestreepjes in de Engelse tekst; "Print the Fit test strip first: every printer is different" staat er letterlijk in. | feit | hoog | opdracht, regel 8 |
| B3 | Eerlijk: "Pictures are renders in Blender, not prints", vroid-pose.jpg houdt het label "Render", "Results differ per model", 9 van 9 met bron (changelog 1.2.25, GEZIEN). | feit | hoog | regel 5 |
| B4 | Eén eigen utm_source per plek: gumroad-, superhive-, itchio-, booth-, dortus-, docs-quickstart; utm_medium sluit aan bij wat er al staat (winkel, click-joints, conversie). itch heet elders "itch-..." (itch-docs, itch-pro-free); "itchio-quickstart" is anders gespeld, wel uniek. | feit | hoog | Meten |
| B5 | Beeld stap 1 (1-rig-panel.jpg): toont "Figure joints" met de knop Figure from rig erin. Dat is de indeling van vóór 1.2.9; in 1.2.25 staat Figure from rig bovenaan het hoofdpaneel onder "Rig found", en "Figure joints" heeft alleen de zes knoppen en de lijst (figuur.py regel 311). Het is ook geen beeld van installeren. Een koper zoekt de knop dan op de verkeerde plek. | feit | hoog | regel 5 (beloof niet meer dan getest), zelf visueel keuren |
| B6 | Beeld stap 2 (w3-testkaart.png): dit is de scharnier-proefstrook (bogen "Bends 0° to 115°" op elk staafje), terwijl de tekst "Click Fit test: ball" zegt; het paneel rechts is bovendien de oude indeling (dat zag de maker zelf). Bijsnijden lost de mismatch kogel/scharnier niet op. | feit | hoog | regel 5 |
| B7 | Op dezelfde site-sectie zegt de lede (regel 279) "shoulders, hips and neck get a ball joint", de Quick Start "a ball joint or a hinge at each hip". Niet in deze kaart, maar ze staan straks een paar regels onder elkaar. | feit | hoog | regel 5 |
| B8 | "More about the fit test" (site stap 2) gaat naar #fit-test: dat blok gaat over de gratis download-strook ("10 means 0.10", "Click each pair together"). Andere strook dan die van Pro, en "click together" is precies wat we niet willen zeggen. | feit | hoog | regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De stappen lezen als handleiding, niet als Quick Start. Het voorbeeld werkt omdat je de zes werkwoorden in één blik ziet. | Per stap één regel: vet werkwoord plus één zin. Bijv. "4. Figure from rig. Click the body, then Figure from rig. Every joint is placed for you." Details (Bone Dir, Make watertight, scharnier/kogel per lid, rok) naar de docs of een klein grijs regeltje. | klein |
| C2 | Droom: kop en stap 7 ("Your character, on your desk, in your hand.") zijn goed; daartussen is het techniek. | Laat de eerste zin van stap 4 het wonder zijn ("One click: your character becomes a poseable figure"), de rest weg. | klein |
| C3 | Stap 5 "Look and bend" is voor een beginner de minst nodige stap. | Kan blijven (het is het Pro-voordeel), maar dan in één regel. | klein |
| C4 | pro-rig.jpg staat op de site al groot een paar blokken lager; als duimnagel bij stap 5 is het dubbel en het is de testfiguur, niet de VRoid. | Tot het demo-frame er is: 3-past-stop-knee.jpg of leeg. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Naast https://extensions.blender.org/add-ons/simple-deform-helper/ (zes stappen van één zin): ons blok is 3 keer zo lang, en twee van de zeven beelden zijn verkeerd (oud paneel, scharnier-strook bij "ball"). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Eerlijk en compleet, en de volgorde met de proefstrook is slim, maar het oogt als werk in plaats van als "één klik". |
| Zou Thijs er trots op zijn? | 6 | Inhoud klopt bijna overal met de code; de vorm haalt de lat "in 10 seconden" niet. |

## Moet (blokkeert akkoord)
1. **Inkorten tot één regel per stap** (A6, C1), in alle Engelse versies (winkels, site, docs mogen iets meer). Dat was de opdracht en het voorbeeld.
2. **De Fit test-collectie goed laten weghalen** (A4): schrijf "right click Fit test in the Outliner > Delete Hierarchy", of eenvoudiger "hide it (the eye next to Fit test)". Exporteer neemt alleen zichtbare delen, dus verbergen is genoeg. Anders krijgt de koper bij stap 6 tien proefbestanden tussen zijn figuurdelen.
3. **Beeld stap 1 weg** (B5): 1-rig-panel.jpg toont het paneel van vóór 1.2.9 en niets over installeren. Op de site een lege `<span>` zoals bij stap 2 en 3, in de winkels geen beeld, tot het demo-frame er is.
4. **Beeld stap 2 niet gebruiken zoals voorgesteld** (B6): w3-testkaart.png is de scharnier-strook. Gebruik het alleen met "Fit test: hinge" in de tekst, of wacht op het frame na "Fit test: ball".
5. **"Beginner guide springt naar de Quick Start" herschrijven** (A14): laat de bestaande link naar docs/#first-figure met zijn utm staan (die pagina wordt de 7 stappen), en hernoem hooguit de linktekst naar "Quick Start". Een sprong binnen de beschrijving bestaat in die editors niet.

## Kan (mag later)
- Stap 2: "Save your .blend first" ervoor, of zeg dat de melding het pad noemt (A5).
- "a few minutes" wordt "a few minutes, longer on very detailed models" (A11).
- Docs: ook regel 9 en 83 ("4 steps") meenemen (A15); data-umami-event="gratis-extensions" op de Extensions-link houden (A16).
- Site: <style> naar styles.css (A18); "Every setting explained" naar docs/#settings-table in plaats van #first-figure.
- Site: "More about the fit test" niet naar #fit-test (gratis strook, "Click each pair together"), of dat blok apart laten keuren (B8). Lede regel 279 over de heupen gelijktrekken (B7).
- Winkels: de tip "read Dimensions Z in the Item tab" (hoe weet ik dat het 30 cm is) verdwijnt met het oude blok; een kort "(check Dimensions Z in the Item tab)" helpt de beginner (A17).
- Gumroad "After you buy": stap 1 noemt "pick the zip" niet; "and pick the zip" toevoegen aan stap 1 maakt de verwijzing kloppend.
- utm "itchio-quickstart" gelijktrekken met de bestaande "itch-..."-namen (B4).

## Nakeuring versie 2
Akkoord: ja

Keurder: aparte keurder (Claude, niet de maker), 14 dec 2026. Wat ik keurde: versie 2 van `2026-12-14-quick-start.md` (Engelse tekst, winkelblokken, BOOTH-blok, site-HTML en docs-HTML). Getoetst aan code Pro 1.2.25 (git show 4566f2f6f: exporteer.py, betaald/testkaart.py, paneel.py, eigenschappen.py), live pagina's met curl op 14 dec (Gumroad, itch, Superhive, BOOTH 9296907, docs-URL met utm geeft 200) en de bron in dortus-site/click-joints/. Geen Blender gestart.

### De 5 moet-punten
| # | Moet-punt | Opgelost? | Bewijs |
|---|---|---|---|
| 1 | Te lang, één regel per stap | ja | Stappen nu 26, 36, 16, 23, 19, 11 en 12 woorden (was ±330 woorden in totaal, nu 188 met kop en VRoid-regel). Stap 2 is de langste omdat de verplichte zin erin moet; de rest zit in het bereik van Simple Deform Helper. |
| 2 | "delete the Fit test collection" | ja | Nu "hide the Fit test collection". Eerlijk en werkt: testkaart.py maakt een eigen collectie "Fit test" onder de scene-collectie en de delen staan alleen daarin (`collectie.objects`); exporteer.delen() neemt alleen `o.get("cj_deel") and o.visible_get()`. Oogje uit op de collectie maakt visible_get() onwaar, dus de staafjes blijven uit Export STL. Docs zegt het voluit ("with the eye in the Outliner"). |
| 3 | Beeld stap 1 (oud paneel) | ja | Weg in winkels en site; lege `<span aria-hidden>` houdt het raster gelijk. |
| 4 | Beeld stap 2 (scharnierstrook bij "ball") | ja | Weg; tabel zegt het eerlijk. |
| 5 | "Beginner guide" springt binnen de pagina | ja | Blijft een link naar docs/#first-figure met de eigen utm; de docs-sectie wordt de 7 stappen. |

### Overige toetsen
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Elke korte stap klopt met 1.2.25: knoppen "Fit test: ball" (testkaart.teken_knop, in stap 2 onder Clearance, ook zonder geselecteerd mesh zichtbaar), "Clearance (mm)", "Figure from rig", "Bend", "Export STL" (`f"Export {inst.formaat}"`, standaard STL), één bestand per deel in mm (eigenschappen.formaat). Stap 4 zegt nu "joints at the shoulders, neck and hips": geen tegenspraak meer met heup kogel of scharnier. | feit | hoog |
| N2 | Niets uit v1.3; geen "snap", "click together", "we printed"; "Print the Fit test strip first: every printer is different" staat letterlijk in Engels, Gumroad-HTML, site en docs. | feit | hoog |
| N3 | Japans blok: natuurlijk Japans (です/ます, korte stappen, knopnamen Engels tussen 「」), stap voor stap gelijk aan het Engels. Kan-punten 1 tot 4 van de Japanse keuring zijn verwerkt (3Dビューポート, 最適なクリアランス, ストッパーを超えた, 机の上に。あなたの手の中に。). Woorden gelijk aan live BOOTH (クリアランス, ガタつかずに回る, ストッパー, Temperance, VRM 1.0-voorbehoud). Ankers live gezien: "English: your VRoid ..." direct boven "■ 2026年11月19日から、無料アップデート15回", "■ 手順（VRMからSTLまで）", "■ インストール", "手順はこのページの下にあります。" bestaan. | feit | hoog |
| N4 | Live BOOTH staat nu op Version 1.2.27 (1.2.26 en 1.2.27: rok bij twee avatars, FBX van 17 m). Raakt geen enkele stap. | feit | hoog |
| N5 | Site-HTML: beelden media/results/vroid-front.jpg, vroid-exploded.jpg, vroid-pose.jpg en pro-rig.jpg bestaan; ankers docs #fittest, #first-figure, #clearance, #convert, #check, #from-rig, #presets, #place, #bend-range, #format en site #fit-test bestaan (elk 1 keer); /click-joints/vroid/ en /ja/avatar/ bestaan; option-parameter van de koopknop staat al 6 keer op de pagina, event "koop-gumroad-pro" bestaat al. id="quick-start" bestaat nog niet (0), dus geen dubbel id. | feit | hoog |
| N6 | Docs-HTML: "4 steps" staat op regel 9, 83, 126, 135, 151 (de kop, apart genoemd) en 222, gids 49, prints 162: de lijst in de kaart dekt ze alle. data-umami-event="gratis-extensions" blijft. | feit | hoog |
| N7 | Live winkelankers nog aanwezig: Gumroad en itch "Guide: from VRM to STL", "Every setting explained", "The guide below shows every click."; Superhive "The Documentation tab shows every click."; "Featured in Digital Production" op alle drie (op itch zit "Digital Production" in een link, tekst is gelijk). | feit | hoog |
| N8 | check.py: "Controle openbare repo: OK". Geen gedachtestreepjes in de kaart. | feit | hoog |

### Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Naast https://extensions.blender.org/add-ons/simple-deform-helper/: nu ook één regel per stap met vet werkwoord. Stap 1 tot 3 nog zonder beeld tot het demo-frame er is, dat haalt het nog niet naar 9. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | In 10 seconden zie je: installeren, proefstrook, importeren, één klik, buigen, exporteren, printen. "No Blender experience needed" is nu geloofwaardig. |
| Zou Thijs er trots op zijn? | 8 | Kort, droom aan het eind, eerlijk over renders, klopt met de code. |

### Moet (blokkeert akkoord)
Geen.

### Kan (mag later of meteen mee bij plaatsen)
1. Winkels en site stap 2: een beginner weet niet hoe je een collectie verbergt. "(the eye next to it in the Outliner)" erachter, zoals in de docs; Japans: "（アウトライナーの目のアイコン）". Gebeurt het niet, dan staan er bij stap 6 tien "Fit ..."-bestanden tussen de delen, geen schade.
2. Japans stap 1: "Nキーを押すと「Click Joints」タブが開きます" belooft iets meer dan N doet (N opent de zijbalk, de tab moet soms nog aangeklikt worden). Live staat "Nキーを押し、「Click Joints」タブを開きます"; dat overnemen is preciezer.
3. Stap 2 vóór het opslaan: Export STL gaat dan naar een tijdelijke map (exporteer.hint, de melding noemt het pad). Docs stap 1 zegt "Save your .blend file now"; de winkels niet (oud kan-punt A5).
4. Docs stap 2, regel "Free version": de link naar /click-joints/#fit-test komt uit bij de tekst "Click each pair together" (bestaande tekst, oud kan-punt B8).
5. Docs: data-umami-event-versie="0.1.11" bij de gratis zip, terwijl de gratis kern nu 0.1.12 is (bestaande tekst, buiten deze kaart).
