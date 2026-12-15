# Keuring merch-pagina Click Joints Studio, 15 dec 2026, Lotte
Wat ik keurde: dortus-site (niet live, niet gecommit) `click-joints/merch/index.html`, `ja/click-joints/merch/index.html`, de nieuwe regel in `click-joints/index.html` (Studio-kaart) en twee regels in `sitemap.xml`. Bekeken: schermafdruk desktop (merch15/merch.png), zelf gemaakt telefoonbeeld 390 breed EN en JA (iframe van 390 px, merch15/lotte-m-en-1.png en lotte-m-ja-1.png), beide renders los.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Droom eerst: kop "Sell your character as a poseable figure" en de droomzin staan boven alles, daarna hoe het werkt, licentie, demo. Volgorde klopt met de opdracht. | Feit | hoog | gezien op desktop en telefoon |
| A2 | Gumroad-optie `Lzd8uGgbNKd3Wcu8rV1RBQ==` is "Studio (commercial licence, up to 5 people)", price_difference_cents 3000 op $19 = $49. Zelfde optie als de Studio-knop op click-joints/index.html. | Feit (curl Gumroad) | hoog | |
| A3 | Alle Studio-knoppen hebben utm_source=merch_page en een eigen utm_content (header, hero, start, ja-hero, ja-start). Umami-events op elke knop en link (koop-gumroad-studio, pro-demo-mail, faq-studio-upgrade, naar-extensions, naar-booth-gratis, naar-merch). | Feit | hoog | |
| A4 | Licentietekst klopt met de bron: Gumroad "sell the figures, prints and STLs you make, also on commission. Up to 5 people", "upgrade for $30", "You still need the right to print and sell the character itself", "Every Pro 1.x update is yours", "Gumroad's 14-day money back guarantee". BOOTH JA: "作ったフィギュア・プリント・可動STLを販売できます（コミッションも可）。最大5人", "キャラクター自体をプリント・販売する権利は別に必要です". Pro ¥3,000 op BOOTH klopt. Upgrade via mail voor BOOTH-kopers staat ook in plak-studio-droom.md r274. | Feit (curl) | hoog | |
| A5 | **Onwaar:** "Those figures are made in a factory, not 3D printed" (EN r164) en "これらのフィギュアは工場で作られたもので" (JA r140). De BOOTH-pagina van 桐咲もでら zegt letterlijk: "レジン複製・組み立て・塗装など全てひとつずつ手作業により製造しています" (resin gegoten, in elkaar gezet en geverfd, alles met de hand, één voor één). Niet uit een fabriek. Over Makeship en Youtooz zegt de pagina niets dat ik kon nakijken. | Feit (curl booth.pm/ja/items/3652766) | hoog | |
| A6 | **Te stellig:** "Figure from rig places ball joints at the neck, shoulders and hips" (EN r121, JA r97 "首・肩・股関節にボールジョイント"). De docs (#from-rig) en de productpagina zeggen: "at the hips a ball joint or a hinge that swings the leg forward when no ball fits", en bij een broek wordt de heup overgeslagen. | Feit (docs en click-joints/index.html) | hoog | |
| A7 | Makeship klopt: "A campaign is a 21-day pre-order window ... If the funding goal is met, we begin manufacturing" en "If minimum quantities are reached before the countdown clock runs out, production begins." Youtooz: "Gone Soon" staat in het menu. 桐咲もでら: ¥22,000, 1/12, 数量限定の完成品, 在庫なし, "完売後、同様の完成品の再販予定はいまのところありません", "キット形式での発売などは現在検討中". Avatar 4458508: "3Dデータを用いてフィギュア等グッズの製作の禁止", "商用利用○", "配信○". | Feit (curl; Makeship gaf eerst een Cloudflare-scherm, met browser-UA wel de pagina) | hoog | |
| A8 | Productfeiten kloppen met de site: 9 of 9 op AvatarSample_D (CC0) bij 30 cm, fit test strip (#fit-test bestaat), #from-rig bestaat in docs, hinges met end stop bij elleboog en knie, STL/3MF, Pro 1.x updates, upgrade $30, 14 dagen. Gratis BOOTH-link 9296940 geeft 200. | Feit | hoog | |
| A9 | Geen v1.3-functies genoemd (geen pin als standaard, geen dubbele knie of elleboog, geen graden invullen, geen snede-voorbeeld, geen elastiek, geen wisselgezichten). | Feit | hoog | |
| A10 | Renders zijn bestaande site-beelden (ook op /click-joints/vroid/), gelabeld "Render" in beeld en in het onderschrift, plus FAQ "Are the pictures real prints? No." | Feit | hoog | |
| A11 | "now sold out" (EN r161): BOOTH zegt 在庫なし (geen voorraad). Dat is waarschijnlijk uitverkocht, maar letterlijk staat er "out of stock". En de pagina is van ワンフェス2022冬; "a kit is being considered" is een zin uit 2022. | Feit | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Regel 5 geschonden door A5 (fabriek) en A6 (kogel in de heup altijd). Beide makkelijk te repareren. | Feit | hoog | 5 Eerlijk |
| B2 | Nergens beweerd dat wij printten of dat het klikt; geen "not print tested"; geen AI-beelden; "a model made in an AI tool like Meshy or Tripo" is de toegestane vorm. | Feit | hoog | 5 |
| B3 | Persoonsgegevens: alleen thijs@dortus.com als zakelijk adres, staat al overal op de site. Niets anders. | Feit | hoog | 2 |
| B4 | Gratis versie op de EN-pagina linkt naar extensions.blender.org zonder Pro-knoppen daar; dat is onze eigen pagina, geen probleem met regel 6.1/6.3 van Extensions. | Feit | hoog | masterplan |
| B5 | "No Blender experience needed" staat er, mag volgens het masterplan. | Feit | hoog | masterplan |
| B6 | Bronnen staan onderaan met datum, mooi voor regel 5 (DERDEN met link). | Feit | hoog | 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Desktop: het rechterbeeld (exploded) is een klein T-pose plaatje op wit, onderaan uitgelijnd naast een grote donkere foto; de rechterhelft van de pagina is leeg. Het oogt half af. Op de telefoon is het exploded beeld postzegelformaat (2fr 1fr blijft staan). | Beide beelden even hoog naast elkaar (grid 1fr 1fr, of exploded bijsnijden tot dezelfde hoogte), op telefoon onder elkaar (@media max-width 640px: 1fr). Of de pose-render alleen groot, exploded verderop bij stap 2. | klein |
| C2 | Het blok "How merch makers sell figures" is het sterkste stuk: concreet, met echte prijs en echte bron. Een VTuber leest hier een plan, niet een add-on. | Laten staan. | |
| C3 | Na de hero is het lange tekst zonder beeld tot de FAQ. Makeship toont elke paar regels een echt product. | Bij stap 2 een beeld van het paneel met de lijst van gewrichten en graden (bestaat al in de docs/site), zodat "the list shows how far each joint bends" zichtbaar wordt. | klein |
| C4 | "of the character" (EN r161) is onduidelijk: welk personage? | "a 1/12 action figure of that VTuber character". | klein |
| C5 | og:image is de T-pose exploded; op X of Discord is de pose-render veel sterker. | og:image naar vroid-pose.jpg met bijpassende alt. | klein |

## Deel C: is het goed genoeg?
Vergeleken met https://www.makeship.com/creators (gelezen met curl): Makeship verkoopt met grote foto's van echte producten, een stappenplan en "no upfront costs". Onze pagina heeft het stappenplan en een eerlijk, sterk "afkijken"-blok, maar alleen renders en een rommelige hero.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Typografie en stappen netjes, telefoon leest goed. Hero met ongelijke beelden en lege rechterhelft haalt het niveau van Makeship niet. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Als VTuber zou ik de gratis demo mailen: dat is de juiste eerste stap en hij staat twee keer duidelijk. Kopen voor $49 nog niet, zonder beeld van wat het paneel doet. |
| Zou Thijs er trots op zijn? | 8 | Droom eerst, eerlijke bronnen, licentie precies. Na de twee feitfouten en de hero zeker. |

Blinde test: niet van toepassing (nieuwe pagina, het hoofdbeeld is de bestaande pose-render die al op /click-joints/vroid/ staat).

## Moet (blokkeert akkoord)
1. **Fabriekszin (A5).** EN r164 vervangen door: "None of these figures are 3D printed with Click Joints: Kirisaki Modera's figure is resin cast, assembled and painted by hand, one by one. They show that fans pay to hold their favourite character; they do not show what a printed figure sells for." JA r140 vervangen door: 「どれも Click Joints で3Dプリントしたものではありません。桐咲もでらさんのフィギュアは、レジン複製・組み立て・塗装をすべて手作業で1体ずつ作ったものです。ファンが好きなキャラクターを手にするためにお金を払うことはわかりますが、プリントしたフィギュアが売れる値段を示すものではありません。」 Niets over hoe Makeship of Youtooz maakt, dat is niet nagekeken.
2. **Heup (A6).** EN r121: "places ball joints at the neck and shoulders, a ball joint or a hinge at the hips, and hinges with an end stop at the elbows and knees." JA r97: 「首と肩にボールジョイント、股関節にボールジョイントかヒンジ、ひじとひざに止まり付きのヒンジ。」
3. **Hero-beelden (C1),** nodig om de cijfers naar 8 te krijgen: twee even hoge beelden naast elkaar op desktop en onder elkaar op telefoon, of alleen de pose-render groot. Daarna nieuwe schermafdruk desktop en 390 breed.

## Kan (mag later)
- A11: "now sold out" wordt "out of stock" (JA "現在は売り切れ" wordt "現在は在庫なし"), en "The same BOOTH page (2022) says a kit ... was being considered".
- C3: paneelbeeld met de gewrichtenlijst bij stap 2.
- C4: "of the character" wordt "of that VTuber character".
- C5: og:image naar vroid-pose.jpg.
- JA r151: 「キャラクターの権利は、あなたの側です。Studio は当社からの許可だけです。」 klinkt stijf. Natuurlijker en gelijk aan de BOOTH-tekst: 「キャラクターの権利について。Studio は Click Joints 側の許可だけです。」
- Japans verder natuurlijk en correct; de mail-body van de demoknop is Engels, en "（返信は英語）" staat er eerlijk bij. Goed zo.

## Nakeuring, 15 dec 2026, Lotte
Wat ik keurde: dezelfde twee pagina's na de fix (regels nagelezen met grep), merch2.png (desktop), m2-en-c.png en m2-ja-c.png (390 breed).
Akkoord: ja

| Moet | Uitslag |
|---|---|
| 1 Fabriekszin | Weg. EN r164 en JA r140 zijn letterlijk de voorgestelde tekst; klopt met de BOOTH-bron (レジン複製・組み立て・塗装…手作業). Bronregel r206/r182 zegt nu "out of stock" / 在庫なし en "(2022)". Opgelost. |
| 2 Heup | EN r120 "ball joints at the neck and shoulders, a ball joint or a hinge at the hips", JA r96 「首と肩にボールジョイント、股関節にボールジョイントかヒンジ」. Klopt met de docs. Opgelost. |
| 3 Hero | Alleen de pose-render, groot en rustig; exploded weg, onderschrift past bij het ene beeld. Op de telefoon vult het beeld de breedte. Opgelost. |

Nieuw beeld bij stap 2: `stap3-avatar.png` is een echte Blender-schermafdruk die al op /click-joints/ en /click-joints/vroid/ staat, met dezelfde alt; het onderschrift ("A real screenshot in Blender (Pro) ... Rig found ... Figure from rig") klopt met wat er te zien is. Geen v1.3-functie in beeld. Kan-punten allemaal verwerkt (og:image pose-render, "that VTuber character", JA r151).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Rustige hero met één sterk beeld, en bij stap 2 nu echt bewijs van het paneel. Makeship heeft echte productfoto's, die hebben wij nog niet; verder gelijkwaardig. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Droom, echte voorbeelden van makers, precieze licentie en een gratis demo als eerste stap: als VTuber mail ik mijn model. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk tot in de bronnen, geen fouten meer gevonden. |

Kan (later, blokkeert niet): op desktop blijft rechts van de hero ruimte leeg (beeld max 520 px); op de telefoon is de tekst in de paneelschermafdruk te klein om te lezen, een uitsnede van alleen het paneel zou helpen.
