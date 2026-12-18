# Keuring PRO-MELDING-1812 (terugvinden overgeslagen gewrichten), 18 dec 2026 13:46 NL, keurder-pro-melding
Wat ik keurde: organisatie/codex/team/pro-melding/terugvinden.py, proef.py, uitslag.txt (nog niet gecommit), tegen
producten/blender-gewrichten/click_joints/betaald/rig.py (regel 1110 tot 1422), rig_dicht.py, redenen.py, figuur.py,
heup_lijm.py, gewricht.py en gesloten.py. Zelf gedraaid: `python proef.py` geeft 9/9 GOED (exit 0). Daarnaast 9 eigen
randgevallen in mijn kladmap (niet in de repo), uitslag hieronder.
Akkoord: ja, als intern prototype (met de Moet-punten hieronder voordat het in Pro komt)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De schrijver is goed nagebootst: rig.py regel 1394 tot 1396 zet `"; ".join(overgeslagen)` op elk object met `cj_figuur == fig` en (`cj_deel` of MESH), ook verborgen tussendelen en het verborgen origineel. `_hoort_bij` doet precies dat. | Feit | hoog | |
| A2 | Oorspronkelijke reden per gewricht komt letterlijk terug, ook met "; " binnen de reden. Eigen proef met de echte zin uit redenen.py (`Neck (no room ... (it would be blocked); place it by hand); Left shoulder (y)`) geeft 2 items met de volledige reden. | Feit | hoog | |
| A3 | Ontbrekend rapport (geen sleutel) en nul meldingen (lege tekst) worden goed gescheiden (proef 3 en 4). Een figuurnaam die niet bestaat geeft ook "ontbreekt", niet "figuur niet gevonden". | Feit | hoog | |
| A4 | Geen dubbeltelling: rapporten worden per tekst samengenomen (proef 1 en 5). `op_delen` telt het verborgen origineel en Shift+D-kopieën mee, maar wordt niet getoond. | Feit | hoog | |
| A5 | Testdata G is geen letterlijke uitvoer van de huidige rig.py: `(it would be blocked);)` kan niet uit `leesbaar()` komen, dat altijd `; place it by hand` erachter zet. De kit-straat heeft de tekst onderweg veranderd. Proef 2 toetst dus een bewerkte zin; mijn proef A2 dekt de echte zin wel. | Feit (zin), vermoeden (waar het wegviel) | hoog / midden | bouw.py van de kit-straat nalezen op een vervanging van "place it by hand" |
| A6 | `item()` splitst de naam op de eerste " (". Een losse-stuk-melding gebruikt de objectnaam (`f"{o.name} ({LOS_TEKST})"`, regel 1387). Heet de figuur bijvoorbeeld `Avatar (VRoid)`, dan wordt de naam "Avatar" en de reden `VRoid) chest (...`. Eigen proef met `Body (1) chest (a loose piece)` gaf ('Body', '1) chest (a loose piece'). | Feit | hoog | |
| A7 | Losse-stuk-meldingen (LOS_TEKST) staan in dezelfde lijst als gewrichten, met een deelnaam als "gewricht". Het prototype toont ze als gewricht. Klopt met de tekst, maar een paneel moet ze apart zetten. | Feit | hoog | |

## Hoofdvraag: verouderde meldingen
| # | Geval | Wat er gebeurt met cj_rig_overgeslagen | Vangt het prototype het? | Feit of vermoeden | Zekerheid |
|---|---|---|---|---|---|
| V1 | Undo (Ctrl+Z) | Eigenschap is ID-data en gaat mee terug met de rest; tekst en delen blijven gelijk. Geeft de knop CANCELLED (niets gelukt), dan komt er geen eigen undo-stap, maar Ctrl+Z gaat terug naar de stand ervoor, dus ook consistent. | niet nodig | Vermoeden (Blender-gedrag, niet in Blender getest) | midden |
| V2 | Place figure joint met de hand na de run | Nieuwe delen komen uit `objects.new` (gewricht.bak) en krijgen `cj_figuur` maar GEEN `cj_rig_overgeslagen`; het verborgen oude deel en de andere delen houden de oude tekst. Het record heet dan `"Shoulder"` (figuur.py regel 141: `naam = naam or preset_naam`, execute geeft geen naam mee), niet `"Left shoulder"`. | Half: `nu_geplaatst` mist het (eigen proef: geen waarschuwing). Wel de waarschuwing "2 delen zonder rapport". Die zegt niet welk gewricht verouderd is. | Feit | hoog |
| V3 | Place joint uit de kern (gratis knop) op een deel | Nieuwe delen krijgen geen `cj_figuur` (gewricht.py zet alleen cj_bron e.d.); ze vallen buiten de figuur. De oude tekst blijft op de rest staan. | Nee: geen enkele waarschuwing, de lijst blijft "meldingen" | Vermoeden (gegevens-dict niet helemaal gelezen) | midden |
| V4 | Shift+D | Kopie neemt de tekst over, zelfde tekst. | Ja, telt één keer (proef 5) | Feit | hoog |
| V5 | Delen verwijderen | Tekst blijft op de overige delen en op het verborgen origineel; niets veranderd aan de inhoud. Zijn alle zichtbare delen weg, dan toont het prototype nog het rapport van het verborgen origineel. | Nee, maar geen echte fout | Feit | hoog |
| V6 | Tweede Figure from rig op een deel | `figuur_naam` geeft dezelfde `cj_figuur`, en de schrijver overschrijft ALLE objecten van die figuur in de scène, ook delen van de vorige run. Twee rapporten op één figuur ontstaan in één scène dus bijna niet; proef 7 toetst een geval dat vooral bij een delen uit een ander bestand of een andere scène voorkomt. Wel: de lus in rig.py slaat al geplaatste gewrichten niet over, dus die worden opnieuw geprobeerd en komen waarschijnlijk als "too close" in het NIEUWE rapport. `nu_geplaatst` noemt dat dan "melding verouderd", terwijl het rapport vers is. | Vals alarm in tekst | Feit (overschrijven), vermoeden (too close) | hoog / midden |
| V7 | Make watertight-kopie | Kopie komt uit `objects.new` zonder eigenschappen en krijgt een nieuwe figuurnaam (`<naam>_gesloten`). Het oude rapport blijft op het verborgen origineel onder de oude naam. rig_dicht haalt bij de automatische tweede ronde beide sleutels van de bron weg (regel 23). | Ja, per figuurnaam gescheiden (proef 8) | Feit | hoog |
| V8 | Opslaan en heropenen | ID-eigenschap blijft in het .blend-bestand, voor altijd, zonder tijd of runnummer. Ouderdom is niet te zien. | Nee | Feit | hoog |
| V9 | Splitsen bij ongebalanceerde haakjes | Een extra ")" gaat goed (diepte op 0 geklemd). Een "(" zonder ")" in één reden of objectnaam plakt ALLE volgende items aan dat item vast (eigen proef: 2 items worden 1). Huidige vaste redenen zijn gebalanceerd; vrije teksten (`cj_weigering` van het scharnier, objectnamen) niet gegarandeerd. | Nee | Feit (gedrag), vermoeden (kans) | hoog / laag |
| V10 | Gewrichtsnamen met " · " | `geplaatst` wordt geknipt op de eerste " · ". Gewrichtsnamen uit rig.py zijn "Left shoulder" e.d. zonder " · ", dus geen probleem. In Pro zou je beter `rec["naam"]` direct gebruiken in plaats van de samenvattingsregel te knippen. | n.v.t. | Feit | hoog |

Conclusie verouderd: het grootste echte geval is V2 en V3 (met de hand verder werken na de run), en juist daar vangt de naamvergelijking het niet. De waarschuwing "meerdere rapporten" gaat over een geval dat in één scène zelden voorkomt (V6), en `nu_geplaatst` geeft vals alarm bij een tweede run.

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen productcode veranderd, los in eigen map. | Feit | hoog | alleen schrijven waar je mag |
| B2 | Bestanden 112 regels elk, ruim onder 400. | Feit | hoog | bestandsgrootte |
| B3 | Proef is niet aangepast om te slagen; verwachtingen volgen de echte data. Wel: proef 2 rust op bewerkte data (A5) en proef 6 gebruikt de naam "Left shoulder", die Place figure joint nooit geeft (V2). Die proef bewijst dus een geval dat zo niet voorkomt. | Feit | hoog | tests eerlijk |
| B4 | Geen persoonsgegevens. Cijfers (9/9) zelf GEZIEN. | Feit | hoog | |
| B5 | Docstring zegt "rond regel 1394": klopt (1394 tot 1396). | Feit | hoog | |
| B6 | Kleine tekst: "0 verschillend rapport", "2 verschillend rapport" (meervoud). | Feit | hoog | nit |

## Deel C (kort, intern)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Nu leest niets in Pro `cj_rig_overgeslagen` (grep: alleen schrijver en de pop in rig_dicht). Een koper ziet de reden 3 seconden in de statusbalk en daarna nooit meer. Een vaste lijst "Still to place by hand: Left shoulder (reason)" in het paneel helpt echt. | Lijst in het paneel | midden |
| C2 | Toon alleen wat NU nog ontbreekt, niet wat ooit ontbrak. | Zie Moet 1 | midden |

## Moet (blokkeert bouwen in Pro) / Kan
Moet
1. Niet de oude tekst als waarheid tonen. Bepaal "nog niet geplaatst" live: gewrichten van de rig min de records in `figuur_gewrichten`, op sleutel plus kant (of plek), niet op naam. Toon de opgeslagen reden alleen voor wat dan nog ontbreekt. Dit lost V2, V3, V6 en V8 tegelijk op.
2. Laat Pro de lijst gestructureerd schrijven (JSON: naam, sleutel, kant, reden, soort gewricht of los stuk) naast de bestaande tekst, in plaats van de tekst terug te parsen. Dat haalt A6, A7 en V9 weg.
3. Proef 6 met de echte naam "Shoulder" uit Place figure joint, en proef 2 met de echte zin uit redenen.py.

Kan
1. Status "figuur niet gevonden" los van "ontbreekt" als er nul objecten zijn.
2. Waarschuwing "meerdere rapporten" laten vallen of zachter maken (zeldzaam in één scène).
3. Meervoud in de kopregel.

## Oordeel in 3 zinnen
Ja, dit is het waard om in Pro te bouwen: de reden staat nu alleen kort in de statusbalk en niets in Pro leest de eigenschap terug, terwijl een koper juist moet weten welk gewricht hij met de hand moet zetten en waarom. Bouw het niet als tekstparser maar als live vergelijking (rig min geplaatste gewrichten) met een gestructureerd opgeslagen reden. Het grootste risico is een verouderde lijst na handwerk: Place figure joint noemt het gewricht "Shoulder" en de kern-knop zet geen `cj_figuur`, dus het prototype blijft "Left shoulder overgeslagen" melden terwijl de schouder er staat, en dat kost vertrouwen bij precies de koper die zijn best doet.
