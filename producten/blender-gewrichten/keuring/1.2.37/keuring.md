# Keuring Click Joints Pro 1.2.37 (testversie), 1 jan 2027, aparte keurder
Wat ik keurde: df6b57af2a..60956b9afc, zip /tmp/f/p66.zip, eigen proeven in /tmp/k37 (Blender 5.3.0)
Akkoord: nee (de regel zelf helpt echt, maar twee bestaande toetsen zijn rood en het bewijs kan stil goed zeggen)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Een bestaande toets verliest een heup. Blok "dijen tegen elkaar en krappe ellebogen: ook een heup" gaf in alle eerdere logs die ik vond 7 gewrichten met Right hip, met p66 zijn het er 6 zonder heup (/tmp/f/v66meer.log). | Feit | Hoog | Die log, tegen v646.log en de GitHub-logs |
| A2 | De oorzaak van A1 is niet bekend. Hetzelfde figuur los gedraaid geeft met p66 wel 7 gewrichten met Right hip, met dicht_op aan en uit (/tmp/k37/dij_aan.log, dij_uit.log). In de hele toets kiest de heup eerst 8,0 mm, los 7,0 mm. Er blijft dus iets hangen uit een eerder figuur, of de uitkomst is wankel. | Verschil feit, oorzaak vermoeden | Hoog / laag | Hele toets nog eens met dicht_op vast op uit, en instellingen vlak voor dit blok naast een verse start leggen |
| A3 | De hele toets is klaar: 2 FOUT (A1 en deze). Blok 6 "korte bovenarm: de elleboog stopt bij 90" is rood: de elleboog haalt nu 135. Dat is beter voor de koper, de eis is verouderd. | Feit | Hoog | v66meer.log |
| A4 | De draaiproef meet echt: in kunstproeven geeft een kogel in de weg False en een weggehaalde eindstop False, ook in een scene in meters. In de toetspoppen worden de scharnieren gevonden en gemeten. | Feit | Hoog | /tmp/k37/p66.log |
| A5 | heel() zegt True zonder te meten als geen scharnier past. Nagespeeld: deel onzichtbaar, scharnierlid heet A, of cj_snijpunt 1 mm anders. In mijn echte runs kwam dit niet voor. | Gedrag feit, in de echte knop vermoeden | Hoog / laag | Tellen hoeveel scharnieren gemeten zijn, nul of te weinig is False |
| A6 | Achterstop weg (knie knikt naar achteren) geeft ook True. De proef draait alleen de buigkant op. | Feit | Hoog | Kunstproef in p66.log |
| A7 | Een groot vlak dwars door de baan, met alle hoekpunten buiten de bol, wordt niet gezien. | Feit in kunstproef, zeldzaam op gewone meshes | Hoog / laag | _bij op doorsnijding met de bol laten kiezen |
| A8 | Te dun op de proefpoppen: nee. Korte dij: kom tot knokkel 12,6 mm, kleinste doorsnede 119 mm2 (1.2.36: 122). Korte bovenarm: 9,9 mm en 105 mm2 (was 62). | Feit | Hoog | p66.log, p64.log |
| A9 | Te dun op echte figuren: nee. Big Vegas en Knight met p66: kom tot knokkel minstens 11,5 mm, kom tot sleuf minstens 10,4 mm. Dit is afstand langs de as, geen sterkte. | Feit | Hoog | /tmp/k37/real.py op de blends |
| A10 | De 2 mm is niet hard. dicht_op meet vanaf cj_snijpunt, het echte draaipunt ligt bij de elleboog 1,8 tot 2,7 mm verder. In het ergste geval blijft er geen wand over, en niets controleert dat. DICHT_WAND_MM is een GOK. | Verschil feit, gevolg vermoeden | Hoog / midden | Meten vanaf cj_scharnier_punt, plus minimale wand toetsen |
| A11 | dicht_op en kk_uit gaan altijd terug: na elke maat in de lus, en in finally van de knop bij een fout. | Feit uit de code, niet met een fout nagespeeld | Hoog | rig.py 1409 en 1837 |
| A12 | De uitkomst kan wijzigen voor figuren die al lukten, maar alleen als een kogel eerst op de afstand strandde. Poging 2 komt voor de kleinere kogels en voor de ronde van 90 graden. Te verwachten bij o.a. Seed-san, HVGirl, HairSample_Male, Michelle, Whiteclown, Bitmoji en AvatarSample. | Code feit, lijst vermoeden | Hoog / midden | Die figuren meten en bekijken |
| A13 | Echte figuren, 1.2.37 tegen eerder: Big Vegas 8 (p64: 6), Knight 8 (p61: 7), Meebit 6 (p58: 0, botnamen niet herkend). Knieen en ellebogen staan niet meer op 90. Big Vegas raakt wel eerder iets: ellebogen 112, knieen 105, en dat staat in het bericht. | Feit | Hoog | uit/P2-*-p66/log |
| A14 | De heupkogels van Big Vegas zijn 6,0 en 6,5 mm op een groot figuur. Kan zwak zijn. | Maat feit, zwak vermoeden | Hoog / laag | Print |
| A15 | Staartregel: geen gewoon skelet veranderd. Mixamo, Bone.001, gemengd met 20 procent Bone, kleine letters en genummerde Joint zijn gelijk. CamelBone gaat van 0 naar 9. | Feit | Hoog | /tmp/k37/n.py |
| A16 | Zip gelijk aan de commit (op versie en manifest na), versie 1.2.37. | Feit | Hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | toetsen_rig_armen.py: terecht, geen oprekken. Nog steeds dezelfde twee heupen met dezelfde graden, en knieen boven 130 in plaats van 90. | Feit | Hoog | Tests niet aanpassen om te slagen |
| B2 | De geslaagde krappe ronde (knieen blijven op 90 omdat de heup er een kogel door krijgt) wordt nergens meer echt gesneden. Blok 13 en figuur 42 toetsen alleen het terugzetten. Voor de ellebogen gebeurt hetzelfde zodra blok 6 wordt aangepast. | Feit | Hoog | Zelf getest |
| B3 | Blok "ook een heup" mag niet soepeler worden gemaakt om groen te worden. Daar verdwijnt echt een gewricht. | Oordeel | Hoog | Tests niet aanpassen om te slagen |
| B4 | Kern-toetsen 21 geslaagd, 3 overgeslagen. check.py goed. architectuur.md bijgewerkt. | Feit | Hoog | |
| B5 | rig.py is ver boven 400 regels (was al zo). | Feit | Hoog | Bestandslengte |

## Deel C
Niet beoordeeld: geen beelden bekeken. Geen cijfers gegeven.

## Moet
1. Zoek uit waarom "ook een heup" zijn heup verliest (A1, A2) en los dat op in de code. De toets blijft zoals hij is.
2. Blok 6 naar de strengere eis (135 graden), en de geslaagde ronde van 90 voor knie en elleboog apart toetsen, bijvoorbeeld met dicht_op uit (A3, B2).
3. heel() geeft False als een scharnier dat hij moest meten niet gevonden is (A5), met een toets.
4. toetsen_meer_figuren.py helemaal groen, daarna pas de testversie.

## Kan (wel voor uitbrengen)
1. Achterstop ook meten (A6).
2. Wand meten vanaf cj_scharnier_punt en een minimum bewaken (A10).
3. De figuren uit A12 en Ch14 meten en op beeld bekijken.
4. _bij ook grote vlakken laten meenemen (A7).
5. rig.py opdelen (B5).

## Niet gecontroleerd
Blender 4.2 en 5.2, Windows, Mac, een echte print, sterkte, Ch14 en HairSample_Male met p66 (liepen nog), de andere figuren uit A12, beelden van de uitkomst, Exploded view in een echte run, de extra rekentijd, de GitHub-run van deze commit.


## Antwoord van de bouwer (1 jan 2027, na de eerste keuring: nee)
- Moet 1: de heup viel weg bij voxel 1 mm omdat de lijmnaad van de andere heup 4 open randen gaf, ver van de naad (twee punten op dezelfde plek). `heup_lijm.las` voegt die samen. De toets is niet soepeler gemaakt.
- Moet 2: blok 6 eist nu 135; de rondes met ellebogen en knieën tot 90 worden apart getoetst met de nieuwe regel uit (`DICHT_WAND_MM` heel groot), in `toetsen_meer_figuren.py` en `toetsen_rig_armen.py`.
- Moet 3: `scharnier_heel.heel` geeft False als een scharnier dat te dichtbij zit niet te vinden is. Ook meegenomen uit "kan": achterstop, grote vlakken, en minstens 1,5 mm wand gemeten vanaf de echte draai-as (GOK).
- Zelf gevonden: Michelle ging van 9 naar 8, want de extra poging sloeg een heup over als de laatste plek een andere reden gaf. Hersteld, weer 9.
- Zelf gevonden: bij Meebit wijzen de botten omhoog, dan heet het onderbeen deel A. De strenge draaiproef vond het niet en weigerde (6 naar 4); in p66 telde dat stil als goed, precies punt 3 van de keurder. Nu meet hij ook deel A, met toets in blok 15.

## Nakeuring (1 jan, e50b1921): akkoord als testversie, nog niet uitbrengen

De keurder vond op de echte Meebit twee fouten. Antwoord van de bouwer:

- **Verkeerde deelnamen.** Het midden van het scheenbot lag bij botten die omhoog wijzen in de romp. Hersteld met `bot_midden` in rig.py. Toets `lange_botten` in `e2e/toetsen_rig_omhoog.py`: op e50b1921 zeven van de tien FOUT, nu 0. Op Meebit zelf nagekeken: romp, dijen en schenen heten goed.
- **Scharnierlijst per deel.** Een knie van het ene been stond op de scheen van het andere. Hersteld met `afstand.verdeel`, en `_bij_deel` kijkt alleen nog naar de afstand. Zelfde toets.
- Deze twee herstellingen zijn na de ene nakeuring gemaakt en dus alleen door de bouwer zelf getoetst.
- GitHub-run 53135586814 op 63ecc4a7: groen in Blender 4.2.23, 5.2.3 en 5.3.0. De 4.2-taak duurde 2 uur 54, de grens is 3 uur: vóór een volgende versie opdelen.
