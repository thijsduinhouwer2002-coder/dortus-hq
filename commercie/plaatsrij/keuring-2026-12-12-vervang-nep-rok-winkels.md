# Keuring vervangers winkelhoofdbeelden Click Joints (nep-rok), 12 dec 2026 20:37, Daan
Wat ik keurde: de 9 beelden in `commercie/filmpjes/recept/vervang/winkels/`, naast de oude in `marketing/wachtrij/` (zelfde namen) en `dortus-uitgaven/recept-video/vervang/oud-nieuw-winkels.jpg`. Elk beeld met de Read-tool bekeken op ware grootte, plus telefoonmaat (390 px breed) voor gratis-16x9-en, eerste-16x9-ja en gratis-vierkant-ja, en een uitsnede van 2x van gezicht en bovenlijf. Maten met PIL nagemeten. Blinde tests: sets staan klaar (7 stuks, `organisatie/blindtest/sets/click-joints-*-vervang-*.json`), maar op origin/main staat alleen de uitslag van de hero, nog geen uitslag voor de winkelbeelden.
Akkoord: **nee** op kwaliteit (geen blinde-testuitslag, cijfers onder 8), **ja als eerlijkheidsfix** voor alle 9 beelden: ze mogen de oude met de nep-rok nu vervangen.

## Per beeld
| Beeld | Maat (oud = nieuw) | Tekst gelijk aan oud | Label | Figuur heel, tekst niet over gezicht | Oordeel |
|---|---|---|---|---|---|
| eerste-16x9-en 1920x1080 | ja | ja | Render, linksonder, heel | ja | **ja als eerlijkheidsfix** |
| eerste-16x9-ja 1920x1080 | ja | ja, geen tofu | レンダー, heel | ja | **ja als eerlijkheidsfix**, kan-punt K1 (marge links) |
| eerste-2x1-en 2400x1200 | ja | ja | Render, heel | ja | **ja als eerlijkheidsfix** |
| eerste-itch-cover-en 630x500 | ja | ja | Render, heel | ja (haar ca. 50 px van de bovenrand) | **ja als eerlijkheidsfix** |
| eerste-itch-cover-ja 630x500 | ja | ja, geen tofu | レンダー, heel | ja | **ja als eerlijkheidsfix** |
| eerste-vierkant-ja 1200x1200 | ja | ja, geen tofu | レンダー, heel | ja, tekst links van het gezicht | **ja als eerlijkheidsfix** |
| gratis-16x9-en 1920x1080 | ja | ja: "Free: place each joint yourself / Pro: the whole figure in one click" | Render, heel | ja (figuur links, tekst rechts) | **ja als eerlijkheidsfix**, kan-punt K2 |
| gratis-itch-cover-en 630x500 | ja | ja: "Free: joint by joint / Pro: the whole figure" | Render, heel | ja | **ja als eerlijkheidsfix** |
| gratis-vierkant-ja 1200x1200 | ja | ja: 無料：関節を1か所ずつ / Pro：全身をワンクリック, geen tofu | レンダー, heel | ja | **ja als eerlijkheidsfix** |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle 9: zelfde naam, zelfde maat (PIL), RGB. Tekst woord voor woord gelijk aan het oude beeld (naast elkaar in `oud-nieuw-winkels.jpg` en op ware grootte). | Feit | hoog | |
| A2 | Label Render of レンダー in alle 9 linksonder, wit op zwart, heel, niet afgesneden. Op itch-maat (630) ca. 80x22 px, nog leesbaar. | Feit | hoog | |
| A3 | Japans in alle 4 ja-beelden: geen tofu, geen afgesneden tekens, de punten 、 en 。 staan er. | Feit | hoog | |
| A4 | Figuur overal heel van haar tot schoen; geen tekst over het gezicht. In de vierkanten staat de kop vlak links naast het hoofd, niet erover. | Feit | hoog | |
| A5 | Niets suggereert print of test: geen "printed", "tested" of foto-woorden; Render-label staat er. De snijmat en het bureau maken het fotografisch, het label dekt dat af (zoals bij de gekeurde hero). | Feit | hoog | |
| A6 | Gratis-beelden zeggen eerlijk wat gratis en Pro doen: gratis per gewricht (zelf plaatsen), Pro het hele figuur in één klik. De figuur in beeld is met Pro gemaakt; de tekst maakt dat duidelijk genoeg ("Pro: the whole figure"). | Feit | hoog | |
| A7 | De rok heeft dikte en geplooide vorm, met de happen van de heupscharnieren zichtbaar in de zoom; geen donkere kleurband meer. Zelfde render als de gekeurde hero. | Feit (beeld; bouwlog uit de hero-keuring) | hoog | |
| A8 | eerste-16x9-ja: de witte kop "あなたのアバターを、" begint op 20 px van de linkerrand (zwarte rand op ca. 8 px). In het oude beeld was dat 88 px. Niet afgesneden, maar krap; bij een winkel die een paar procent bijsnijdt of ronde hoeken zet raakt de あ de rand. | Feit (gemeten) | hoog | Het beeld bekijken zoals BOOTH en Gumroad het tonen |
| A9 | Leesbaarheid op telefoonmaat: kop en knop overal goed. De twee kleine regels van gratis-16x9-en ("Free: place each joint yourself / Pro: ...") zijn op 390 px breed ca. 7 px hoog, net leesbaar. Was in het oude beeld even klein. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Haalt een overtreding van harde regel 5 weg: de oude 9 tonen een rok die niet in de delen zit. | Feit | hoog | harde regel 5 |
| B2 | Geen AI-beeld of AI-persoon (VRoid-voorbeeldavatar CC0, Blender-render); geen persoonsgegevens. | Feit | hoog | harde regels 2 en 5 |
| B3 | Geen blinde-testuitslag voor deze 9 (alleen de sets). Volgens het formulier is het akkoord op kwaliteit dan altijd nee. | Feit | hoog | skill keuren, blindtest |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Bureau, snijmat, kopje en toetsenbord: veel levendiger dan de lege beige muur van de oude beelden. Voelt als een hobbyplek, de droom "in your hand" komt over. | Behouden. | |
| C2 | Facetten op het vest (grote vlakke driehoeken) en lange vlakke banen op de benen; zichtbaar op 2x en op de grote formaten (2x1, 16x9). Dezelfde open punt als bij de hero. | Smooth shading alleen voor de render, of zachter licht. | midden |
| C3 | Plukjes haar langs wang en hals renderen als grijs doorschijnende strepen; op 2x lijkt het of er iets over de kin hangt. Op winkelmaat valt het weinig op. | Haarplukken bij de hals nakijken in het .blend. | klein |
| C4 | Figuur is op 16x9 en 2x1 ca. 65 tot 75 procent van de hoogte, beter dan de hero. Op de itch-covers klein maar duidelijk. | | |

## Deel C: is het goed genoeg?
Vergeleken met de concurrenten uit de blinde-testsets (JointLab, NB Figure Joints, Cut Flex op Superhive; printtools op itch en BOOTH) en de hero-uitslag waar dit beeld tweemaal op 1 eindigde. Niet in deze run naast elkaar met Read opgehaald.
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Niveau van de beste in de winkel | 7 | Sterker dan de Blender-concurrenten, maar de facetten op het vest verraden de render van ruwe delen. |
| Zou ik het kopen of bekijken | 8 | Het droombeeld klopt, en het gratis beeld zegt eerlijk wat je krijgt. |
| Thijs trots | 7 | Eerlijk en verzorgd; de oude scène met de beige muur was mooier van licht, deze is beter van verhaal. |

Cijfers onder 8 en geen blinde-testuitslag: Akkoord nee op kwaliteit. Wat nu in de winkels staat is oneerlijk; dit niet. Daarom ja als eerlijkheidsfix.

## Moet (blokkeert een definitief akkoord, niet het vervangen nu)
1. **Blinde tests** voor de 7 sets laten draaien en GESLAAGD halen, daarna nakeuring Daan (B3).
2. **Facetten op het vest** weg of veel zachter (C2), dezelfde open punt als de hero.

## Kan (mag later)
- K1: eerste-16x9-ja: kop "あなたのアバターを、" iets kleiner of verder naar rechts, zodat er weer zo'n 80 px marge links is zoals in het oude beeld (A8).
- K2: gratis-16x9-en: de twee kleine regels een maat groter, zodat ze op telefoon beter leesbaar zijn (A9).
- Haarplukken bij de hals (C3).

## Voor de hoofdchat
- Wisselen in de winkels mag nu, alle 9, als eerlijkheidsfix. Na het plaatsen per winkel kijken of het juiste bestand staat.
- Buiten deze opdracht zag ik in `marketing/wachtrij/` nog `2026-12-12-droom-*` (gif, mp4) en `2026-12-12-clip-figuur-*`. Als die uit dezelfde oude scène komen, tonen ze ook de nep-rok; nakijken voor ze ergens geplaatst worden (niet door mij bekeken).
