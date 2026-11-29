# Keuring Figure from rig snijdt langs de rig (#549), 29-11-2026 18:27 NL, automatische keurder
Wat ik keurde: commit af741f088 (51ab0c8..af741f0), alleen de tekst van de wijziging gelezen
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Getoetst tegen de belofte in KAART.md en `winkel/pro-volgende.md`: Figure from rig snijdt altijd langs de bot en laat de Axis-keuze van de koper staan.)
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `execute` zet `as_bron` op CURSOR, roept `_uit_rig` aan en zet de oude waarde in een `finally` terug. Dat past bij de oorzaak die KAART noemt: View direction in een venster. | Feit (uit de code) | Hoog | Een run in een echt venster. De toets gebruikt een nep-vooraanzicht. |
| 2 | De getallen (vóór de fix 4 gewrichten, na de fix 9) staan als GEZIEN lokaal in Blender 5.3.0. Ik kan ze niet narekenen. | Vermoeden | Midden | De e2e op deze commit met toets `toetsen_rig_kijk.py`. Er staat geen runnummer bij. |
| 3 | De fix staat alleen in Figure from rig. Is er een andere knop die in één keer meerdere gewrichten plaatst (bijvoorbeeld "alle ledematen" volgens het sjabloon), dan kan die hetzelfde probleem hebben. | Vermoeden | Laag | Zoeken in `betaald/` en `figuur.py` naar andere plekken die `as_bron` lezen terwijl ze assen zelf berekenen. |
| 4 | Zou `_uit_rig` ooit een modale operator teruggeven (`RUNNING_MODAL`), dan wordt de oude Axis te vroeg teruggezet. In de diff zie ik dat niet. | Vermoeden | Laag | Controleren dat `_uit_rig` altijd FINISHED of CANCELLED teruggeeft. |
| 5 | De changelogregel in `pro-volgende.md` noemt ook de nek ("no ball joints in shoulders, hips and neck"). De toets eist alleen schouders en heupen als kogel. | Feit | Hoog | Een regel `Neck is een kogel` in de toets (zie kan-punt 3). |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md`, KAART.md en `pro-volgende.md` zijn alle drie bijgewerkt. De changelogregel is Engels en geschreven vanuit de koper. | Feit | Hoog | architectuur.md bijgewerkt |
| 2 | Geen test is aangepast om te slagen. Er is een nieuwe toets bij, en volgens KAART faalt die op de oude code (4 FOUT) en slaagt hij op de nieuwe (0 FOUT). | Feit (de claim) | Midden | Tests niet aangepast om te slagen |
| 3 | KAART zegt "Toets in de e2e". De wijzigingenlijst bevat geen werkstroombestand en geen aanroep van `toetsen_rig_kijk.py` vanuit een ander script. Misschien wordt hij via een bestaand script of een patroon opgepikt. | Vermoeden | Midden | Beweringen kloppen met de code |
| 4 | `proeven/proef_549_fbx.py` heeft de regel `fbx = "os.path.join(os.environ.get("TMPDIR", "/tmp"), "robot549.fbx")"`. Die heeft geneste aanhalingstekens, dus het bestand laadt niet. Het bevat ook vaste paden onder `/home/claude/`. | Feit | Hoog | Bewijs moet te herhalen zijn |
| 5 | `betaald/rig.py` heeft minstens 700 regels (de wijziging begint bij regel 687) en groeit met 14. Dat zat al ruim boven de ±400. | Feit | Hoog | Bestanden onder ±400 regels |
| 6 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. Cijfers zijn gemerkt als GEZIEN of GOK. | Feit | Hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Alleen tekst gezien, geen scherm of spel.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een koper met een Mixamo-FBX krijgt nu kogels in schouders, heupen en nek in plaats van alleen scharnieren. Dat is een groot verschil na één klik, als het klopt. | Niets nodig. Een voor/na-plaatje van die FBX helpt later in de winkeltekst. | Klein |
| 2 | De knop negeert nu stil de Axis-instelling. Een koper die Axis bewust op View direction zette, snapt niet waarom die niet telt. | Eén regel in het paneel of de melding: "Uses the bones of your rig, not the view." | Klein |

## Deel C: is het goed genoeg?
Er is geen beeld, hoofdbeeld, omslag, spel of site gewijzigd, dus de blinde test geldt hier niet. Alleen de changelogregel is klanttekst. Cijfers kan ik niet geven zonder iets te zien of te spelen, en ik verzin ze niet. Daan en Iris keuren beeld en gebruik, zoals KAART al vraagt.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet beoordeeld | Niets te zien in deze wijziging. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet beoordeeld | Het is een foutherstel. De winkeltekst is duidelijk, maar ik zie geen beeld erbij. |
| Zou Thijs er trots op zijn? | Niet beoordeeld | Dit hangt af van wat Daan ziet op een echte FBX. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer of `toetsen_rig_kijk.py` echt in de e2e draait (werkstroom of aanroepend script), en noteer het runnummer van een groene run op deze commit voordat de fix in een versie gaat.
2. Repareer de aanhalingstekens in `proef_549_fbx.py` en haal het vaste pad `/home/claude/` weg. Zo blijft de proef na te doen.
3. Voeg `Neck` toe aan de kogelcontrole in de toets, of haal "neck" weg uit de changelogregel.
4. Zoek of andere knoppen die meerdere gewrichten in één keer plaatsen hetzelfde View direction-probleem hebben.
5. Splits `betaald/rig.py` (ruim boven de ±400 regels) bij een volgende ronde.
6. Laat Daan de Mixamo-FBX bekijken in een echt venster, met de standaard Axis (View direction).

---
Automatische keurder, model `claude-sonnet-5-5`, 29408 tokens in, 6145 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
