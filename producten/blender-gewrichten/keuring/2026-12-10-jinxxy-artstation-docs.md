# Keuring docs 1.2.21 en plakkaart Jinxxy/ArtStation, do 10 dec 2026, keurder (aparte Claude)
Wat ik keurde:
- A) site-repo, tak `click-joints-docs-1221`, commit b1db427, `click-joints/docs/index.html` (#hinge-fix, nieuw #hinge-knee, #hinge-bent, inhoudsopgave)
- B) `producten/blender-gewrichten/winkel/plak-jinxxy-artstation.md` (werkboom, nog niet gecommit)

Akkoord A (docs): **nee** (1 moet-punt, klein)
Akkoord B (Jinxxy/ArtStation): **nee** (1 moet-punt, klein)

Bronnen, GEZIEN: plakkaart `4d73db3f:.../winkel/plak-1.2.21.md`; code op 4d73db3f: `betaald/scharnier_buig.py`, `betaald/scharnier_vorm.py` (ACHTER, ACHTER_KNIE, ACHTER_NU, TERUG), `betaald/figuur.py` r. 132 tot 175 en 214 tot 290 (knop Knee, terugval), `betaald/scharnier.py` r. 370 tot 392 (terugval als de stand niet gehaald wordt); toetsen `e2e/toetsen_mens_buig.py`, `e2e/toetsen_knie_achter.py`; `plak-studio-droom.md` en de keuring van 9 dec; `plak-jinxxy-pro.md` (ook deel 7: installatie van de Download All-vorm getest in 4.2.23 en 5.2.3); `commercie/geplaatst.md`. Met curl (do 10 dec): https://jinxxy.com/terms-of-service 200 (6.6 en 6.7.2 letterlijk zoals op de kaart), https://jinxxy.com/Dortus/click-joints-pro 404, https://www.artstation.com/marketplace-product-eula 403 (botcontrole niet omzeild). `python3 organisatie/controle/check.py`: "Controle openbare repo: OK". Geen Blender gestart.

## Deel A: doet het wat beloofd is?
### A) Docs
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | "With Place hinge ... 15% behind the cursor" en "Elbows and ankles from Figure from rig use the same 15%": klopt. `ACHTER = 0.15`; alleen `figuur.plaats_gewricht` met sleutel KNEE zet `ACHTER_NU = ACHTER_KNIE`. | feit | hoog | code |
| A2 | Knie-as in het midden "with Figure from rig or the Knee button": klopt. De knop Knee bestaat (`plaats_preset`, PRESETS "Knee") en gaat door `plaats_gewricht`. Uitzondering die de docs niet noemen: de schuine knie (#1073, `soort_over`) houdt de oude as. | feit | hoog | figuur.py r. 148 |
| A3 | "37 to 53 percent less ... about the same bend range ... thicker wall" op VRoid, MakeHuman, Rigify: klopt met de tabel van de plakkaart; "about the same" is zelfs voorzichtiger dan de winkeltekst (MakeHuman 119,5 tegen 120). | feit | hoog | plakkaart, logs d121_knie_* |
| A4 | **"If the knee does not fit that way, Pro falls back to the axis behind the middle." belooft meer dan de code doet.** De terugval gebeurt alleen in twee gevallen: (1) de snede geeft "no watertight parts" (figuur.py r. 157) en (2) de knie haalt de stand niet na de zwaai-uitsparing (scharnier.py r. 378). Bij "Tight" of "overlap" valt hij níet terug: Figure from rig probeert een volgende plek, nog steeds met de as in het midden (bewust, keuring bec274f5), en de knop Knee weigert gewoon. Een koper die bij de Knee-knop "Tight" krijgt, denkt volgens de docs dat Pro het al met de oude as probeerde. Getest is de terugval alleen met een nagebootste zwaai (`nep_zwaai`) en een droge proef zonder snijden (`toetsen_knie_achter`), niet op een echte lastige knie. | feit | hoog | code figuur.py r. 157 tot 167, scharnier.py r. 378 tot 390 |
| A5 | #hinge-bent nieuw deel: as uit de mesh als het niet past langs de cursoras, melding "says so" (`MELDING` "Limb axis taken from the mesh..."), melding bij mislukken begint met "Tight here. If the limb is bent ..." (`MELDING_BUIG`): klopt letterlijk. MakeHuman 300 mm, 47 graden, 0 tot 135, geweigerd in 1.2.19: klopt met `toetsen_mens_buig` (eis bereik >= 130, kop: gefaald op 1.2.19). | feit | hoog | code, toets |
| A6 | "put the cursor in the middle of the joint; you no longer need to turn the 3D cursor": de toets doet precies dat (cursor zonder rotatie, op het midden van de doorsnede, kijken langs boven x onder). Maar het is één figuur, één elleboog; "no longer need" klinkt als altijd. De volgende zin ("If it still does not fit ... the manual steps ... still help") vangt het grotendeels op. Knie op een gebogen lid: niet getest, wel genoemd in de kop van de tip (stond er al). | feit | midden | toets |
| A7 | De tip #hinge-bent is nu één lange alinea met nieuw en oud door elkaar, en twee keer "On our test figure (MakeHuman ...)", één keer met "refused in 1.2.19" en één keer "refused when seen from the front". Klopt allebei, maar leest verwarrend. | feit | hoog | lezen |
| A8 | Inhoudsopgave: anker #hinge-knee bestaat (li in de lijst van #hinge-fix). Werkt. | feit | hoog | HTML |

### B) Jinxxy en ArtStation
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| B1 | Jinxxy-eisen kloppen met de voorwaarden (curl 10 dec): 6.6 licentie op de pagina, 6.7.2 AI melden "in product descriptions and metadata" met "AI-Generated"/"AI-Assisted". De kaart doet beide. 404 nu: GEZIEN, de kaart stopt terecht tot vrijgave en maakt geen tweede product. | feit | hoog | curl |
| B2 | NEW IN 1.2.21: letterlijk de gekeurde Gumroad-zinnen uit plak-1.2.21.md. | feit | hoog | diff met plakkaart |
| B3 | **Het voorbehoud voor Blender 4.2 is weggevallen.** De gekeurde bron (Studio-kaart r. 133) zegt: "Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which)". Jinxxy zegt alleen "tested on 4.2 LTS, 5.2 LTS and 5.3", en de plakkaart 1.2.21 noemt onder "Niet beweren" juist dat een knie in 4.2 kan terugvallen. Zonder die zin belooft de pagina meer dan getest is; de afwijking staat ook niet in 1f. | feit | hoog | Studio-kaart r. 133, plak-1.2.21 "Niet beweren" |
| B4 | Installatie via Download All: de vorm (alles in één map, zip van Jinxxy) is op 7 dec getest in 4.2.23 en 5.2.3 (plak-jinxxy-pro deel 7), en de installzin is die van Lotte (#1008). | feit | hoog | plak-jinxxy-pro.md |
| B5 | "WHAT WE TESTED": bronnen 1.2.15/1.2.16 kloppen; de zin over rokken is terecht weg (1.2.18). Met "Every avatar is different ... hips are skipped" eerlijk genoeg. | feit | hoog | changelog Studio-kaart |
| B6 | ArtStation-plan: alles over ArtStation staat als GOK, de hoofdchat kijkt in Chrome vóór plakken, en er zijn harde stoppunten op licentie (standaardlicentie van ArtStation die commercieel gebruik toestaat botst met "Please do not sell") en op AI. Account, uitbetaling en kosten bij Thijs. Een ander hoofdbeeldformaat gaat eerst door de blinde test. Veilig genoeg. | feit | hoog | kaart 2a, 2b, 2d |
| B7 | Upgrade-regel "we help you upgrade for the difference ($30)": er is nog geen werkwijze (open vraag 2). Belofte van hulp, geen bedragbelofte die niet kan; acceptabel, maar de hoofdchat moet weten hoe hij dit oplost voor de eerste mail binnenkomt. | feit | midden | open vraag 2 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| R1 | Licentietekst Jinxxy tegen de gekeurde Studio-licentie: gelijk, op deze punten na. Genoemd in 1f: "free updates of Pro 1.x" (stond al gekeurd op Jinxxy, "All Pro 1.x updates included"), "your own avatar ... Bought your avatar? ...", upgrade-regel. **Niet genoemd in 1f:** in de Studio-regel van de licentie zijn "Selling on Etsy or taking commissions? This is the one." en de zin voor avatarmakers weggehaald; ze staan nu in "PERSONAL OR STUDIO?". Inhoudelijk geen verschil, GPL blijft eerlijk (§4 en §10: alleen de naam, verkopen van kopieën mag onder de GPL; Personal als verzoek). | feit | hoog | regel 5 |
| R2 | AI: in de beschrijving (regel "AI-assisted: ...") en in het meldveld; niet in de titel; beelden zijn renders, geen AI-beeld. Klopt met 6.7.2 en met onze regel. De regel staat wel helemaal onderaan een lange tekst; 6.7.2 vraagt "prominent" en "easily visible". Het meldveld van Jinxxy is het label; de tekstregel is extra. | feit | midden | regel 5, Jinxxy 6.7.2 |
| R3 | Nergens "print tested", "we printed" of "printed" (grep). "Print the Fit test strip first" is een aanwijzing. | feit | hoog | regel 5 |
| R4 | Persoonsgegevens: alleen thijs@dortus.com (zakelijk supportadres, staat op alle winkels) en de GitHub-loketlink die al live staat. check.py OK. | feit | hoog | regel 2 |
| R5 | GEZIEN/DERDEN/GOK staat bij elke bewering over winkels (Jinxxy-voorwaarden GEZIEN, kosten DERDEN, tag `3d-printing` GOK, alles ArtStation GOK, effect op verkoop GOK). | feit | hoog | regel 5 |
| R6 | utm: Jinxxy twee keer `utm_source=jinxxy` (Blender Extensions, docs), ArtStation vervangt ze door `utm_source=artstation`. Goed. | feit | hoog | meten |
| R7 | "FROM VRM TO STL" als kop: het bezwaar van 7 dec had als moet-punt "geen VRM-claim". De stappen zeggen eerlijk dat je de VRM als glTF opent; de kop kan toch gelezen worden als VRM-ondersteuning. Reden van de vlag bij Jinxxy is onbekend. | vermoeden | laag | geplaatst.md 7 dec |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Docs #hinge-bent: nieuwe en oude werkwijze in één blok van ±200 woorden. | Splitsen: eerst "From 1.2.21: ..." (kort), dan "Still refused, or an older version?" met de handmatige stappen. | klein |
| C2 | Jinxxy-tekst leest goed: droomzin, Personal of Studio vroeg, stappen VRM naar STL, eerlijk testblok. | zo laten | |
| C3 | Controle 1j checkt niet de prijs $49 of dat Supporter verborgen is. | `grep -o "4900"` of de variantnaam erbij | klein |

## Deel C: is het goed genoeg?
Alleen tekst; geen nieuw hoofdbeeld (Jinxxy houdt het geslaagde vierkante beeld, ArtStation het geslaagde 16:9-beeld; ander formaat moet eerst door de blinde test, zoals de kaart zegt).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | A 8, B 8 | Docs: concreet, met getallen en meldingen letterlijk; Jinxxy: duidelijker licentie dan FingerRig op Jinxxy (eigen vergelijking van 6 dec) en Auto-Rig Pro op Superhive. |
| Zou ik het zelf kopen of bekijken op basis van dit? | A 8, B 8 | Ja; na de moet-punten belooft het niets wat niet waar is. |
| Zou Thijs er trots op zijn? | A 8, B 8 | Ja, na de twee kleine reparaties. |

## Moet (blokkeert akkoord)
**A (docs):**
1. **Terugval knie (A4):** "If the knee does not fit that way, Pro falls back to the axis behind the middle." vervangen door wat de code doet, bijvoorbeeld: "If the cut with the axis in the middle fails, or the knee does not reach its stop, Pro tries the same knee again with the axis behind the middle. If the knee is refused as Tight, Figure from rig tries another spot (still with the axis in the middle); with the Knee button, move the cursor as usual."

**B (Jinxxy/ArtStation):**
1. **Voorbehoud 4.2 terug (B3):** na "tested on 4.2 LTS, 5.2 LTS and 5.3" de gekeurde zin "Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which)." (geldt voor Jinxxy en via 2c ook ArtStation), of in 1f uitleggen waarom hij weg mag.

## Kan (mag later)
- A: "you no longer need to turn the 3D cursor" iets voorzichtiger: "on our test figure the cursor did not need turning" of "usually" (A6).
- A: tip #hinge-bent splitsen in nieuw en oud (A7, C1).
- A: de schuine knie (#1073) houdt de oude as; eventueel één bijzin (A2).
- B: in 1f ook noemen dat de Etsy-zin en de avatarmaker-zin uit de Studio-regel van de licentie naar "PERSONAL OR STUDIO?" zijn verhuisd (R1).
- B: AI-regel hoger zetten (bijvoorbeeld direct na de eerste alinea of boven "LICENCE"), zodat hij "easily visible" is zoals 6.7.2 vraagt; kan ook helpen bij het bezwaar (R2).
- B: kop "FROM VRM TO STL" overwegen als "FROM VROID TO STL" of "FROM YOUR AVATAR TO STL", gezien het moet-punt "geen VRM-claim" van 7 dec (R7).
- B: werkwijze voor de upgrade van $30 op Jinxxy en ArtStation vastleggen voor de eerste aanvraag (B7).
- B: controle 1j uitbreiden met prijs 4900 en Supporter verborgen (C3).
- B: in NEW IN 1.2.21 "with the same bend range" kan "with about the same bend range" worden, zoals in de docs (MakeHuman 119,5 tegen 120).

## Nakeuring (de enige), do 10 dec 2026, zelfde keurder
Wat ik keurde: A) site-repo tak `click-joints-docs-1221` op 2712817 (diff tegen b1db427); B) `winkel/plak-jinxxy-artstation.md` (werkboom). check.py: "Controle openbare repo: OK".
Akkoord A (docs): **ja**
Akkoord B (Jinxxy/ArtStation): **ja**

| Punt | Uitslag | Wat ik zag |
|---|---|---|
| A moet: terugval knie | opgelost | #hinge-knee zegt nu: opnieuw met de oude as als de snede mislukt of de stop niet gehaald wordt; bij Tight probeert Figure from rig een andere plek met de as in het midden, bij de knop Knee de cursor verplaatsen. Klopt met figuur.py r. 157 en scharnier.py r. 378. |
| A kan: cursor | opgelost | "on our test figure the 3D cursor did not need turning" |
| A kan: tip splitsen | opgelost | #hinge-bent (nieuw, 1.2.21) en een eigen punt "Still refused, or an older version?" met de handmatige stappen. |
| B moet: 4.2-zin | opgelost | r. 57, direct na "tested on 4.2 LTS, 5.2 LTS and 5.3", letterlijk uit de Studio-kaart; in 1f genoemd. ArtStation neemt hem over via 2c. |
| B kan: AI-regel hoger | opgelost | r. 59, direct onder de Blender-alinea; staat één keer in 1e; meldveld 1h blijft. |
| B kan: kop | opgelost | "FROM YOUR AVATAR TO STL" |
| B kan: bend range | opgelost | "with about the same bend range" |
| B kan: 1f verhuizing | opgelost | 1f r. 120 |
| B kan: controle | opgelost | 1j: grep 4900 en Supporter 0 |

Kan (nieuw, klein):
- Docs #hinge-bent: twee zinnen na elkaar beginnen met "On our test figure"; de eerste kan "there" worden of samengevoegd met de volgende.
- Upgrade van $30 op Jinxxy en ArtStation: werkwijze nog vastleggen (open vraag 2), blijft staan.
