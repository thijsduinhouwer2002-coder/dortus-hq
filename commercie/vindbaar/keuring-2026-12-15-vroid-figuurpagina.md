# Keuring VRoid-figuurpagina (EN nieuw, JA verbeterd), 2026-12-15 17:10, aparte keurder
Wat ik keurde: dortus-site, nog niet gecommit: avatar/vroid-figure/index.html (nieuw), ja/avatar/gids/vroid-figure-after-pixivfactory/index.html (diff), avatar/index.html, click-joints/index.html, sitemap.xml. Lokaal op http://127.0.0.1:8765/, screenshots vfbreed0 t/m 3, vfsmal0 en 5, vfsmal_tab, vfja2 en 3 met Read bekeken.
Akkoord: nee (één klein Moet-punt, daarna alleen dat punt nakeuren)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Pagina richt zich op "vroid figure", "vroid 3d print", "VRoid avatar figure": title, h1 (precies één), description, eyebrow en tabelkop bevatten die woorden. "print my vroid avatar" staat er alleen als variant ("3D print your VRoid avatar"). | feit | hoog | Search Console na 2 tot 4 weken |
| A2 | Droom eerst: h1 "Your VRoid avatar, as a figure that moves. On your desk." met hoofdbeeld vroid-pose.jpg, label Render en onderschrift "Render in Blender, not a print photo". | feit (vfbreed0, vfsmal0) | hoog | |
| A3 | Drie wegen staan er (Pro $19 / BOOTH ¥3,000, kit $29 binnen 5 dagen, gratis kit + gratis add-on), elk met eigen knop en eigen utm_campaign onder utm_source=dortus-vroid-figure. | feit | hoog | |
| A4 | Kit $29 en "within 5 days", "STL files for every part", "Fit test strip" kloppen met https://duinhouwer8.gumroad.com/l/yttrsb (curl: price 29.0, "within 5 days"). | feit | hoog | |
| A5 | pixivFACTORY-feiten gecontroleerd met curl: /vroid geeft 301 naar /archive/vroid; JS-bundel index-DegD4dGA.js bevat "※ このサービスは終了しました". CGWORLD: 10cm 9,900円, 12cm 15,940円, 15cm 21,780円 (税込), 約10営業日, datum 2021/02/24 op de pagina. MoguLive 16 feb 2021 (published_time klopt): フルカラー. ITmedia 31 mei 2021: 10営業日ほどで配送, 海外への発送に対応していない. Alles in tabel en bronregel klopt. | feit | hoog | |
| A6 | Testuitslagen (AvatarSample_D, 30 cm, Pro 1.2.25, Blender 5.3.0, 9 van 9, 0 tot 135°, heup 0 tot 56° links en 0 tot 60° rechts, ±20°, twee inkepingen in de zoom) zijn woordelijk gelijk aan /avatar/. Gratis kit 10 delen, 9 gewrichten, 30 cm klopt met /avatar/free-kit/. Export STL of 3MF in mm klopt met exporteer.py. | feit | hoog | |
| A7 | "Pro's Make figurine makes one solid figure in your pose, with a round base and **holes for magnets**." De code (betaald/beeldje.py, bl_description en regels 267 tot 283) maakt **één** gat voor één schijfmagneet. Meervoud belooft meer dan er is. | feit | hoog | beeldje.py regel 341: "a hole for a disc magnet" |
| A8 | FAQ: 7 vragen zichtbaar, 7 in FAQPage-schema, tekst gelijk. JA: 6 zichtbaar, 6 in schema, gelijk. Alle JSON-LD blokken parsen (python json.loads). | feit | hoog | Rich Results Test na live |
| A9 | hreflang wederzijds: EN heeft en + ja + x-default; JA heeft ja + en + x-default, beide naar elkaar. Canonical klopt op beide. Sitemap: EN toegevoegd, JA lastmod 2026-12-15. | feit | hoog | |
| A10 | Alle interne links en beelden geven 200 op 127.0.0.1:8765 (17 paden, ook fit-test-strip.stl 2,99 MB en #first-figure in docs). Ankers #ways, #pixivfactory, #faq bestaan. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Elk beeld heeft "Render" in label of onderschrift; drie keer staat er "not a print / not prints". Nergens dat wij printten of dat het klikt of past; geen "not print tested". "Then click the parts together" is een instructie aan de klant, geen bewering. | feit | hoog | 5 |
| B2 | Geen AI-beelden of AI-personen; AvatarSample_D is de CC0-voorbeeldavatar. | feit | hoog | 5 |
| B3 | Elk pixivFACTORY-cijfer heeft een bron met link en jaartal ("in 2021", "checked 15 Dec 2026"). | feit | hoog | 5 |
| B4 | Alleen bestaande functies, behalve A7 (meervoud magneetgaten). Geen v1.3-functies genoemd. | feit | hoog | 5, masterplan |
| B5 | Persoonsgegevens: alleen thijs@dortus.com, staat al op /avatar/ als zakelijk adres. | feit | hoog | 2 |
| B6 | Merkregel: "not affiliated with ... pixiv (VRoid, pixivFACTORY)" en "We are not a print service and not linked to pixiv" staan erin. | feit | hoog | |
| B7 | Gratis knop gaat naar extensions.blender.org, geen Pro-knop in de add-on zelf geraakt. | feit | hoog | 6.1/6.3 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Hero belooft "raise an arm", terwijl de schouder een kogel van ±20° is. Zelfde zin staat al op /avatar/, dus niet nieuw, maar een koper die zijn arm omhoog wil, valt tegen. | "move an arm" of "turn an arm" | klein |
| C2 | Tweede testbeeld heet "Elbows and knees bent", maar op het beeld zie je vooral de knieën gebogen; de armen lijken recht vooruit. Zelfde onderschrift als op /avatar/. | onderschrift "Knees bent, side view" of een beeld met zichtbaar gebogen elleboog | klein |
| C3 | Smal (390): menu toont alleen "Three ways", geen Get Pro in de kop. Hero-knop staat wel direct boven de vouw. | geen actie nodig | |
| C4 | Hero noemt heupen niet, terwijl dat de meest gezochte "pose"-beweging is (staan, lopen). | "hinges at the hips, knees and elbows" | klein |
| C5 | EN heeft alleen FAQPage-schema, geen WebPage/Article met dateModified zoals de JA-pagina. | Article- of WebPage-blok toevoegen | klein |
| C6 | Vergelijkingstabel is sterk: eerlijk (pixivFACTORY wint op kleur en gemak) en daardoor geloofwaardig. Op smal leesbaar zonder horizontaal scrollen (vfsmal_tab). | | |

## Deel C: is het goed genoeg?
Blinde test niet nodig volgens opdracht: hoofdbeeld vroid-pose.jpg en og-droom-1200.jpg zijn eerder gekeurd en live.
Vergelijking: https://www.eldritchfoundry.com/ gaf 403 op curl, dus vergeleken met de live https://dortus.com/avatar/ (zelfde stijl, zelfde beelden).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zelfde verzorgde opmaak als /avatar/, rustige hero met echt sfeerbeeld, drie kaarten op één rij, tabel netjes op breed en smal. Geen echte printfoto, dat houdt het onder de 9. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als VRoid-maker die pixivFACTORY mist: ja, de tabel beantwoordt precies mijn vraag en de $29-kit vangt wie geen Blender wil. |
| Zou Thijs er trots op zijn? | 8 | Droom eerst, eerlijk, met bronnen; sterker dan /avatar/ voor de zoekterm "vroid figure". |

## Moet (blokkeert akkoord)
1. avatar/vroid-figure/index.html, lijst onder "Print it at home": "with a round base and holes for magnets" wordt "with a round base and a hole for a magnet". Make figurine maakt één magneetgat (betaald/beeldje.py).

## Kan (mag later)
1. C1: "raise an arm" vervangen door iets wat bij ±20° past (ook op /avatar/).
2. C2: onderschrift van vroid-joints.jpg laten kloppen met wat je ziet (ook op /avatar/).
3. C4: heupen noemen in de hero.
4. C5: WebPage- of Article-JSON-LD met dateModified op de EN-pagina.
5. JA og:title en og:description zijn nog de oude; mogen meeschuiven met de nieuwe title.

## Nakeuring, 2026-12-15, aparte keurder
Akkoord: ja

| # | Punt | Uitslag (gezien met grep en curl op 127.0.0.1:8765) |
|---|---|---|
| Moet 1 | Magneetgat | avatar/vroid-figure/ regel 174: "round base and a hole for a magnet". "holes for magnets" komt nergens meer voor. Opgelost. |
| C1 | Arm | "swing an arm" op avatar/vroid-figure/ en avatar/; JA-gids 腕を動かしたり. "raise an arm" komt niet meer voor. Opgelost. |
| C2 | Onderschrift vroid-joints.jpg | EN alt en figcaption "knees bent" op beide pagina's; JA alt en figcaption alleen ひざ. Opgelost. Andere gidsen hebben nog de oude alt (buiten deze opdracht, Kan). |
| C4 | Heupen in hero | "hinges at the hips, knees and elbows". Opgelost. |
| Kan 5 | JA og-tags | og:title en og:description nieuw, passen bij de title. Opgelost. |
| Controle | Geen schade | JSON-LD op alle vier pagina's parst, precies één h1, alle vier geven 200. |

Moet: geen. Kan: oude alt "elbows and knees bent" op de overige avatar/gids-pagina's en ja/avatar/gids/vroid-figure-3d-print gelijk trekken.
