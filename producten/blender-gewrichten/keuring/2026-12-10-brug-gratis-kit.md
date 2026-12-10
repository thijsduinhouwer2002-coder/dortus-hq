# Keuring brug gratis kit naar Pro en Studio, do 10 dec 2026, aparte keurder (agent)
Wat ik keurde: `producten/blender-gewrichten/winkel/plak-brug-gratis-kit.md` (blokken 1 tot 3) en site-tak `free-kit-brug-studio`, commit 97dee61 (avatar/free-kit/ en ja/avatar/free-kit/), tegen live bronnen gelezen met curl do 10 dec ±06:55.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | "Vervang"-ankers kloppen met live: Printables eindigt op "We did not print this figure ourselves; if you do, we'd love to see a make." + avatar-regel (utm printables) + "Click Joints Pro on Gumroad" (utm printables-kit); Gumroad free-vroid-figure op "Want a figure ... How it works" + "Click Joints Pro:" (utm gumroad-free); BOOTH 9318023 op ご自分のVRoidアバター... + Click Joints Pro（BOOTH）. De zin over niet zelf printen blijft overal staan. | feit | hoog | curl Printables graphql, Gumroad, booth.pm json |
| A2 | Gratis-zin klopt met live Pro-tekst Gumroad ("Free ($0, on Blender Extensions): ball and pin joints, one at a time, with the bend range in degrees") en BOOTH (ボールジョイントとピンジョイントを1か所ずつ配置。曲がる角度の表示). | feit | hoog | gpro.html, 9296907.json |
| A3 | Pro $19 klopt (price_cents 1900, "Pro Personal ($19) ... For one person and your own projects"). Hinges met eindstop en Figure from rig zijn Pro-functies (live lijst). Kit heeft scharnieren aan ellebogen, knieën en heupen (live kittekst). | feit | hoog | gpro.html, kittekst |
| A4 | Studio $49 klopt: variant `Lzd8uGgbNKd3Wcu8rV1RBQ==` heet "Studio (commercial licence, up to 5 people)", price_difference_cents 3000 (19+30=49), beschrijving "sell the figures, prints and articulated STLs you make, also on commission ... Same download as Personal". Plaktekst zegt hetzelfde, zonder "up to 5 people" (weglaten is geen onwaarheid). | feit | hoog | Gumroad data-page |
| A5 | `?option=` wordt server-side niet voorgekozen (option_id null in de HTML); de voorkeuze gebeurt in de browser. Zelfde patroon staat al live op BOOTH 9296907 en eerder op dortus.com/click-joints/ (geplaatst.md 30 nov, "option= live"). | vermoeden | midden | in een browser de Studio-link openen: staat Studio aangevinkt? (hoofdchat bij plakken) |
| A6 | Alle links geven 200: extensions.blender.org, Gumroad Pro, Gumroad Studio-link, dortus.com/avatar/, BOOTH 9296940 en 9296907 (ook met utm), dortus.com/avatar/free-kit/ en /ja/. | feit | hoog | curl -L statuscodes |
| A7 | "No Blender? ... How it works" klopt: dortus.com/avatar/ zegt live "No Blender? We make the kit for you ($29)". | feit | hoog | curl dortus.com/avatar/ |
| A8 | BOOTH-blok noemt Studio ¥7,800, maar de link gaat naar Gumroad waar $49 staat, zonder melding dat het Gumroad is. Live Pro-pagina BOOTH doet hetzelfde maar met de uitleg "BOOTHで Studio を選べない場合は". Op de site staat wel "Studio（Gumroad）". | feit | hoog | 9296907.json, BOOTH-variaties (alleen ¥3,000) |
| A9 | Site-diff doet wat blok 4 zegt: kop + lijst van drie met utm dortus-free-kit / dortus-ja-free-kit en umami-events naar-gratis, koop-gumroad-pro, koop-gumroad-studio, koop-booth-pro. Oude Pro-regel vervangen, rest van de pagina onveranderd. | feit | hoog | git diff main...free-kit-brug-studio |
| A10 | Controle-greps voor de hoofdchat vangen het juiste (Studio-link bevat ook `utm_source=gumroad-free&utm_medium=free-kit`, dus 2 treffers op Gumroad). | feit | hoog | plaktekst |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "we printed", geen "print tested", geen "klikt"; de zin "We did not print this figure ourselves" blijft staan. Geen AI in de tekst. | feit | hoog | regel 5 |
| B2 | utm per plek uniek: printables-kit (+ bestaande printables voor /avatar/), gumroad-free, booth-free, dortus-free-kit, dortus-ja-free-kit; Studio met utm_content=studio. BOOTH-interne links zonder utm, zoals live. | feit | hoog | meten |
| B3 | Geen persoonsgegevens in plakkaart of diff. `python3 organisatie/controle/check.py`: "Controle openbare repo: OK". | feit | hoog | regel 2 |
| B4 | Elk cijfer heeft een bron (live winkeltekst, variant-gegevens); effect op verkoop als GOK gemarkeerd. | feit | hoog | regel 5 |
| B5 | Japans: correct en natuurlijk. 1か所ずつ配置し、曲がる角度を表示します / このキットで使ったストッパー付きヒンジと Figure from rig。ご自分で楽しむフィギュアやプリントに。 / Studio-zin vrijwel letterlijk uit de gekeurde live BOOTH-tekst. Kop ご自分のキャラクターでも作るには leest goed. | feit | midden | taal |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Wie de kit net downloadde, ziet nu in drie regels gratis / $19 / $49 met wat elk doet; veel duidelijker dan één kale Pro-link. | | |
| C2 | "Figure from rig" zegt een nieuwkomer niets. | "(the whole figure in one click)" erachter, zoals op de Pro-pagina. | klein |
| C3 | Site EN: de regel "Want a figure ... How it works" staat boven de nieuwe kop, op Printables/Gumroad eronder met "No Blender?". Klein verschil, niet fout. | Gelijk trekken bij een volgende wijziging. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Heldere drietrapsladder zoals goede Gumroad-makers (gratis / personal / commercial) onderaan een freebie; kort en feitelijk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Pro wordt concreet gekoppeld aan wat ik net gedownload heb ("that made this kit"). |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, klopt met live, meetbaar. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. BOOTH-blok (en ja-site): zeg bij Studio dat het via Gumroad gaat en daar $49 kost, bijv. `・Studio（$49・約¥7,800・商用利用、Gumroadで購入）：...` of de regel "BOOTHで Studio を選べない場合は" van de Pro-pagina. Nu klikt een Japanse koper op ¥7,800 en komt op een Engelse pagina met $49 (A8).
2. "(the whole figure in one click)" achter Figure from rig in EN (C2).
3. Bij plakken in een browser één keer kijken of `?option=` Studio echt voorkiest (A5).
4. Volgorde van de /avatar/-regel op de EN-site gelijk trekken met Printables/Gumroad (C3).

Webpagina's lees je met curl in Bash, nooit met WebFetch.
