# Keuring D47 draaiboek gratis Click Joints 0.1.15, do 24 dec 2026, 02:15 NL, aparte keurder (D61)
Wat ik keurde: `d47-uitgave-0115-2312.md`, `d47-bouw-direct.py`, `d47-wissel.py`. **Akkoord: nee, cijfer 7. Met moet 1 tot en met 6 erin en `keuring-d47-toets.py` op GOED: ja, 8, zonder nieuwe keuring.**
Hoe: stap 1 tot en met 4 en de terugwegen nagespeeld op kopieën met een nep-GitHub (hq e1c8607, site 246de08 na m61, D46, D49, D52). Geen Blender, geen echte push, geen winkels.
De zips zijn goed. De fouten zitten in het draaiboek; geen ervan zet stil iets half live, alles stopte met een melding.
## Moet
1. **Variabelen gaan verloren.** `H`, `R`, `W`, `C`, `X`, `S` en de `export` staan maar één keer; elke Bash-aanroep van de hoofdchat begint leeg, en stap 0b is een dag eerder. Leeg geeft `cannot change to 'tag'` (GEZIEN). Zet boven elk blok dezelfde regel met alle zes en de export; `C=$(git -C $W rev-parse HEAD)`.
2. **De controle van stap 1 en 2 laat op de HP de uitslag niet zien.** Door de rtk-haak toont die `grep -E` alleen `head_sha`, geen `conclusion` en geen `head_branch` (twee keer GEZIEN). Je zou dus blind taggen. Vervang alles na de `|` door (getest):
   `python -I -c "import json,sys;[print(r['head_branch'],r['head_sha'][:10],r['status'],r['conclusion']) for r in json.load(sys.stdin)['workflow_runs']]"`
3. **Stap 0b heeft geen grens.** Valt Blender om, dan toont `grep cj-direct` gewoon minder regels. Draai na `d47-bouw-direct.py` ook `keuring-d47-toets.py`; alleen "UITSLAG: GOED" telt. Bij `test_direct.py` moet twee keer "KLAAR 0 FOUT" staan.
4. **Site-push kan geweigerd worden en daar staat niets over.** Duwt iemand tussen stap 3 en 4, dan faalt de sleeplink-push (GEZIEN). Voor elke push naar de site: `git -C $X fetch origin main && git -C $X rebase origin/main`. De terugweg `revert HEAD` pakt na stap 4 de verkeerde commit: noteer de sha van stap 3.
5. **Stap 3 stopt zolang D46 niet is hersteld.** Met de huidige D46-patch geeft m61 vijf fouten (up to 40% off, sale-xmas), dus geen commit (GEZIEN). Eerst moet 1 van `keuring-d46-2312.md`, dan D46, dan m61 `--schrijf`, en pas daarna stap 3.
6. **Gratis zip wist Pro.** Beide hebben id `click_joints`. Wie Pro via Install from Disk zette en de gratis zip ook zo installeert in dezelfde bron (standaard User Default), is Pro kwijt tot hij die opnieuw installeert (GEZIEN in de Blender-code van 5.3, geen versiecontrole; niet gedraaid). Bestond al, maar T4 stuurt mensen er nu heen. Voeg aan T4 toe: `Already have Click Joints Pro? Skip this zip: it can replace Pro.`
## Kan
- Stap 4: `pull --ff-only` faalt als de gewone map eigen commits heeft (vannacht 4 vooruit, GEZIEN). `readme` stopt dan netjes. Beter: `git -C $H pull --no-rebase origin main`.
- Tussen goedkeuring en stap 4 is de sleeplink op onze site kapot. Kijk na de upload elk halfuur, ook 's avonds.
- `e2e/toets_direct_zip.py` geeft op de HP 1 FOUT op `__init__.py`: vals alarm, `init_direct.py` heeft daar Windows-regeleinden. In de zip klopt het.
- Afwijzing door de moderator: klein risico (GOK). De website in het manifest is nu `/free/`, met onderaan een stuk over Pro.
## Zips (GEZIEN, bestand voor bestand)
| Vergelijking | Verschil |
|---|---|
| gratis 0.1.15 tegen 0.1.14 (sha van de live sleeplink) | 21 bestanden, alleen `paneel.py` en manifest (versie, website) |
| direct 0.1.15 tegen de live zip op dortus.com (`a40d4067`) | 22 bestanden, alleen `paneel.py` en manifest |
| direct tegen gratis 0.1.15 (`concept-0115-b`) | alleen `direct.py` erbij en `__init__.py` |

Beide sha's gelijk aan de tabel in D47. GPL-3.0-or-later, versie 0.1.15, geen `betaald/`. Pro-knoppen en Gumroad-link alleen in direct; de gratis zip noemt Pro nergens. Persoonsgegevens: alleen het openbare zakelijke adres in het manifest en de GitHub-link, allebei al in 0.1.14.
## Kan de vorige versie altijd terug? Niet altijd
- **Onze site en winkels: ja.** Terugdraaien geeft precies de oude zip (`a40d4067`, GEZIEN).
- **Blender Extensions: nee.** Alleen vooruit met 0.1.16, weer langs de moderator. De noodzips kloppen (alleen het manifest anders, GEZIEN), maar workflow, site, sleeplink en winkels voor 0.1.16 zijn handwerk.
- **De gebruiker: alleen met een 0.1.14-zip**, en die staat na 29 dec niet meer bij ons (GitHub-release 404, GEZIEN). Laat hem op itch zichtbaar als "previous version". Bestanden blijven bruikbaar: gewrichten, instellingen en export zijn bytegelijk.
## Wat merkt een gebruiker? (uit de code; de toets controleert het)
- **0.1.14 via Extensions:** Blender biedt de update aan; instellingen en gesneden delen blijven, bovenaan komt een dichte hulp plus tips. **Via onze zip:** geen melding, zelf opnieuw installeren.
- **Pro ernaast, gratis via Extensions:** gratis staat uit en blijft uit na Update; Pro blijft aan. De hulp komt niet in Pro.
## Niet gecontroleerd
De toets zelf in Blender (alleen de Python-kant met een nagemaakte Blender), upload en moderator, winkels in Chrome, PR 1269, en een rebase in stap 1 met een echte tussenpush.
## Verschil b naar c, 04:05 NL: akkoord ja, cijfer 8, mits de volledige toets vannacht 8 van 8 geeft (zelf geen Blender gedraaid)
- **Zips en code (GEZIEN):** b en c verschillen alleen in `gewricht.py` en `paneel.py`, in beide zips; `gewricht.py` is byte voor byte 0.1.14 plus `e18-exploded.patch`. Geen Pro-code, geen nieuwe gegevens. De code rekent alleen bij een klik op de knop en alleen voor het verschoven deel de cursor om; snijden, passing en export zijn gelijk. Met de cursor van voor Exploded view snijdt hij waar je de cursor ziet staan.
- **Scripts (GEZIEN):** sha's kloppen overal, c en de terugval naar b bouwen exact na, droge proeven goed (43 van 43). In mijn toets zijn alleen het pad en twee sha's anders. 30 in plaats van 15 minuten is geen soepeler eis: het is alleen een rem op hangen, en niets anders viel weg. Nodig is het nauwelijks: b duurde 1,2 minuut per versie.
- **Moet, zinnen onder E18 (niet de zip):** "0.1.14" op `/free/`, ja, ko of zh laat stap 3 stoppen ("er blijft 0.1.14 staan", GEZIEN). Ook heeft Pro de fout nog, en een Pro-koper met 1.2.30 leest "0.1.14 or older" als "niet voor mij". Neem zinnen zonder nummer, die kloppen voor elke versie. EN: `Nothing was cut. Turn off Exploded view and set Bend to 0. Then click the chest, set the 3D cursor on the knee again and click Place joint.` JA: `まだ何も切られていません。Exploded view をオフ、Bend を0にしてから、胸をクリックし、ひざに3Dカーソルを置き直して、Place joint をクリックします。` KO: `다음 관절을 넣기 전에 Exploded view를 끄고, 자르려는 파트를 클릭한 다음 3D 커서를 놓으세요.` ZH-Hans: `放置下一个关节之前，请先关闭 Exploded view，点选要切的部件，再放 3D 游标。` ZH-Hant: `放置下一個關節之前，請先關閉 Exploded view，點選要切的部件，再放 3D 游標。` ("放下一个关节" leest ook als "een gewricht neerleggen".) Achter stap 6, na de uitgave: `From free version 0.1.15 you can leave it on.` en `無料版0.1.15以降は、オンのままでも大丈夫です。` Taalkeurder blijft nodig.
- **Kan, alleen als er toch opnieuw gebouwd wordt (nieuwe sha's):** hulp stap 6 is een stap zonder handeling. Beter, ook 43 regels: `6. The body floats up so you can see the ball. Leave it like that: your STL files do not change.` Tip, stap 7, 8 en CHANGELOG (662 tekens) zijn duidelijk en kloppen.
