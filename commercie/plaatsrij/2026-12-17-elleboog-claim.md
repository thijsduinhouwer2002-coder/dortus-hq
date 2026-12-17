# Elleboog-claim Click Joints: eerlijk maken (17 dec 2026)

STATUS: GEPLAATST 17 dec (Gumroad x2, Superhive, BOOTH; curl GEZIEN); was GEKEURD (keurder-elleboog-claim, 17 dec, akkoord na de moet-punten; keuring: commercie/plaatsrij/2026-12-17-elleboog-claim-keuring.md)

**Waarom (GEZIEN):** op Avatar D (gratis VRoid-kit) botsen de ellebogen al bij 129,78° (links) en 129,82° (rechts): de onderarm loopt in de bovenarm, 25 mm van de as. De knieën halen 134,98°, dat valt binnen de speling samen met de aanslag op 135°. Bron: `organisatie/codex/droombeelden/controle-d/keuring-claude.md`. Oorzaak: de beweegproef telt alleen driehoeken binnen een bol rond het draaipunt (`scharnier.py` regel 424 en 425), dus vlees verderop telt niet mee.

**Regel voor de nieuwe tekst:** de knie mag 0 tot 135° blijven. De elleboog van Avatar D wordt "0° to about 130°". Bij Pro is 135 een aanslag die je kunt kiezen; dat blijft waar, maar we zeggen niet meer dat de elleboog of knie tot 135° buigt. Andere figuren (Mixamo-testfiguur, MakeHuman) zijn niet nagemeten: daar noemen we alleen de aanslag.

Alle huidige zinnen hieronder: GEZIEN met curl op 17 dec 2026, 14:10 NL.

## Winkels (plaatst de hoofdchat)

### 1. Gumroad, free-vroid-figure
https://duinhouwer8.gumroad.com/l/free-vroid-figure, blok "Joints"
- Nu: `Elbows and knees: hinges that bend 0° to 135°`
- Nieuw (twee regels):
  - `Knees: hinges that bend 0° to 135°`
  - `Elbows: hinges that bend 0° to about 130°`

### 2. Gumroad, click-joints-pro
https://duinhouwer8.gumroad.com/l/click-joints-pro
- Nu: `hinges at the elbows and knees that stop where the rig says (0° to 135° when the rig sets no limit)`
- Nieuw: `hinges at the elbows and knees that stop where the rig says (a 135° end stop when the rig sets no limit; a full arm can meet itself sooner: on our free VRoid figure the elbows stop at about 130°)`
- Nu: `Hinges at the elbows and knees that stop where your rig stops (or at 90, 115 or 135 degrees), so a knee does not bend backwards.`
- Nieuw: `Hinges at the elbows and knees that stop where your rig stops (or at an end stop of 90, 115 or 135 degrees), so a knee does not bend backwards.`

### 3. Superhive, click-joints-pro
https://superhivemarket.com/products/click-joints-pro
- Dezelfde twee zinnen als bij Gumroad Pro staan er letterlijk; dezelfde vervanging.

### 4. BOOTH, item 9318023 (gratis VRoid-figuur, Japans)
https://dortus.booth.pm/items/9318023.json, veld description, blok 関節
- Nu: `・ひじ、ひざ：ヒンジ（0°〜135°）`
- Nieuw (twee regels):
  - `・ひざ：ヒンジ（0°〜135°）`
  - `・ひじ：ヒンジ（0°〜約130°）`

### Gecontroleerd, geen 135-claim
- BOOTH 9296907, 9296940, 9304014, 9410457: geen 135 of graden-bereik voor ellebogen (GEZIEN, JSON).
- Gumroad click-joints-free, Superhive click-joints: geen 135 (GEZIEN).
- Jinxxy https://jinxxy.com/Dortus/click-joints-pro: curl gaf 404, de winkel laadt met JavaScript; niet te controleren met curl. Hoofdchat: kijk in Chrome of er "135" staat.
- ArtStation: curl gaf 403. Hoofdchat: zelfde controle in Chrome.
- Ook nog: de README in de ZIP van de gratis kit zegt "Hinge · 0–135°" per gewricht (GEZIEN in de keuring). Hoort bij de eigenaar van de kit bij de volgende uitgave.

## dortus.com (zet de maker zelf live na keuring)

| Pagina | Nu | Nieuw |
|---|---|---|
| /avatar/free-kit/ | `Elbows and knees: hinges that bend 0° to 135°` | `Knees: hinges that bend 0° to 135°` en `Elbows: hinges that bend 0° to about 130°` |
| /ja/avatar/free-kit/ | `ひじ、ひざ：ヒンジ（0°〜135°）` | `ひざ：ヒンジ（0°〜135°）` en `ひじ：ヒンジ（0°〜約130°）` |
| /avatar/ | `Elbows and knees: hinges that bend 0 to 135°. The VRoid rig sets no limits, so 135° is the preset.` | `Knees: hinges that bend 0 to 135°. Elbows: 0 to about 130°, where the forearm meets the upper arm before the 135° stop. The VRoid rig sets no limits, so 135° is the preset stop.` |
| /ja/avatar/ | `ひじとひざ：0〜135度曲がるヒンジ。このリグには曲がる範囲の設定がないので、135度はプリセットの値です。` | `ひざ：0〜135度曲がるヒンジ。ひじ：0〜約130度（135度のストッパーの手前で前腕が上腕に当たります）。このリグには曲がる範囲の設定がないので、135度はプリセットのストッパーです。` |
| /avatar/vroid-figure/ | `Elbows and knees: hinges that bend 0 to 135°.` | `Knees: hinges that bend 0 to 135°. Elbows: 0 to about 130°, where the forearm meets the upper arm.` |
| 7 gidsen (avatar/gids: mmd-model-3d-print, vrchat-avatar-3d-print, vrchat-avatar-figure, vrm-to-stl, vroid-vrm-to-3d-print, vtuber-model-3d-print; click-joints/gids/articulated-figure-3d-print-blender), alinea "What we tested" over AvatarSample_D | `Elbows and knees got hinges that bend 0 to 135°,` | `The knees got hinges that bend 0 to 135° and the elbows hinges that bend 0 to about 130°,` |
| /ja/avatar/gids/vroid-figure-3d-print/ en /ja/avatar/gids/vroid-figure-after-pixivfactory/ | `ひじとひざは0〜135度曲がるヒンジ` | `ひざは0〜135度、ひじは0〜約130度曲がるヒンジ` |
| /click-joints/docs/, uitslag VRoid (9 van 9) | `both elbows and knees as hinges that bend 0 to 135°,` | `both knees as hinges that bend 0 to 135° and both elbows as hinges that bend 0 to about 130°,` |
| /click-joints/docs/, uitslag Mixamo-testfiguur (7) en /click-joints/gids/mixamo-character-3d-print/ (niet nagemeten) | `both elbows and knees as hinges that bend 0 to 135°` | `both elbows and knees as hinges with a 135° end stop` |
| /click-joints/docs/ #hinge-bent, MakeHuman-elleboog (niet nagemeten), twee keer | `placed with a range of 0 to 135°` | `placed with a 135° end stop` |

Blijft staan (waar, het gaat over de aanslag die je kiest): "end stop at 90, 115 or 135 degrees" op /, /click-joints/docs/, de hinge-gids; "135° by default" op /click-joints/vroid/ en de Mixamo-gids; 90°・115°・135° op /ja/click-joints/vroid/, /ko/, /zh-hans/, /zh-hant/; de video-alt op /click-joints/ ("the left knee bends up to its 135 degree stop", gaat over de knie). /ja/ en /click-joints/ zelf: geen elleboog-135 (GEZIEN).

## Productfout (voor de eigenaar, niet voor deze kaart)
De beweegproef van Pro meldt 135° terwijl de elleboog eerder botst. Zolang dat zo is, kan "Every joint shows how far it bends" te hoog uitvallen. Zie het advies in de keuring D-SCHARNIER.
