# X35 · Keuring lange film VRM naar STL · vr 25 dec 2026
**UITSLAG: de film die nu gemaakt wordt NEE, na `maak_film-x35.patch` JA op tekst en bordjes.** Alle opnames en renders blijven bruikbaar: na deze run de patch toepassen en alleen `"alleen": "montage", "vorige": "<run_id>"` draaien. De film zelf heb ik nog niet gezien.
De patch is oud en nieuw per regel (29 wijzigingen). Getest: `git apply --check` goed, script draait, alle ankerwoorden gevonden, geen bordjes over elkaar (nagebootste stemtijden). Lengte rond 6:00 (GOK, was 5:24 in dezelfde rekensom).

| Scène | Nu | Waarom, en nieuw |
|---|---|---|
| 1 haak | ja | Figuur op 0:00, kapotte jurk rond 0:05. Gewone taal, geen reclamestem. |
| 2 waarom | ja | Klopt met X23 (72% van het haar dunner dan 0,8 mm). |
| 3 import | ja | Kaart erbij: "Windows hides the ending? Turn on File name extensions". |
| 4 pose | **nee** | Oud "press R, and bring the arm down." Zonder klik blijft de arm aan de muis hangen, en schuin kijken draait hem scheef. Nieuw "Turn the view, so you look at it straight from the front. ... press R, bring the arm down, and click." |
| 5 vast | **nee** | Niet gezegd waar je kiest, en toetsen werken alleen met de muis boven het 3D-venster. Nieuw "In the list at the top right, hold Control, and click ...", "press H to hide it", "keep the mouse over the 3D view". |
| 6 maat | **nee** | Na S 173 kan het figuur uit beeld zijn; de film toont Frame Selected maar zegt het niet. Nieuw "Is the figure out of view? Choose View, Frame Selected." Kaart: "a size that fits your printer" (300 mm past vaak niet). |
| 7 dikte | **nee** | Zie "jurk of rok". Ook "open the tab with the wrench", en haar en achterhaar krijgen hun instelling hardop. |
| 8 dicht | **nee** | Oud: opslaan ná Convert en Ctrl+J. Dan is Solidify al vast en kun je niet terug. Nieuw: "Save your file first, so you can come back to this point." |
| 9 verschil | ja | Stukken en kruimels komen uit de run zelf. |
| 10 export | **nee** | Oud "Go back, and make it a bit thicker", kon niet (zie 8). Nieuw "Open the file you saved, and make that part a bit thicker." |
| 11 eerlijk | **nee** | Oud "Everything you see here comes from Blender" klopt niet: scène 12 toont onze webpagina. Nieuw "The figures in this video are 3D renders from Blender, not photos of a print." |
| 12 product | ja | 45 woorden, rond 19 s (GOK). 9 tot 0 klopt. Bordje wordt "Free check, an estimate", zoals op de pagina zelf. |
| 13 slot | ja | "written out below the video" wordt "The link below the video has all the steps in text". |

**Jurk of rok:** geen fout, wel verwarrend. De film doet een jurk met mouwen (Simple), de gids begint bij "Skirt: set Mode to Complex" en noemt de jurk pas daarna. Film nieuw: "This dress is one piece with its sleeves, so keep the mode on Simple", bordje "Dress with sleeves: Simple, 1.5 mm". Gidsen nieuw:
- Engels, oud: "Skirt: set Mode to Complex. Is it a dress in one piece with the sleeves? Then look at the armpits. On our sample avatar Complex gave two spikes of about 7 mm there, and Simple gave none." Nieuw: "Dress in one piece with its sleeves: leave Mode on Simple. On our sample avatar Complex gave two spikes of about 7 mm at the armpits, and Simple gave none." plus een eigen punt "Separate skirt: set Mode to Complex. Do you see spikes? Go back to Simple."
- Japans, achter 「モード（Mode）を複雑（Complex）にします。」 erbij: 「そでまで一体のワンピースなら、シンプル（Simple）のままにします。サンプルアバターでは、複雑にすると脇の下に約7 mmのトゲが2本出ました。」

**Teksten: JA, verbeterd in `teksten.md`.** Resultaat en link in de eerste twee regels; "without losing the hair" weg (haar verdween in de meting niet); kopje "Stuck?"; check is een schatting; kleur komt uit de texturen; Japans gladder. Vaste reactie herschreven als X33, nu met Japans. Zinnen "voice is computer generated" en "a script moves the mouse" weg (regel Thijs 23 dec); de uploadvraag van YouTube zelf eerlijk met Yes beantwoorden.
**Nagekeken (GEZIEN):** vier pagina's 200, geen hoektekens of gedachtestreepjes, titels 65 en 50 tekens, tags 332. Script en ondertitels zin voor zin gelijk aan de film mét patch.
**Vóór plaatsen:** zes nieuwe bronnen in `meters/bronnen.py` (lijst in `teksten.md`); echte hoofdstuktijden; in de film zelf kijken naar R1, R4 ("rough eyelashes") en de menu's in scène 5 en 9 (rond 1,5 s per klikreeks, kan te snel zijn).
**Niet gedaan:** stem beluisterd, Blender, YouTube. Japans niet door een moedertaalspreker gelezen.
