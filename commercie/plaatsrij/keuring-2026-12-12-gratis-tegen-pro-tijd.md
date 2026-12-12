# Keuring gratis tegen Pro in tijd en klikken, za 12 dec 2026, aparte keurder (Claude)
Wat ik keurde: commercie/plaatsrij/2026-12-12-gratis-tegen-pro-tijd.md, met producten/blender-gewrichten/sneeuwbal/meet_gratis_tijd.py, de logs gratis.json, gratis.log en p/beeld.log in de scratchpad van de kapitein, en https://dortus.com/click-joints/docs/ (curl, stap 3)
Akkoord: nee (één moet-punt, klein; na die ene aanpassing ja)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | 8 van 9 klopt: gratis.json geeft "geplaatst": 8, nek drie keer CANCELLED (cursor 0, 30 en 50% langs het bot). | feit | hoog | gratis.json |
| 2 | Rekentijd gratis 56 s klopt: rekentijd_place_joint_s 56.4. Per gewricht klopt ook: schouders 1,8 en 1,7 s, heupen 2,2 en 2,5, ellebogen 5,4 en 5,2, knieën 12,3 en 11,9, nek 13,4 s. Make watertight 1,9 s (gratis) en 4 s (Pro): "2 tot 4 s" klopt. | feit | hoog | gratis.json, beeld.log |
| 3 | Pro: beeld.log toont "Click Joints Pro 1.2.24", "Figure from rig: FINISHED, 9 gewrichten, 222 s", "KLAAR: 9 gewrichten, 0 overgeslagen", model 300 mm. "A few minutes of waiting" (3,7 min) klopt. | feit | hoog | beeld.log |
| 4 | Versie gratis 0.1.9 klopt: blender_manifest.toml in g, g2, g3 en src zegt 0.1.9. Gratis eerst (json 11:39), Pro daarna (log vanaf 11:39:56): achter elkaar, niet tegelijk, klopt. | feit | hoog | bestandstijden |
| 5 | gratis.log toont geen geslaagde meting maar een Traceback (`gw.meld` bestaat niet), geschreven ná gratis.json (11:39:33 tegen 11:39:20). Dat is een latere poging om de weigermelding van de nek te lezen; de json komt van de run ervoor. Het script in de repo heeft die regel niet meer en schrijft precies dit json-formaat. De cijfers zijn dus te volgen, maar het log van de geslaagde run is weg en alle uitvoer staat alleen in de scratchpad. | feit (tijden), vermoeden (welke run) | midden | gratis.json en het log van de geslaagde run in de repo bewaren (geen persoonsgegevens) |
| 6 | **"placed 8 of the 9 joints by hand" klopt niet letterlijk.** Niemand plaatste met de hand: het script zette de cursor exact op de kop van het bot, met Axis op 3D cursor langs het bot. Een beginner zet de cursor met Shift + rechtsklik op het oppervlak, met Axis op View direction (de standaard, eigenschappen.py: default "KIJK"). De zin beweert een handtest die er niet was. | feit | hoog | zin aanpassen, zie moet 1 |
| 7 | Klikkentelling: de docs (stap 3, Free) noemen alleen "Shift + right click on the joint to put the 3D cursor there, then click Place joint. Do this for each joint." Dat is 2 per gewricht. De maker telt daarbij het deel kiezen (nodig na elke snede, het script doet het ook), het beeld langs het lid draaien (nodig omdat Axis standaard View direction is) en een keer kijken. ±6 per gewricht en ±51 samen is redelijk en eerder aan de lage kant. Maar het is een telling op papier, niet gemeten, en "clicks" telt ook cijfertoetsen mee. | vermoeden (redelijk) | midden | een proef met een mens die zijn klikken telt |
| 8 | Tijd 20 tot 30 minuten staat eerlijk als schatting in de zin ("our estimate for a beginner"), en de werkwijze staat als GOK in het bestand (2 min per gewricht, plus rekentijd, plus 3 tot 10 min voor de nek). Som klopt: 18 + 1 + 3 tot 10 = 22 tot 29. | feit | hoog | |
| 9 | De zin belooft niet dat Pro sneller rekent; het bestand waarschuwt er zelfs voor. Goed. Pro rekent 222 s tegen 56 s gratis; de zin zegt "a few minutes of waiting", dat is eerlijk. | feit | hoog | |
| 10 | Telling Pro: het bestand telt 2 (lijf aanklikken plus Figure from rig), de zin zegt "one click", terwijl bij gratis het deel aanklikken wel meetelt. Klein scheef. "One button" of "two clicks" is gelijk getrokken. | feit | hoog | |
| 11 | Reden van de nekweigering is niet gezien (alleen vermoeden: haar raakt de rug). Een beginner die met de hand op het oppervlak klikt kan een andere uitkomst krijgen. Daarom is "8 of 9" alleen veilig als "in our test", niet als "the free version can't do the neck". | vermoeden | midden | de nek met scherm plaatsen in 0.1.9 en de melding lezen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `python3 organisatie/controle/check.py`: "Controle openbare repo: OK". Geen persoonsgegevens. | feit | hoog | regel 2 |
| 2 | Geen "prints", geen "not print tested", geen bewering dat wij printten of dat het klikt. | feit | hoog | regel 5 |
| 3 | "Clicks" is hier muisklikken. Naast de naam Click Joints leest "about 50 clicks" en "one click" als muisklikken; "one click" is gewone winkeltaal. Niet verwarrend genoeg om te blokkeren. Wel: nergens "clicks into place" of zo ernaast zetten. | vermoeden | midden | regel "clicks" |
| 4 | Geen v1.3-functies, geen AI in titels; "Figure from rig" bestaat in Pro 1.2.24 (log). | feit | hoog | masterplan, regel 5 |
| 5 | Cijfers zijn gemerkt: meting GEZIEN, tijd beginner GOK met werkwijze. De klikkentelling staat in het bestand niet expliciet als GOK, wel met ±. | feit | hoog | GEZIEN/DERDEN/GOK |
| 6 | Bewijs staat alleen in de scratchpad ("niet bewaard"). Voor een openbaar cijfer onder de naam Dortus beter de json in de repo. | feit | hoog | eerlijk, na te gaan |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De lange zin is helder en eerlijk: gratis werkt, kost tijd; Pro doet het in één keer. Dat past bij de keus van Thijs (gratis niet slechter maken, verschil in tijd en gemak). | | |
| 2 | "8 of 9" zonder uitleg laat een gratis gebruiker denken dat de nek in gratis niet kan. Dat maakt gratis zwarter dan we weten (reden onbekend). | "(the neck needed a different spot)" of de 8 van 9 weglaten en "all main joints, one at a time" zeggen; of de reden eerst zien | klein |
| 3 | Korte versie "about 50 clicks for a full figure" is sterk en eerlijk; prima voor de winkel. | | |

## Deel C: is het goed genoeg? (tekstzin, kort)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau van de beste in de winkel? | 8 | Concreet getal naast een concreet getal, zeldzaam in add-on-winkels. |
| Zou ik kopen op basis hiervan? | 8 | Ja, als ik meer dan één figuur maak; 25 min tegen 1 klik is duidelijk. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk en zonder de gratis versie af te kraken, na moet 1. |

Japans: natuurlijk en beleefd genoeg. Twee keer "で" in "無料版で手作業で" loopt stroef, en "見ています" mag "見込んでいます" zijn. Voorstel (kan): 「VRoid のサンプルアバターで試したところ、無料版では関節を 1 か所ずつ手で入れる必要があり、9 か所中 8 か所に入りました。クリックはおよそ 50 回、初心者なら 20〜30 分ほどと見込んでいます（当社の目安）。Pro では Figure from rig のワンクリックで 9 か所すべてに入り、待ち時間は数分です。」 Let op: de JA-zin heeft dezelfde "手作業で…入れられました"-bewering als de EN-zin (moet 1 geldt ook hier).

## Moet (blokkeert akkoord)
1. "by hand" weg uit de EN- en JA-zin: de meting was een script, geen handtest. Bijvoorbeeld: "On the VRoid sample avatar, the free version places one joint at a time: in our test it placed 8 of the 9, with about 50 clicks, and our estimate for a beginner is 20 to 30 minutes. Pro placed all 9 with one button (Figure from rig), with a few minutes of waiting." JA gelijk aanpassen (手作業で入れられました weg, "試したところ" erbij).

## Kan (mag later)
1. gratis.json en het log van de geslaagde run in de repo bewaren (bijv. naast meet_gratis_tijd.py), zodat het GEZIEN-cijfer na te gaan blijft.
2. Pro-telling gelijk trekken met gratis: "one button" of "two clicks".
3. De nek met scherm plaatsen in 0.1.9 en de melding lezen; is het een fout in gratis, dan hoort die gemeld in de voorraad (repareren, Thijs: gratis niet slechter).
4. Klikkentelling in het bestand ook als GOK merken ("telling op papier, niet gemeten").
5. Japans: voorstel hierboven.
