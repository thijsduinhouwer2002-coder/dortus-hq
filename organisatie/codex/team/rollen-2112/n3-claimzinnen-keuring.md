Akkoord: ja

# Keuring claimzinnen (A1, A2) en claimscan.py --zinnen, 21 dec 2026, keurder (losse Claude)
Wat ik keurde: `organisatie/controle/claimzinnen.json` (nieuw), `zin_scan` en `--zinnen` in `organisatie/controle/claimscan.py` (werkkopie, niet gecommit), `n5-proef/claimzinnen_proef.py` met `claimzinnen-proef.txt`, en de sectie "Verboden zinnen A1 en A2: --zinnen" in `n3-claimscan-2112.md`.
Eigen run: 21 dec 20:46 tot 21:00 UTC. Pagina's zelf opgehaald met curl om 20:46:51 UTC (alle 200), plus de BOOTH-pagina's als html om ongeveer 20:55 UTC.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Proef zelf gedraaid: N5 0 van 25 alarm, A1 3 van 3, A2 8 van 8, toegestaan 0 van 4, claims-hero.patch oud 3/3 nieuw 0/3, ja-a2.patch oud 9/18 nieuw 0/18. Precies gelijk aan `claimzinnen-proef.txt` en het verslag. | Feit | hoog | |
| A2 | Patronen zijn smal: ze vangen vooral de letterlijke voorbeelden. Eigen verboden varianten die **stil** bleven: "Pro does your entire figure in one click", "Pro places every joint in one click", "Figure from rig: the complete figure with one button", "One click and your whole character is jointed", "If a joint is skipped, Pro shows you why", "Pro lists every joint it could not place", "You always see which joints were skipped", en de gemiste itch-zin "... and a reason for any joint it skipped". Wel gevangen: "whole figure into a poseable toy with a single click", "Skipped joints are listed with the reason", "Pro tells you which joints it skipped". 6 van 15 eigen verboden varianten gevonden. | Feit | hoog | Het verslag zegt dit zelf ook ("vindt alleen wat al eens is afgekeurd") |
| A3 | Te breed op een paar eerlijke zinnen: "This does not turn the whole figure into joints" (ontkenning) geeft A1; "Bend shows the range, and it tells you which way is too far" geeft A2 (patroon `(the list\|Pro\|it) tells you (which\|why)` raakt elke functie die iets uitlegt); "Pro tells you why it skipped the hips" geeft A2 terwijl heupen wel een reden krijgen. 3 van 14 eigen eerlijke zinnen vals alarm. De echte eerlijke zinnen op de pagina's ("the panel tells you why", "hips are skipped with a reason", "tells you; under 0.8 mm") blijven stil. | Feit | hoog | |
| A4 | Een toegestaan patroon zet de hele regel stil voor die zin, ook als er een verboden stuk in staat. "Pro tells you which joint it skipped and why, even if you see no warning." geeft geen alarm. Juist de A2-slotzin ("even if you see no warning") is de toegestane zin, dus een half bijgewerkte zin met beide delen glipt erdoor. | Feit (getest) | hoog | |
| A5 | Vastlegging vooraf eerlijk: sha256 nu `2a134820...dff29a`, gelijk aan het verslag. mtime claimzinnen.json 21:43:57 NL = 20:43:57 UTC; proefscript 20:44:28, proefuitslag 20:44:33, live kopieën 20:44:51 tot 20:44:58, uitslag.txt 20:45:01 UTC. Volgorde klopt met het verslag (20:44:29 en 20:44:50 zijn op een paar seconden na gelijk). | Feit | hoog | |
| A6 | Of er vóór 20:43:57 met de patronen tegen de patches is geoefend, kan ik niet zien (het bestand is niet in git). De 9 missers op ja-a2.patch wijzen eerder op geen bijschaven. | Vermoeden | midden | Shell- of sessielog van de maker |
| A7 | Live, mijn eigen curl 20:46 UTC, `claimscan.py --map <map> --zinnen`: alle 5 pagina's 0 alarm. Zinnen per pagina 121, 257, 33, 56, 21: gelijk aan het verslag. | Feit | hoog | |
| A8 | Exitcode van die run is 2 (23 andere pagina's niet opgehaald), niet 0. Het verslag zegt "De uitkomst is 0" en bedoelt alarmen; de exitcode staat er niet bij. | Feit | hoog | |
| A9 | De 9 missers op ja-a2.patch zelf nagelopen: precies de 3 echte A1/A2-zinnen die het verslag noemt (理由も表示される, スキップした関節の理由が表示される, キャラクター全体をスケルトンからワンクリックで仕上げます), de andere 6 gaan over demo, A6 of JSON-LD met "主な関節をまとめて". Klopt. | Feit | hoog | |
| A10 | De A2-zin op itch Pro staat echt live (GEZIEN, curl 20:46 UTC): "Click Figure from rig and check the list: each joint with its range, and a reason for any joint it skipped." Het is A2 in andere woorden: een bot dat niet herkend wordt komt niet in Skipped (claimlijst A2). | Feit | hoog | |
| A11 | Vervangzin "Click Figure from rig and check the list: each joint it placed, with its range." is alleen inkorten. "each joint with its range" stond al live en staat ook in de Japanse BOOTH-tekst (一覧に、関節ごとの曲がる角度が表示されます). De slotzin "some joints may be skipped, so check every joint before you print, even if you see no warning." staat op dezelfde pagina (GEZIEN). Niet groter dan de waarheid. Of het paneel echt per gewricht een bereik toont heb ik niet in Blender gezien. | Feit (tekst), vermoeden (paneel) | midden | Paneel na Figure from rig bekijken |
| A12 | Eigen zoektocht op de 5 pagina's naar A1/A2 die lijst en verslag missen: geen nieuwe gevonden. Twijfel, geen alarm: itch gratis "Want a whole figure that moves? See the difference. Free: ... about 50 clicks for a full figure. Pro: one button. On the VRoid sample avatar it placed 9 of 9 joints; results differ per model." (zelfde op Gumroad). Met de beperking direct erbij vind ik dit binnen de regel. itch gratis "Results vary by model: check every joint before you print." mist het A2-deel "some joints may be skipped ... even if you see no warning" (Gumroad en itch Pro hebben dat wel). | Feit (tekst), oordeel vermoeden | midden | |
| A13 | **BOOTH Pro via `.json` leest maar een klein deel van de pagina.** De json geeft 21 zinnen (alleen `description`); de html van https://booth.pm/ja/items/9296907 geeft 200 zinnen, met de secties できること, 使い方, デモ en 利用規約. Ik heb de html door dezelfde scan gehaald: 0 alarm, en de secties hebben de juiste slotzin (一部の関節がスキップされることがあるので、警告が出ていなくても...). De uitkomst 0 klopt dus, maar "BOOTH 9296907, 21 zinnen, 0 alarm" toetst vooral de kop. BOOTH gratis: json 56, html 116 zinnen, ook 0 alarm. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen productcode in de diff: `git diff --stat` raakt alleen `organisatie/`. De ongetrackte productbestanden (o.a. `grof_net.py`, mtime 13 dec) zijn ouder en horen niet bij dit werk. | Feit | hoog | geen productcode |
| B2 | `python3 organisatie/controle/check.py`: "Controle openbare repo: OK". | Feit | hoog | regel 2 |
| B3 | Geen persoonsgegevens in json, proef of verslag. | Feit | hoog | regel 2 |
| B4 | Cijfers in het verslag met bron en tijd (GEZIEN, curl). | Feit | hoog | regel 5 |
| B5 | `zin_scan`: dubbele zinnen tellen één keer (getest: 3 keer dezelfde zin geeft 1 alarm). Een fout in een patroon of een ontbrekend json-bestand valt in de `except` van main en geeft exit 2 met FOUT, niet stil. claimzinnen.json wordt per pagina opnieuw gelezen; onschuldig. Één zin kan een A1- en een A2-alarm geven, dat is bedoeld. | Feit | hoog | |
| B6 | claimscan.py blijft klein (geen regel boven ±400). | Feit | hoog | |

## Deel C
Interne controle, geen klanttekst of beeld: kort. Voor een gebruiker verandert er niets tot de itch-zin (A10) vervangen is; die vervanging maakt de pagina eerlijker zonder de belofte kleiner te laten klinken dan nodig.

## Moet (blokkeert akkoord)
Geen. Het gevraagde is gedaan, vooraf vastgelegd, getoetst, en het verslag klopt met wat ik zelf zie.

## Kan (mag later)
1. Hoofdchat: de itch Pro-zin uit A10 vervangen door de voorgestelde zin (ik vind die eerlijk, zie A11), daarna `curl -sL https://thijs-dortus.itch.io/click-joints-pro | grep -c 'a reason for any joint it skipped'` moet 0 geven.
2. Verslag: bij de live run de exitcode 2 noemen, en dat BOOTH via `.json` alleen de `description` leest (21 van ±200 zinnen bij Pro). In `claimwoorden.json` de BOOTH-pagina's liever als html ophalen, of beide.
3. Volgende vastgelegde versie van claimzinnen.json (met regel in n3, als bijstelling achteraf):
   - toegestaan alleen laten gelden voor het stuk dat het patroon raakt, of verboden voor toegestaan laten gaan (A4);
   - A2-patroon `(the list|Pro|it) tells you (which|why)` beperken tot zinnen met skip/skipped in de buurt (A3);
   - de gemiste vormen toevoegen: entire/complete/every joint/whole character, "reason for any joint it skipped", "shows you why", de 3 JA-zinnen uit A9.
4. itch gratis "Results vary by model: check every joint before you print." gelijktrekken met de A2-slotzin van Gumroad ("some joints may be skipped ... even if you see no warning").
