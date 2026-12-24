# Keuring VRoid-makertest (protocol en drie conceptmails), vr 18 dec 2026 12:40 NL, aparte keurder
Wat ik keurde: `organisatie/codex/team/vroid-makertest/protocol.md`, `commercie/plaatsrij/vroid-makertest-togari.md` (C3), `commercie/plaatsrij/vroid-makertest-egomixer.md` (C6), `commercie/plaatsrij/vroid-makertest-hakua.md` (C7), zoals ze op 18 dec 12:35 NL in de werkmap stonden (niet gecommit).
Akkoord: **nee** (vier moet-punten, alle vier klein; na verwerking één nakeuring op alleen die punten)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Wat ik zelf nakeek (GEZIEN, 18 dec)
- `rig.py` regel 1020 `bl_label = "Figure from rig"`, regel 1026 `BoolProperty(name="More bones", default=False, description="Also the ankles")`, regel 1419 `Skipped: {'; '.join(overgeslagen)}` als WARNING-report; elke regel is `naam (reden)` (regels 1161, 1372, 1380, 1387). Er is geen paneel dat de Skipped-lijst blijft tonen (alleen `cj_rig_overgeslagen` als eigenschap op het object, regel 1396). Klopt met het protocol.
- `producten/blender-gewrichten/kern/botten.py` regel 11: `STANDAARD = ("SHOULDER", "ELBOW", "HIP", "KNEE", "NECK")`, dus zonder enkels 9 gewrichten. Klopt.
- curl: https://dortus.com/click-joints/vroid/ met `utm_source=makertest-c3`, `-c6`, `-c7` alle drie 200; anker `id="blender"` bestaat. De sectie zegt: hernoemen naar .glb, Bone Dir Temperance, VRM-add-on "Not tested with Click Joints yet", daarna **schalen naar ongeveer 30 cm** ("much smaller, and the elbows are skipped"), **Check mesh en Make watertight**, dan Figure from rig, dan Export in stap 3.
- Gumroad Pro: "latest 1.2.30, 15 Dec" (curl 18 dec).
- C3: B1 in `bundel-avatar-2026-12-04.md` (ELEXY6, full-scratch, VRM inbegrepen, gemaakt in Blender); `geplaatst.md` regel 289 (verstuurd 5 dec 08:35) en **regel 295: togari "belooft geen feedback"; wij stuurden toen installatie, VRM-import en het advies haar en gitaar eerst weg**; regel 368 fotovraag 7 dec; `verkopen.csv` regel 6 (5 dec, elexy6, $0). Reviews-en-testers regel 51 en 89 (testersmail vr 18 dec 01:40).
- C6: `2026-12-15-egomixer-ja.md` en `-update-egomixer.md`, `geplaatst.md` regels 759, 767, 769 (CJE[code staat bij Thijs] 15 dec 09:16 NL). Klopt.
- C7: `2026-12-14-hakua-zelf.md`, `2026-12-15-update-hakua.md`, `geplaatst.md` regel 805 (CJH[code staat bij Thijs] 15 dec 16:20 NL, "modelleert eerst, dat duurt even"). Klopt.
- H1: `2026-12-17-gin-hamill-ja.md`, `geplaatst.md` regels 903 en 904. Klopt.
- `python3 organisatie/controle/check.py` op de vier bestanden: OK. Geen mailadres behalve thijs@dortus.com, geen gedachtestreepjes.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Protocol dekt de opdracht: 9 verwachte gewrichten vooraf, drie vragen (a) (b) (c), geen print of passing beloofd, drie maten plus "melding gezien", stopregel bij stille uitval, wachten op PRO-SCHOUDER-1812 en nulmeting op dezelfde versie. | feit | hoog | |
| A2 | De mails geven een eigen, kortere stappenlijst ("open in Blender, click Figure from rig, export") die de pagina tegenspreekt: geen schaal naar 30 cm, geen Check mesh of Make watertight. Bij C6 en C7 is de pagina zelfs alleen "if it's a VRM". Een maker die de mail volgt, draait dus op een andere maat dan de nulmeting (30 cm) en de pagina zegt zelf dat kleiner de ellebogen kost. Dan meten we onze mail, niet product plus pagina. | feit (tekst naast pagina gelegd) | hoog | Moet 1 |
| A3 | "Tijd tot resultaat" en "juist aangewezen ontbrekende delen" (score tegen de Skipped-regel uit hun schermafbeelding of geplakte tekst) staan in het protocol, maar geen mail vraagt naar tijd of schermafbeelding. Twee van de vier maten zijn dan niet te meten. | feit | hoog | Moet 2 |
| A4 | Volgorde stap 3: zonder antwoord op 23 dec alsnog de makertest naar C3. Hij beloofde op 5 dec geen feedback, gaf geen antwoord op de fotovraag van 7 dec en krijgt 18 dec de testersmail. Een vierde bericht, met de zwaarste vraag tot nu toe, is geen "één vriendelijke herinnering" meer en botst met "geen druk". Ook "eerste keus" voor wie geen feedback beloofde is wankel. | feit (geplaatst.md 295, 368) | hoog | Moet 3 |
| A5 | C3 kreeg op 5 dec al hulp (installatie, VRM-import, advies haar en gitaar eerst weg). Het protocol noemt dat niet en de mail zegt "without me explaining anything". De test is bij hem dus niet helemaal "zonder hulp"; dat moet in kandidaatrij en uitslag staan, anders lezen Codex en de hoofdchat een te mooie uitkomst. | feit | hoog | Moet 4 |
| A6 | De mails vertellen vooraf dat er een melding hoort te komen. Dat vroeg de opdracht (eerlijk zijn), maar het maakt "melding gezien" optimistisch: een koper die niets weet, let minder op. | vermoeden | midden | Kan 3 |
| A7 | PRO-CONTROLE (aan-claude.md regel 21): ook met de patch "zonder beide armbotten of zonder nek geen melding". "It should tell you which one" is dus niet in alle gevallen waar; "should" houdt het eerlijk genoeg, en de stopregel vangt het. De nulmeting moet die bekende gaten wel benoemen. | feit | midden | Kan 6 |
| A8 | De live pagina zegt "The list shows how far each joint bends, in degrees, and why a joint was skipped". In de code is de reden alleen een Blender-report (statusbalk en Info-log), geen blijvende lijst (protocol zegt dat ook, GEZIEN). Dat is een belofte op de pagina die de test kan weerleggen; buiten deze vier bestanden, wel melden. | feit (curl en rig.py) | midden | Kan 7 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens: alleen openbare namen (togari, 凡, 霧狼ハクア, Gin), adressen "staan bij Thijs"; check.py OK. | feit | hoog | 2 |
| B2 | Niets verstuurd, alles CONCEPT, hoofdchat verstuurt na keuring als antwoord in bestaande draden. | feit | hoog | 4 |
| B3 | Niet beweerd dat wij printten of dat het klikt; "No printing needed", geen passing. Cijfers met GEZIEN of onbekend. Geen v1.3, geen geld, geen affiliate. | feit | hoog | 5 |
| B4 | Nasturen aan C3 op 23 dec (zie A4). | feit | hoog | 4 (één herinnering, geen spam) |
| B5 | Nederlands zonder gedachtestreepjes; zin "Webpagina's lees je met curl" staat erin. | feit | hoog | 3, 8 |
| B6 | utm per maker (makertest-c3, -c6, -c7), alle drie curl 200. | feit | hoog | meten |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Toon is goed: kort, eerlijk over het overslaan, "fine to say no", vastlopen is ook een antwoord. Past bij gin-hamill en hakua-zelf. | | |
| C2 | De mails gaan pas uit als antwoord op een "yes", maar openen met "A small request, and fine to say no" zonder het ja te noemen. Dat leest alsof we hun antwoord niet lazen. | Kan 1 | klein |
| C3 | Japans leest beleefd en klopt inhoudelijk met het Engels (C6 en C7 regel voor regel naast elkaar gelegd; Hakua mist niets, C6 mist niets). Een paar plekken zijn stroef of te hard, zie Kan 2. | Kan 2 | klein |
| C4 | Hakua wil printen; "Before you print, could you try it like this?" vraagt haar te wachten. | Kan 4 | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | protocol 8, mails 7 | Protocol is meetbaar en eerlijk. Mails zijn vriendelijk, maar hun eigen stappenlijst wijkt af van de pagina en twee maten worden niet gevraagd (Moet 1, 2). Vergeleken met de gekeurde gin-hamill-ja.md, die naar één gids wijst in plaats van eigen stappen. |
| Zou ik het zelf doen op basis van dit? | 8 | Duidelijk wat het kost (geen print) en waarom. |
| Zou Thijs er trots op zijn? | 7 | Niet met een vierde onbeantwoorde mail aan togari (Moet 3). |
Na Moet 1 tot 4 verwacht ik 8 of hoger.

## Moet (blokkeert akkoord)

**Moet 1 (alle drie mails): de pagina is de handleiding, geen eigen kortere stappenlijst.**
Engels, C3, vervang de alinea "What it would take: ..." door:
> What it would take: update Pro to [VERSIE] from your Gumroad library, then follow this page from "Open it in Blender" to the export, with ELEXY6: https://dortus.com/click-joints/vroid/?utm_source=makertest-c3#blender That page is the only help I'd give. Use "Figure from rig" with the default settings ("More bones" off), then open the exported parts in your slicer. No printing needed.

C6 Engels, vervang "What it would take: ..." tot en met de link door:
> What it would take: update Pro to [VERSIE] from your Gumroad library, then follow this page from "Open it in Blender" to the export, with your character (if it isn't a VRM, just open it in Blender as usual and start at "Make it about 30 cm tall"): https://dortus.com/click-joints/vroid/?utm_source=makertest-c6#blender That page is the only help I'd give. Use "Figure from rig" with the default settings ("More bones" off), then open the exported parts in your slicer. No printing needed.

C6 Japans, vervang de alinea 「お願いしたい手順：…」 tot en met de link door:
> お願いしたい手順：Gumroad のライブラリから Pro を [VERSIE] に更新し、こちらのページ（英語）の「Open it in Blender」から書き出しまでを、ご自身のキャラクターで進めてください（VRM でない場合は、いつもどおり Blender で開き、「Make it about 30 cm tall」から始めてください）。こちらからの説明はこのページだけです。「Figure from rig」は初期設定のまま（「More bones」はオフ）で使い、書き出したパーツをスライサーで開いてください。プリントは不要です。
> https://dortus.com/click-joints/vroid/?utm_source=makertest-c6#blender

C7 Engels, vervang de tweede alinea door:
> Before printing, could you try it this way? Update Pro to [VERSIE] from your Gumroad library, then follow this page from "Open it in Blender" to the export, with your character (if it isn't a VRM, open it in Blender as usual and start at "Make it about 30 cm tall"): https://dortus.com/click-joints/vroid/?utm_source=makertest-c7#blender Use "Figure from rig" with the default settings ("More bones" off), then open the exported parts in your slicer.

C7 Japans, vervang de alinea 「印刷の前に、…」 tot en met de link door:
> プリントの前に、次の方法で試していただけますか。Gumroad のライブラリから Pro を [VERSIE] に更新し、こちらのページ（英語）の「Open it in Blender」から書き出しまでを、ご自身のキャラクターで進めてください（VRM でない場合は、いつもどおり Blender で開き、「Make it about 30 cm tall」から始めてください）。「Figure from rig」は初期設定のまま（「More bones」はオフ）で使い、書き出したパーツをスライサーで開いてください。
> https://dortus.com/click-joints/vroid/?utm_source=makertest-c7#blender

Pas de Nederlandse terugvertalingen mee aan.

**Moet 2 (alle drie mails): vraag naar tijd en, vrijblijvend, een schermafbeelding.** Anders zijn "tijd tot resultaat" en "juist aangewezen" niet te meten.
Engels (alle drie), zet direct na de zin met de drie dingen:
> And roughly how long it took, plus a screenshot of the slicer and of the message if that's easy.

Japans (C6 en C7), zet direct na 「…どこでつまずいたか。」:
> あわせて、だいたいの所要時間と、もし手間でなければスライサーとメッセージのスクリーンショットもいただけると助かります。

**Moet 3 (protocol, Volgorde): geen nasturen zonder ja.** Vervang stap 3 door:
> 3. Geen antwoord op de testersmail van 18 dec: niets nasturen. De makertest gaat alleen als antwoord naar wie zelf ja zei. C3 beloofde op 5 dec geen feedback en antwoordde niet op de fotovraag van 7 dec (`geplaatst.md` regels 295 en 368); een extra mail is daar druk.

En in de kandidatentabel bij C3, kolom Geschikt: `ja, alleen na zijn ja` in plaats van `**eerste keus**`. Volgorde in stap 2 mag blijven (C3, C6, C7), want alleen wie ja zei, krijgt hem.

**Moet 4 (protocol, kandidaat C3): eerdere hulp vastleggen.** Zet in de rij C3, kolom "Afspraak staat in", erbij:
> Kreeg 5 dec al hulp: installatie, VRM-import en het advies haar en gitaar eerst weg (`geplaatst.md` regel 295). Bij hem is de test dus niet helemaal zonder hulp.

En onder Meten, na de zin over `uitslag.md`:
> Per maker ook: eerdere hulp van ons vóór de test (ja of nee, wat).

## Kan (mag later)
1. Erken het ja (alle drie, want ze gaan alleen na een ja). Engels eerste zinnen: "Thanks for the yes! Here's the first thing I'd love you to try, and it's fine to skip it." Japans: 「ご返信ありがとうございます。さっそくですが、最初に試していただきたいことがあります。もちろん、お断りいただいても大丈夫です。」 Bij Hakua blijft de zin over haar personage ervoor staan.
2. Japans fijner: 印刷 wordt プリント (C6 「印刷は不要です」, C7 「印刷の前に」, zoals keuring 15 dec K4); C6 「実際のキャラクターにどう動くか」 wordt 「実際のキャラクターでどう動くか」; 「知りたいのです」 wordt 「知りたいと考えています」 (minder nadrukkelijk); 「（その件のメッセージを見たか）」 wordt 「（それについてのメッセージが出たか）」; C7 「今回は事前に何も説明しません」 wordt 「今回はあえて事前の説明はしないでおきます」 (zachter).
3. Schrijf in `uitslag.md` bij "Melding gezien" dat de mail de melding vooraf noemde, zodat niemand het als blinde vindbaarheid leest.
4. Hakua: "Before printing" kan als uitstel van haar print voelen. Liever: "If you haven't printed yet, could you try it this way first?" / 「まだプリント前でしたら、先に次の方法で試していただけますか。」
5. Protocol: pad voluit `producten/blender-gewrichten/kern/botten.py`; en noteer dat meerdere overgeslagen gewrichten in één regel staan, gescheiden door "; ".
6. Nulmeting: zet de bekende gaten uit PRO-CONTROLE erbij (zonder beide armbotten of zonder nek geen melding), zodat een stille uitval daar meteen te herkennen is.
7. Signaal voor de hoofdchat (buiten deze bestanden): de pagina belooft "The list shows ... why a joint was skipped", maar de reden staat alleen in de Blender-report (statusbalk, Info-log). Deze test laat zien of dat klopt; zo niet, de zin op de pagina aanpassen.
8. Codex noemt in TOEPASSING-04 de pagina https://dortus.com/avatar/vroid-figure/; de mails wijzen naar /click-joints/vroid/#blender (opdracht hoofdchat). Prima, maar zet in het protocol welke van de twee de proef is, zodat de latere paginatest niet op de verkeerde meet.

## Nakeuring
Vr 18 dec 2026, dezelfde keurder, alleen Moet 1 tot 4 opnieuw gelezen in de vier bestanden.
Akkoord: **ja**

- Moet 1, verwerkt. C3, C6 en C7 (Engels en Japans) verwijzen nu naar de pagina van "Open it in Blender" tot de export, met de regel voor wie geen VRM heeft ("Make it about 30 cm tall"). "More bones" staat uit. Links met makertest-c3, -c6 en -c7 zijn dezelfde die op 18 dec 200 gaven. De terugvertalingen lopen mee.
- Moet 2, verwerkt. Alle drie vragen naar de tijd en naar een schermafbeelding van de slicer en de melding (Engels letterlijk zoals voorgesteld; Japans in C6 en C7 letterlijk).
- Moet 3, verwerkt. In Volgorde stap 3 staat "niets nasturen", alleen na een ja. Bij C3 staat "ja, alleen na zijn ja".
- Moet 4, verwerkt. De rij C3 noemt de hulp van 5 dec (`geplaatst.md` regel 295). Onder Meten staan de regel "eerdere hulp per maker" en de opmerking dat het geen blinde vindbaarheidstest is.

Geen moet-punten meer.
Resterende kan-punten (niet blokkerend):
- Japans: 「（その件のメッセージを見たか）」 in C6 en C7 kan nog worden 「（それについてのメッセージが出たか）」.
- Japans: 「知りたいのです」 in C6 kan nog worden 「知りたいと考えています」.
- Kan 7 is een signaal voor de hoofdchat over de zin op de pagina en blijft open.
