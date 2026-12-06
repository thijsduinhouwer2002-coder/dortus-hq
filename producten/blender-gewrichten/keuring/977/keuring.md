# Keuring Jinxxy-plakkaart Click Joints Pro, zo 6 dec 2026, Daan
Wat ik keurde: `producten/blender-gewrichten/winkel/plak-jinxxy-pro.md` (commit d15a640), issue #977
Akkoord: **nee**, om één punt: het hoofdbeeld. Velden, titel, tekst, varianten, prijs, AI-meldveld en de galerij zijn goed (ja). Nakeuring alleen op het hoofdbeeld en de platformregel.

Alles gelezen met curl op zo 6 dec 08:54 tot 09:10: dortus.com/avatar/, de live Gumroad-pagina van Pro, en drie Jinxxy-pagina's (Hyroe/shapekeytool, Meshwright/fingerrig, idbi/WillowAvi). Beelden en video zelf bekeken.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het bevestigt of weerlegt |
|---|---|---|---|---|
| 1 | Velden kloppen: beide add-ons hebben `"category":"scripts"` en `"type":["blender_addon"]`; FingerRig $14,99 (`base_price` 1499); hoofdbeelden vierkant (FingerRig 1200x1200 jpeg, ShapeKey Tool 640x640 gif) | feit, GEZIEN | hoog | curl productgegevens |
| 2 | Beide add-ons laten `platforms` leeg; alleen de avatar heeft `vrchat`. VRM aanvinken zegt tegen een koper die op VRM filtert dat dit een bestand is dat in VRM-apps werkt. Dat is het niet | feit (leeg), vermoeden (hoe kopers het lezen) | midden | |
| 3 | Elke zin van 2b staat letterlijk op dortus.com/avatar/ of Gumroad, op de kopjes en de vier gemelde afwijkingen na (zelf nagelopen met een script, zin voor zin) | feit, GEZIEN | hoog | |
| 4 | Afwijking "You need Blender, which is free.": waar en nodig op een winkel vol Unity-spullen. **Ja** | feit | hoog | |
| 5 | Afwijking zip-regel zonder "from your Gumroad library": juist. **Ja** | feit | hoog | |
| 6 | Afwijking "Also for other rigs:" met dezelfde lijst: klopt. **Ja** | feit | hoog | |
| 7 | Afwijking heupzin in "Figure from rig": Gumroad zegt nog "shoulders, hips and neck become ball joints", maar het blok 1.2.15 op dezelfde pagina zegt dat VRoid-heupen een scharnier 0 tot 60 graden krijgen. De nieuwe zin klopt voor VRoid en belooft niets extra; dat heupen op andere rigs een kogel worden valt weg, dat is weglaten, geen fout. **Ja** | feit | hoog | |
| 8 | Weglaten van "(from rig, mirror or preset)": prima | feit | hoog | |
| 9 | Cijfers in "What we tested" (7 in 8, 8 in 9, vier avatars op 300 mm, 6 naar 8) staan zo op dortus.com/avatar/ | feit, GEZIEN | hoog | |
| 10 | Video: sha256 `fbcaee02bd717c2d...`, 540x960, 37,8 s, alleen een videostroom, geen geluid (ffprobe) | feit, GEZIEN | hoog | |
| 11 | Varianten en prijs $19 vanaf ma 7 dec: zoals Gumroad na de introprijs | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen print- of klikbelofte, geen "not print tested", geen AI in titel of beschrijving | feit | hoog | harde regel 5 |
| 2 | AI-meldveld eerlijk aan; elke bewering klopt: beelden zijn Blender-renders op de CC0-sample (alle vier bekeken), video is een stille schermopname. De Short met gemaakte stem bewust weggelaten: goed | feit | hoog | besluit 3 dec 15:48 |
| 3 | Cijfers over Jinxxy (13K+, $10M+) als DERDEN met link; effect als GOK | feit | hoog | harde regel 5 |
| 4 | Alleen het steunadres van Dortus dat al op Gumroad staat; geen persoonsgegevens | feit | hoog | harde regel 2 |
| 5 | Plaatsen pas na ja van Thijs op een account, door de hoofdchat | feit | hoog | |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het hoofdbeeld spreekt Japans op een Engelse winkel. Een Jinxxy-koper ziet in de lijst alleen het vierkantje; de grote kop ("jouw avatar als beweegbare figuur") kan hij niet lezen. FingerRig zegt in één blik in het Engels wat het doet ("Finger bones in one click", voor en na) | Vierkant met de Engelse kop "Your avatar, in a real pose." uit hetzelfde opmaakscript (staat al onder "Kan" in de kaart) | klein |
| 2 | Tekst is lang maar goed ingedeeld met kopjes; "What we tested (honest)" past bij deze kopers | niets | |

## Deel C: is het goed genoeg?
Vergeleken met de beste add-on in dezelfde hoek: https://jinxxy.com/Meshwright/fingerrig (hoofdbeeld naast het onze bekeken).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Render en voor/na zijn even sterk als FingerRig, maar de kop, het belangrijkste stuk van het eerste beeld, is voor deze kopers onleesbaar. Tekst en galerij: 8 |
| Zou ik het zelf kopen op basis van dit? | 7 | Als Engelse VRChat-speler klik ik door op het plaatje, maar het voelt als een Japans product dat hier verdwaald is |
| Zou Thijs er trots op zijn? | 8 | Eerlijke, nette kaart |

## Moet
1. **Engels vierkant hoofdbeeld** 1200x1200: zelfde render en opmaak als `booth-1200x1200.jpg`, met de Engelse kop en onderschriften van `geposeerd-1920x1080.jpg`. Door de blinde test (uitslag GESLAAGD), dan nakeuring door Daan of Lotte. Tot die tijd mag het niet als cover; tussenoplossing die ook goed is: het BOOTH-vierkant niet gebruiken en wachten.
2. **Platforms leeg laten** (zoals beide add-ons op Jinxxy), niet VRM. VRM en VRoid staan al in titel en tags.

## Kan
- Tag `vrm` kan blijven; `3d-printing`, `figure`, `avatar` ook.
- Kit-regel pas toevoegen na het lezen van de voorwaarden van Jinxxy (met curl), zoals de kaart zegt.

## Nakeuring Daan zo 6 dec 09:55 (issue #980, commit 20e394b): **Akkoord ja**
1. Moet 1, Engels vierkant `ontwerp/pro-avatar-geposeerd/beelden/vierkant-en-1200x1200.jpg`: ja. 1200x1200 (GEZIEN). Zelf bekeken naast `booth-1200x1200.jpg`: renderdeel (rij 360 tot 1040) pixel voor pixel gelijk, verschil 0 (GEZIEN, PIL). Kop "Your avatar, in a real pose.", onderschriften "VRoid avatar" en "The figure Pro makes (posed)", één Engelse regel onderaan, alles leesbaar op telefoonmaat, niets afgesneden. Blinde test GESLAAGD, Gemini gemiddeld plek 1 van 4 (`organisatie/blindtest/uitslag/click-joints-pro-avatar-jinxxy-2026-12-06-0944.md`, GEZIEN). Naast FingerRig: nu in één blik in het Engels te lezen en het voor/na zegt meer. Cijfer beeld 8.
2. Moet 2, platforms: ja, plakkaart deel 1 zegt **leeg**; deel 3 heeft het Engelse vierkant als cover.

Kan (niet nodig): de blinde test had één rechter; een tweede model bij de volgende test maakt de uitslag sterker.
