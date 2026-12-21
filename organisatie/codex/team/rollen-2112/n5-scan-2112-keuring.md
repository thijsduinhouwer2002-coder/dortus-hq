# Keuring N5 claimscan live winkels, ma 21 dec 2026 21:13 NL, keurder (Claude-agent, niet de maker)
Wat ik keurde: `organisatie/codex/team/rollen-2112/n5-scan-2112.md` (vervangtabel 17 regels, Grens-tabel, Al weg), getoetst tegen `claimlijst.md` A1 tot A6, B1 tot B3, C1 tot C5 en de docs.
Akkoord: nee (de 17 regels zelf zijn goed; twee duidelijke A1/C3-treffers op gescande pagina's ontbreken in de tabel)

## Deel A: doet het wat beloofd is?
Steekproef met `curl -sL -A "dortus-check"` om 21:12 NL, telling na html-unescape en tags weg (scratch, niets in de repo):

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Oude zinnen letterlijk live: Gumroad Free regel 1, 2 en 3 (json elk 1), Gumroad Pro regel 4 (1), itch Free regel 5 en 6 (1), itch Pro regel 7 tot 10 (elk 1), BOOTH 9296940 json regel 11 (1), /click-joints/ regel 12 en 13 (1), /creators/ regel 14 (1), /press/ regel 15a, b, c (elk 1), /merch/ regel 17 (1). 16 van 17 regels gecontroleerd | feit | hoog | curl (itch staat op thijs-dortus.itch.io, niet dortus.itch.io) |
| A2 | Regel 16 Superhive: kop "One click, the whole figure" staat live (curl met gewone UA `dortus-check` gaf 200, geen browser-UA, dus niet G1). De oude A2-zin "the list tells you why" staat er niet meer: daar staat nu "Some joints may be skipped, so check every joint before you print, even if you see no warning." Hoort in "Al weg" | feit | hoog | curl superhivemarket.com/products/click-joints-pro |
| A3 | Inhoud nieuwe zinnen klopt met de docs: Pro plaatst hinges met eindstop aan ellebogen en knieën, ball joints aan schouders en nek, heup ball joint of een scharnier dat het been naar voren laat zwaaien; leest ook CATS en Unity humanoid (VRChat) | feit | hoog | docs #from-rig, curl |
| A4 | **Gemist (A1, Gumroad Free, grootste verkeer):** het veld `summary` van de Gumroad Free-pagina (json en de HTML-pagina) zegt: "Want the whole figure in one click? That is Click Joints Pro." Dat is de verboden A1-vorm "the whole figure in one click". N5 las alleen `description_html` | feit | hoog | curl click-joints-free.json, veld summary; ook in click-joints-free HTML |
| A5 | **Gemist (C3 en B3, /click-joints/press/, zelfde pagina als regel 15):** "Those tests run in Blender; how well a joint clicks depends on the printer, which is what the fit test strip is for." "clicks" ligt op C3 ("it clicks"), en de gratis strip staat op pauze (B3). Voorstel: "Those tests run in Blender, not on a printer. How tight a joint holds depends on your printer and filament, so test one joint from your own model before printing the whole figure." (C2 en B3 toegestaan) | feit (zin live), oordeel C3 vermoeden | hoog / midden | curl press |
| A6 | Grens-tabel: terecht niet vervangen. itch "under 0.8 mm ... the panel tells you why" is de muurcheck, geen Skipped-lijst; docs #from-rig heeft de beperking direct erna; ±20° bij 1.2.25 is een testuitslag met versie en maat (rol 6 laten kijken is juist). "which you would place by hand" in 7 gidsen leunt op A6; de zachtere vorm "could try by hand" die N5 zelf noemt is beter | feit / oordeel | midden | |
| A7 | Kleine grensgevallen die niet genoemd zijn (geen moet): itch Pro changelog "skips a ball whose neck would be under 2.5 mm (it tells you)" (A2-achtig, wel over één geval); itch Pro "Print the Fit test strip first" en Superhive "The Fit test strip (0.10 to 0.30 mm) finds the clearance" gaan over de Pro-knop, mag volgens B3 | feit | midden | curl itch Pro, Superhive |

## Deel B: houdt het zich aan onze regels?
Per nieuwe zin:

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1, 5 | "places hinges and ball joints in one click ... Results vary by model." Volgt A1 toegestaan; droom eerst blijft ("Your own avatar as a figure on your desk") | feit | hoog | A1 |
| 2 | "places hinges ... Results vary by model: some joints may be skipped ... even if you see no warning." Letterlijk A2-slotzin; geen B1/B2 (gaat over Pro) | feit | hoog | A1, A2 |
| 3, 6, 8 | "on the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model" letterlijk A3 toegestaan | feit | hoog | A3 |
| 4 | Letterlijk A2-slotzin | feit | hoog | A2 |
| 7, 15b, 15c, 16 | "joints from your rig in one click" letterlijk A1 toegestaan | feit | hoog | A1 |
| 9 | Verleden tijd, over één voorbeeld; "results vary by model" staat er niet bij, maar regel 10 direct erachter toont de variatie (8 van 9) | feit | midden | A3 |
| 10 | "you can try the neck joint by hand, at a spot you pick" volgt A6; "Results vary by model" ontbreekt, maar de zin zelf is een voorbeeld van variatie | feit | midden | A6 |
| 11 | Japans: geen A1-claim meer (全身 weg), 結果はモデルによって違います gelijk aan de live BOOTH Pro-zin | feit | hoog | A1 |
| 12, 14 | A1 toegestaan, met "Results vary by model." | feit | hoog | A1 |
| 13 | "on the VRoid sample avatar: 9 of 9 joints from one button" met voorbeeld; geen werkwoord in verleden tijd, maar regel 12 zet "Results vary by model." er net voor en "What Pro did on two characters" (7 van 9) staat eronder | feit | midden | A3 |
| 15a | "places the joints in one click: hinges ..." zonder "Results vary by model". A5 zegt dat "the joints" als "alle" leest; 15b op dezelfde pagina heeft de slotzin wel | feit | midden | A1, A5 |
| 17 | A2-slotzin plus A6-vorm; "why a joint was skipped" is weg | feit | hoog | A2, A6 |
| alg | Geen persoonsgegevens in het bestand; geen C1, C2, C4, C5, B1, B2 in de nieuwe zinnen; geen "it clicks", "holds a pose", "snap" | feit | hoog | harde regel 2 en 5 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Regel 2 wordt één lange zin met twee dubbele punten voor de link ("... (hinges that swing forward ...). Results vary by model: some joints ... warning. Get it here:"). Leest als bijsluiter midden in de verkoopalinea | Slotzin als eigen korte regel na de link, of de kortere free-kit-variant uit A2 | klein |
| 2 | Regel 3 en 8: "Pro: one button (on the VRoid sample avatar Pro placed 9 of 9 joints; ...)" zegt twee keer Pro | "Pro: one button. On the VRoid sample avatar it placed 9 of 9 joints; results differ per model." | klein |
| 3 | Regel 7: "joints from your rig in one click, end stops from your rig" zegt twee keer "from your rig" | "Figure from rig: joints from your rig in one click, with end stops from the rig" | klein |
| 4 | Regel 11 Japans: natuurlijk genoeg; 「無料版は関節を1か所ずつ、」 heeft geen werkwoord en は/が wisselt. Vloeiender: 「無料版は関節を1か所ずつ入れます。リグのあるアバターなら、Pro版がボタンひとつで関節を配置します。結果はモデルによって異なります。」 | zie links | klein |
| 5 | Droom eerst blijft in regel 1 en 5 overeind; de nieuwe zinnen zijn eerlijk zonder het verlangen weg te nemen | | |

## Deel C: is het goed genoeg?
Geen beeld, geen hoofdbeeld; blinde test niet van toepassing. Tekstkeuring:
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste? | 8 | Zinnen kort en eerlijk, droom blijft; regel 2 te lang |
| Zou ik kopen op basis hiervan? | 8 | "Your own avatar as a figure on your desk" blijft de haak |
| Zou Thijs er trots op zijn? | 8 | Ja, zodra de twee gemiste zinnen meegaan |

## Moet (blokkeert akkoord)
1. (A4) Gumroad Free, veld summary: "Want the whole figure in one click? That is Click Joints Pro." toevoegen als regel 18. Voorstel: "Want joints from your rig in one click? That is Click Joints Pro."
2. (A5) /click-joints/press/: "how well a joint clicks depends on the printer, which is what the fit test strip is for" toevoegen als regel 19 (C3 en B3), met de voorgestelde zin uit A5.

## Kan (mag later)
1. Regel 15a: "Results vary by model." erachter, zoals 15b (A5).
2. Regel 2, 3, 7, 8 en 11: leesbaarheid zoals in deel C.
3. Regel 9 en 13: werkwoord in verleden tijd ("Pro placed 9 of 9 joints").
4. "Al weg" aanvullen: Superhive A2-zin is weg (Superhive staat nog in de A2-live-tabel van claimlijst.md).
5. Gidsen: "which you would place by hand" naar "which you could try by hand" (rol 6).
6. itch Pro changelog "(it tells you)" bij de nek onder 2.5 mm: bij de volgende wijziging laten nakijken.

## Nakeuring (21 dec, na verwerking door N5)
Alleen de gewijzigde punten.
Akkoord: ja

| # | Punt | Oordeel |
|---|---|---|
| 18 | Gumroad Free summary: oude zin letterlijk live (curl: 1 in de HTML, 1 in json `summary`); nieuwe zin is A1 toegestaan | goed |
| 19 | /press/: oude zin letterlijk live (curl: 1); nieuwe zin gebruikt C2 ("depends on your printer and filament") en B3 ("test one joint ..."), geen "clicks" of strip meer | goed |
| 2 | Slotzin als eigen alinea onder de link: leest nu als verkoopzin plus waarschuwing, niet als bijsluiter | goed |
| 3, 8 | "Pro: one button. On the VRoid sample avatar it placed 9 of 9 joints; results differ per model." A3 toegestaan, verleden tijd | goed |
| 7 | "with end stops from the rig": geen dubbel "your rig" meer | goed |
| 11 | Japans: werkwoord erbij, 違います gelijk aan live BOOTH Pro; natuurlijk | goed |
| 13 | "placed 9 of 9 joints on the VRoid sample avatar": verleden tijd, met voorbeeld | goed |
| 15a | "Results vary by model." na de hele zin | goed |
| Al weg | Superhive A2-zin weg: klopt met mijn curl | goed |

Moet: geen.
Kan: niets nieuws. Regel 5 en 6 verwijzen naar 1 en 3, dus de itch Free-teksten gaan vanzelf mee.
