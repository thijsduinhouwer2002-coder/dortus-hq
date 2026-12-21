# Keuring kerstvariant "Gumroad en Superhive" en winkel-a2, ma 21 dec, keurder (los van rol 2)
Wat ik keurde: `superhive-banner-beide.patch`, `yt-xmas-beide.patch`, `kerst-beide.md` en `winkel-a2.md` (map rollen-2112), tegen verse curl van /click-joints/ (200, 31991 bytes, met claims-hero en from-blender live) en /yt/ (200, 6789 bytes).

# Item 1: kerstvariant Gumroad en Superhive
Akkoord: nee (1 moet)

| # | Toets | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | apply --check, -R --check, terug gelijk | JA | Lege map buiten repo, `git -c core.autocrlf=false apply`: beide patches `--check` exit 0. Na toepassen beide `-R --check` exit 0. Teruggedraaid: `cmp` gelijk aan de curl-kopieën. 0 CR. De Superhive-only-patches passen ook nog op de live pagina's. |
| 2 | Tekst | JA | "Christmas sale: Click Joints Pro is 30% off on Gumroad and Superhive, Dec 22 to Dec 26." Kort, geen streepjes, geen verboden claims, geen ongezien bedrag (E2). |
| 3 | E1: geen knop met $19 bij een winkel met korting | JA voor Personal | Na toepassen staat "30% off" op 8 plekken (5 Gumroad-knoppen, 2 Superhive-knoppen, 1 regel). Op /yt/ is de bovenste knop aangepast; de onderste noemt geen prijs. |
| 4 | E3: Studio | NEE | Zie moet 1. |
| 5 | E4: claim op beide winkels pas na GEZIEN | JA | De beslisregel in `kerst-beide.md` kiest per gezien geval; nooit twee varianten tegelijk; het geval "alleen Gumroad" krijgt eerst een eigen variant. |
| 6 | Meetattributen | JA | Knoppen houden href, event en plek (alleen de tekst verandert). De regel heeft twee links: Gumroad `utm_campaign=gumroad-xmas-30` met `koop-gumroad-pro`, Superhive `superhive-xmas-30` met `koop-superhive-pro`, allebei plek `xmas-30`. Ze zijn apart te tellen via het event. Gumroad-link met option=Personal, zoals de andere knoppen. |
| 7 | "$19 once" blijft | JA, met kanttekening | r103, r122, r225 en /yt/ r70 noemen $19 als gewone prijs. Dat is niet onwaar, maar r122 "$19 once, 14-day money back guarantee on Gumroad" staat direct boven "30% off on Gumroad". Zie mag 1. |
| 8 | Terugdraaien | JA | Wie en wanneer staan in de Superhive-only-md; hier `apply -R` plus grep-controle. Ook: eerder terug als Gumroad de korting niet toont. |

## Moet (item 1)
1. **De beslisregel mist Studio.** Volgens de kaart (§2) werkt de Gumroad-procentcode waarschijnlijk op elke variant, dus ook op Studio ($34.30, GOK tot G4). Deze patch laat "Get Studio, $49" (Gumroad-knop r245), "$49 once" (r238) en "Studio, $49" in de hero-note (r122) staan, en zegt tegelijk "Click Joints Pro is 30% off". Dat is goed voor maar één van de twee uitkomsten:
   - Studio GEZIEN op $34.30: de Studio-knop op Gumroad mag niet $49 zeggen (zelfde reden als E1). Dan "Get Studio, 30% off" erbij in de patch.
   - Studio blijft $49: dan "Pro Personal is 30% off" in de regel (E3), op beide pagina's.
   Zet de Studio-controle als kolom in de beslistabel, met per uitkomst welke patch. Of maak de regel nu al "Pro Personal is 30% off" en zet de Studio-knop alleen bij gezien $34.30 erbij.

## Mag (item 1)
1. r122 en r103 tijdens de actie: "$19 once" wordt "Normally $19 once". Zo leest de prijs niet als het actiebedrag.
2. Doe de 00:30-controle op Gumroad met de echte knop-URL (met `option=` en utm) in een privévenster, niet alleen op de kale productpagina. Volgens geplaatst.md (27 nov 13:15) kent Gumroad geen "vanzelf toepassen" meer, terwijl de kaart (G2) daar wel op rekent. Een korting die alleen via een code-link werkt, laat de knoppen "30% off" beloven terwijl de klant $19 ziet.

# Item 2: winkel-a2 (itch Pro r82, r90 en Superhive Pro)
Akkoord: nee (1 moet)

| # | Toets | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | itch r82 | JA | Oud "the list tells you why and what to try" (bron r82 GEZIEN). Nieuw: de A2-slotzin letterlijk. |
| 2 | itch r90 | JA | "(the list tells you which)" en het handwerk zijn weg (A2, A6). "in 4.2 some joints may be skipped, so check every joint" belooft niets extra. |
| 3 | itch r75, r87, r88 laten staan | JA | Dat gaat over gewrichten die Pro wel probeerde (wand te dun, arm te dun, heupen te dicht). Die meldt rig.py wel (r1161, 1372, 1380). |
| 4 | Superhive r29 | JA | Alleen de zin "A joint that does not fit ... tells you why" wordt vervangen. De rest (9 van 9, 7, twee ellebogen) staat al in de docs. |
| 5 | Superhive volledig | NEE | Zie moet 1. |
| 6 | Na plaatsen | JA | De itch-grep controleert op `tells you` 0 keer. Let op: r75 "the panel tells you why" blijft staan, dus `grep -c 'tells you'` geeft 1, niet 0 (zie mag 2). |

## Moet (item 2)
1. **Superhive heeft nog een tweede A2-zin.** `commercie/plaatsrij/2026-12-14-winkeltekst-pro-kort/superhive.html` r17: "5. Look and bend: ... A skipped joint tells you why." De hoofdchat zoekt in Chrome alleen op "the list tells you why" en mist deze. Voorstel: "Past the stop, the parts turn red. Check every joint before you print." Of leg uit waarom hij mag blijven, maar dan wel in winkel-a2.md.

## Mag (item 2)
1. itch r82: na de nieuwe zin dekt de kop "Honest when it can not." niets meer. Overweeg "Honest about limits."
2. Controle na plaatsen op itch: `grep -c 'list tells you'` geeft 0, niet `tells you`, anders telt r75 mee.

## Eindoordeel
- Item 1 (kerstvariant beide): **NIET AKKOORD**. Na moet 1 (Studio in de beslisregel) is een nakeuring van alleen dat punt genoeg.
- Item 2 (winkel-a2): **NIET AKKOORD**. Na moet 1 (Superhive r17 erbij) is een nakeuring van alleen dat punt genoeg.

## Nakeuring, ma 21 dec, zelfde keurder (alleen de moet-punten plus apply)
Verse curl: /click-joints/ 200, 31991 bytes; /yt/ 200, 6789 bytes. Lege map buiten repo, `git -c core.autocrlf=false apply`.

| Punt | JA/NEE | Bewijs |
|---|---|---|
| apply op alle 4 beide-patches | JA | `superhive-banner-beide`, `yt-xmas-beide`, `superhive-banner-beide-studio` en `yt-xmas-beide-studio`: elk `--check` exit 0, na toepassen `-R --check` exit 0, en teruggedraaid geeft `cmp` de bron. 0 CR in alle vier. |
| Item 1, moet 1: Studio in de beslisregel | JA | De beslistabel heeft een Studio-kolom ("GEZIEN op $34.30 in beide winkels"). Personal-variant: de regel zegt "Pro Personal is 30% off on Gumroad and Superhive" en "Get Studio, $49" blijft staan, dat klopt met E3. Studio-variant: "Click Joints Pro is 30% off ...", "Get Studio, 30% off", en "Studio, $49" in de hero-note is weg. "$49 once" op de prijskaart blijft als gewone prijs, net als "$19" daar. Gumroad-controle via de echte knop-URL in een privévenster; werkt het alleen met een code-link, dan telt het als nee. "Normally $19 once" staat in r103 en r122. |
| Item 2, moet 1: Superhive r17 | JA | "A skipped joint tells you why." wordt "Past the stop, the parts turn red. Check every joint before you print." De zoekopdracht van de hoofdchat is nu "tells you why", met twee treffers genoemd. De itch-controle gebruikt "list tells you". |

Mag (geen blokkade): op /yt/ staat in r70 nog "Personal license $19 once" onder een regel met 30% off op Gumroad. Eventueel ook "normally $19" maken.

Eindoordeel nakeuring: item 1 **AKKOORD**, item 2 **AKKOORD**.
