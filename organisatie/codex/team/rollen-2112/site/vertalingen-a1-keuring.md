# Keuring vertalingen-a1.patch (A1 uit es, pt, de, fr, id en docs), 2026-12-21 22:02, aparte keurder (taal en claims)
Wat ik keurde: `organisatie/codex/team/rollen-2112/site/vertalingen-a1.patch` voor dortus-site, toegepast in worktree v9wt (6 bestanden, 32 regels erbij, 32 eraf)
Akkoord: ja

## Controles
- Live gelijk aan origin/main (fd940a2, 21 dec 21:54): GEZIEN, curl van /click-joints/es/, /pt/, /de/, /fr/, /id/, /docs/ byte voor byte gelijk aan `git show origin/main:<pad>`.
- `git -c core.autocrlf=false apply --check` op een schone kopie van origin/main: GEZIEN, past. Na toepassen zijn de 6 bestanden byte voor byte gelijk aan de worktree.
- claimscan `--zinnen`: vóór de patch 10 A1-alarmen (2 per taal: lead of vergelijkingsalinea plus lijstpunt) en 1 A2-alarm in docs. Na de patch 0 A1-alarmen, alleen nog het A2-alarm in docs (zie B3). De overige alarmen (`figure_from_rig [gratis]`, `fit_test_strip [gratis]`) komen doordat claimscan site-*.txt als gratis pakket leest; ze staan er vóór en na even vaak (35 naar 25 alarmen totaal) en gaan niet over deze patch.
- Meta description, og:description en JSON-LD description: per taal woord voor woord gelijk (script, GEZIEN).

## Terugvertalingen (letterlijk)
Toegestane Engelse vorm (claimlijst A1): "Pro reads your character's rig and places the joints in one click. Results vary by model." / lijstpunt "Figure from rig: joints from your rig in one click".

| Taal | Plek | Nieuwe zin | Letterlijk terug naar Engels |
|---|---|---|---|
| es | meta, og, JSON-LD | Pro coloca las articulaciones desde tu esqueleto con un clic (los resultados varían según el modelo). | Pro places the joints from your skeleton with a click (the results vary according to the model). |
| es | lead | Pro lee el esqueleto de tu personaje y coloca las articulaciones con un clic. Los resultados varían según el modelo. | Pro reads the skeleton of your character and places the joints with a click. The results vary according to the model. |
| es | vergelijking | Pro coloca las articulaciones desde el esqueleto con un clic (los resultados varían según el modelo). | Pro places the joints from the skeleton with a click (the results vary according to the model). |
| es | lijstpunt | Figure from rig: articulaciones desde tu esqueleto con un clic | Figure from rig: joints from your skeleton with a click |
| pt | meta, og, JSON-LD | o Pro coloca as juntas a partir do rig com um clique (os resultados variam conforme o modelo). | the Pro places the joints starting from the rig with a click (the results vary according to the model). |
| pt | lead | O Pro lê o rig do seu personagem e coloca as juntas com um clique. Os resultados variam conforme o modelo. | The Pro reads the rig of your character and places the joints with a click. The results vary according to the model. |
| pt | vergelijking | O Pro coloca as juntas a partir do rig com um clique (os resultados variam conforme o modelo). | The Pro places the joints starting from the rig with a click (the results vary according to the model). |
| pt | lijstpunt | Figure from rig: juntas a partir do seu rig com um clique | Figure from rig: joints starting from your rig with a click |
| de | meta, og, JSON-LD | Pro setzt die Gelenke mit einem Klick aus deinem Rig (Ergebnisse je nach Modell verschieden). | Pro sets the joints with one click out of your rig (results different depending on model). |
| de | lead | Pro liest das Rig deines Charakters und setzt die Gelenke mit einem Klick. Die Ergebnisse sind je nach Modell verschieden. | Pro reads the rig of your character and sets the joints with one click. The results are different depending on the model. |
| de | vergelijking | Pro setzt die Gelenke mit einem Klick aus dem Rig (Ergebnisse je nach Modell verschieden). | Pro sets the joints with one click out of the rig (results different depending on model). |
| de | lijstpunt | Figure from rig: Gelenke aus deinem Rig mit einem Klick | Figure from rig: joints out of your rig with one click |
| fr | meta, og, JSON-LD | Pro place les articulations depuis votre squelette en un clic (les résultats varient selon le modèle). | Pro places the joints from your skeleton in one click (the results vary according to the model). |
| fr | lead | Pro lit le squelette de votre personnage et place les articulations en un clic. Les résultats varient selon le modèle. | Pro reads the skeleton of your character and places the joints in one click. The results vary according to the model. |
| fr | vergelijking | Pro place les articulations à partir du squelette en un clic (les résultats varient selon le modèle). | Pro places the joints starting from the skeleton in one click (the results vary according to the model). |
| fr | lijstpunt | Figure from rig : les articulations depuis votre squelette en un clic | Figure from rig: the joints from your skeleton in one click |
| id | meta, og, JSON-LD | Pro memasang sendi dari rig-mu dengan satu klik (hasilnya beda-beda per model). | Pro fits joints from your rig with one click (the result is different per model). |
| id | lead | Pro membaca rig karaktermu dan memasang sendi dengan satu klik. Hasilnya beda-beda per model. | Pro reads your character's rig and fits joints with one click. The result is different per model. |
| id | vergelijking | Pro memasang sendi dari rig dengan satu klik (hasilnya beda-beda per model). | Pro fits joints from the rig with one click (the result is different per model). |
| id | lijstpunt | Figure from rig: sendi dari rig-mu dengan satu klik | Figure from rig: joints from your rig with one click |
| docs | r176 | ... and hinges with an end stop at the elbows and knees. Results vary by model. Check the list ... | (Engels) |
| docs | r491 | Reads the rig and tries to place a joint on each main bone: ... | (Engels) |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle 6 plekken per taal zijn vervangen; "hele figuur" komt in geen enkele taal meer voor als belofte over Pro. Wat overblijft ("Antes de imprimir la figura entera", "Bevor du die ganze Figur druckst", enz., r87) gaat over printen, niet over wat Pro doet. | feit | hoog | grep op entera, inteiro, ganze Figur, entière, utuh |
| A2 | Betekenis per taal gelijk aan de toegestane vorm: leest het rig, plaatst de gewrichten met één klik, resultaat verschilt per model. Nergens "alle", "elk", "automatisch" of "altijd" toegevoegd. Geen nieuwe belofte. | feit | hoog | tabel hierboven |
| A3 | Aanspreekvorm klopt: es tu, pt seu (você), de dein/du, fr votre (vous), id -mu (kamu). Termen gelijk aan de rest van de pagina: esqueleto en articulaciones (es), rig en juntas (pt), Rig en Gelenke (de), squelette en articulations (fr), rig en sendi (id). | feit | hoog | pagina's gelezen |
| A4 | Docs r491 "tries to place" en r176 "Results vary by model." staan goed en passen bij de uitslag 7 van 9 verderop in de docs. | feit | hoog | docs #resultaten |
| A5 | Meta, og en JSON-LD per taal woord voor woord gelijk. | feit | hoog | script |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens, geen cijfers toegevoegd. | feit | hoog | harde regel 2 en 5 |
| B2 | Patch raakt alleen de beoogde regels (6 bestanden, 32 regels). | feit | hoog | |
| B3 | Het A2-alarm in docs ("Joints it tries but cannot place are listed in the message after Skipped: with the reason. A bone it does not recognise is not in that message, so check the joint list.") is GEEN losse belofte. Claimlijst A2 verbiedt de zin "als losse belofte" omdat niet-herkende botten nooit in Skipped komen. Deze zin zegt precies dat, direct erachter, en stuurt de lezer naar de gewrichtenlijst. Hij klopt met rig.py (alleen de lus over herkende gewrichten vult `overgeslagen`). Toegestaan. De zin staat al op origin/main en is niet door deze patch veranderd. | feit (tekst), oordeel | hoog | claimlijst A2 |
| B4 | Hand-zoektocht naar andere A1- of A2-zinnen in de 5 vertalingen: geen "why", "por qué", "warum", "pourquoi", "kenapa" of een melding-per-gewricht-belofte. De zin "Motivo que da Pro / Begründung von Pro / Raison donnée par Pro / Alasan dari Pro" (r103) hoort bij een gemeten testuitslag (Mixamo 7 van 9, heupen overgeslagen) en is geen algemene belofte. Wel staat in stap 2 (r86) per taal "Pro lee el esqueleto: bisagras ... en codos y rodillas, articulaciones en hombros, cuello y caderas" zonder "probeert"; dat is dezelfde vorm als de Engelse hoofdpagina live (r138 "Figure from rig: one click. Hinges with an end stop at the elbows and knees, joints at the shoulders, neck and hips.") en direct eronder staat de uitslag 7 van 9 met "resultaten verschillen per model". Geen A1-zin volgens de claimlijst; zie Kan 1. | feit | hoog | claimlijst A1, A2 |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Lead leest in alle vijf talen natuurlijk en eerlijk. Meta's zijn iets stijver door het haakje, maar duidelijk. |
| Zou ik het zelf kopen op basis van dit? | 8 | De belofte (één klik vanuit je rig) blijft sterk; de beperking is kort. |
| Zou Thijs er trots op zijn? | 8 | Weg met de laatste A1-zinnen in de vertalingen, zonder de droom kapot te maken. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Stap 2 (r86) in alle talen en de Engelse hoofdpagina (r138) laten lezen als "probeert", zoals docs r491 nu: es "Pro lee el esqueleto e intenta colocar bisagras con tope en codos y rodillas y articulaciones en hombros, cuello y caderas." (en zo per taal). Eerst Engels, dan vertalen.
2. fr: in meta en lijstpunt "depuis votre squelette" vervangen door "à partir de votre squelette", gelijk aan de vergelijkingsalinea ("à partir du squelette"). Natuurlijker Frans.
3. de: meta en vergelijking iets soepeler: "Pro setzt die Gelenke aus deinem Rig mit einem Klick (das Ergebnis hängt vom Modell ab)." Dat sluit aan bij "Das Ergebnis hängt vom Modell ab." verderop op dezelfde pagina. Nu staan er twee vormen.
4. es: verderop staat "Los resultados cambian según el modelo" en nu ook "varían según el modelo". Eén vorm kiezen. "desde tu esqueleto" kan "a partir de tu esqueleto" worden.
5. pt meta: "a partir do rig" mag "a partir do seu rig" worden, gelijk aan het lijstpunt.
6. Docs r176 "Pro places the main joints at once" kan "Pro tries to place the main joints at once" worden, gelijk aan r491, en de slotzin gelijktrekken met A2: "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning."
7. claimscan: het A2-patroon vangt nu ook de toegestane docs-zin met beperking erachter; een uitzondering voor "tries but cannot place ... is not in that message" scheelt een vals alarm.

## Na de keuring
Kan 2 tot en met 6 letterlijk overgenomen door de bouwer (fr à partir de, de das Ergebnis hängt vom Modell ab, es cambian en a partir de, pt seu rig, docs r176 tries to place plus de A2-slotzin), zonder nakeuring. Kan 1 en 7 niet.
