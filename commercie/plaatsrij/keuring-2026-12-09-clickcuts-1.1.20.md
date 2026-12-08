# Keuring Click Cuts 1.1.20 uitbrengen (plaatsrij sectie 2), 2026-12-09, keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-09-clickcuts.md` sectie 2 (zip-instructie, uitbrengtabel, teksten Gumroad, itch.io, BOOTH), tak `clickcuts-dunne-wanden` commit f370914c, zip `scratchpad/zip120/click_cuts-1.1.20.zip`
Akkoord: nee

Moet (kort, beide klein):
- M1. Harde poort in de plaatsrij: niet plaatsen tot e2e in GitHub Actions groen is op f370914c (of de mergecommit) en `extension validate` op deze zip geslaagd is. Nu staat er alleen "start de workflow na de merge"; skill `uitbrengen` stap 2 zegt: groen op precies deze commit, anders stop.
- M2. BOOTH "更新情報" is niet plakklaar: de live beschrijving heeft geen kopje 更新情報. Zeg precies waar de regel komt (bijv. nieuw blok `■ 更新情報` boven `■ できること`), of laat hem weg.

Alles verder klopt: beloftes, Japans, zip-hash, oude zinnen.

Zelf gedaan (9 dec):
- `python3 -X utf8 -I e2e/test_logica.py` in de worktree: eindregel `[sj-logica] KLAAR 0 FOUT []`.
- Zip herbouwd: `git -c core.autocrlf=false archive f370914c producten/blender-splitser/split_joints`, ingepakt met Python zipfile zonder `__pycache__` en `winkel.txt`: 36 bestanden, geen CRLF, alle .py zonder syntaxfout. `cuts-zip-vast.sh inhoud`: eigen zip en de zip van de maker allebei `15a2aff95dd612dd30310a2a3980ca221b1add625505a52f6a5b3f52fe5447aa 36`. Manifest `id = "click_cuts"`, `version = "1.1.20"`, `binnenblok.py` zit erin. Zip van de maker 121.961 bytes, geen CRLF.
- origin/main sinds de aftakking: alleen `webtool/keuring/*` gewijzigd in `producten/blender-splitser`, geen botsing met `split_joints`.
- curl Gumroad `.json` (description_html), itch-pagina, BOOTH `items/9304014.json` (description), allemaal 9 dec.
- `check.py`: "Controle openbare repo: OK".

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | "we tested 2 and 3 mm", "two per cut", "8 pins (8 in inner bosses)", "outside stays": gedekt door de codekeuring van 8 dec (toetsen_naven 98 OK, helm r max 110,000, uitslagregel gezien) en de CHANGELOG-kop 1.1.20. De oude "2 to 6 mm" is weg (K5 opgelost). | Feit | hoog | |
| A2 | Uitslagregel: `splitsen.py` r. 452-454 bouwt "{} pieces, {} pins" + " ({} in inner bosses)", dus echt "4 pieces, 8 pins (8 in inner bosses), all fit". Tekst klopt. | Feit | hoog | |
| A3 | "Switch off Thin walls: add inner bosses in step 3 under More settings": het vinkje staat in `paneel.py` r. 170 in het blok "3  Joints and numbers", alleen bij pennen. De docstring van `paneel.py` zegt: "the four numbered steps folded under More settings". Klopt dus, uit de code, niet in Blender gezien. | Feit (code) | hoog | Paneel openen in Blender |
| A4 | "Bosses are for pins only, magnets get the glue note": `soort != "magneet"` en tooltip "Pins only, not magnets" (keuring A8, K4). | Feit | hoog | |
| A5 | Geen "klikt", geen "we printed", geen "not print tested". "so the parts line up and cannot turn" is een vormbelofte van twee pennen, geen printbelofte. | Feit | hoog | |
| A6 | "cosplay helmets" in de doelgroepzin: eerlijk als doelgroep, de functie is precies voor dunne schalen en de tekst zegt erbij wat getoetst is. Wel: getoetst op een kunsthelm (bol 220 mm) en een buis, niet op een echt helmmodel uit een winkel of spel. "masks and armor" is niet apart getoetst; het is dezelfde soort dunne schaal. | Feit | hoog | Een echte helm (bijv. de spelhelm uit de 1.1.17-toets) door Split to fit |
| A7 | Japans in het paneel: 6 nieuwe sleutels in `vertaal.py`, alle Engelse sleutels komen letterlijk in de code voor (`eigenschappen.py` r. 67-69, `splitsen.py` 454 en 472, `in_een_klik.py` 154, `binnenblok.py` 200). Toets "Japans 1.1.20" en de staarttoets voor `is_info` slagen. | Feit | hoog | |
| A8 | Japanse winkeltekst: natuurlijk en correct, zelfde betekenis als de Engelse Gumroad-vraag. Woorden gelijk aan vertaal.py (ボス, 内側, ピン穴, 切断面) en aan BOOTH ("2 mm" met spatie zoals "0.10 mm", 接着, Click Cuts が表示します zoals de huidige A). "これはピンの場合です。" is wat stijf maar juist. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Tabel is eerlijk: zegt zelf dat e2e in Actions op f370914c en `extension validate` nog niet gedaan zijn, en dat test_kern op 92db68a6 liep (f370914c raakt alleen vertaal.py, test_logica, CHANGELOG-kop). | Feit | hoog | eerlijk |
| B2 | Maar er staat geen stopregel: skill `uitbrengen` stap 2 eist groen op precies deze commit voor het uitbrengen. Zie M1. | Feit | hoog | uitbrengen |
| B3 | Cijfers met bron (GEZIEN, bronnen-tabel). Geen persoonsgegevens; `check.py` OK. | Feit | hoog | harde regels 2, 5 |
| B4 | Test niet aangepast om te slagen: f370914c voegt alleen toetsen toe. | Feit | hoog | tests |

## Plakklaar (toets 5)
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| P1 | Gumroad: "Pick your printer. Click once. Every part fits.", "Press Split to fit", vraag "Thin or hollow models?" en "Made for busts, cosplay props, terrain and statues" staan letterlijk zo live. | Feit | hoog |
| P2 | Gumroad punt 1 (Content-blok, installatiezin "1.1.19") is niet openbaar, niet na te kijken met curl. | Feit | hoog |
| P3 | itch: "Version 1.1.19." en "Thin or hollow models? Some joints have no room for a pin or magnet; Click Cuts tells you which ones to glue." staan letterlijk zo live. | Feit | hoog |
| P4 | BOOTH: "Version 1.1.19。", "1回でプリントするには大きすぎる胸像、コスプレ小道具、テレイン、スタチューのために作りました。" en "Q. 薄いモデルや中が空洞のモデルは？" staan letterlijk zo live. | Feit | hoog |
| P5 | BOOTH "更新情報": geen kopje of plek in de live beschrijving. Zie M2. | Feit | hoog |
| P6 | itch houdt "Made for busts, cosplay props, ..." en krijgt geen nieuwe tweede alinea; Gumroad wel. Niet fout, wel ongelijk. | Feit | hoog |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De nieuwe vraag "Thin or hollow models, like a helmet?" geeft eindelijk een ja in plaats van "glue it". Sterk voor cosplayers. | Een winkelbeeld helm met blokje en pen (na Daan/Lotte), zie kan-punt codekeuring C4 | midden |
| C2 | Het "What's new"-blok op Gumroad is lang (8 zinnen). Een koper leest de eerste twee. | Prima zo; eventueel later inkorten | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Heldere, eerlijke tekst met getoetste maten; splitters als Puzzlecut of de slicer-cut beloven niets voor dunne schalen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja als cosplayer met een helm: de tekst noemt precies mijn probleem. |
| Zou Thijs er trots op zijn? | 8 | Ja, zodra het via een groene e2e uitgaat. |

## Moet (blokkeert akkoord)
- M1. In sectie 2 een stopregel: "Niet plaatsen tot e2e in Actions (4.2.23 en 5.3.0) groen is op f370914c of de mergecommit en `extension validate` op deze zip slaagt; uitslag met curl op de Actions-API." Daarna mag de hoofdchat plaatsen zodra die uitslag er is.
- M2. BOOTH 更新情報: plek noemen (of schrappen). Voorstel: blok `■ 更新情報` met de regel `Version 1.1.20：薄い壁にもピンが付くようになりました。` direct boven `■ できること`.

## Kan (mag later)
- K1. itch ook "cosplay helmets and props" en de korte "New in 1.1.20"-alinea, gelijk met Gumroad (P6).
- K2. Eén echte helm uit een winkel of spel door Split to fit halen voor we in advertenties op helmen leunen (A6).
- K3. Na plaatsen ook de Gumroad Content-zin "1.1.20" laten zien (schermbeeld of download-zip naam), want curl ziet hem niet (P2).

## Nakeuring 9 dec
Akkoord: ja
- M1: opgelost. STOP-regel staat vet bovenaan sectie 2: niet plaatsen tot e2e (4.2.23 en 5.3.0) groen op f370914c of de mergecommit en `extension validate` slaagt, uitslag via curl op de Actions-API.
- M2: opgelost. Blok `■ 更新情報` met `Version 1.1.20：薄い壁にもピンが付くようになりました。` direct boven `■ できること`, met de opmerking dat het blok live nog niet bestaat. Plakklaar.
- K1: verwerkt. itch krijgt de alinea "New in 1.1.20" en "cosplay helmets and props". Kleine kanttekening (kan, blokkeert niet): de plek van die alinea op itch staat er niet bij; logisch is direct na de eerste zin "Model too big for your 3D printer? ...".

## Nakeuring 2 (1.1.21)
Wat ik keurde: samenvoeging f63f2ead (tak `claude/click-cuts-1.1.21`, ouders 0cf372d2 Rods en f370914c dunne wanden) en sectie 2 van `2026-12-09-clickcuts.md`, nu voor 1.1.21.
Akkoord: ja

(a) Samenvoeging, zelf nagekeken:
- Per bestand de wijzigingen van elke kant vergeleken (basis 7221de57 naar ouder, tegen andere ouder naar f63f2ead). Alleen de bestanden die beide kanten raakten verschillen: CHANGELOG, manifest, eigenschappen.py, verbind_3d.py (ook lite), vertaal.py. Die heb ik regel voor regel gelezen: niets van Rods en niets van dunne wanden is verloren.
- Rods intact: ROD-keuze, `staaf_mm`, `staaf_lengte_mm`, `staaf_opties`, `staven()`, `soort in ("magneet", "staaf")`, geen pennenplaat bij staaf, melding "a rod", 20 JA-regels voor Rods.
- Dunne wanden intact: `naven`-vinkje en optie, `vul_aan`, `naaf_van`, `gat["naaf"]`, melding via `eil.get("naven")`, 6 JA-regels, `test_kern.te_klein` herschreven (M1 van 8 dec) en `toetsen_naven` in de lijst.
- Blokjes alleen bij `soort == "pen"` (was `!= "magneet"`, nu ook niet bij staaf). Tooltip en JA zeggen "not magnets or rods", sleutel en code gelijk.
- `from . import binnenblok` binnen de functie: Pin Cut (lite) heeft geen binnenblok.py en komt nooit in die tak (`naven` niet in zijn opties). `split_joints/verbind_3d.py` en `lite/click_cuts_lite/verbind_3d.py` zijn in git dezelfde blob (349e00e6).
- `test_logica` op f63f2ead: `[sj-logica] KLAAR 0 FOUT []`.
- Actions op f63f2ead (curl op de API, 9 dec): 48186136748 "Blender splitser e2e" completed **success**; 48186136840 "Click Cuts Lite e2e" completed **success**. De splitser-workflow draait ook `extension validate` op click_cuts.zip en click_cuts_superhive.zip (`.github/workflows/blender-splitser-e2e.yml` r. 61 en 63), dus ook die is geslaagd. Daarmee is aan de STOP-regel voldaan.

(b) Sectie 2 voor 1.1.21:
- Zip herbouwd uit f63f2ead (`git -c core.autocrlf=false archive`, Python zipfile, zonder `__pycache__` en `winkel.txt`): 36 bestanden, geen CRLF, geen syntaxfout, manifest `click_cuts` 1.1.21. `cuts-zip-vast.sh inhoud`: `525e8afb217455a1024c0dffabdbb5a21c3f61d398433990c2ceb0747b225b50 36`, gelijk aan de plaatsrij.
- "What's new in 1.1.21" en "1.1.20" letterlijk gelijk aan de CHANGELOG op f63f2ead. "with magnets or rods" klopt met `soort == "pen"`.
- Rods is wel gekeurd: Daan, #1170, "ja, 8" (8 dec 03:59), met e2e 47981896984 en paneelfoto. De plaatsrij zegt "geen keuringsbestand gevonden": dat is achterhaald.
- Japans: nieuwe A ("マグネットやロッドの場合や") en 更新情報 1.1.21 natuurlijk en correct.

Moet: geen.

Kan:
- K1. Bij "Hoofdchat beslist" en in de brontabel: "Rods gekeurd door Daan, #1170 (ja, 8)" zetten, dan hoeft de hoofdchat niet te zoeken.
- K2. BOOTH-regel 1.1.20: woorden gelijk aan het paneel (`vertaal.py`): "金属棒・木製ダボ・カーボンパイプ" in plaats van "金属棒・木のダボ・カーボンチューブ". Niet fout, wel ongelijk.
- K3. Gaat Rods mee, dan zijn deze live regels onvolledig: Gumroad "Which connectors? Round pins, or holes for disc magnets ..." en "Pins or magnets.", itch idem, BOOTH 「Q. コネクターは？」 en 「・ピンまたはマグネット」. Een korte toevoeging "or holes for a rod you buy (metal rod, wooden dowel or carbon tube)" houdt de pagina's kloppend.
- K4. Zin "Wat het doet" en de brontabel noemen alleen magneten; "magneten of staven" maakt het gelijk met de winkeltekst.
