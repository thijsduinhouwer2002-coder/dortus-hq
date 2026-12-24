# V43 · De gratis Pro demo op het moment dat iemand vastloopt · do 24 dec 2026
**Uitslag: het aanbod staat op bijna elke pagina, maar nergens bij een foutmelding of bij de uitslag van de gewrichtencheck. In onze logboeken stuurde tot nu toe één persoon modellen, twee keer; die persoon kocht. Drie plekken staan hieronder klaar.** Concept: nog te keuren, niets geplaatst. Verwacht weinig in aantallen: de Engelse docs hadden 7 bezoekers in zes dagen (D82). Register: geen nieuw product.

## 1. Waar staat het nu? (curl, 24 dec 17:45 NL; plaats = deel van de tekst dat erboven staat)
| Plek | Staat het er? | Woorden | Op het vastloopmoment? |
|---|---|---|---|
| `/click-joints/` | ja, 18%, blok op 33%, nog eens 84% | "Not sure? Send us your character first." | nee, bij twijfel voor de koop |
| `/click-joints/free/` | ja, 82% en knop op 97% | "Not sure? Send us your character first" | nee: "Stuck?" staat erboven en stuurt naar een enquête |
| `/click-joints/docs/` | ja, 2%, 81%, 93% | "Get a free Pro demo" | nee: "Messages and what to do" noemt het niet |
| `/click-joints/vroid/` | ja, 78% | "Send it to us for a free Pro demo" | nee, na alle stappen |
| `/click-joints/joint-check/` | **nee** | geen | nee |
| `/ja/click-joints/` | pagina bestaat niet (404); `/ja/avatar/` heeft een eigen blok | 無料の Pro デモ | nee |
| `/ja/click-joints/free/` | ja, in deel Pro en knop onderaan | 先にキャラクターを送ってください | nee |
| `/ja/click-joints/docs/` | **nee**, wel een hulpmail bij stap 8 (72%) | 困ったときは | half: hulp, geen demo |
| `/ja/click-joints/vroid/` | ja, onder de stappen | 無料のProデモ | nee |
| `/ja/click-joints/joint-check/` | **nee** | geen | nee |
| itch gratis / itch Pro | ja, 58% / 5% en 30% | "Not sure Pro works on your character?" | nee |
| Gumroad gratis / Pro | ja, onder de prijs / 16% en 59% | "See Pro on your own character first" | nee |
| README gratis versie (GitHub) | **nee**, wel mailadres en issues | geen | nee; laten zo |

Op `/feedback/` ("I got stuck in Blender") krijgt men een gids en GitHub, geen demo.
## 2. Hoeveel mensen, hoe snel? (GEZIEN, `commercie/geplaatst.md`)
- **Eén persoon, twee inzendingen.** De eerste kwam vóór het aanbod bestond. De tweede (11 dec 03:48) is op 11 dec rond 08:30 beantwoord: ruim 4,5 uur. Van de eerste staat geen aankomsttijd in het logboek; antwoord met beelden 10 dec 09:19.
- Sinds het aanbod live is (11 dec) vond ik **geen inzending van een nieuw iemand**. De drie mappen van 15 dec in de werkmap zijn proeven van onszelf.
- Knoppen `pro-demo-mail`, `gids-demo`, `results-demo`, `twijfel-demo`: 0 kliks van 10 t/m 24 dec (`meters/bronnen.csv`). `naar-pro-demo` en `hulp-vast` staan niet in de meter.
- **Beloof dus geen antwoordtijd.** Eén meting is te weinig. De mailbox kon ik niet lezen (koppeling geeft 0 resultaten), dus een gemiste mail sluit ik niet uit: **hoofdchat, zoek één keer op "Pro demo", ook in spam.**

## 3. Drie wijzigingen tegen de live pagina
Zet elk blok direct VOOR de genoemde regel; die staat één keer op de pagina. Het onderwerp verschilt per plek, zo tellen we ook echte mails en niet alleen kliks.

**A. `/click-joints/free/`, onder de lijst "Stuck?".** Voor `<p>Did it work? <a href="https://extensions.blender.org`
```html
<p id="stuck-demo"><strong>Still stuck on your own character?</strong> Send us the file, free. We try it in Blender with Click Joints Pro, our paid version. You get pictures of the joints it placed and a list of the ones it skipped. Your file needs a rig (bones): FBX, GLB, VRM or .blend. The pictures come from Blender, not from a printer, and not every character works. We use your file only for this and delete it after we reply. <a href="mailto:thijs@dortus.com?subject=Pro%20demo%20-%20stuck&amp;body=My%20character%20%28attached%2C%20or%20a%20download%20link%29%3A%0D%0A%0D%0AWhere%20I%20got%20stuck%3A%0D%0A" data-umami-event="demo-na-vastloop" data-umami-event-pagina="gratis-hulp">Email my character</a>, or write to thijs@dortus.com with the subject "Pro demo".</p>
```
Japans, `/ja/click-joints/free/`. Voor `<p>うまくいったら、<a href="https://extensions.blender.org`
```html
<p id="stuck-demo"><strong>自分のキャラクターでうまくいかないときは：</strong>ファイルをお送りください。無料です。有料版の Click Joints Pro を Blender で試し、入った関節の画像と、入らなかった関節の一覧をお送りします。ボーン（リグ）の入った FBX、GLB、VRM、.blend が必要です。画像は Blender で作ったもので、プリントした写真ではありません。うまくいかないキャラクターもあります。ファイルはこのためだけに使い、返信のあとに削除します。返信は英語になります。<a href="mailto:thijs@dortus.com?subject=Pro%20demo%20-%20stuck%20JA" data-umami-event="demo-na-vastloop" data-umami-event-pagina="ja-gratis-hulp">キャラクターをメールで送る</a>（宛先：thijs@dortus.com、件名：「Pro demo」）</p>
```
**B. `/click-joints/joint-check/`, in de uitslag.** Voor `<p id="verder">`
```html
<p id="demo"><strong>Want to see what Pro really does with it?</strong> This check only estimates. Email us the file and we run Click Joints Pro on it in Blender, free. You get pictures of the joints it placed and a list of the ones it skipped. This time your file does leave your computer: we use it only for this and delete it after we reply. The pictures come from Blender, not from a printer, and not every character works. <a href="mailto:thijs@dortus.com?subject=Pro%20demo%20-%20check&amp;body=My%20character%20%28attached%2C%20or%20a%20download%20link%29%3A%0D%0A%0D%0AHeight%20I%20want%20to%20print%3A%0D%0A" data-umami-event="demo-na-check" data-umami-event-pagina="joint-check">Email my character</a>, or write to thijs@dortus.com with the subject "Pro demo".</p>
```
Japans, `/ja/click-joints/joint-check/`. Voor `<p id="verder">`
```html
<p id="demo"><strong>Pro で実際にどうなるか見てみませんか？</strong>このチェックは予測です。ファイルをメールでお送りいただければ、Blender で Click Joints Pro をかけてみます。無料です。入った関節の画像と、入らなかった関節の一覧をお送りします。この場合は、ファイルがあなたのパソコンの外に出ます。このためだけに使い、返信のあとに削除します。画像は Blender で作ったもので、プリントした写真ではありません。うまくいかないキャラクターもあります。返信は英語になります。<a href="mailto:thijs@dortus.com?subject=Pro%20demo%20-%20check%20JA" data-umami-event="demo-na-check" data-umami-event-pagina="ja-joint-check">キャラクターをメールで送る</a>（宛先：thijs@dortus.com、件名：「Pro demo」）</p>
```
In `/click-joints/joint-check/pagina.js` (beide talen gebruiken dit bestand), voor `teken(uit);` + nieuwe regel + `return n;`: `if ($("demo")) $("demo").hidden = !n;`. Bij 0 verwachte gewrichten blijft het aanbod dus weg, net als Pro nu al: de check zit er meestal te gunstig naast, dus dan komt er bijna zeker niets uit. Bij 1 tot 9 staat het er wel.

**C. `/click-joints/docs/`, onder de foutmeldingen.** Voor `<h2 id="other"`
```html
<p id="messages-demo"><strong>Still getting a message on your own character?</strong> Email us the file, free. We run Click Joints Pro on it in Blender and send you pictures of the joints it placed and a list of the ones it skipped. Your file needs a rig (bones). The pictures come from Blender, not from a printer, and not every character works. We use your file only for this and delete it after we reply. <a href="mailto:thijs@dortus.com?subject=Pro%20demo%20-%20message&amp;body=My%20character%20%28attached%2C%20or%20a%20download%20link%29%3A%0D%0A%0D%0AThe%20message%20I%20get%3A%0D%0A" data-umami-event="demo-na-melding" data-umami-event-pagina="click-joints-docs">Email my character</a>, or write to thijs@dortus.com with the subject "Pro demo".</p>
```
Japans, `/ja/click-joints/docs/`. Voor `<p class="honest">Blenderの「自動のウェイトで」`
```html
<p id="messages-demo"><strong>ボーン（リグ）入りのキャラクターで、まだメッセージが出るときは：</strong>ファイルをメールでお送りください。無料です。Blender で Click Joints Pro をかけてみて、入った関節の画像と、入らなかった関節の一覧をお送りします。画像は Blender で作ったもので、プリントした写真ではありません。うまくいかないキャラクターもあります。ファイルはこのためだけに使い、返信のあとに削除します。返信は英語になります。<a href="mailto:thijs@dortus.com?subject=Pro%20demo%20-%20message%20JA" data-umami-event="demo-na-melding" data-umami-event-pagina="ja-click-joints-docs">キャラクターをメールで送る</a>（宛先：thijs@dortus.com、件名：「Pro demo」）</p>
```
**Meter:** zet `demo-na-vastloop`, `demo-na-check` en `demo-na-melding` naast `pro-demo-mail` in `meters/bronnen.py`, anders tellen ze niet mee.
**Getest:** op een kopie van de zes live pagina's: elk anker staat er één keer, HTML sluit, geen dubbele id. Niet in een browser gezien; het Japans is niet door een ander nagelezen. Oudere patches voor deze pagina's (D82, E53, V10, V13) liggen er ook: plaats op tekst, niet op regelnummer.

## 4. Wat kost een inzending, en kan het zonder Thijs?
- **Rekentijd (GEZIEN, `commercie/pro-demo/LEESMIJ.md`):** 135 s voor een Mixamo-figuur, 278 s voor VRoid, 12 minuten of meer voor een zwaar model. Eén Blender tegelijk, alleen op deze pc. Geen geld per stuk, wel tegoed van Claude voor zes stappen: bijlage ophalen, draaien, drie beelden bekijken, eigen noot, versturen, wissen.
- **Zonder Thijs: ja, door de hoofdchat.** De antwoordmail is gekeurd en `maak.py` vult hem in. Een gewone agent kan het niet alleen: die kan de mailbox niet lezen en Google Drive en WeTransfer vragen Chrome. Blender 5.3 en Pro 1.2.30 staan klaar; ik heb `maak.py` nu niet gedraaid.
- **Let op het verschil met de verkoop:** daar vond Pro zelf alleen de ellebogen; knieën en nek zetten wij met de hand. `maak.py` doet alleen het automatische deel. Komen er bij een serieuze vraag weinig gewrichten uit, zet er dan een paar met de hand bij en zeg welke.

## 5. Eerst regelen, anders klopt de tekst niet
1. **Wissen is nu half.** `--wis` wist de werkmap en de download, maar de mail met bijlage blijft in Gmail (staat in LEESMIJ stap 7). Verwijder na het antwoord ook die mail, ook uit de prullenbak, of schrijf "delete our working copy". Zet dit in LEESMIJ stap 7. In `dortus-uitgaven/klanten` staat nog materiaal van vóór dit aanbod en van daarna: nakijken.
2. **D82 stelt juist voor de demo van de site te halen** (0 kliks) en wacht op een ja van Thijs. Deze drie plekken gaan daar tegenin: kies één koers, plaats niet allebei. Mijn advies: houden tot 20 jan, want op het vastloopmoment is het nog nooit getoond.
3. Op `/free/` loopt een proef tot 60 bezoeken of 20 jan. Plaats B en C eerst; A erbij verandert die pagina, noteer dan de datum.
**Meten op 20 jan:** mails met "Pro demo -" in het onderwerp per plek, en de drie events. Geen enkele mail bij minstens 30 bezoeken aan deze pagina's samen: dan is het aanbod het probleem en niet de plek. Minder bezoek: geen oordeel.
