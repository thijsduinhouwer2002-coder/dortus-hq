# Keuring dortus.com vindbaar in Google (/avatar, /click-joints, /docs), vr 11 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-11-dortus-google.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle geciteerde huidige title, description en h1 van de drie pagina's zijn letterlijk gelijk aan live (curl vr 11 dec, GEZIEN). Docs-description is te lang (262), klopt. | feit | hoog | |
| A2 | Tellingen kloppen: /click-joints/ VRChat 0, link naar /avatar/ 0; /docs/ poseable 0, VRChat 0, link naar /avatar/ 0; /avatar/ linkt 7 keer naar zichzelf/anderen (GEZIEN, grep op live HTML). | feit | hoog | |
| A3 | Eerste alinea /avatar/: live staat `into a printable, poseable figure: hinges at the elbows...`; de vervanging levert een goede zin op. | feit | hoog | |
| A4 | "Zoekplek niet te meten met curl" is eerlijk: DuckDuckGo html gaf ook bij mij 202 (botcontrole) op `vroid 3d print`. Search Console bij Thijs is de juiste bron. | feit | hoog | |
| A5 | Docs-alinea `Mixamo or VRChat FBX? Import it, scale it to about 30 cm tall, then click Figure from rig. It also reads CATS and Unity humanoid bone names.` is bijna woordelijk de regel die op 10 dec gekeurd is (Moet 1, keuring-2026-12-10-vindbaar-winkels) en klopt met #1152 en #526. Belooft geen echte VRChat-avatar. | feit | hoog | |
| A6 | Geen heupkogel bij VRoid in de nieuwe zinnen ("hinges and ball joints", zonder plek). Klopt met A3 van 10 dec. | feit | hoog | |
| A7 | /avatar/ krijgt "VRChat" in de title, maar de stappen op die pagina zijn alleen VRM (`.vrm` hernoemen, 30 cm). Een koper met een gekochte VRChat-FBX (BOOTH) vindt daar zijn eigen stap niet. De pagina zegt wel "also the one you wear in VRChat", dus het is geen onwaarheid. | feit | midden | zie Kan 1 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Lengtes (python): title avatar 65, click-joints 69, docs 65; description 153, 153, 157. Alleen de click-joints-title zit iets boven 65; de zoekwoorden staan vooraan, dus een knip raakt alleen "figures". | feit | hoog | lengte |
| B2 | Geen v1.3, geen cijfers, niets over zelf geprint of "klikt", geen AI in titels, geen gedachtestreepjes (0 gevonden), `check.py`: OK. | feit | hoog | harde regels 2, 5, 8 |
| B3 | GEZIEN en GOK staan bij meting en effect. | feit | hoog | regel 5 |
| B4 | HTML is geldig te plakken: `<a href="/avatar/">...</a>` netjes gesloten, alinea in `<p>...</p>`. | feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Descriptions openen met de droom ("Your ... as a figure on your desk, in any pose"), niet met techniek. Goed. | | |
| C2 | Nieuwe zin onder de h1 van /click-joints/ (`A rigged character from VRoid, VRChat or Mixamo? Click Joints Pro builds the whole figure from the rig.`) staat direct boven de live alinea `Already have the free Click Joints? Pro turns your whole character into a poseable figure in one click: Figure from rig reads common rigs (Mixamo, VRoid...)`. Twee keer achter elkaar dezelfde Pro-boodschap. | zie Kan 2 | klein |
| C3 | h1 /click-joints/ botst niet met de gratis versie: "Your own poseable figure" kan ook met de gratis add-on. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op het niveau van de beste? | 8 | Titels zeggen in één regel wat het is en voor wie, zoals Pose to Print (https://superhivemarket.com/products/pose-to-print), en noemen de bron (VRoid, VRChat, Mixamo) die de koper intypt. |
| Zou ik klikken op basis hiervan? | 8 | Als VRoid- of Mixamo-gebruiker ja: mijn woord staat in de title. |
| Trots? | 8 | Eerlijk, droom eerst, geen overbelofte. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. /avatar/: zet de FBX-regel ook hier (bijv. onder de stappen: "Bought a VRChat avatar as FBX? Import it, scale it to about 30 cm tall, then click Figure from rig."), of link naar `/click-joints/docs/#from-rig`. Anders komt een VRChat-FBX-koper via de nieuwe title op een pagina met alleen VRM-stappen (A7).
2. /click-joints/: de nieuwe linkzin dubbelt met de "Already have the free Click Joints?"-alinea eronder. Liever de link naar /avatar/ in die bestaande alinea zetten (bijv. "VRoid" als link), of de nieuwe zin laten en "Mixamo" eruit halen, want de link gaat naar een VRoid-pagina; een Mixamo-gebruiker hoort bij `/click-joints/docs/#from-rig` met de schaalstap.
3. /docs/: "direct na de eerste alinea" in `#from-rig` is de `<p class="where">`; zet de nieuwe alinea na de beschrijvende alinea ("Reads the rig ... Skipped: with the reason."), dan sluit "It also reads CATS and Unity" aan op "recognises bone names from Rigify, Mixamo, MMD".
4. Title /click-joints/ (69): eventueel "Click Joints: ball joint Blender add-on for poseable 3D prints" (61) of laten zo.
