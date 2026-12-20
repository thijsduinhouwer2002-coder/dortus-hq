# Keuring TOEPASSING-04 (correctie protocol.md, 20 dec)

Keurder: onafhankelijke Claude, zo 20 dec 2026 22:45 NL (date -u 21:45 plus 1 uur). Gekeurd: de ongecommitte diff van `protocol.md` plus `wijziging-04.md`, tegen `aan-claude.md` regel 150 (TOEPASSING-04, kolom 3 en 5). Niets gebouwd of gewijzigd behalve dit bestand. Regelnummers hieronder: `protocol.md` zoals nu op schijf.

## Punten

**1. Klopt elke codebewering met de code? JA, met een kanttekening.**
- `rig.py` 1058: `self.report(*self._uitslag)`, de melding wordt hier gegeven. Klopt (protocol regel 28).
- `rig.py` 1419: `f"{tekst}. Skipped: {'; '.join(overgeslagen)}"` als WARNING. Klopt (regel 28, scheiding "; " in regel 30).
- `rig.py` 1361 tot 1373: heup eerst kogel, bij mislukken `heup_scharnier` (dij naar voren), dan `heup_lijm`; geslaagde lijm gaat in `overgeslagen` met `LIJM_TEKST`. `heup_lijm.py` regel 14: `"glued seam: no room for a moving joint here, glue this joint"`, letterlijk gelijk aan regel 26. Klopt.
- Geen paneel met de overgeslagen lijst: GEZIEN, `cj_rig_overgeslagen` (rig.py 1396) wordt alleen op de objecten gezet en door geen paneel getoond. Klopt.
- Kanttekening: regel 1020 is `bl_label`; de tekst over kogel of scharnier staat in 1021 tot 1023 (`bl_description`, alleen een tooltip). En de terugval naar scharnier en lijm gebeurt alleen als `uit_voeten` waar is (rig.py 1126 en 1361); anders gaat een mislukte heupkogel meteen naar Skipped met een gewone reden. Voor VRoid met voeten maakt dat geen verschil voor de uitslag (dan ook gemist), dus geen moet.

**2. E en G per heup ondubbelzinnig? NEE.**
- Regel 51, kolom Bron: "hun schermafbeelding of geplakte melding". De melding bevat geen soort per heup: hij is `samenvatting` ("9 joints · 2 rig ...", `figuur.py` 103 tot 116) plus de Skipped-lijst. Een geslaagde heup staat er niet in, als kogel noch als scharnier. Een tester die de melding plakt, kan dus nooit "voorwaarts scharnier" vaststellen.
- Waar het wel staat: de gewrichtenlijst in Blender. GEZIEN in `team/pro-schouder/uitslag/E-na.json` en `G-na.json`: "Left hip · Hinge · 0–58°" en "Right hip · Hinge · 0–56°". Op E en G is de heup in de praktijk dus een scharnier; dat woord heet in Pro "Hinge", niet "voorwaarts scharnier". Het protocol zegt niet dat "Hinge" bij een heup = voorwaarts scharnier en "Ball" = kogel, en niet waar de nulmeting dit afleest.
- Regel 26 laatste zin: "Geen heup of niet te zien welke soort: gemist of onbekend". Welke van de twee wanneer? Regel 51 zegt "niet te zien is onbekend". Dubbelzinnig voor een eerste lezer.
- Vaste referenties D/E/G (regel 30): het protocol raakt ze niet aan en zegt dat uitdrukkelijk. JA. Maar het zegt niet waar ze staan. GEZIEN: tabel in `team/pro-schouder/stand.md` regel 53 tot 57 (D 9/10, E 8/9, G 7/8) en `groei/toets_kit.py`. Daar staat ook dat E op de patch 9/10 geeft tegen de referentie 8/9 ("niet te herhalen", stand.md 59 en 78). Een eerste lezer weet zonder verwijzing niet waartegen hij de nulmeting legt.

**3. Gelijmde heup eenduidig gemist en in Skipped? JA.** Regel 26 (telt als gemist, ook al lijkt het dijdeel op een gewricht), regel 51 (gelijmd telt als gemist) en regel 58 (staat in de Skipped-waarschuwing, dus geen stille uitval; telt in de score als ontbrekend; niet genoemd door de maker is een gemist ontbrekend deel). Past bij de code (rig.py 1372). Klein: regel 49 (score) noemt de lijm zelf niet, maar regel 58 dekt het.

**4. Geen beloftes buiten de test, doelgroep, taal? JA.** Regel 28: "Wij beloven de maker dus geen blijvende lijst". Regel 35: "Wij beloven geen print en geen passing". Doelgroep eigen VRoid-avatar plus Blender: regel 8 en 33. Mails STOP tot keuring, vrijgegeven versie en nulmeting: regel 3 en 30. Nederlands, geen gedachtestreepjes (geteld: 0). `check.py`: OK. Klein: regel 53 zegt "de vier maten", de tabel heeft er nu vijf.

## Moet
1. Regel 51 en 26: de soort per heup komt uit de gewrichtenlijst van Pro in Blender ("Left hip · Ball" = kogel, "Left hip · Hinge" = voorwaarts scharnier), voor de nulmeting door ons en bij de maker alleen als die een schermafbeelding van die lijst stuurt. Niet uit de geplakte melding: daar staat de soort niet in. Haal "geplakte melding" als bron voor de soort weg.
2. Regel 26 laatste zin eenduidig: geen heup (ontbreekt in de slicer of staat in Skipped) = gemist; heup aanwezig maar soort niet te zien = onbekend. Beide nooit als raak.
3. Regel 30: verwijs naar waar de vaste referenties staan (`team/pro-schouder/stand.md` tabel regel 53 tot 57 en `groei/toets_kit.py`), en noem dat E op de patch al afweek (9/10 tegen 8/9), zodat de nulmeting op E niet als regressie of als nieuwe referentie wordt gelezen.
4. Regel 53: "de vier maten" wordt "de vijf maten".

## Mag
- Regel 26: "regel 1020 tot 1023" wordt "1021 tot 1023 (tooltip)", of alleen 1361 tot 1373 noemen.
- Regel 26: noemen dat scharnier en lijm alleen gebeuren als Pro de voorkant uit de voeten haalt (`uit_voeten`, rig.py 1361); zonder voeten gaat een mislukte heupkogel meteen naar Skipped.
- Regel 28: de lijst staat ook als eigenschap `cj_rig_overgeslagen` op elk deel (Object Properties, Custom Properties). Geen paneel voor de maker, wel een plek voor ons bij de nulmeting.

## Eindoordeel
**NIET AKKOORD.** Punt 3 en 4 zijn goed, de code klopt. Maar bij E en G kan een tester met deze tekst niet per heup vaststellen of er een kogel of een voorwaarts scharnier staat, en de vaste referenties zijn niet te vinden. Na moet 1 tot 4 volstaat één nakeuring.

## Nakeuring

Zelfde keurder, zo 20 dec 2026 22:49 NL (date -u 21:49 plus 1 uur). Gekeurd: `protocol.md` zoals nu op schijf. Alle verwijzingen zelf nagekeken.

- **Moet 1: JA.** Regel 26 en 51: de soort wordt afgelezen in de gewrichtenlijst van Pro in Blender, uitdrukkelijk niet in de melding. "Ball" is kogel, "Hinge" is voorwaarts scharnier. GEZIEN: `E-na.json` en `G-na.json` zeggen "Left/Right hip · Hinge"; in `D-na.json` staat het formaat "Neck · Ball · ±15°", dus "Left hip · Ball" past bij de echte lijst. De bron in regel 51 is nu de schermafbeelding van de lijst.
- **Moet 2: JA.** Regel 27: geen heup (ontbreekt, of staat in Skipped, ook gelijmd) is gemist; heup aanwezig maar soort niet te zien is onbekend; beide nooit raak.
- **Moet 3: JA.** Regel 30 verwijst naar `stand.md` regel 53 tot 57 (D 9/10, E 8/9, G 7/8: klopt) en `samenwerking/groei/toets_kit.py`. De beschrijving klopt met de code: `MISSEND` per figuur, nek en schouders "ball" en de rest "hinge" (regel 25 van toets_kit). De afwijking van E (9/10, stand.md regel 59 en 78, "twee nieuwe runs") staat er; het oordeel blijft bij Codex.
- **Moet 4: JA.** Regel 53 zegt nu "de vijf maten".
- **Mag-punten:** alle drie verwerkt of netjes opgelost (1021 tot 1023 als tooltip, `uit_voeten` op rig.py 1361: klopt).
- **Nieuw ingeslopen:** niets fouts. Nul gedachtestreepjes, `check.py` OK, geen beloftes erbij.

Nog een mag (geen voorwaarde): `toets_kit.py` verwacht op D, E en G heupen als Hinge. Komt er in de nulmeting op D, E of G een heup als Ball uit, dan is dat voor het protocol "kogel", maar voor de vaste referentie een afwijking. Eén zin daarover bij regel 30 voorkomt verwarring. De STATUS-regel (regel 3) zegt nog "nog niet gekeurd"; die werkt de hoofdchat bij na dit oordeel.

**Eindoordeel nakeuring: AKKOORD.** Mails blijven STOP tot de versie is vrijgegeven en de nulmeting op D, E en G op die versie is gedaan (protocol regel 3 en 30).
