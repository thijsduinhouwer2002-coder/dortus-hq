# Keuring antwoordkaart Suuria (Japans), 21 dec 2026, aparte keurder (Claude, niet de maker)
Wat ik keurde: `commercie/antwoorden/2026-12-21-suuria.md` (mailtekst in het codeblok), naast `organisatie/codex/team/rollen-2112/claimlijst.md`, https://dortus.com/click-joints/docs/, de twee Japanse pagina's en https://duinhouwer8.gumroad.com/l/click-joints-pro (alles met curl, 21 dec).
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Korte uitleg: 2 zinnen (wat het is, wat Figure from rig doet) plus 1 zin advies. Binnen de opdracht van 2 tot 3 zinnen. | feit | hoog | tekst |
| A2 | Beide URL's geven 200, ook met `?utm_source=outreach-suuria&utm_medium=email` (curl 21 dec: 4 keer 200, geen omleiding). Eigen `utm_source`, goed. | feit | hoog | curl |
| A3 | Studio-code met plekken `<LINK>` en `<CODE>` aanwezig; variantnaam "Studio (commercial licence, up to 5 people)" staat letterlijk zo op Gumroad (curl). Knop heeft geen eigen tekst (`custom_button_text_option` null), dus de standaardknop "I want this!" klopt. | feit (knoptekst: vermoeden, Gumroad tekent de knop met script) | midden | kaart in Chrome openen |
| A4 | Stappen op Gumroad missen de laatste klik: na het invullen van het mailadres moet ze nog op de betaal/ontvang-knop drukken. "メールアドレスを入力すると、ダウンロードリンクがメールで届きます" slaat die stap over. | feit (Gumroad-afrekenen) | midden | proef in Chrome met de echte link, zonder af te rekenen |
| A5 | Ondertekend "Thijs, Dortus", kort en persoonlijk ("説明が足りず失礼しました" sluit aan op haar vraag). | feit | hoog | tekst |
| A6 | De twee gelinkte Japanse pagina's bevatten zelf verboden claims uit de claimlijst. `/ja/click-joints/vroid/`: "一覧に、各関節が何度まで曲がるかと、スキップした関節の理由が表示されるので、その関節は手で置けます" (A2 én A6). `/ja/avatar/`: "入らない関節はスキップされ、その理由が一覧に表示されます。" (A2). De claimlijst noemt in tabel A2-live alleen de Engelse pagina's; de Japanse ontbreken daar. Wij sturen haar precies naar die zinnen, en zij vroeg om materiaal, dus ze gaat ze lezen. | feit | hoog | curl op beide pagina's (GEZIEN 21 dec) |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen 'snap', 'clicks', 'whole figure', geen "alle gewrichten", geen belofte dat Pro meldt welk gewricht het oversloeg (A1, A2 in de mailtekst zelf schoon). "球体関節と蝶番関節を配置し" klopt met de docs ("ball joints at the shoulders and neck, ... hinges with an end stop at the elbows and knees"). | feit | hoog | claimlijst A1, A2, A5 |
| B2 | Geen hand-plaatsbelofte (A6) in de mailtekst. | feit | hoog | claimlijst A6 |
| B3 | Geen teststrip aangeboden; wel "まずはご自身のモデルから関節をひとつだけ試し印刷", gelijk aan de toegestane zin B3/C3 ("test one joint from your own model before printing the whole figure"). | feit | hoog | claimlijst B3, C3 |
| B4 | Niet beweerd dat wij printten; "結果はモデルによって異なる" staat erin. Mist alleen het tweede deel van de A2-slotzin ("even if you see no warning"); met "すべての関節を確認" is het in de mail zelf verdedigbaar. | feit | midden | claimlijst A2-slotzin |
| B5 | Geen bedragen behalve "$0" bij de gratis code; geen betaalde deal, geen affiliate-toezegging. | feit | hoog | opdracht, regel 1 |
| B6 | Geen persoonsgegevens in de kaart (adres staat in de draad, niet in de repo). | feit | hoog | harde regel 2 |
| B7 | Taal (streng): natuurlijk en beleefd, maar de afsluiting "ご不明な点があれば、このメールにご返信ください。" + direct de naam is kortaf voor een Japanse zakelijke mail; een slotgroet als "よろしくお願いいたします。" ontbreekt. "試し印刷" klinkt naar papier printen; bij 3D-printen is "テストプリント" of "試しに出力" gangbaar. "コード <CODE> が入力済みで価格が $0 になります" is begrijpelijk maar stroef. "蝶番関節" wijkt af van "ヒンジ" dat de gelinkte Japanse pagina's gebruiken (11 en 5 keer). | feit (taal), vermoeden (hoe zij het leest) | midden | opdracht: natuurlijk Japans |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Zij vroeg om materiaal; ze krijgt twee pagina's maar geen beeld. | Eén zin bij de VRoid-link dat er renders van een VRoid-voorbeeldavatar op staan, zodat ze weet waarom ze moet klikken. | klein |
| C2 | De droom ontbreekt bijna: het is techniek (rig, gewrichten, onderdelen). | Halve zin over wat zij eraan heeft, bv. haar eigen VRoid-personage als poseerbare figuur, ook om te verkopen met de Studio-licentie. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Helder en eerlijk, maar slot kortaf en "試し印刷"; een goede Japanse zakelijke mail (zoals BOOTH-makers onderling schrijven) sluit af met よろしくお願いいたします. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Gratis Studio is aantrekkelijk, maar de gelinkte pagina's beloven meer dan Pro doet (A6), en dat is wat ze leest. |
| Zou Thijs er trots op zijn? | 7 | Mailtekst zelf netjes; met de verboden zinnen op de doelpagina's en de stroeve slotregels nog niet. |

## Moet (blokkeert akkoord)
1. De gelinkte Japanse pagina's bevatten verboden claims: `/ja/click-joints/vroid/` "スキップした関節の理由が表示されるので、その関節は手で置けます" (A2 en A6) en `/ja/avatar/` "入らない関節はスキップされ、その理由が一覧に表示されます。" (A2). Eerst die zinnen op beide pagina's vervangen door de Japanse versie van de A2-slotzin en A6-toegestaan (rol 6 Site, en ze toevoegen aan tabel A2-live), en dan pas versturen; of een link kiezen zonder die claim.
2. Slot natuurlijk maken: na "ご不明な点があれば…" een slotgroet "よろしくお願いいたします。" toevoegen vóór "Thijs, Dortus" (bv. "ご不明な点がございましたら、お気軽にこのメールへご返信ください。よろしくお願いいたします。").

## Kan (mag later)
1. "試し印刷" vervangen door "テストプリント" (of "試しに出力").
2. "蝶番関節" gelijktrekken met "ヒンジ" zoals op de Japanse pagina's.
3. Gumroad-stap afmaken: na het mailadres ook de knop om te bestellen noemen (knoptekst eerst in Chrome bekijken), en "コード <CODE> が入力された状態で、価格が $0 と表示されます" i.p.v. "入力済みで価格が $0 になります".
4. Eén zin droom of beeld (deel C1, C2).
5. Eventueel A2-slotzin compleet: "警告が出ていなくても" bij "すべての関節を確認".

## Nakeuring 21 dec
Nakeuring door een aparte keurder (Claude, skill keuren), 21 dec 19:58 NL. Japanse pagina's opnieuw met curl gelezen. check.py op de kaart: OK.
Akkoord: nee (alleen door moet 1, de site; de mailtekst zelf is in orde)

| Moet | Opgelost | Citaat / bewijs |
|---|---|---|
| 1 verboden zinnen op de gelinkte Japanse pagina's | nee, staan nog live | curl 21 dec ~19:55 NL, beide 200. `/ja/click-joints/vroid/`: "一覧に、各関節が何度まで曲がるかと、スキップした関節の理由が表示されるので、その関節は手で置けます。" (A2 en A6). `/ja/avatar/`: "入らない関節はスキップされ、その理由が一覧に表示されます。" (A2), en ook "脚がくっついているアバター（ズボンなど）では、股関節は理由付きでスキップされます。" (randgeval van A2, rol 6 meenemen). De schrijver kan dit niet oplossen; rol 6 Site. |
| 2 Japans slot | ja | "ご不明な点がございましたら、お気軽にこのメールへご返信ください。\nよろしくお願いいたします。" Natuurlijk en gangbaar. |

Kan-punten:
- Kan 1 ja: "関節をひとつだけテストプリントする".
- Kan 2 ja: "ボールジョイントとヒンジを配置し", gelijk aan de Japanse pagina's.
- Kan 3 ja: "コード <CODE> が入力された状態で、価格が $0 と表示されます。「I want this!」を押し、メールアドレスを入力して注文を確定すると、ダウンロードリンクがメールで届きます。" Laatste stap staat er nu.
- Kan 5 ja: "警告が出ていなくても、プリントする前にすべての関節を確認し".
- Kan 4 (droom) niet verwerkt; mag.

Japans streng nagelezen: beleefd, natuurlijk, geen fouten die blokkeren. Kleine punten (kan):
- "リンクを開いて「Studio …」を選ぶと、コード <CODE> が入力された状態で" leest alsof het kiezen van de variant de code invult; de link vult hem in. Beter: "リンクを開くとコード <CODE> が入力された状態になっています。「Studio …」を選ぶと、価格が $0 と表示されます。"
- De lange zin "結果はモデルによって異なるため、…確認し、まずは…テストプリントすることをおすすめしています" is correct maar zwaar; mag in twee zinnen.
- De A2-slotzin mist nog "一部の関節がスキップされることがあります"; met "警告が出ていなくても…すべての関節を確認" is het in de mail verdedigbaar.
Nieuwe fouten in de mail: geen.

| Vraag | Cijfer |
|---|---|
| Ziet het er top uit? | 8 (mailtekst) |
| Zou ik het zelf kopen of bekijken? | 7 (zij leest de gelinkte pagina's, en die beloven nog meer dan Pro doet) |
| Zou Thijs er trots op zijn? | 7 (zelfde reden) |
Open moet-punt: 1, de verboden zinnen op /ja/click-joints/vroid/ en /ja/avatar/ (rol 6). Zodra die weg zijn (curl laat het zien), is de kaart akkoord zonder nieuwe keuring van de mailtekst.
