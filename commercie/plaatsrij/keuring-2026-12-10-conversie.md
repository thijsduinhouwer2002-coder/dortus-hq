# Keuring conversie 1, 2 en 3 (gratis naar Pro), 10 dec 2026, aparte keurder (Claude, niet de conversie-agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-10-conversie-1.md`, `-2.md`, `-3.md` (ongecommit, 10 dec 18:40 NL).
Alles hieronder met curl in Bash gelezen op 10 dec, of met git op `origin/claude/blender-stap2` (b2409236c). `check.py` op de drie bestanden: OK.

| Plakkaart | Akkoord |
|---|---|
| Conversie 1 (regel op dortus.com/click-joints) | **nee** |
| Conversie 2 (Gumroad-post en itch-devlog met code) | **nee** |
| Conversie 3 (zips vervangen, itch-tekst, voorstel kapitein) | **nee** voor de itch-tekst; de bestandswissels (stap 1, 2 en de zip in stap 3) mogen door zodra de tag er is |

## Deel A: doet het wat beloofd is? (klopt het bewijs?)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Blok `#from-blender` verschijnt alleen bij `utm_source=blender` (landing.js: `if (bron !== "blender") return;`). Klopt. | feit | hoog | curl landing.js |
| A2 | Manifest op claude/blender-stap2 (0.1.9): `website = "https://dortus.com/click-joints/"` zonder utm; CHANGELOG 0.1.6 "without a tracking tag". Klopt. | feit | hoog | git show |
| A3 | Conv-1 zegt "sinds 0.1.6 ziet geen enkele gratis gebruiker dat blok". Niet helemaal: de oude direct-zip 0.1.4 (dortus.com en itch) heeft in zijn manifest `website = "https://dortus.com/click-joints/?utm_source=blender&utm_medium=addon-prefs"`, dus wie die zip heeft ziet het blok wel. Verandert de actie niet; wel na de wissel naar 0.1.9 ziet ook die groep het niet meer, wat conv-1 juist belangrijker maakt. | feit | hoog | zip uitgepakt, manifest gelezen met python -I |
| A4 | Huidige regel "Already installed? ... see Click Joints Pro" onder de knoppen "Get it on Blender Extensions" en "Download the zip", kop "See how far it bends, before you print." Klopt (regel 117 tot 121 van de pagina). | feit | hoog | curl dortus.com/click-joints/ |
| A5 | Conv-1 voorstel gebruikt `class="already"`. Die klasse bestaat niet: niet in de pagina, niet in `/styles.css` (0 treffers). De huidige regel heeft `class="lede enter enter-3"` met eigen marge en lettergrootte. Met "already" valt de opmaak weg (en de inkomanimatie). | feit | hoog | curl styles.css, grep `.already` |
| A6 | Conv-1 zegt "dortus.com en de extensiepagina zeggen hetzelfde" over Figure from rig. Niet helemaal: dortus.com noemt schouders, ellebogen, heupen, knieën en nek; extensions.blender.org noemt "shoulders, elbows, hips and knees" (geen nek). De klanttekst volgt dortus.com, dat mag. | feit | hoog | curl beide pagina's |
| A7 | Figure from rig werkt niet op elke rig. De add-on zelf zegt het voorzichtiger: direct.py 0.1.9 "Figure from rig reads your rig, places the joints it can and names the rest to place." dortus.com: "Recognises common bone names: Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, Biped and Daz." De lat (`organisatie/lat/click-joints-pro.md`): standaardrig van MPFB geeft 1 van 9. Alle drie de plakkaarten zeggen zonder voorbehoud "pick your rigged character ... the joints go in at the shoulders, elbows, hips, knees and neck" / "Click Joints Pro does it with one button". Dat belooft meer dan getest is (regel 5). | feit | hoog | direct.py op de tak, curl dortus.com, lat |
| A8 | "Knees and elbows become hinges that stop where your rig stops": alleen waar is als de rig een Limit Rotation heeft; anders een preset per lichaamsdeel (dortus.com: "No limit gives a preset per body part"). Dezelfde zin staat al op de extensiepagina en dortus.com, dus niet nieuw, wel half waar. | feit | hoog | curl dortus.com |
| A9 | Gumroad gratis 0 verkopen/downloads (stand regel 70), Blender 817 (regel 10), itch gratis 0 beoordelingen (regel 74). Klopt. | feit | hoog | meters/stand.md |
| A10 | CHANGELOG 0.1.9: sample character bovenaan met volgende stap, Make watertight hele personage, afstand tot 3D-cursor, melding grote modellen met teller, fix voor krimpen en geheugen. De vijf punten in conv-2 kloppen met de CHANGELOG. 0.1.8 en 0.1.9 staan daar als "not released yet"; de extensiepagina toont wel "What's New 0.1.8 December 10th". | feit | hoog | git show CHANGELOG, curl extensiepagina |
| A11 | Conv-2 zegt "update in Blender if you installed it from Blender Extensions". Dat werkt pas als 0.1.9 op extensions.blender.org staat; de plakkaart wacht alleen op de direct-zip op Gumroad en itch. | feit | hoog | CHANGELOG "not released yet" |
| A12 | Conv-2 opent met "You have the free Click Joints." Publiek is volgers van Dortus plus kopers van de gratis (die 0 zijn). Volgers hebben de gratis niet per se. Klopt dus niet voor bijna iedereen die hem krijgt. | feit | hoog | plakkaart regel 20 en 32 |
| A13 | Conv-3: itch-bestand `click_joints_direct-0.1.4.zip` en dortus.com zip 0.1.4. Klopt. Drag-link op dortus.com is `add-on-click-joints-v0.1.5.zip` (regel 188). Klopt. | feit | hoog | curl itch, zip, dortus.com |
| A14 | Conv-3 zegt: "Zonder `utm_source=blender` blijft het Pro-blok op die pagina verborgen (landing.js)". Fout. De knoppen in 0.1.4 gaan naar `?from=addon#pro`, en `<section class="band" id="pro">` is gewoon zichtbaar. Alleen het bovenblok `#from-blender` is verborgen. Het echte lek van 0.1.4 is: geen utm (geen meting), oude technische knopnamen, geen Mixamo-fix en geen sample character. | feit | hoog | curl dortus.com: `id="pro"` zonder hidden, `id="from-blender" hidden` |
| A15 | Conv-3 stap 3 wil de drag-link (v0.1.5) vervangen door de pagina `extensions.blender.org/add-ons/click-joints/`. Maar de zin eromheen zegt "drag this link into the Blender" window: een gewone pagina kun je niet in Blender slepen om te installeren. Dan klopt de instructie niet meer. | feit | hoog | regel 188 van dortus.com/click-joints |
| A16 | direct.py 0.1.9: vak "Turn your character into a figure:", drie slotknoppen ("Whole figure in one click", "Knees and elbows that stop", "Body-part buttons, no rig"), venster met "Get Pro" naar Gumroad `utm_source=free-addon` en eigen `utm_content`. Klopt met conv-3. "click one to read what it does" in de itch-tekst klopt. | feit | hoog | git show direct.py |
| A17 | 0 verkopen met utm free-addon: `organisatie/meten/verkopen.csv` heeft geen treffer op free-addon. Klopt. | feit | hoog | grep |
| A18 | Studio $49 is een variant op dezelfde Gumroad-pagina (tekst "Studio ($49): the same download as Pro"), dus een code op `click-joints-pro` geldt ook voor Studio (GOK tot de hoofdchat de code aanmaakt en het ziet). | vermoeden | midden | Gumroad-dashboard bij het aanmaken |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens; `check.py` OK. De Gumroad-winkelnaam is de winkel, geen persoon. | feit | hoog | regel 2 |
| B2 | Elke link heeft een eigen utm_source (`dortus-already-free`, `gumroad-post`, `itch-devlog`, `itch-free`) met `utm_medium=conversie`. Klopt. | feit | hoog | meten |
| B3 | Cijfers dragen GEZIEN of GOK. Klopt, op A3, A6 en A14 na (bewijs half of fout, zie boven). | feit | hoog | regel 5 |
| B4 | Niets over printen door ons of "het klikt", geen v1.3-functies (geen pin standaard, dubbele knie, graden invullen, voorbeeld snede, elastiek, wisselgezichten), geen AI in titels. Klopt in alle drie. | feit | hoog | regel 5, masterplan |
| B5 | Niets voor extensions.blender.org of de release notes daar; Pro-knoppen alleen in de direct-zip. Klopt. | feit | hoog | 6.1 en 6.3 |
| B6 | "No Blender experience needed" staat er; mag volgens het masterplan. | feit | hoog | masterplan |
| B7 | Beloof niet meer dan getest is: zie A7 en A8. Raakt alle drie de klantteksten. | feit | hoog | regel 5 |
| B8 | Droom eerst: conv-2 opent met vijf regels changelog (techniek) en noemt de droom pas in alinea 4. | feit | hoog | masterplan, `droom-verkopen` |
| B9 | Nederlands zonder gedachtestreepjes: geen gevonden (de streepjes zijn opsommingstekens). | feit | hoog | regel 8 |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Conv-1: een grijze regel onder twee grote knoppen valt weinig op, en er staat geen prijs. Wie van de Website-knop komt wil in één blik "dit kan Pro, zo duur". | Eén zin met "$19 once" erbij; de link mag ook naar `#pro` waar de 12-secondenfilm staat, of laat de link naar Gumroad en zet een tweede link "watch it (12 s)" naar `#pro`. | klein |
| C2 | Conv-2: de mail leest als release notes met een advertentie eronder. Een gratis gebruiker die het al prima vindt leest de fixes niet en mist de code. | Draai om: openingszin is de droom ("Your character as a poseable figure, one button"), dan de code met einddatum, dan kort "also new in the free version" met drie punten. | klein |
| C3 | Conv-2 bereikt nu bijna niemand (Gumroad 0 kopers, volgers en itch-volgers onbekend). Dat zegt de plakkaart zelf eerlijk. | Hou hem, maar verwacht er niets van; de echte duw zit in conv-3 (de knoppen in de zip). | n.v.t. |
| C4 | Conv-3 itch-tekst is helder en eindigt met wat je in het paneel ziet. Goed. | Rig-voorbehoud erin (zie Moet). | klein |
| C5 | Voorstel kapitein (Pro-regel na eerste "Good fit", beoordeling pas na export): goed idee, zoals TrailPrint3D het doet; het moment na succes is het sterkste. | Doorgeven aan de kapitein als idee, niet als klanttekst. | midden |

## Deel C: is het goed genoeg?
| Vraag | Conv-1 | Conv-2 | Conv-3 (itch-tekst) | Waarom, en waarmee vergeleken |
|---|---|---|---|---|
| Op het niveau van de beste in de winkel? | 7 | 6 | 8 | Split 3D Print en JointLab zetten de gratis versie en de upgrade naast elkaar met één heldere stap (lat, Etalage). Conv-1 is een losse regel zonder prijs; conv-2 is techniek eerst; conv-3 zegt in gewone woorden wat Pro doet en waar je het ziet. |
| Zou ik op basis hiervan Pro kopen? | 7 | 6 | 7 | Na het rig-voorbehoud en de prijs (conv-1) en de omdraaiing (conv-2) wel richting 8. Met de 25%-code is conv-2 sterker dan het nu leest, maar de code staat onderaan. |
| Zou Thijs er trots op zijn? | 7 | 6 | 8 | Droom eerst is zijn lijn; conv-2 volgt die niet. |

Elk cijfer onder 8 = akkoord nee.

## Moet (blokkeert akkoord)
**Alle drie**
1. Rig-voorbehoud in elke klanttekst over Figure from rig (A7). Bijvoorbeeld na "Figure from rig": "it reads common rigs (Mixamo, VRoid, Rigify, Auto-Rig Pro and more) and puts the joints in at ...". De lijst staat zo op dortus.com, dus is getest gezegd.

**Conversie 1**
2. Houd de bestaande opmaak: `class="lede enter enter-3"` met de huidige `style`, niet `class="already"` (bestaat niet, A5).
3. Prijs erbij ("$19 once"), zodat de regel in één blik zegt wat het kost (C1; cijfer 7).
4. Bewijs bijwerken: A3 (0.1.4-zip had wel utm_source=blender) en A6 (extensiepagina noemt geen nek). Intern, maar het bewijs moet kloppen.

**Conversie 2**
5. Openingszin niet "You have the free Click Joints." (A12): volgers hebben hem niet per se. Bijvoorbeeld "Click Joints 0.1.9 is out, and for this week Pro is 25% off."
6. Droom en code eerst, changelog daarna en korter (B8, C2).
7. "update in Blender if you installed it from Blender Extensions" alleen als 0.1.9 daar al live staat; anders schrappen. Zet die voorwaarde in de status bovenaan (A11).

**Conversie 3**
8. Bewijs A14 rechtzetten: het Pro-blok `#pro` is wel zichtbaar; het lek van 0.1.4 is geen utm, oude knopnamen en oude fixes.
9. Drag-link (A15): niet vervangen door de extensiepagina, want de zin zegt "drag this link into Blender". Of de link naar de actuele zip van extensions.blender.org (nu 0.1.8) zetten, of de zin herschrijven naar "Get it on Blender Extensions". Let op: dat is een wijziging aan de pagina buiten de zip-wissel.

## Kan (mag later)
- A8: "hinges that stop where your rig stops" eerlijker: "...stop where your rig stops, or at a preset per body part if your rig has no limits". Staat zo al op dortus.com; de extensiepagina hoeft niet mee (kapitein beslist).
- Conv-1: tweede linkje "watch it (12 s)" naar `#pro`, waar de film staat.
- Conv-1: meet ook `naar-pro` naast `koop-gumroad-pro`, dan zie je of mensen eerst willen kijken.
- Conv-2: code op Gumroad controleren voor Studio (A18) voor de tekst "$36,75" ergens gebruikt wordt (nu niet in de klanttekst, goed zo).
- Conv-3: de zip-wissels (itch, Gumroad, dortus.com zip) zijn bestandswissels zonder nieuwe klanttekst; die mogen door zodra de tag `click-joints-v0.1.9` staat en de direct-zip met `maak_zip.sh direct` gebouwd en in Blender getest is.
- Voorstel kapitein (C5) apart aan de kapitein geven.

Nakeuring: alleen de Moet-punten, één keer.

## Nakeuring (10 dec 2026, zelfde keurder, alleen de 9 moet-punten)
Gelezen: de drie plakkaarten na verwerking. Nagekeken met curl: de gratis Gumroad-pagina `click-joints-free` geeft 200; extensions.blender.org heeft de downloadlink `add-on-click-joints-v0.1.8.zip` (sha256 046e3464...), dus de sleeplink kan daarheen. `check.py`: OK. Geen gedachtestreepjes.

| # | Moet-punt | Verwerkt? |
|---|---|---|
| 1 | Rig-voorbehoud in alle klantteksten | ja: "reads common rigs (Mixamo, VRoid, Rigify, Auto-Rig Pro and more)" in conv-1, conv-2 en conv-3, zoals dortus.com. Ook het Kan-punt A8 ("or at a preset per body part") is meegenomen in conv-2 en conv-3. |
| 2 | Conv-1 opmaak | ja: `class="lede enter enter-3"` met de huidige style. |
| 3 | Conv-1 prijs | ja: "$19 once", plus tweede link "watch it (12 s)" naar `#pro` met eigen umami-plek. |
| 4 | Conv-1 bewijs A3/A6 | ja: 0.1.4-zip met utm_source=blender genoemd; extensiepagina zonder nek genoemd. |
| 5 | Conv-2 opening | ja: "Click Joints 0.1.9 is out, and for this week Pro is 25% off." Klopt voor volgers en kopers. |
| 6 | Conv-2 droom en code eerst | ja: onderwerp en eerste alinea's zijn de droom en de code; changelog kort in drie punten daarna, alle drie volgens CHANGELOG 0.1.8/0.1.9. |
| 7 | Conv-2 regel over Blender-update | ja: alleen als 0.1.9 op extensions.blender.org live is, ook in de STATUS. |
| 8 | Conv-3 bewijs A14 | ja: `#pro` zichtbaar; het lek is geen utm, omweg, oude namen en fixes. |
| 9 | Conv-3 sleeplink | ja: naar de actuele downloadlink van extensions.blender.org (nu v0.1.8), niet naar de pagina, met de afspraak om hem bij elke versie bij te werken. |

Deel C na verwerking: conv-1 8 (droom, prijs en film in één regel), conv-2 8 (droom en code bovenaan; bereik blijft klein, dat zegt de plakkaart eerlijk), conv-3 8.

| Plakkaart | Akkoord |
|---|---|
| Conversie 1 | **ja** |
| Conversie 2 | **ja**, plaatsen pas na conv-3 (0.1.9 op Gumroad en itch), regel over Blender-update alleen als 0.1.9 op extensions live is |
| Conversie 3 | **ja**, zodra de tag click-joints-v0.1.9 staat en de direct-zip in Blender getest is |

Kan (blijft, blokkeert niet): de kortingscode op Gumroad nakijken voor Studio (A18); voorstel na eerste Good fit apart naar de kapitein.
