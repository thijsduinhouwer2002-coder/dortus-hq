# Keuring antwoordkaart Vladimir (Pro-licentie, printer en clearance), 21 dec 2026, aparte keurder (Claude, skill keuren)
Wat ik keurde: commercie/antwoorden/2026-12-21-vladimir.md (mail tussen de ``` regels)
Akkoord: nee

## Deel A: doet het wat beloofd is?
(toets tegen de opdracht: Pro-licentie met <CODE> en <LINK>, printer en clearance alleen uit de docs, resin eerlijk, betaald segment vriendelijk af zonder bedrag, kort, persoonlijk, "Thijs, Dortus")
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Plekken <LINK> en <CODE> staan erin; de hoofdchat vult ze in (kop r3: 100%-code, alleen Pro Personal, 1 gebruik). | feit | hoog | kaart r3, r20, r22 |
| A2 | Clearance klopt met de docs: standaard 0.20 mm, vast of versmolten meer, los minder, Fit test in Pro van 0.10 tot 0.30 mm. | feit | hoog | curl 21 dec https://dortus.com/click-joints/docs/: "Clearance 0.20 mm ... Stuck or fused print: more. Loose, will not hold a pose: less." en "In Pro, the Fit test buttons offer clearances from 0.10 to 0.30 mm." (docs: vijf staafjes 0.10, 0.15, 0.20, 0.25, 0.30) |
| A3 | Geen printersoort aanbevolen; docs noemen geen resin of filament (grep op resin, filament: niets). Goed. | feit | hoog | zelfde curl |
| A4 | "To be honest, we haven't tested resin" is waar maar half: het suggereert dat we filament wel testten. Wij printten niets (Thijs heeft geen printer). Een lezer met resin en filament leest: filament is getest, resin niet. Dat botst met regel 5. | feit (tekst), vermoeden (hoe hij het leest) | hoog | CLAUDE.md regel 5, claimlijst C3 |
| A5 | Betaald segment: vriendelijk afgewezen, geen bedrag, geen toezegging, geen druk om een video te maken. | feit | hoog | kaart r28 |
| A6 | Kort, persoonlijk ("I'd love to hear how it goes, good or bad", "I'd be very curious what works for you on both"), ondertekend "Thijs, Dortus". | feit | hoog | kaart r19, r26, r32 |
| A7 | Startstappen kloppen met de docs: ongeveer 30 cm, armature selecteren, Figure from rig. | feit | hoog | docs r167, r171, r176, r496 |
| A8 | Zijn model begon als AI-model (Meshy of Tripo-achtig). De docs-voorbeelden doen eerst Make watertight, dan Figure from rig; de mail noemt Make watertight niet. | feit (docs), vermoeden (dat zijn mesh het nodig heeft) | midden | docs r549; claimlijst C4 en H4 |
| A9 | "Click "I want this!"": knoptekst op de Pro-pagina bij $0 niet zelf gezien; andere kaarten gebruiken dezelfde tekst. | vermoeden | midden | Gumroad-pagina met code in Chrome bekijken |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | "Pro reads the rig and places the joints in one click. Results vary by model, so check every joint before you print." De eerste zin is de toegestane A1-zin. Maar "places the joints" valt onder A5 en dan moet de volledige A2-slotzin eronder: "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." De mail mist "some joints may be skipped" en "even if you see no warning". Bij een AI-model met een onbekende rig is overslaan zonder melding juist waarschijnlijk (docs r495: "A bone it does not recognise is not in that message"). | feit | hoog | claimlijst A1, A2, A5 |
| B2 | Geen "snap", "clicks", "it clicks", "holds a pose", "not print tested", "we printed". | feit | hoog | claimlijst C3 |
| B3 | "the whole figure" staat er, maar alleen in de toegestane zin "print one joint from your own model first ... before the whole figure" (claimlijst B3 en C3 toegestaan), niet als "Pro does the whole figure". In orde. | feit | hoog | claimlijst A1, B3 |
| B4 | Geen belofte dat Pro meldt welk gewricht het oversloeg of waarom; geen "place by hand" (A6). | feit | hoog | claimlijst A2, A6 |
| B5 | De gratis teststrip wordt niet aangeboden; alleen de Pro-knop Fit test, als Pro. | feit | hoog | claimlijst B3 |
| B6 | Geen v1.3-functies, geen bedragen, geen kortingsbedrag. | feit | hoog | CLAUDE.md, claimlijst E |
| B7 | Persoonsgegevens: alleen voornaam en openbare kanaalnaam (geekatplay); geen mailadres, geen achternaam. | feit | hoog | CLAUDE.md regel 2 |
| B8 | utm_source=outreach-geekatplay op de docslink. | feit | hoog | CLAUDE.md Meten |
| B9 | De kop van de kaart zegt al "Dus eerlijk: resin niet getest"; dat is de bron van A4. Eerlijk zou zijn: wij hebben op geen enkel materiaal geprint. | feit | hoog | CLAUDE.md regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Hij vroeg concreet "a printer type or clearance you'd recommend". Hij krijgt 0.20 mm en een richting, dat is bruikbaar. | Eén zin over de vijf Fit-test-staafjes ("prints five small bars at 0.10 to 0.30 mm; use the one that turns without wobble") maakt het meteen doenbaar, staat zo in de docs. | klein |
| C2 | Hij print resin en filament en is maker van een image-to-print-kanaal: hij kan ons het eerste echte resin-getal geven. De mail vraagt daar al naar ("curious what works for you on both"). | Mooi zo; eventueel expliciet vragen om een foto van de geteste joint. | klein |
| C3 | AI-model: zonder Make watertight kan zijn eerste poging vastlopen, en dan is de eerste indruk slecht, op video. | Eén zin: "If the mesh came from an AI tool, run Make watertight first." | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Persoonlijk, kort en eerlijk over geld; zoals een goede indie-maker antwoordt. Maar de resin-zin wekt een verkeerd beeld en de skip-waarschuwing is zwakker dan de gekeurde slotzin. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als YouTuber zou ik het proberen: gratis licentie, duidelijke start, geen druk. |
| Zou Thijs er trots op zijn? | 7 | Hij wil eerlijkheid boven alles; "we haven't tested resin" terwijl we niets printten zou hem storen als het later uitkomt, juist bij een maker die video's maakt. |

Cijfers onder 8: akkoord nee.

## Moet (blokkeert akkoord)
1. Vervang "To be honest, we haven't tested resin, so I can't give you a resin number yet." door een zin die niet suggereert dat filament wel getest is, bijvoorbeeld: "To be honest, I don't have a tested number for resin or filament yet; 0.20 mm is the starting point in the docs." (CLAUDE.md regel 5, claimlijst C3).
2. Vervang "Results vary by model, so check every joint before you print." door de gekeurde slotzin: "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." (claimlijst A2 en A5).

## Kan (mag later)
1. Eén zin voor zijn AI-model: "If the mesh came from an AI tool, run Make watertight first." (docs r549; niet beloven dat het altijd lukt, claimlijst C4).
2. Fit test concreter: vijf staafjes van 0.10 tot 0.30 mm, kies de die draait zonder wiebelen (docs r539 tot r541).
3. Knoptekst "I want this!" bij $0 met de code even in Chrome bekijken voor verzenden.

## Nakeuring 21 dec
Nakeuring door een aparte keurder (Claude, skill keuren), 21 dec 19:58 NL. Docs opnieuw met curl gelezen (https://dortus.com/click-joints/docs/), claimlijst C4 nagelopen. check.py op de kaart: OK.
Akkoord: ja

| Moet | Opgelost | Citaat uit de kaart nu |
|---|---|---|
| 1 resin-zin | ja | "To be honest, I don't have a tested number for resin or filament yet; 0.20 mm is the starting point in the docs." Suggereert niet meer dat filament getest is. |
| 2 A2-slotzin | ja | "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." Letterlijk de toegestane zin uit claimlijst A2 en A5. |

Kan 1 (Make watertight), getoetst: "If the mesh came from an AI tool, run Make watertight first: it works on a copy, so your original stays as it is, and if it can't close the mesh it says so." Past bij claimlijst C4 toegestaan ("closes that on a copy, so your original stays as it is (just hidden). If it can't, it says so"), niet de verboden vorm "fixes that". Docs (curl): "Make watertight works on a copy, so your original mesh is kept as it was." en de volgorde "then Make watertight and Figure from rig" bij de voorbeeldfiguren. Geen belofte dat het altijd lukt. In orde.
Kan 2 deels ("a few clearances between 0.10 and 0.30 mm"; docs: vijf staafjes 0.10 tot 0.30). Klopt, niet verplicht om meer te zeggen.

Nieuwe fouten: geen die blokkeren.
- Klein (kan): de Make watertight-zin staat ná "click Figure from rig" maar zegt "first"; leest iets achterstevoren. Eventueel vóór de Figure from rig-zin zetten. Make watertight werkt op de mesh, niet op de armature; dat staat in de docs, hoeft niet in de mail.
- Kan 3 (knoptekst "I want this!" in Chrome bekijken) blijft voor de hoofdchat bij het invullen van <LINK>.

| Vraag | Cijfer |
|---|---|
| Ziet het er top uit? | 8 |
| Zou ik het zelf kopen of bekijken? | 8 |
| Zou Thijs er trots op zijn? | 8 |
Open moet-punten: geen.
