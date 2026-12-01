# Keuring blender-gewrichten plakkaart en controle na de sale, 01-12-2026 04:14 NL, automatische keurder
Wat ik keurde: commit 35a137bc1 (876d7f9..35a137b): `producten/blender-gewrichten/winkel/controle-na-sale.sh` en `plak-na-sale-2dec.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Getoetst tegen de commitboodschap: CYBER25 weg op 9 plekken plus Superhive, met een plakkaart en een controle.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het script controleert 9 plekken (5 dortus.com, 3 Gumroad, Blender Extensions), de Gumroad-cover, Superhive en elk YouTube-filmpje uit de RSS. Dat past bij "9 plekken plus Superhive". | Feit (uit de diff) | Hoog | n.v.t. |
| 2 | De kaart geeft per plek de letterlijke tekst die eruit moet, wat blijft staan en hoe je nakijkt. Dat is bruikbaar voor iemand anders dan de maker. | Feit | Hoog | Iemand voert de kaart uit en het script eindigt op ALLES GOED. |
| 3 | De kaart zegt dat het script om 04:12 FOUT gaf op 15 plekken. Ik zie die uitvoer niet. | Vermoeden | Midden | De uitvoer in #723, of het script nu draaien: dan moet het weer FOUT geven. |
| 4 | De kaart zegt dat tak `claude/na-sale-2dec` (4c8e015) in repo dortus schoon op main past en 0 salewoorden heeft. Die repo zit niet in deze wijziging. | Vermoeden | Midden | `git merge --no-commit` en `grep` in repo dortus. |
| 5 | De Superhive-logica klopt met de kaart: GOED als alles weg is, WACHT tot en met 2 dec, daarna FOUT. | Feit (uit de code) | Hoog | n.v.t. |
| 6 | De cover-check geeft ook GOED als de cover op geen van beide bekende covers lijkt, of als het Python-stuk niets teruggeeft. Een onbekende cover met sticker haalt dus ALLES GOED. De tekst zegt wel "kijk zelf". | Feit (uit de code) | Hoog | Met een testplaatje met sticker draaien: dan staat er GOED. |
| 7 | De bash-syntax (heredocs in `$( )`, `set -u`, de tel-functie) lijkt correct. Ik heb het script niet gedraaid. | Vermoeden | Midden | Eén run op een schone machine met curl, python3 en Pillow. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test of testbestand aangeraakt. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | Script 107 regels, kaart 82 regels. | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | Er is geen productcode veranderd, dus `architectuur.md` hoeft niet bij. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in. Wel publieke winkel- en kanaallinks. Inloggen laat de kaart Thijs doen. | Feit | Hoog | Geen persoonsgegevens |
| 5 | Cijfers en tijden zijn gelabeld (GEZIEN, GOK bij ±20 minuten). Het GEZIEN van de 04:12-uitvoer kan ik niet nalopen, zie Deel A punt 3. | Feit voor het label, vermoeden voor de inhoud | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | De kaart zegt dat de vervangende cover GESLAAGD is in de blinde test. Het uitslagbestand zit niet in deze wijziging. | Vermoeden | Midden | Blinde test voor klantbeelden |
| 7 | Er is geen spelerstekst van Hats en er zijn geen AI-beelden of -geluid voor Steam. | Feit | Hoog | Hats en Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De kaart zegt "vanaf wo 2 dec 00:00". Tot Thijs de ±20 minuten werk doet, ziet een bezoeker "25% off" met een verlopen code, en daar haakt hij op af. | De dortus-samenvoeging en YouTube-regels pas vlak voor middernacht klaarzetten, of Thijs vooraf een tijdstip geven. | Klein |
| 2 | Het Short zvXOQ5GpgF4 krijgt "Get Click Joints Pro at dortus.com/yt". Dat is een nette, korte slotzin zonder gat. | Niets nodig. | n.v.t. |
| 3 | Zonder de kaart zou een koper na de sale een dode code zien. Deze wijziging voorkomt dat. | Niets nodig. | n.v.t. |

## Deel C: is het goed genoeg?
Deze wijziging bevat zelf geen beeld, video, spel of winkelpagina. Ze verwijst alleen naar een coverwissel, en daar kan ik niets van zien. Ik geef dus geen cijfers. Er is geen cijfer onder 8 en geen blokkade door een gebrek aan blinde test, want de cover zit niet in deze commit.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Alleen tekst gezien. De cover moet Daan of Iris met eigen ogen bekijken. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Zelfde reden. |
| Zou Thijs er trots op zijn? | geen cijfer | Zelfde reden. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Laat de cover-check bij "ANDERS" of lege uitvoer WACHT of CONTROLEER geven in plaats van GOED, zodat ALLES GOED niet kan met een ongecontroleerde cover. Dit is het belangrijkste kan-punt.
2. Gebruik `grep -F` en matchen op `$14.25` in plaats van `14.25`. De punt is nu een wildcard en "14.25" kan in CSS of JSON staan, wat een valse FOUT geeft.
3. Voeg de README van click-joints op GitHub toe aan het script. De kaart noemt hem bij "al goed", maar het script kijkt er niet naar.
4. Superhive kan op do 3 dec vroeg (NL-tijd) nog on_sale zijn door tijdzoneverschil. Draai de controle dan liever later op de dag.
5. Laat de hoofdmanager de claims over tak 4c8e015 en de 15 FOUT-plekken uit #723 nalopen (vermoeden, zie Deel A 3 en 4).
6. Laat de coverwissel en de blinde-testuitslag bij Gumroad door Daan of Iris met eigen ogen keuren.

---
Automatische keurder, model `claude-sonnet-5-5`, 24384 tokens in, 8601 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
