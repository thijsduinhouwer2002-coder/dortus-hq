# Keuring V2 kerstmail XMAS30, ma 21 dec 2026, aparte keurder (Claude-agent, niet de maker)
Wat ik keurde: `organisatie/codex/team/rollen-2112/v2-kerst-2112.md` (secties 1 tot 5), plus de link met curl om 22:01 NL (`date -u` 21:01).
Akkoord: nee

Cijfers: 8 / 7 / 7 (top niveau / zelf kopen / Thijs trots)

## Deel A: klopt de lijst?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | "Alleen V1" klopt met de repo. `verkopen.csv` heeft 8 regels van $0: zes zijn Pro via code (CJP x2, i88 x2, CJH, CJE), één Split Pro-code (8 dec), één gratis VRoid-figuur (12 dec, V1). `meters/stand.md` vandaag 17:50: Gumroad Click Joints Free 0, VRoid-printkit 1 (GEZIEN). | feit | hoog | Gumroad /customers per product (bij Thijs) |
| A2 | V1 is mogelijk C8 (R6-3): C8 kreeg zijn code op 12 dec, printte de gratis figuur en V1 haalde de figuur op 12 dec via "direct". Is dat dezelfde persoon, dan is de groep **nul**. V2 noemt deze voorwaarde terecht; het is geen randgeval maar de waarschijnlijkste uitkomst. | vermoeden | midden | kopersadres V1 naast de draad van C8 in Gmail |
| A3 | Mail 3 aan V1 is volgens `geplaatst.md` nooit verstuurd: geen regel "mail V1", en de nieuwe kit-zips staan na "zips volgen" (r877, 16 dec 21:33) nergens als geplaatst. Dus nu geldt 3b als nieuwe draad, of 3a als de zip eerst geplaatst wordt. | feit (in de repo) | midden | Gmail Verzonden en Gumroad free-vroid-figure, inhoud |
| A4 | Uitsluitingen G5 en G7 terecht: betaalde kopers van Click Cuts (in de vriezer), niet "gratis", en ze kregen al bedankmail of reviewvraag (r879, reviews-en-testers r38). | feit | hoog | n.v.t. |
| A5 | Uitsluiting Split Pro-code terecht: affiliate-contact van 8 dec (r399), Split Pro in de vriezer; een kortingsmail voor ander product is in feite koude werving. | feit | hoog | n.v.t. |
| A6 | Uitsluiting niet opgehaalde 100%-codes (C8/R6-3, C9, C10, R9-2, R17-22, 21 dec) terecht: ze hebben Pro gratis klaarliggen; C10 vroeg zelf om januari. Strookt met `verkoop-2112/mail.md` ("geen prijs, geen kerstkorting"). | feit | hoog | n.v.t. |
| A7 | itch gratis: V2 zegt "geen mailadres", maar de reviewkaart van 17 dec (r54) zegt "itch.io niet nagekeken". Een $0-download via het betaalscherm van itch kan een adres met mailtoestemming geven. Niet bewezen dat er niemand is. | vermoeden | laag | itch dashboard, Purchases/Downloads van Click Joints gratis, kolom e-mail |
| A8 | "Geen herinnering" bij V1 komt uit de reviewkaart (r26: geen eigen herinnering op de reviewvraag). Gaat 3b als Re: in een onbeantwoorde reviewdraad, dan leest het als tweede duwtje in dezelfde draad. | feit (tekst kaart) | midden | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | 3a, 3b en K zeggen "Click Joints Pro is 30% off". Dat is letterlijk de verboden zin van **E3** zolang niet GEZIEN is dat Studio ook korting krijgt (H2 is GOK). V2 schrijft zelf in sectie 1 "alleen over Pro Personal", maar de tekst doet dat niet. | feit | hoog | claimlijst E3 |
| B2 | A1 goed: "Pro reads your character's rig and places the joints in one click" plus "in Blender"; daarna de A2-slotzin letterlijk ("Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning."). Geen "whole figure", geen "tells you why". | feit | hoog | A1, A2 |
| B3 | C3 en C5 schoon: geen "clicks", "snap", "holds a pose", "we printed", "in any pose". "I'd love to see a photo" belooft niets. | feit | hoog | C3, C5 |
| B4 | E1, E2, E4, E5 schoon: geen bedrag, geen "Superhive only", geen Superhive-prijs; alleen de Gumroad-link. | feit | hoog | E1 tot E5 |
| B5 | Link (curl zonder browser-UA, 21:01 UTC): HTTP 200, pad bewaard, paginadata `"selection_discounts":{"url_code":"XMAS30"...}` en `"discount_code":{"valid":false,"error_code":"inactive"}` op elke variant: Gumroad leest de code uit het pad, hij is nog niet actief (start 22 dec 00:00 NL). `price_cents` 1900. | feit | hoog | n.v.t. |
| B6 | Option-id: in de paginadata is `"id":"1mHrvgaPRTHFGYM4QWZSCA==","name":"Personal"` (Studio `Lzd8uGgb...`, Supporter `bQN5...`, quantity_left 0). De link gebruikt dezelfde id zonder `==`. De server zet `"option_id":null`; het voorkiezen doet de pagina zelf in de browser, dat is met curl niet te zien. Nu niet te zien: de prijs na korting en of de keuze Personal echt aanstaat; dat hoort bij de controle van 00:30. | feit (id) / vermoeden (voorkiezen) | hoog / midden | privévenster na 00:00 |
| B7 | "until December 26": de code loopt tot 26 dec 21:59 PST = 27 dec 00:59 VS-oost = 27 dec 06:59 NL. Voor Europa en VS-oost klopt het ruim (korting loopt langer dan gezegd). Voor de VS-west vervalt hij op de 26e om 21:59, niet om middernacht: kleine afwijking, onschuldig. | feit | hoog | eerlijk (regel 5) |
| B8 | Geen namen, adressen of codes van personen in het bestand (grep op `@`, CJ- en SP-codes: 0). Labels V1, C8, R9-2 enz. zijn geen persoonsgegevens. | feit | hoog | regel 2 |
| B9 | "the guide names every menu" staat op dortus.com in de FAQ ("This page names every menu and key you need"), niet in de claimlijst; mag, maar alleen als de link naar Gumroad de lezer ook bij die gids brengt. | vermoeden | laag | regel 5 |

## Deel C: zou een maker er blij van worden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Kort (3b: vijf zinnen plus link), persoonlijk ("Since you have the free VRoid figure"), en de droom komt in de eerste zin ("your own character on your desk"). Geen druk, "No need to reply". Voor iemand die de gratis figuur haalde voelt dit als een attent kerstbericht, niet als spam. | | |
| C2 | 3a vervangt de gekeurde reviewmail 3 en laat de reviewvraag weg. Terecht (geen korting en review in één mail), maar zo krijgt V1 nooit een reviewvraag voor de gratis figuur. | Na 26 dec, als V1 reageert, alsnog de reviewzin uit mail 3. | klein |
| C3 | De waarschuwingszin ("some joints may be skipped, so check every joint...") staat midden in een kerstmail en is de langste zin. Verplicht door A2, maar hij drukt de droom. | Geen vervanging nodig; eventueel de volgorde: droom, link, dan de grens. | klein |
| C4 | Geen afmeldregel. Bij een eerste commerciële mail aan een gratis downloader is één zin "If you'd rather not get mails like this, just say so." vriendelijk en veilig. | zie Kan 3 | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Korter en persoonlijker dan de standaard Gumroad-saleblast (Cleave stuurt een algemene "35% off"-post zonder persoonlijke opening); de droom eerst. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Ik zou klikken, maar "Click Joints Pro is 30% off" terwijl Studio misschien vol prijs blijft geeft bij doorklikken een teleurstelling op Studio; en V1 is mogelijk C8, die al een gratis Studio-code heeft. |
| Zou Thijs er trots op zijn? | 7 | Eén zin uit de claimlijst-verbodskolom (E3) in een mail onder zijn naam. Na moet 1 een 8. |

## Moet (blokkeert akkoord)
1. **E3 in 3a, 3b en K.** Vervang in 3a en 3b "Click Joints Pro is 30% off until December 26." door letterlijk:
   `Click Joints Pro Personal is 30% off until December 26.`
   en in tekst K "By the way, Click Joints Pro is 30% off until December 26," door letterlijk:
   `By the way, Click Joints Pro Personal is 30% off until December 26,`
   (Ziet de hoofdchat om 00:30 dat Studio ook 30% krijgt, dan mag "Pro" zonder "Personal", maar dat staat dan in `geplaatst.md`.)
2. **3b in een onbeantwoorde reviewdraad.** Vervang in 3b de zin "In de draad van mail 3 als die er is (Re:), anders nieuw met hetzelfde onderwerp zonder "Your free VRoid figure, and"." door letterlijk:
   `Is mail 3 al verstuurd en kwam er geen antwoord, dan geen kerstmail aan V1 (kaart 17 dec: geen eigen herinnering in die draad). Is mail 3 niet verstuurd, dan 3b als nieuwe draad met onderwerp "A Christmas offer on Click Joints Pro".`
3. **V1 is waarschijnlijk C8: eerst nakijken, niet pas "vooraf".** Vervang de uitkomstzin in sectie 2 door letterlijk:
   `Uitkomst: de mailbare groep is hooguit één persoon, V1, en waarschijnlijk nul: V1 haalde de figuur op 12 dec, dezelfde dag dat C8 zijn Studio-code kreeg en de figuur ging printen. De hoofdchat vergelijkt het kopersadres van V1 met C8 en met de printmaker van 14 dec vóór er iets gepland wordt; is het dezelfde, dan geen kerstmail.`

## Kan (mag later)
1. Tijd preciezer voor de VS-west: "until December 26 (ends 9:59 pm Pacific)" of simpelweg zo laten; het wijkt alleen daar af.
2. itch gratis echt nakijken (dashboard, downloads met e-mail) voordat "niet te mailen" als feit in de tabel staat; nu is het overgenomen, niet gezien (reviewkaart r54).
3. Eén afmeldzin vóór de groet in 3a en 3b: `If you'd rather not get mails like this, just say so.`
4. Bij de 00:30-controle in een privévenster bevestigen dat `?option=1mHrvgaPRTHFGYM4QWZSCA` (zonder `==`) Personal voorkiest en $13.30 toont; met curl is dat niet te zien (server `option_id` null).
5. Na 26 dec: als V1 reageert, de reviewzin uit mail 3 alsnog meegeven (3a liet hem terecht weg).

## Nakeuring
Wat ik keurde: `v2-kerst-2112.md` na verwerking (21 dec, alleen de drie moet-punten plus de verwerkte kan 2, 3 en 4). `check.py`: "Controle openbare repo: OK". Grep "Click Joints Pro is 30% off": 0.
Akkoord: ja
Cijfers: 8 / 8 / 8 (top niveau / zelf kopen / Thijs trots)

| Moet | Opgelost | Waar |
|---|---|---|
| 1. E3 | ja | r34 (3a), r48 (3b), r60 (K): "Click Joints Pro Personal is 30% off until December 26", letterlijk |
| 2. 3b niet als Re: in onbeantwoorde reviewdraad | ja | r44, letterlijke vervangzin; nieuwe draad met onderwerp "A Christmas offer on Click Joints Pro" |
| 3. V1 waarschijnlijk C8, eerst vergelijken | ja | r23, letterlijke uitkomstzin |

Afmeldzin: breekt niets. Geen claim, geen belofte, regel 4 juist beter gediend. 3a r37 leest goed na de fotozin. In 3b r51 staat "No need to reply, and if you'd rather not get mails like this, just say so": licht tegenstrijdig (geen antwoord nodig, maar zeg het), wel begrijpelijk.
Kan 2 (itch) en 4 (privévenster, r64) verwerkt.

Kan (nieuw, blokkeert niet):
1. 3b r51 strakker: `Have a good Christmas, and if you'd rather not get mails like this, just say so.` (zonder "No need to reply").
2. r23 zegt nog "wie de gratis add-on via Blender Extensions, itch of Printables haalt, laat geen adres achter", terwijl r15 nu zegt dat itch niet is nagekeken: "itch" daar weghalen of "(itch nog nakijken)" erbij.
3. Kop van 3b ("als mail 3 al WEL verstuurd is") botst met de nieuwe regel r44; kop wordt bijvoorbeeld "V1, als de nieuwe zip er nog niet staat (of mail 3 verstuurd is en V1 antwoordde)".
