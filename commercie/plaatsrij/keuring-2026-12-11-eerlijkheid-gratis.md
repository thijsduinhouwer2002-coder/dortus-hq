# Keuring eerlijkheid gratis items Click Joints, vr 11 dec 10:37, keurder (los van Vindbaar)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-eerlijkheid-gratis.md` (plakregels P1 Gumroad, P2 BOOTH, P3 extensions.blender.org)
Akkoord: ja

Oordeel: **ja**. P1 en P2 mogen geplakt worden zoals ze er staan, P3 is een juist voorstel voor Thijs. Geen moet-punten. De kan-punten hieronder mogen later, of in dezelfde ronde als de plakker tijd heeft.

## Wat ik met curl GEZIEN heb (11 dec ±10:25 tot 10:37, gewone curl, niet ingelogd)
| Pagina | Wat er staat |
|---|---|
| booth.pm/ja/items/9296940.json, veld description | 1604 tekens. De zin "Click Joints Pro（有料）はリグを読み取り、ひじとひざにはストッパー付きのヒンジ、肩・股関節・首にはボールジョイントを配置します。" staat er precies één keer. Met P2 erin: 1632 tekens (Python len, zelf nagerekend). Fit test-link, "高さ約200 mm以上" en de slotjes-zin staan er. |
| duinhouwer8.gumroad.com/l/click-joints-free | "puts a hinge with an end stop at every elbow and knee, and a ball joint at shoulders, hips and neck: Click Joints Pro" staat er letterlijk. Bestand: één zip van 64.120 bytes (past bij direct-0.1.9). **Geen** slotjes-zin, **geen** Fit test-link, **geen** "about 200 mm". |
| extensions.blender.org/add-ons/click-joints/ | Kop "Click Joints Pro" met "Want the whole figure at once? Click Joints Pro takes your rigged figure and, with one button, cuts it into printable parts ... Knees and elbows get hinges that stop where your rig stops. It also makes a Fit test strip ..." en "Get Click Joints Pro on Superhive or Gumroad. This free add-on stays free and keeps working on its own." Websiteveld: dortus.com/click-joints. 886 downloads, versie 0.1.9. Vier beelden en de film bekeken (Read, en de film als 7 stilstaande beelden met ffmpeg): alleen functies van de gratis versie (bend range, fit ring, paneel, één kogel in de heup van een eigen figuur, houten pop met losse gewrichten). |
| thijs-dortus.itch.io/click-joints | "puts the joints in at the shoulders, elbows, hips, knees and neck. Knees and elbows become hinges that stop where your rig stops, or at a preset per body part." Klopt ook bij VRoid. Fit test-link, 200 mm en slotjes-zin staan er. Bestand click_joints_direct-0.1.9.zip. |
| extensions.blender.org/terms-of-service/ | "Last updated: 10 August 2026". 6.2 letterlijk: "The description and images on the platform should only showcase features that are available in the version that is available on the platform. Showcasing features from commercial versions will be considered an advertisement and is not allowed." 6.1 staat in de beschrijving alleen links naar "external funding platforms" toe, geen winkel. |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle drie "staat er nu"-zinnen staan echt live, woord voor woord (zie tabel boven). | Feit | hoog | curl hierboven |
| A2 | Heup klopt. `betaald/figuur.py` PRESETS: HIP is "BALL". `rig.py` r. 1275: lukt de kogel niet en heeft de rig voeten (`uit_voeten`), dan `heup_scharnier` (dij zwaait naar voren); lukt ook dat niet, dan een lijmnaad (`heup_lijm`). Commentaar #881: op alle drie geteste VRoid-avatars paste geen kogel. KAART r. 27: "heupen 0 tot 60". Dus "eerst kogel, terugval scharnier, bij VRoid een scharnier" is juist, en P1 en P2 gebruiken dezelfde woorden als BOOTH Pro (eerlijkheid-2 r. 39: "股関節はボールジョイント（VRoidでは前に振るヒンジ）"). | Feit | hoog | code en KAART gelezen |
| A3 | Kleine nuance: de terugval naar een scharnier geldt voor elke rig met voeten waar geen kogel past, niet alleen VRoid (Mixamo heeft ook voeten). "on VRoid avatars a hinge" is waar voor wat getest is, maar niet de hele regel. BOOTH Pro zegt het verderop preciezer: "入らないときは、脚を前に振るヒンジを試します". | Feit (code), gevolg vermoeden | midden | Een Mixamo-proef waar de heupkogel faalt |
| A4 | Lezing van 6.2 is juist; P3 (het hele Pro-blok weg, niets ervoor in de plaats) is het juiste voorstel. Een kortere Pro-zin of een winkellink valt ook onder "advertisement" (6.2) en is geen "funding platform" (6.1). Verder schendt niets op de listing 6.2: korte tekst, beelden, film en What's New tonen alleen gratis functies. | Feit | hoog | ToS en listing gelezen, beelden bekeken |
| A5 | De kaart zegt bij "Wat goed is": "Overal: slotjes-zin, Fit test-link, about 200 mm". Dat klopt niet: op Gumroad gratis staat geen van de drie, op extensions geen Fit test-link en geen 200 mm (slotjes horen daar terecht niet). Geen leugen op een pagina, wel een fout in de kaart en een gat voor de koper. | Feit | hoog | curl Gumroad gratis |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen nieuwe cijfers in P1, P2, P3. 1632 tekens is GEZIEN en klopt. | Feit | hoog | GEZIEN/DERDEN/GOK |
| B2 | Geen bewering dat wij printten of dat het klikt, geen VRChat-bewering, geen "standard Mixamo", geen meshhoogte, geen functie uit v1.3. | Feit | hoog | harde regel 5 |
| B3 | Geen persoonsgegevens. thijs@dortus.com is het zakelijke adres dat al op alle pagina's staat. | Feit | hoog | harde regel 2 |
| B4 | P3 past bij het masterplan (geen Pro op extensions.blender.org, regel 6.1 en 6.3) en wordt terecht aan Thijs gelaten (Blender ID). | Feit | hoog | harde regel 4 en 6 |

## Taal
- **P2 Japans:** "肩と首にはボールジョイント、股関節にはボールジョイント（VRoidでは脚を前に振るヒンジ）を配置します。" is goed Japans en loopt mee in de opsomming met "を配置します". Het woord ボールジョイント staat er twee keer kort na elkaar; dat is wat stijf maar duidelijk, en gelijk aan BOOTH Pro. Past in de alinea.
- **P1 Engels:** grammaticaal goed. "at the hips a ball joint" leest beter als "at the hips ball joints" (twee heupen, net als "ball joints at the shoulders"). Kan.

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Gumroad gratis zegt niets over de maat (200 mm) en heeft geen Fit test-link. Op itch staat al een koper (Everret, 3 dagen terug) die bij elke plek "Too thin here for a ball joint" krijgt; precies dat voorkomt de 200 mm-zin. | Zelfde twee zinnen als op itch toevoegen aan Gumroad gratis. | klein |
| C2 | itch gratis heeft twee Pro-alinea's na elkaar die hetzelfde zeggen ("Want a whole figure that moves?" en "Want your whole character as a poseable figure?"). | Eén Pro-alinea houden. | klein |
| C3 | Gumroad en itch gratis: "Pro does your whole rigged figure in one click (Mixamo, VRoid, Rigify and more)". In ronde 1 goedgekeurd en direct gevolgd door "Not sure Pro works on your character?", maar de Pro-pagina's noemen nu Mixamo 7 van 9 en bij een koper alleen de ellebogen. | Eventueel "places the joints on your whole rigged figure in one click" en de twijfelzin laten staan. Niet opnieuw openbreken zonder reden. | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Kleine, juiste tekstwissels; de pagina's zelf blijven zoals ze waren. |
| Zou ik het kopen op basis hiervan? | 8 | Eerlijker over de heup zonder de belofte te verzwakken. |
| Zou Thijs er trots op zijn? | 8 | Haalt een echt risico weg op extensions.blender.org (afkeuring of weghalen bij 886 downloads). |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
| # | Wat | Waar |
|---|---|---|
| K1 | Kaart verbeteren: "Overal" bij slotjes, Fit test en 200 mm geldt niet voor Gumroad gratis (en extensions). | kaart, regel 9 |
| K2 | Gumroad gratis: Fit test-link en "Works best on figures with separate arms and legs, at about 200 mm tall or more." toevoegen, zoals op itch. | Gumroad gratis |
| K3 | P1: "at the hips a ball joint" wordt "at the hips ball joints". | P1 |
| K4 | P1 en P2 eventueel preciezer zoals BOOTH Pro: "(a hinge that swings forward where no ball fits, as on VRoid avatars)" / "（入らないとき、たとえばVRoidでは脚を前に振るヒンジ）". Niet nodig voor akkoord. | P1, P2 |
| K5 | itch gratis: dubbele Pro-alinea samenvoegen. | itch gratis |
| K6 | Extensions zegt "Tested on Blender 4.2 LTS and 5.2 LTS", BOOTH en itch noemen ook 5.3. De e2e draait standaard op 4.2.23, 5.2.3 en 5.3.0, dus 5.3 mag ook op extensions. Geen fout, wel ongelijk. | extensions (Thijs) |
