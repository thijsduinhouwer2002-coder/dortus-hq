# Keuring plakkaart Studio $49 en "droom eerst", wo 9 dec 2026, keurder (aparte Claude)
Wat ik keurde: `producten/blender-gewrichten/winkel/plak-studio-droom.md` (werkboom, nog niet gecommit)
Akkoord: nee

Bronnen, allemaal GEZIEN op 9 dec ±21:30 NL met curl: docs https://dortus.com/click-joints/docs/ ; live Gumroad, Superhive, itch, BOOTH (ook items/9296907.json); Gumroad-hulp 333; Superhive-hulp 157, 397 en 238; code `click_joints/` en `click_joints/betaald/rig.py`, `kern/botten.py`, `gesloten.py`, `levering/maak_kit.py`. Geen Blender gestart.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Elke functie in tabel en tekst bestaat. Free: kogel en pen, Auto, speling 0,20 mm, fit-kleur (`kleur.py`), Make watertight, uit elkaar, STL en 3MF staan in de docs zonder PRO. Pro: scharnier 90/115/135 met Flip bend, Figure from rig, More bones (enkels), zes knoppen, Fit test strip (5 stuks 0,10 tot 0,30), Make figurine (voet 5 mm, magneet 6 x 3, speling 0,2) staan met PRO in de docs. Botnamen Rigify, Mixamo, Auto-Rig Pro, Unreal, CC, VRoid, Biped, Daz staan in `kern/botten.py` (docs noemen er minder, plus MMD). Wanddikte 1,5 en 0,8 mm klopt met de docs. | feit | hoog | docs en code |
| A2 | Verdeling Free tegen Pro klopt met de docs ("Settings marked PRO are only in Click Joints Pro"). | feit | hoog | docs |
| A3 | Stappenblok VRM naar STL klopt met `maak_kit.py` (glTF-import met Temperance, schalen, samenvoegen, Make watertight, Figure from rig, export). Stap 3 (Check mesh, dan Make watertight) is bij een VRoid-avatar niet strikt nodig: met meer meshes op de rig maakt Figure from rig zelf een dichte kopie (`rig.py` r. 972 tot 985, `dichte_kopie`). Bij één open mesh is hij wel nodig (docs: "The mesh ... is not watertight: Click Check mesh, then Make watertight"). De stap is dus eerlijk en schaadt niet. | feit | hoog | code |
| A4 | Stap 2 "Make it about 30 cm tall" zegt niet hoe. Convert to mm in het paneel maakt van een avatar van 1,6 m 160 mm (1 eenheid = 10 cm), niet 300 mm; de koper moet zelf de rig schalen (S). | feit (docs, regel Convert to mm) | midden | één import in Blender |
| A5 | Prijzen kloppen overal: $19 en $49, upgrade $30, ¥3,000 en ¥7,800 ($49 x 161,36 = ¥7,907, omlaag afgerond zoals ¥3,000). Gumroad nu: Personal verschil 0, Studio optie-id `Lzd8uGgbNKd3Wcu8rV1RBQ==` verschil 4000 (= $59), dus naar 3000 is $49. Die optie-id staat ook in de itch- en BOOTH-link. Superhive nu Studio $59, Lite $3. itch $19 or more. BOOTH ¥3,000, één variant, 32 tags. | feit | hoog | curl live |
| A6 | Controle na plakken, regel 2, werkt niet: de Gumroad-HTML zet aanhalingstekens als `&quot;`. `grep -o '"price_difference_cents":4000'` geeft nu 0, `&quot;price_difference_cents&quot;:4000` geeft 1. Na een goede plak meldt de controle dus een fout, en de volgorde zegt "stopt bij de eerste fout". | feit | hoog | curl gum, beide greps |
| A7 | Affiliate Gumroad klopt: dashboard "in the main sidebar, under Analytics", Add affiliate, 1% tot 75%, berekend na korting zonder btw, "less their share of the fees", cookie 30 dagen, Signup Form met "Affiliate products", goedkeuren in dashboard, Gumroad Affiliates vast 10% met cookie 7 dagen en opt-out (dus standaard aan). $19,60 op $49 klopt. | feit (DERDEN) | hoog | hulpartikel 333 |
| A8 | Affiliate Superhive klopt: 5% automatisch, niet uit te zetten; Creator Ambassador 10% tot 99%, New Affiliate, "Include all products"; formulier "open to partnering"; percentage van onze commissie ($20, 10%, $2); cookie 14 dagen; coupons alleen voor ambassadeurs. Terecht geen "40% voor iedereen" op de pagina. | feit (DERDEN) | hoog | artikelen 157, 397, 238 |
| A9 | Changelog onderaan, laatste 1.2.19, klopt met live. Japanse "1 体は6つから8つ" bij 1.2.16 staat ook in de Engelse 1.2.16 op Gumroad en Superhive. | feit | hoog | curl gum en sh |
| A10 | Superhive "After you buy" neemt de oude zin over: "can not be enabled at the same time. Disable the free one first". Docs en Gumroad zeggen nu: Pro zet de gratis versie zelf uit. Tegenstrijdig, niet schadelijk. | feit | hoog | docs "Free and Pro together" |
| A11 | "12 months of updates" staat in de licentietekst voor alle winkels. Op Superhive is dat het beleid; op Gumroad, itch en BOOTH staat het nu nergens (daar: "free update"). Nieuwe belofte zonder afspraak of werkwijze. | feit | midden | besluit Thijs |
| A12 | Zin 2 en "Figure from rig" in de tekst: "a ball joint at the shoulders, hips and neck" en "at every elbow and knee". Bij VRoid zijn de heupen een scharnier en gewrichten kunnen afvallen; dat staat verderop eerlijk, maar de belofte bovenaan is ruimer dan getest. "Turn any rigged character" is de zin van Thijs zelf. | feit | midden | docs, "Good to know" |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Licentie, Studio-regel:** "Studio does not let you sell Click Joints itself as your product" en in het Japans nog sterker "Click Joints 本体を自分の製品として…販売することはできません" ("je kunt Click Joints zelf niet verkopen"). GPL-3.0 §4 staat iedereen toe kopieën te verkopen ("You may charge any price or no price for each copy"), mits met bron, en §10 verbiedt extra beperkingen. De Japanse zin is dus onjuist; de Engelse leest als een verbod. Tegenstrijdig met de eigen openingszin "nothing on this page takes that away". Alleen "under our name" (naam en logo) is te verdedigen. | feit | hoog | regel 5 eerlijk; opdracht "geen juridische belofte die niet klopt" |
| B2 | **Licentie, Free-regel:** "Free: try it, and use it for your own projects" (JP: お試しと、ご自分の制作に) wekt de indruk dat de gratis versie niet commercieel mag. De gratis versie is GPL van Blender Extensions zonder extra afspraak; wat je ermee maakt mag je verkopen. | feit | hoog | regel 5 |
| B3 | **Personal "Please do not sell":** als verzoek met een Studio-route is het te verdedigen (GPL §2: uitvoer valt niet onder de GPL, onbeperkt draaien; een verbod kan niet). Maar de variantbeschrijvingen op Gumroad (1a) en Superhive (2a) zeggen hard "Not for selling what you make." Dat is een verbod, geen verzoek, en botst met de licentietekst. | feit | hoog | regel 5; opdracht licentie |
| B4 | **BOOTH, avatarmakers:** "アバター制作者の方へ：ご自分のアバターの購入者に、プリントできる可動フィギュアを特典として用意できます" staat direct onder de licentieregels. Een figuur als extraatje bij een betaalde avatar is commercieel gebruik; bij Pro (¥3,000) staat er net "販売しないでください". Zonder "Studio" erbij spreekt de kaart zichzelf tegen. Deze zin staat niet in de Engelse bron. | feit | hoog | regel 5; opdracht "geen beweringen die in het Engels niet staan" |
| B5 | Geen print-beweringen ("print tested", "we printed", プリント済み): GEZIEN, niets gevonden. "Print the Fit test strip first" is een aanwijzing. "so the magnet presses in" komt uit de docs (ontwerpbedoeling). | feit | hoog | regel 5 |
| B6 | Geen AI in titels; itch AI Disclosure blijft. GEZIEN. | feit | hoog | regel 5 |
| B7 | Persoonsgegevens: alleen thijs@dortus.com (bedrijfsadres) en de GitHub-loketlink die al live staat. `check.py` op het bestand: "Controle openbare repo: OK". | feit | hoog | regel 2 |
| B8 | Cijfers met GEZIEN/DERDEN/GOK: aanwezig bij live prijzen, koers, affiliate en effect op verkoop (GOK). | feit | hoog | regel 5 |
| B9 | 動作環境 "Blender が動く Windows・macOS・Linux" staat niet in de Engelse bron. Het manifest heeft geen platform-beperking, dus waarschijnlijk juist, maar of macOS getest is weet ik niet. | vermoeden | midden | "beloof niet meer dan getest is" |
| B10 | VRM 0.x en 1.0: de tekst is eerlijk (geen eigen VRM-import, 1.0 niet apart nagekeken). Welke VRM-versie de geteste VRoid-voorbeeldavatars hadden, staat nergens in de repo (grep op VRMC_vrm/specVersion: niets). De kop "0.x と 1.0 について" suggereert dat 0.x getest is. | feit | midden | bestand van de testavatar |

Japans (4b), los: natuurlijk en correct op een paar plekken na. "ボールジョイントとピンジョイントを1つずつ配置" kan gelezen worden als "één kogel en één pen"; bedoeld is "één voor één" (1か所ずつ). "フィットの色" is stroef (フィット判定の色). De upgrade-regel noemt geen bedrag en zegt niet dat het een Gumroad-code in dollars is. Verder klopt het met de Engelse bron en met 4c, behalve B1 (sterker dan het Engels) en B4 (staat niet in het Engels; 4c zegt wel "de alinea voor avatarmakers").

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Eerste scherm Gumroad: film, droomzin, één-knop-zin. Dat verkoopt, veel beter dan "Rig in. Joints out." met drie changelog-blokken. | zo laten | klein |
| C2 | "Free, Pro or Studio?" is proza, geen tabel; de Free-alinea komt eerst en is even lang als Pro. Op een Pro-pagina trekt dat naar gratis. | drie korte opsommingen, Pro eerst of Free in één regel | klein |
| C3 | Stappenblok zegt niet hoe je 30 cm maakt (A4). | "select the rig, press S and type the factor; the panel shows the height" | klein |
| C4 | De pagina is lang (±60 regels). "What you get" herhaalt "Built for real 3D printers" en "From rig to a figure" (Figure from rig drie keer uitgelegd). | één van de drie blokken weg | klein |
| C5 | Studio-koper ziet niet in één oogopslag wat hij mag. De licentietekst staat onderaan. | één regel direct onder de Studio-zin: "Selling figures on Etsy or taking commissions? That is Studio." | klein |

## Deel C: is het goed genoeg?
Alleen tekst; geen hoofdbeeld, dus geen blinde test nodig. Vergeleken met https://superhivemarket.com/products/auto-rig-pro (stoelen-tiers, licentie apart).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Droomzin bovenaan, eerlijke stappen, techniek met getallen. Duidelijker dan de tiers van Auto-Rig Pro, die alleen stoelen noemen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Ja voor Pro. Voor Studio twijfel: de licentietekst spreekt zichzelf tegen (B1 tot B4) en een koper die over GPL leest, vraagt zich af wat hij voor $49 echt krijgt. |
| Zou Thijs er trots op zijn? | 7 | Na de licentiepunten wel; nu staat er een Japanse zin die juridisch niet klopt onder zijn naam. |

## Moet (blokkeert akkoord)
1. **Licentie, Studio-regel (B1):** de zin "Studio does not let you sell Click Joints itself as your product" en de Japanse "販売することはできません" vervangen door iets wat klopt met GPL §4 en §10, bijvoorbeeld: "Studio is about what you make, not about Click Joints itself. The code stays GPL: anyone may share or sell copies under the GPL, with the source. Our name and logo are not part of that." Japans gelijk trekken.
2. **Licentie, Free-regel (B2):** geen gebruiksgrens suggereren voor de gratis versie, bijvoorbeeld "Free: GPL, no extra terms from us."
3. **Variantbeschrijvingen Personal (B3):** op Gumroad (1a) en Superhive (2a) "Not for selling what you make." vervangen door de verzoekvorm uit de licentie, bijvoorbeeld "For your own figures and prints. Want to sell what you make? Choose Studio."
4. **BOOTH avatarmakers (B4):** de zin "アバター制作者の方へ…特典として用意できます" onder Studio zetten ("Studio なら…") of weghalen, en in 4c melden dat hij nieuw onder de licentie staat.
5. **Controle na plakken (A6):** regel 2 zoeken op `&quot;price_difference_cents&quot;:3000` (of eerst `sed 's/&quot;/"/g'`), anders faalt de controle na een goede plak.

## Kan (mag later)
- Stap 2: zeggen hoe je de avatar op 30 cm zet (rig selecteren, S, factor); Convert to mm geeft 160 mm, niet 300 (A4).
- Superhive "After you buy": de oude zin "can not be enabled at the same time" vervangen door de Gumroad-zin "just enable Pro, it turns the free one off" (A10).
- "12 months of updates" alleen op Superhive, of Thijs laten beslissen dat het overal geldt (A11).
- Zin 2: "every elbow and knee" en "hips" iets voorzichtiger, of "where it fits" erbij (A12).
- Japans: "1つずつ" wordt "1か所ずつ", "フィットの色" wordt "フィット判定の色"; upgrade-regel: "差額（US$30、Gumroad のコード）".
- 動作環境: "Windows・macOS・Linux" alleen als getest, anders "Blender が動く環境（Windows と Linux でテスト）" of wat echt getest is (B9).
- VRM: in de repo vastleggen welke VRM-versie de testavatars hadden; dan kan de kop "0.x" hard (B10).
- Pro eerst in "Free, Pro or Studio?", Free in één regel (C2); één van de drie Figure-from-rig-blokken weg (C4); Studio-voorbeeld "Etsy or commissions" direct onder de Studio-zin (C5).

## Nakeuring (de enige), wo 9 dec 2026, zelfde keurder
Alleen de 5 moet-punten opnieuw bekeken in `winkel/plak-studio-droom.md`.
Akkoord: ja

| Moet | Uitslag | Wat ik zag |
|---|---|---|
| 1 Studio/GPL-regel | opgelost | r. 46: alleen nog de naam ("please do not sell copies of the add-on under our name"), plus "anyone may share or sell copies under the GPL, with the source". Klopt met GPL §4 en §10. Japans r. 272 gelijk, "販売することはできません" is weg. |
| 2 Free-regel | opgelost | r. 43 "for anything the GPL allows", verkopen alleen nog als verzoek. Japans r. 269 gelijk. |
| 3 Personal-varianten | opgelost | r. 79 en r. 165 "Selling what you make? Please choose Studio."; "Not for selling" staat nergens meer. |
| 4 BOOTH avatarmakers | opgelost | zin staat nu in de Studio-regel (r. 271), de losse regel is weg. |
| 5 Controle | opgelost | r. 332 zoekt op `&quot;price_difference_cents&quot;:3000` (geeft nu 0, na de plak 1; nu staat er 4000, GEZIEN). |

Kan (nieuw, klein):
- Free r. 43 "the same GPL code" kan gelezen worden als "dezelfde code als Pro"; beter "GPL code" of "the free Click Joints, under the GPL".
- De zin voor avatarmakers staat alleen in het Japans; in de Engelse Studio-regel past "Avatar makers: offer a printable figure as a bonus to your buyers" erbij, zodat de bron gelijk is.
