# Keuring reviewvraag do 17 dec, 2026-12-16, Lotte
Wat ik keurde: `commercie/plaatsrij/2026-12-17-reviewvraag.md` (onversioneerd, stand 16 dec ±22:00 NL)
Akkoord: nee

Bronnen nagekeken: `2026-12-16-reviews-en-testers.md`, `2026-12-12-reviewvraag.md` (via de reeks), `commercie/geplaatst.md` regels 810, 842, 847, 848, 852, 856, 864, 865, 877, `organisatie/meten/verkopen.csv`, `2026-12-16-printkit-d-hoeken.md`, `commercie/antwoorden/2026-12-14-jim-printfeedback.md`. curl 16 dec ±22:05 NL.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Groepen, aantallen en tekst per groep staan er: (a) codehouders 7 verzilverd in de reeks, 4 niet verzilverd, Click Cuts-code 0, Split Pro 1 (vriezer); (b) Gumroad 4 Pro plus 1 Click Cuts in de reeks, nieuw G6, G7, V1; Superhive 3 en BOOTH 0 niet te mailen. Klopt met reeks, `verkopen.csv` (12 dec $0 eur figuur, 13 dec Click Cuts) en `geplaatst.md` 847 (Pro 00:48 PST) en 864 (Click Cuts 7:30 PST) | feit | hoog | |
| A2 | Niemand uit de reeks krijgt deze mail; regel "wie is al gevraagd" staat er als tabel. CJH[code staat bij Thijs] $0 van 15 dec 7:20 PST (regel 810) = C7 15 dec 16:20 NL, zit in de reeks | feit | hoog | |
| A3 | Linkvormen kloppen: Gumroad `/l/click-joints-pro`, `/l/click-cuts`, `/l/free-vroid-figure` met utm geven 200, ratings count 0 op alle drie, reviews staan aan. `app.gumroad.com/library` gaat via 301/302 naar inloggen en dan de bibliotheek. Superhive `/products/click-joints-pro/ratings` en `/click-cuts/ratings` 200. BOOTH 9296907 200, 0 keer レビュー, スキ staat er | feit (curl) | hoog | |
| A4 | V1 haalde het gratis figuur op 12 dec. Daarna bleek dat kit (D) te strakke kogels te hebben en brak de nek bij de eerste echte print (`jim-printfeedback.md`, 14 dec: "Raakt: gratis D-kit ... Gumroad free-vroid-figure"); 15 dec kwam de kogelsteel-versie, 16 dec de watertight-fix, en volgens `printkit-d-hoeken.md` staan de nieuwe zips nog NIET op Gumroad ("zips nog uploaden"). Mail 3 vraagt om een beoordeling zonder te zeggen dat de onderdelen zijn verbeterd en dat de nieuwe versie in de bibliotheek staat. Een koper die de oude versie printte, loopt tegen precies die fout aan | feit | hoog | Gumroad free-vroid-figure: bestandsdatum van de zip in het product na upload |
| A5 | V1 kan iemand zijn die we al kennen: C8 (printmaker VS, Studio-code 12 dec, "print ons gratis voorbeeldfiguur") en Jim (printte de D-kit, mail 14 dec) passen allebei bij een download op 12 dec. De kaart vangt dit alleen algemeen af ("in Gmail zoeken op het kopersadres"). Voor C8 zegt de reeks uitdrukkelijk: geen reviewvraag | vermoeden | midden | Kopersadres V1 in /customers naast de adressen van C8 en Jim (staat bij Thijs) |
| A6 | Herinnering: geen eigen herinnering, Gumroad stuurt er een 5 dagen na aankoop (instelling AAN, `geplaatst.md` 848). Voor G6 en G7 komt die rond 21 dec, 4 dagen na onze mail: acceptabel, het is Gumroads automatische mail. Voor V1 (aankoop 12 dec) kan Gumroads herinnering rond 17 dec vallen, dezelfde dag als onze mail: dan twee keer gevraagd op één dag (als Gumroad die ook bij $0 stuurt) | vermoeden | midden | Gumroad Settings of de help-pagina over review reminders bij gratis producten |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen namen of mailadressen, alleen codes en aantallen; `check.py`: "Controle openbare repo: OK". Land als GOK, maildomein alleen als ".co.uk" | feit | hoog | 2 |
| B2 | Niets in ruil voor een beoordeling, geen korting, geen testersaanbod in deze mails; "Good or critical" en "whether it worked for you or not" staan er | feit | hoog | 5, Gumroad-voorwaarden xiv |
| B3 | Cijfers met GEZIEN, GOK bij landen; geen bewering dat wij printten of dat iets klikt | feit | hoog | 5 |
| B4 | Geen gedachtestreepjes in de mails; Japans voor BOOTH, Engels voor de rest | feit | hoog | 8 |
| B5 | Telling: 3 extra mails op do 17, 3 koude mails schuiven naar de wachtrij, hooguit 20 | feit | midden (hoofdchat telt na) | 4 |
| B6 | Click Cuts staat volgens CLAUDE.md in de vriezer, volgens `vriezer.md` niet. Een reviewvraag aan een bestaande koper is klantzorg, geen promotie: geen bezwaar | feit | hoog | |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Mail 1 en 2 zijn kort, warm, eerst hulp, dan de vraag, "once you've had a go with it": goed voor iemand die gisteren kocht | Met de voornaam ("Hi {naam},", staat bij Thijs) voelt het nog persoonlijker | klein |
| C2 | Mail 3 helpt de ontvanger niet met het echte probleem van de versie die hij heeft (zie A4) | Eerst het nieuws: "The parts got an update since you downloaded: the ball sockets are easier to click in and the neck is sturdier. The new files are in your Gumroad library." (alleen wat echt veranderd en getest is), dan pas de vraag | klein |
| C3 | Tekst J: "als antwoord op dit bericht ... helpt anderen" klopt niet, een privé-antwoord ziet niemand anders | "X で" als hoofdroute, of vragen of we hun antwoord mogen delen | klein |
| C4 | Mail 1 kan één nuttig ding meegeven (link naar de startuitleg of het filmpje), zodat de mail iets geeft voor hij iets vraagt | Eén regel met de docs-link, eigen utm | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Mail 1 en 2 zijn even kort en persoonlijk als de bedankmails van Cleave-achtige solo-makers op Gumroad; netter dan de standaard Gumroad-reviewmail |
| Zou ik het zelf kopen of bekijken op basis van dit? (zou ik als koper reageren?) | 7 | Als V1 de oude kit printte en de nek brak, voelt een kale "rate it" als niet luisteren; dan geef ik eerder een lage ster dan geen |
| Zou Thijs er trots op zijn? | 7 | Niet op mail 3 zolang we een bekende fout niet noemen en de fix nog niet in de bibliotheek staat |

## Moet (blokkeert akkoord)
1. Mail 3 (V1) pas versturen als de nieuwe kit-zips op Gumroad free-vroid-figure staan (`printkit-d-hoeken.md`: "zips nog uploaden"), en dan in mail 3 eerst één eerlijke zin dat de onderdelen sinds zijn download zijn bijgewerkt en dat de nieuwe bestanden in zijn Gumroad-bibliotheek staan (alleen wat echt veranderde), pas daarna de reviewvraag. Kan dat niet op do 17, dan schuift V1 naar de dag dat de zips live zijn (en niet op de dag van Gumroads eigen herinnering).
2. In "Vooraf" voor V1 uitdrukkelijk: kopersadres V1 vergelijken met C8 en met Jim (printfeedback 14 dec). Is V1 een van hen: geen mail 3; C8 krijgt geen reviewvraag (reeks), Jim antwoorden we in zijn eigen draad.

## Kan (mag later)
1. Voornaam in de aanhef van mail 1 tot 3 (staat bij Thijs), zoals in de Japanse reeksmails.
2. Tekst J: de route "antwoord op dit bericht helpt anderen" vervangen door X, of vragen of we het antwoord mogen delen.
3. Mail 1: één regel met de startuitleg (docs of filmpje, eigen utm).

---

## Nakeuring, 2026-12-16 ±22:15 NL, Lotte (alleen de 2 moet-punten)
Akkoord: ja

| Moet | Stand | Bewijs |
|---|---|---|
| 1. V1 pas na de nieuwe zips, eerst de update-zin | opgelost | Kaart mail 3: "Voorwaarde" (pas versturen als de nieuwe kit-zip op Gumroad free-vroid-figure staat, anders 16:20 NL op die dag, niet op de dag van de Gumroad-herinnering); tabel verzendtijden mail 3 aangepast. Mail begint met de update: "all 10 STL files are now closed meshes, and the hips bend 0 to 60 degrees each" plus de bibliotheeklink, daarna pas de reviewvraag. Feiten kloppen met `printkit-d-hoeken.md` (10 STL's, 0 open randen; heupen 0 tot 60) en met de live Gumroad-pagina (curl: "0° to 60° each") |
| 2. V1 vergelijken met C8 en de printmaker van 14 dec | opgelost | Blok "Vooraf V1": adres vergelijken, bij een match geen mail 3, C8 geen reviewvraag, printmaker alleen in eigen draad. Geen naam in de kaart |

Kan-punt 2 (tekst J naar X) ook verwerkt; Japans en Engels zeggen hetzelfde. `check.py`: OK, geen gedachtestreepjes.

| Vraag | Cijfer |
|---|---|
| Ziet het er top uit? | 8 |
| Zou ik als koper reageren? | 8 |
| Zou Thijs er trots op zijn? | 8 |

Kan (blijft): voornaam in de aanhef; in mail 3 eventueel ook de ruimere kogelopening noemen als die in deze zip zit (alleen als het echt veranderd is).
