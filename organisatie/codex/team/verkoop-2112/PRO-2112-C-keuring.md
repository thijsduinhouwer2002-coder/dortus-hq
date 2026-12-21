# Keuring PRO-2112-C keuzehulp, 21 dec 2026, keurder (Claude, los van de maker)
Wat ik keurde: `organisatie/codex/team/verkoop-2112/keuze.html` met controles in `keuze.md`; opdracht `organisatie/codex/aan-claude.md`, VERKOOP-DOOR, rij PRO-2112-C.
Bronnen live met curl gelezen op 21 dec: https://dortus.com/click-joints/docs/ (met vergelijkingstabel), https://dortus.com/avatar/free-kit/, https://dortus.com/click-joints/, en de Gumroad-productdata van click-joints-pro.
Akkoord: ja

## Punt 1: beweringen tegen de live bronnen: JA
| Bewering | Oordeel | Bewijs (live) |
|---|---|---|
| Gratis: ball and pin joints, one at a time, bend range in degrees | klopt | docs-tabel: "Ball and pin joints, one at a time, with bend range ... Yes Yes Yes"; free-kit: zelfde zin letterlijk |
| Gratis: geen scharnier met eindstop | klopt, niet beweerd voor gratis | docs-tabel: "Hinges with an end stop at elbows and knees No Yes Yes"; keuze.html noemt hinges met eindstop alleen bij Pro |
| 3D cursor op het gewricht, zelf plaatsen | klopt | docs: "Every joint is cut at the 3D cursor" |
| "This is what made the kit you downloaded" | klopt | free-kit: "Click Joints Pro placed all 9 joints of this kit with one button, Figure from rig" |
| Figure from rig: ball schouders en nek, heup ball of hinge, hinges met eindstop ellebogen en knieën | klopt | docs #from-rig: "ball joints at the shoulders and neck, at the hips a ball joint or a hinge ... hinges with an end stop at the elbows and knees" |
| Overgeslagen gewricht met reden, zelf plaatsen | klopt | docs: "a joint it skipped shows the reason"; free-kit: "a joint that doesn't fit is skipped, and Pro tells you why" |
| Personal: voor eigen figuren en prints | klopt | docs-tabel verkoopregel Personal: "No, for your own figures and prints" |
| Studio: zelfde download, commercieel, ook op commissie, tot 5 mensen | klopt | docs-tabel: "Yes, also on commission", "People Anyone 1 Up to 5"; Gumroad-optie "Studio (commercial licence, up to 5 people)" |
| Studio dekt de add-on, niet je avatar | klopt | click-joints: "Studio covers our add-on, not your avatar." |
| Upgrade later voor $30 | klopt | docs: "Email thijs@dortus.com with your order number and we send you a code to upgrade to Studio for the difference ($30)" |
| 14 dagen geld terug, eenmalig, Pro 1.x updates op Gumroad | klopt | click-joints: "Pay once, no subscription. All Pro 1.x updates and a 14-day money back guarantee on Gumroad." |
| Gratis en licentie | eerlijk | docs-tabel gratis: "GPL code; if you sell, we'd be glad if you chose Studio". keuze.html beweert nergens dat verkopen met gratis verboden is |

## Punt 2: links, Gumroad-optie, utm: JA
| Link | HTTP (curl -L) | Optie volgens live productdata (zelfde regel als toets_licentiekeuze.py: option-id tegen props.product.options) | utm |
|---|---|---|---|
| Blender Extensions | 200 | n.v.t. | utm_source=dortus-free-kit |
| docs#place | 200, anker bestaat ("Place joint, big button in step 2") | n.v.t. | geen (eigen site) |
| Pro Personal | 200 | 1mHrvgaPRTHFGYM4QWZSCA== = "Personal" (+0), quantity_left None | dortus-free-kit / free-kit / gratis-kit-d |
| docs#from-rig | 200, anker bestaat | n.v.t. | geen |
| Studio | 200 | Lzd8uGgbNKd3Wcu8rV1RBQ== = "Studio (commercial licence, up to 5 people)" (+3000 cent) | idem plus utm_content=studio |
Supporter-optie (quantity_left 0) wordt nergens gebruikt. Product native_type digital.
Kanttekening: de links delen hun utm met de live free-kit-pagina, dus verkoop via deze keuzehulp is niet los te meten. Voor een intern voorbeeld goed; zie moet-voorwaarde hieronder.

## Punt 3: geen verboden beloftes: JA
Gezocht op "we print", "it clicks", "flawless", "perfect", AI, aantallen gewrichten: niets gevonden. Wel "14-day money back guarantee", dat is een live winkelvoorwaarde en geen kwaliteitsbelofte. "No Blender experience needed" staat live en mag volgens CLAUDE.md.

## Punt 4: herkenbare situaties, eerlijk naar de juiste keuze: JA
Drie situaties in koperstaal ("try a joint or two", "my own avatar, for myself", "sell ... or take commissions") passen één op één op de drie kolommen van de docs-tabel. Niet sturend naar duurder: situatie 1 raadt gratis echt aan, Studio komt alleen bij verkopen, en de upgrade later voor $30 haalt de druk weg om nu al Studio te nemen. Niet sturend naar goedkoper: verkopers krijgen Studio en de waarschuwing over de licentie van hun avatar.
Kleine zwakte: situatie 1 zegt niet dat ellebogen en knieën met eindstop gratis niet kunnen; wie een buigbare knie wil, ontdekt dat pas later.

## Punt 5: zelfstandig HTML, 390 px: JA
Geen `<script>`, geen `<link>`, geen @import, geen externe CSS of fonts (system-ui). `meta viewport` aanwezig. Enige breedte is `max-width: 760px` met `padding: 0 1rem`; geen vaste breedtes, knoppen zijn inline-block en lopen door op smal scherm. Op 390 px leesbaar.
`python organisatie/controle/check.py`: "Controle openbare repo: OK".

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 8 | drie situaties, één keuze per blok, prijs in de kop; linktekst "docs, step 2: Place" kan verwarren omdat de docs ook "Step 1: Place" hebben |
| Eerlijkheid | 9 | elke zin heeft een live bron-zin; GPL-kant van gratis netjes niet verdraaid |
| Verkoopkracht | 8 | Pro-knop met voorselectie, prijs, geld-terug en "this is what made the kit" als bewijs; geen beeld van het resultaat en de knoppen zijn alleen omlijnd |

## Moet
- Geen blokkade voor dit interne voorbeeld.
- Voorwaarde vóór elk gebruik buiten de repo: eigen `utm_content` per knop (bijv. keuzehulp-free, keuzehulp-personal, keuzehulp-studio), anders telt de verkoop mee bij de free-kit-pagina. Dan opnieuw keuren, want dat valt onder plaatsen en meten.

## Mag
- Situatie 1 één bijzin: "Knees and elbows that bend one way and stop are a Pro hinge."
- Linktekst "docs, step 2: Place" vervangen door "docs: Place joint".
- Bij de upgrade "email us your order number" erbij, zoals op de site.
- Pro-knop gevuld maken (hoofdkeuze voor deze doelgroep), en een klein beeld van het kitfiguur bovenaan.

Eindoordeel: AKKOORD (intern voorbeeld; buiten gebruik pas na eigen utm en nakeuring).

## Nakeuring PRO-2112-F (eigen utm_content per link), 21 dec 2026, zelfde keurder
Wat ik keurde: werkkopie van `keuze.html` tegen commit 5e0bdcead8; tabel PRO-2112-F onderaan `keuze.md`.
| Toets | Oordeel | Bewijs |
|---|---|---|
| Vijf links status 200 (curl -L) | JA | Blender Extensions, docs#place, Gumroad Personal, docs#from-rig, Gumroad Studio: alle 200 |
| Bestemming en anker ongewijzigd | JA | zelfde host en pad per link; ankers #place en #from-rig staan achteraan en bestaan in de live docs |
| Eigen utm_content per link | JA | keuze-free, keuze-place, keuze-personal, keuze-fromrig, keuze-studio; docs-links ook utm_source dortus-free-kit, medium free-kit, campaign gratis-kit-d |
| Gumroad-optie nog juist | JA | option-id tegen props.product.options van de live pagina: 1mHrvgaPRTHFGYM4QWZSCA== = Personal, Lzd8uGgbNKd3Wcu8rV1RBQ== = Studio (commercial licence, up to 5 people) |
| Tekst ongewijzigd | JA | md5 van het bestand met lege href's gelijk aan 5e0bdcead8; git diff: 5 regels, alleen href's |
| check.py | JA | "Controle openbare repo: OK" |
Opmerking (geen moet): de Free-link heeft alleen utm_source en utm_content, zonder medium en campaign; dat was al zo en is voor de telling per link genoeg. De mag-punten uit de eerste keuring staan nog open.

Eindoordeel nakeuring: AKKOORD. De moet-voorwaarde voor gebruik buiten de repo is ingelost.
