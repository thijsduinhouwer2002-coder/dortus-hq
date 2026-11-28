# Keuring blender-gewrichten, plakkaart Superhive Free ($0 in plaats van Lite), 28-11-2026, automatische keurder
Wat ik keurde: commit 377a8de42 (`winkel/plak-superhive-free.md` nieuw, `winkel/plak-gratis-0.1.3.md` één regel erbij)
Akkoord: ja

## Deel A: doet het wat beloofd is?
Toets tegen de opdracht uit het bericht en commit (#417): Free van $0 in plaats van Lite van $3, plakkaart, blinde test en besluit.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De kaart is stap voor stap te volgen: veld, nieuwe waarde, letterlijke tekst, controle met curl. De poort staat bovenaan: pas plakken na ja van Daan en GESLAAGD in de blinde test. | Feit | Hoog | n.v.t. |
| 2 | De kaart noemt voor de blinde test alleen het patroon `uitslag/click-joints-pro-gratis-variant-*.md`. Ik zie in deze wijziging geen uitslag. De poort wacht dus nog op die uitslag. | Feit | Hoog | Een uitslagbestand met GESLAAGD in `organisatie/blindtest/uitslag/` |
| 3 | De regel in `plak-gratis-0.1.3.md` ("sla dit blok over als Free eerst geplakt is") past bij de kaart ("dit vervangt het blok Lite"). Ze spreken elkaar niet tegen. | Feit | Hoog | n.v.t. |
| 4 | Het grep-commando `grep -c "Lite (same code"` kan 0 geven terwijl Lite nog op de pagina staat. De Lite-zin die het andere bestand citeert, begint met "Lite is the same code as". | Vermoeden | Midden | Curl op de live pagina vóór het plakken: staat de tekst "Lite (same code" daar nu echt, minstens 1 keer? |
| 5 | Bestandsmaat (51.270 bytes), sha256 `7a943b69...80df` en het pad `uitgave/click_joints_direct-0.1.3.zip` heb ik niet kunnen nalezen. De zip zit niet in deze wijziging. | Vermoeden | Midden | `sha256sum` en `stat` op het bestand |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen code, geen tests en geen beelden gewijzigd. Een update van `architectuur.md` is dus niet nodig. | Feit | Hoog | architectuur.md |
| 2 | Beide bestanden blijven ruim onder 400 regels. Geen persoonsgegevens, sleutels of wachtwoorden gezien. | Feit | Hoog | ±400 regels, geen persoonsgegevens |
| 3 | De geldclaims hebben een bron. Split met 400+ Sales en Downloads is GEZIEN. De Superhive-stand komt uit `stand.md`. Het effect op verkoop is als GOK gemarkeerd. De claim "sale van 35% geldt alleen voor Personal en Studio" heeft geen label. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De claim "Split doet dit ook, dus Superhive staat het toe" is een gevolgtrekking. De kaart zegt het zelf niet als gok. | Vermoeden | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | De kaart noemt "±21:45 NL" en de regel in het andere bestand "28 nov 21:45". Mijn keuring staat op 21:12. De tijd klopt dus niet met de commit. | Feit | Midden | Nauwkeurigheid van het logboek |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De Engelse tekst voor de variant is kort en eerlijk: "show as locked buttons and come with Pro". Een gratis gebruiker weet dus wat hij krijgt. Ik zie de pagina niet en kan niet zeggen hoe die oogt. | Na het plakken een schermafbeelding van de koopkolom met de licentielijst laten bekijken door Daan | klein |
| 2 | Wie gratis downloadt, ziet drie knoppen op slot en "Upgrade to Pro". Dat is een verkoopduw die ook gaat irriteren als hij te opdringerig is. | Dit in de eerste weken terugzien in meldingen en ratings | klein |

## Deel C: is het goed genoeg?
Ik geef hier geen cijfers. Deze wijziging bevat zelf niets wat een klant als eerste ziet: geen beeld, geen video en geen pagina. Het is een plakinstructie. De kaart zet zelf een poort vóór het plakken (ja van Daan en een blinde test). De cijfers 1 tot 10 en de vergelijking met de beste concurrent horen bij die keuring van de live pagina, en die kan ik uit tekst niet doen.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Pas de curl-controle voor Lite aan, of check eerst met curl wat de live pagina nu bevat, zodat "0" echt betekent dat Lite weg is (Deel A, 4).
- Controleer vóór het plakken de sha256 en de bestandsmaat van de zip (Deel A, 5).
- Zet GOK achter "Superhive staat een variant van $0 toe" en achter de 35%-sale-claim (Deel B, 3 en 4).
- Zet bij het plakken wel de echte tijd in `commercie/geplaatst.md`, want 21:45 klopt niet met deze commit (Deel B, 5).
- Controleer in Superhive of "nieuwe versie 0.1.3" voor alleen de variant geldt en niet de versie van de hele Pro-pagina overschrijft. Dat kan ik uit tekst niet zien.

---
Automatische keurder, model `claude-sonnet-5-5`, 20562 tokens in, 5413 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
