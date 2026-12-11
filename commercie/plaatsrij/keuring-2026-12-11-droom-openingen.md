# Keuring droom-openingen Pro-pagina's, vr 11 dec 2026, keurder (Vindbaar-keuring, losse agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-droom-openingen.md` (E1, E2, S1, S2) en de niet-gecommitte diff in `scratchpad/site-eerlijk` (avatar/index.html, click-joints/index.html, op HEAD 3767608).
Akkoord: **ja mits** (twee moeten, allebei op BOOTH; E1, S1 en S2 mogen zo)

## Wat ik met curl GEZIEN heb (vr 11 dec)
- Gumroad /l/click-joints-pro, Superhive /products/click-joints-pro, itch /click-joints-pro: de drie te vervangen alinea's staan er woord voor woord, van "Your own character, standing on your desk, in any pose you like." tot "...import your character, click Figure from rig, export STL.". Direct eronder op alle drie: "Mixamo or VRChat FBX? ... not yet on an avatar bought from BOOTH."
- Twijfelblok met "9 of 9 joints ... Mixamo rig 7 ... only the two elbows": Gumroad en itch direct onder de VRChat-zin; Superhive verderop (na de VRM-stappen), maar wel op de pagina. Licentieblok met "Your character is your part ... You still need the right to print and sell the character itself" staat op alle drie.
- BOOTH 9296907.json, veld description: 5923 tekens; begin- en eindzin van de wissel staan er woord voor woord. Na de wissel 5931 tekens (Python len, zelf nagerekend), onder 6000. Twijfelblok (9つの関節すべて, Mixamo 7つ, 両ひじの2つだけ) en "BOOTHで購入したアバターでは、まだテストしていません" blijven.
- dortus.com/avatar/ en /click-joints/: live gelijk aan HEAD van site-eerlijk (diff leeg); de oude lede-zinnen staan er woord voor woord. Op /avatar/ blijven "9 of 9 joints", Mixamo 7 met heupen overgeslagen, en de VRChat-testzin. Op /click-joints/ blijven het blok "In short", "VRoid sample avatar: 9 of 9", "Mixamo rig: 7 joints, hips skipped" en "neck and both shoulders as ball joints (±20°)".
- HTML-diff: 2 regels in avatar, 1 regel in click-joints (4 eruit), alleen tekst binnen bestaande `<p>` en `<li>`, geen tags geraakt, niets kapot.
- `check.py` op de kaart: OK.

## Deel A: klopt elke bewering?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Bend the knees / elbows: scharnieren met eindstop (`rig.py` kop, `figuur.py` regel 6). Klopt. | Feit | hoog | |
| A2 | Raise an arm: schouder is een kogel, maar gemeten ±20 tot ±25 graden (KAART #953, #1137; /click-joints/ zegt zelf ±20°). Arm een stukje heffen klopt; "arm boven het hoofd" zou niet kloppen. De tekst zegt dat niet. | Feit | hoog | |
| A3 | Turn the head / 首をかしげる: nek is een kogel, standaard in Figure from rig (`rig.py` regel 4-5). Op sommige avatars valt de nek weg (AvatarSample_F, Shino: KAART #932, #1123); het twijfelblok dekt dat. | Feit | hoog | |
| A4 | "Click one button": Figure from rig; laden en exporteren staan er als aparte stappen bij. Zelfde niveau als de oude zin "click Figure from rig". Bij VRM komen er nog stappen bij (hernoemen, Bone Dir, schalen, Make watertight), die staan lager op de pagina. | Feit | hoog | |
| A5 | "Free: one joint at a time", "shows how far each ball joint bends": gratis heeft `gradenboog.py` en "bend range in degrees" in de winkeltekst. Klopt. | Feit | hoog | |
| A6 | Geen bewering dat wij printten of dat het klikt; "the parts you print can move" is wat het product doet. Niets uit v1.3, geen nieuwe cijfers, geen AI in titels; "made in tools like Meshy or Tripo" mag. | Feit | hoog | |
| A7 | "leave it on your desk in the pose that is so them" suggereert dat de print zijn stand houdt. Dat hangt af van de speling en is niet door ons geprint. Beeldtaal, geen harde belofte; de Fit test strip staat lager. | Vermoeden | midden | een echte print die zijn stand houdt |
| A8 | /click-joints/: de kaart zegt dat "8 richtingen" in "In short" blijft staan. Dat klopt niet: "in 8 directions" en "before the parts collide" staan alleen in de lede die weggaat. Niets oneerlijks valt weg, wel een technisch verkoopargument. | Feit | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | BOOTH: 球体関節 komt in de hele beschrijving maar één keer voor, in de alinea die weggaat (geteld). Na de wissel is het zoekwoord van de BJD-doelgroep weg van de pagina. Ook "VRoid（.vrm）" staat alleen daar. | Feit | hoog | vindbaarheid, BJD is een doelgroep (CLAUDE.md) |
| B2 | BOOTH: "自分用にも、そのアバターの持ち主へのプレゼントにも" botst met de eigen licentieregel op dezelfde pagina: Pro = "1人で、ご自分で楽しむフィギュアやプリントに". Een cadeau aan een ander is niet "zelf genieten". Daarnaast: de opening zegt "あなたのキャラクター", dan is "de eigenaar van die avatar" jijzelf; en bij een gekochte avatar moet de vriend het modelbestand aan jou geven, wat de meeste BOOTH-avatarvoorwaarden (VN3 e.d.) verbieden. Japanse VRChat-kopers lezen hier scherp op. | Feit (botsing), vermoeden (VN3 per avatar) | hoog / midden | eerlijk, geen belofte die we niet kunnen doen |
| B3 | Engels: "as a gift for the friend behind the avatar" bij Pro Personal ("for one person and your own figures and prints. Please do not sell"). Een cadeau is geen verkoop, dus niet strijdig met de Engelse tekst. Wel hetzelfde punt over het recht op andermans (gekochte) avatar; op Gumroad, Superhive en itch staat de regel "You still need the right to print ... the character itself" verderop, op /avatar/ staat alleen de makersregel ("Only for avatars you made yourself or whose licence allows it"). Geen harde belofte. | Feit | midden | eerlijk |
| B4 | 9 van 9 VRoid en Mixamo deels blijven waar en vindbaar op alle zes pagina's (zie GEZIEN). | Feit | hoog | |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | E1: "In your hand", "Pick it up", "Finally something you can hold": drie keer vasthouden in vijf alinea's. | Eén van de drie schrappen, bv. "Pick it up." | klein |
| C2 | E2: "Rig in. Joints out." staat nu zonder de Japanse uitleg (リグを読み込めば、関節はおまかせ。) die er stond. | Uitleg terugzetten achter de Engelse zin. | klein |
| C3 | Japans leest verder natuurlijk: "画面の中にしかいません", "いちばんその子らしいポーズで、机に飾れます" zijn goed. "やっと、手で持てる。" is kort maar werkt. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau van de beste in de winkel? | 8 | Opening verkoopt nu een gevoel in plaats van een lijst; vergelijkbaar met hoe Cults/Etsy-figuurverkopers openen. Geen hoofdbeeld, dus geen blinde test nodig. |
| Zou ik kopen op basis hiervan? | 8 | De droom staat bovenaan en de eerlijke testzinnen staan er direct onder. |
| Zou Thijs trots zijn? | 8 | Ja, zodra BOOTH zijn zoekwoord en een kloppende cadeauzin heeft. |

## Moet (blokkeert akkoord)
| # | Waar | Wat |
|---|---|---|
| M1 | E2 BOOTH | 球体関節 terug in de nieuwe opening, bv. "...3Dプリント用の可動フィギュア（球体関節）にするBlenderアドオン". Tellen blijft onder 6000. |
| M2 | E2 BOOTH | De cadeauzin aanpassen zodat hij niet botst met "ご自分で楽しむ" en niet het printen van andermans avatar aanraadt. Simpelst: schrappen, of "自分用にも。" laten staan. Wil Thijs cadeaus wel toestaan, dan eerst de licentieregel aanpassen (besluit Thijs), daarna pas de zin. |

## Kan (mag later)
| # | Waar | Wat |
|---|---|---|
| K1 | E1, S1 | "the friend behind the avatar" vervangen door iets dat niet over andermans model gaat ("or as a gift for a friend"), of op /avatar/ een korte regel over het recht op het model toevoegen. |
| K2 | S2 | "in 8 directions" ergens laten staan (In short of features); de kaart klopt hier niet. |
| K3 | E1 | C1: één keer minder "vasthouden". |
| K4 | E2 | C2: Japanse uitleg van "Rig in. Joints out." terug; "VRoid（.vrm）" ergens laten staan. |
| K5 | alle | "leave it in the pose" is beeldtaal; als een koper een print toont die zijn stand houdt, die foto erbij. |
