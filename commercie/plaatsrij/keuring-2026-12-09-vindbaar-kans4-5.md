# Keuring vindbaar kans 4 en 5 (itch Click Joints Pro, BOOTH Click Cuts), wo 9 dec 2026, aparte keurder-agent
Wat ik keurde: `commercie/plaatsrij/werk-2026-12-09-itch-cjpro.md` en `commercie/plaatsrij/werk-2026-12-09-booth-clickcuts.md`, naast `meters/winkeltekst/itch-click-joints-pro.txt`, `meters/winkeltekst/booth-click-cuts.txt` (beide GEZIEN curl 9 dec 02:53), `meters/zoekplek.md` (9 dec 02:45 tot 02:53), `commercie/geplaatst.md`, `commercie/vindbaar/plaatsen-2026-12-09.md` en de code in `producten/blender-gewrichten/` en `producten/blender-splitser/`.
Ik heb het werk niet gemaakt en niets verbeterd. `python3 organisatie/controle/check.py`: "Controle openbare repo: OK". Geen gedachtestreepjes in beide werkstukken (geteld: 0).

Uitslag:
- Werkstuk 1, itch.io Click Joints Pro: **Akkoord: nee** (1 moet-punt, klein; na die regel mag het zonder nieuwe inhoudelijke keuring door).
- Werkstuk 2, BOOTH Click Cuts: **Akkoord: ja** (alleen kan-punten).

---

# Werkstuk 1: itch.io Click Joints Pro
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Oude titel en oude korte tekst kloppen letterlijk met `meters/winkeltekst/itch-click-joints-pro.txt` (titel 87 tekens, korte tekst = meta description, 113 tekens). | feit | hoog | geteld met python |
| A2 | Nieuwe titel 97 tekens, terugvaltitel 88, nieuwe korte tekst 117 tekens: onder de 120 van itch. | feit | hoog | geteld met python |
| A3 | Tags: 10, dus binnen de 10 van itch. Oud is niet live gezien; het werk zegt duidelijk "hoofdchat controleert voor plaatsen". | feit | hoog | |
| A4 | Beschrijving (veld 4): oud komt uit `plaatsen-2026-12-09.md` regel 114 en is volgens `geplaatst.md` 8 dec 22:55 met curl gezien. Klopt met de bron. Maar het werk zegt alleen "niet live gezien" en zegt niet dat de hoofdchat eerst controleert of de zin er nog letterlijk staat (sinds 9 dec 02:30 is de itch-tekst nog eens aangepast voor 1.2.19). Dat vraagt de opdracht expliciet. | feit | hoog | bewerkpagina itch |
| A5 | "Blender joints" (Pro 2) en "ball joint blender" (Pro 2): Blender, Ball Joints, Joints blijven in titel en korte tekst. "Poseable" verhuist van titel naar korte tekst; "3D Print" en "Figures" blijven in de titel. Terugval staat erbij met oude titel en oude korte tekst letterlijk. | feit | hoog | meting een dag na plaatsen |
| A6 | Winst bij "action figure joints" en "articulated figure" hangt aan de aanname dat itch titel en korte tekst doorzoekt; staat eerlijk als GOK. | vermoeden | midden | zoekplek.py na plaatsen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering dat wij printten of dat het klikt of past; geen "not print tested"; geen AI in titel; geen prijs. | feit | hoog | harde regel 5 |
| B2 | Elke belofte bestaat: hinges met end stop (`click_joints/betaald/scharnier.py`, `scharnier_boog.py`), ball joints, rig lezen (`rig.py`). "Action figure" en "articulated" zijn woorden voor wat het al doet, geen nieuwe functie. | feit | hoog | beloof niet meer dan getest |
| B3 | Cijfers in het werk dragen GEZIEN of GOK. | feit | hoog | regel 5 |
| B4 | Geen persoonsgegevens; check.py OK. | feit | hoog | regel 2 |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | In de itch-zoektegel zie je maar zo'n 40 tekens ("Click Joints Pro: Ball Joints and Hinge…"), dus het zichtbare deel blijft gelijk; de nieuwe woorden werken alleen op de vindbaarheid en op de pagina zelf. Prima. | | |
| C2 | Korte tekst "gives your poseable action figure ball joints and hinges" leest even als één zelfstandig naamwoord ("action figure ball joints"). Begrijpelijk, niet mooi. | zie kan-punt K2 | klein |
| C3 | "to 3D print" valt weg uit de korte tekst, en dat is ook de meta description die Google en DuckDuckGo tonen. Daar staat dan nergens meer dat het om printen gaat. | zie kan-punt K1 | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Naast "Going Through the Fully Articulated Mot…" en "Cozy Characters & Critters, 150 Articu…" (nr 1 tot 3 bij "articulated figure", `meters/zoekplek.md`) is onze titel de enige die zegt wat je krijgt (ball joints, hinges, Blender). Iets vol, maar helder. |
| Zou ik het kopen of bekijken op basis hiervan? | 8 | Wie "action figure joints" zoekt, ziet precies dat woord terug. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, geen opgeblazen beloftes. |

## Moet (blokkeert akkoord)
1. **Veld 4: de controle door de hoofdchat moet er staan.** Vervang in rij 4, kolom Oud, het stuk `(volgens `commercie/vindbaar/plaatsen-2026-12-09.md` deel 5, geplaatst 8 dec 22:55 volgens `commercie/geplaatst.md`; niet live gezien)` door:
   `(volgens `commercie/vindbaar/plaatsen-2026-12-09.md` deel 5, geplaatst 8 dec 22:55 volgens `commercie/geplaatst.md`; niet live gezien. Hoofdchat: kijk eerst op de bewerkpagina of deze zin er letterlijk staat. Staat er iets anders, plaats veld 4 dan niet en meld het aan Vindbaarheid.)`

## Kan (mag later)
- K1. Korte tekst met printen erin, bijvoorbeeld: `Blender add-on: one button reads your rig and gives your poseable action figure ball joints and end-stop hinges to print` (geteld met python: 120 tekens, precies op de grens; nakijken voor plaatsen). Alleen doen als Vindbaarheid het wil; de huidige nieuwe tekst mag ook.
- K2. Veld 4 iets vloeiender: `... into a printable, poseable, articulated action figure: knees and elbows ...` in plaats van `poseable action figure with articulated joints` ("articulated joints" zegt twee keer hetzelfde).

---

# Werkstuk 2: BOOTH Click Cuts
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Oud klopt letterlijk met `meters/winkeltekst/booth-click-cuts.txt`: naam, eerste regel `プリンターを選んで、クリックひとつ。すべてのパーツがベッドに収まります。`, en het Q&A-blok eindigt op `Click Joints Pro：https://dortus.booth.pm/items/9296907` direct boven `■ サポート・ライセンス`. | feit | hoog | |
| A2 | Tags staan niet in het gezien-bestand; het werk zegt duidelijk "Op de bewerkpagina eerst nakijken of die nog zo staat". | feit | hoog | |
| A3 | Meer dan 20 tags: onderbouwd met Pro, 12 erbij op 9 dec 00:47 (`geplaatst.md`, curl GEZIEN). Volgorde bij te weinig ruimte staat erbij. | feit | hoog | |
| A4 | Naam niet gewijzigd, geen woorden weg uit de beschrijving: 「分割 3Dプリント」 (33) en 「blender 分割」 (13) kunnen niet uit de set vallen door tekst. Terugval staat erbij met de oude eerste regel letterlijk. | feit | hoog | zoekplek.py na plaatsen |
| A5 | De verwachting is eerlijk klein: alleen in de set voor 「Blender addon」, top 60 waarschijnlijk niet (zelfde ervaring bij Pro). Goed dat dat er staat. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Elke belofte in regel 1 en 2 staat al in de live tekst en bestaat in de code: pinnen en pingaten, magneet- en staafgaten (live: Joint Magnets/Rods), ingegraveerde nummers (`split_joints/splitsen.py` r. 288, `verbind_3d.py`), 3MF op het bed (live: Export), zelf een snede trekken (live: Draw cut). Helmen in de tags: live tekst 1.1.21 en Q&A (getest bij 2 en 3 mm). | feit | hoog | beloof niet meer dan getest |
| B2 | Geen "wij printten", geen "het past bij jou", geen "not print tested", geen AI. | feit | hoog | regel 5 |
| B3 | ♡-regel vraagt, beloont niet; zelfde regel als bij Click Joints Pro (live sinds 8 dec). | feit | hoog | |
| B4 | Japans natuurlijk en zonder tikfouten (regel 1, regel 2, ♡-regel nagelezen). Engelse ♡-regel correct. | feit | hoog | winkelregels BOOTH |
| B5 | Geen persoonsgegevens; check.py OK. (Het mailadres in de live サポート-regel is het zakelijke adres en valt buiten dit werk.) | feit | hoog | regel 2 |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Regel 1 zegt in één zin wat het is en voor wie (model te groot voor je printer). Beter dan de huidige eerste regel als snippet in BOOTH en in DuckDuckGo/Bing. | | |
| C2 | Regel 2 en de alinea eronder noemen allebei pinnen en nummers; licht dubbel, niet storend. | | |
| C3 | 「ベッドに並べた3MFで書き出せます」 is begrijpelijk maar iets kort door de bocht. | zie kan-punt K1 | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Op het niveau van de beste in de winkel? | 8 | Naast 「【Blender addon】干渉チェックツ...」 en 「【無料】Mendbox BedSplit L...」 (nr 1 en 3 bij 「blender アドオン 3Dプリント」) zegt onze opening nu net zo snel wat het doet, en noemt wat BedSplit Lite mist (magneten, 3MF, zelf snijden). |
| Zou ik het kopen of bekijken op basis hiervan? | 8 | De eerste twee regels beantwoorden "wat doet het" en "wat krijg ik" voor de prijs zichtbaar wordt. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk en concreet. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
- K1. Regel 2 iets natuurlijker: `…パーツ番号が付き、すべてのパーツをベッドに並べた3MFファイル1つで書き出せます。` in plaats van `…パーツ番号が付き、ベッドに並べた3MFで書き出せます。`
- K2. Overweeg later 【Blender addon】 vooraan in de naam, zoals de nr 1 bij 「blender アドオン 3Dプリント」; nu terecht niet, om de meting van veld 2 en 4 leesbaar te houden.
