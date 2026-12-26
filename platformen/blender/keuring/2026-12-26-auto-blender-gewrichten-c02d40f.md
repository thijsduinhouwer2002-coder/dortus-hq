# Keuring blender-gewrichten (Pro 1.2.31 en gratis 0.1.16 concept), 26-12-2026, automatische keurder
Wat ik keurde: commits f817a49..c02d40f (laatste 090edb453), alleen de tekst van de diff. Beide beelden (`beeld-5.3.png`, `zo-ging-het-mis.jpg`) zijn niet meegestuurd. Ik heb niets gedraaid.
Akkoord: ja

## Deel A: doet het wat beloofd is?
(De opdracht is hier de LEESMIJ van beide concepten, want `ontwerp.md` zegt niets over deze wijziging.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `benen_vast.py` weigert een gewricht als het deel onder de snede beide onderbenen of voeten bevat maar niet beide dijen. De code doet dat, en `een_lid_diep` hangt de controle om `bereid_diep` heen. | Feit (code) | hoog | n.v.t. |
| 2 | De auteur meldt 11 fouten in 1.2.30 en 0 in 1.2.31, en 838 proeven met 0 blokken met beide benen. Dat zijn cijfers uit de LEESMIJ, die ik niet kan nalopen. | Vermoeden | midden | Groene run van `e2e/toetsen_benen_vast.py` in 4.2.23 en 5.3.0 op de kandidaat-zip. |
| 3 | De Hip-knop, Figure from rig en `plaats_preset` zijn aangepast (HIP_KNOP, `schenen_vast`, de melding KORT bij de tweede keer). Dat is voor het gedrag logisch opgebouwd. | Feit (code) | midden | Toets: Figure from rig op losse benen geeft beide knieën. Die staat in de toets, maar ik zie geen uitslag. |
| 4 | Gratis patch: de redraw-fout is gericht opgelost met `temp_override`. Dat past bij de oorzaak die de auteur beschrijft. De auteur zag met een echte muis `[muis] GOED` in 5.3.0 en 4.2.23. | Vermoeden | midden | Zelf draaien van `toets_echte_muis.py` met en zonder patch. |
| 5 | Eerste klik na "Load sample character": de cursor staat op een knie, en bij mislukken volgen nog twee pogingen (0,4 mm hoger en lager). De logica klopt: de sleutels van `HERKANS_MM` stoppen na twee pogingen. | Feit (code) | hoog | n.v.t. |
| 6 | Bekende leemte, door de auteur genoemd: bij AvatarSample_A zegt de gratis versie nog "Good fit" terwijl de snede door beide broekspijpen gaat. Bij een lange jas helpt spreiden mogelijk niet. | Feit (LEESMIJ) | hoog | Alleen een eerlijke noot in de uitgavetekst. Pro lost het wel op. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast om te slagen. De 4 rode gratis toetsen verwachten nog de oude meldingen en zijn bewust niet aangepast. | Feit | hoog | Tests niet aanpassen om te slagen: goed. De 4 moeten wel mee in de uitgave van 0.1.16. |
| 2 | `architectuur.md` is bijgewerkt voor `benen_vast.py`. Voor de gratis patch (voorbeeld.py, HERKANS_MM, BENEN_VAST) staat nog niets, maar die staat nog als patch buiten de bron. | Feit | hoog | architectuur bijwerken: Pro goed, gratis erbij zetten bij het samenvoegen. |
| 3 | `rig.py` en `figuur.py` zijn al ver boven 400 regels (regelnummers in de diff tot ±1380). Er komen nog regels bij in plaats van in `benen_vast.py`. | Feit | midden | Bestanden onder ±400 regels (bestaande schuld, nieuwe code is wel gebundeld in een eigen bestand van 232 regels). |
| 4 | De nieuwe toets `toetsen_benen_vast.py` staat niet in een gewijzigd `test_betaald.py` of workflow. De concept-toetsen voor 0.1.16 ook niet. Vergelijkbare toetsen draaien elders "vanuit test_betaald". | Vermoeden | midden | Toetsen horen in de keten. Bevestigen met een bestand of workflow buiten deze diff dat hem aanroept. |
| 5 | De LEESMIJ zegt dat e2e op main rood was (run 51541360130, nek op VRoid overgeslagen). De laatste commit zegt dat main weer gelijk is op `gesloten.py` en `glad.py`. Dat spreekt elkaar tegen. | Vermoeden | midden | Een groene e2e-run op main na commit 090edb453. |
| 6 | Geen persoonsgegevens of sleutels gezien. Cijfers hebben GEZIEN, gok of gemeten erbij. De prijs in de rekensom ($170 bij 9 verkopen) past niet bij $12 uit `ontwerp.md`. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK: grotendeels goed. Prijs in `ontwerp.md` of de rekensom rechtzetten. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Pro toont de stappen nu in een venster in plaats van een lange regel die in de statusbalk wordt afgekapt. Dat is een verbetering. Of het venster goed leest, kan ik niet zien (alle toetsen draaien zonder venster). | Een schermafdruk van het venster op 5.3.0 en 4.2.23. | klein |
| 2 | De gratis melding BENEN_VAST is één heel lange regel met 4 stappen, precies het soort tekst dat de Pro-commits afkapten. | Dezelfde aanpak als Pro: korte regel plus venster. | midden |
| 3 | Bij Figure from rig kan het venster opengaan terwijl er meer plekken worden geprobeerd. In de test is dat niet te zien. | Eén keer tonen, aan het eind. De code lijkt dat te doen, maar controleer het. | klein |
| 4 | Na Figure from rig zijn de armen al gesneden. De uitleg moet dus beginnen met "Undo" (de auteur noemt dit zelf). | Eerste stap "Undo" in de stappen toevoegen. | klein |
| 5 | Twee knieën met 2 klikken in het voorbeeld is een sterke eerste indruk. Elke nieuwe gebruiker ziet daarna dezelfde knie, steeds hetzelfde. | Na de eerste keer een tweede plek tonen of een kleine variatie. | klein |

## Deel C: is het goed genoeg?
De blindtest geldt voor winkelbeelden en omslagen, en die zitten niet in deze wijziging. Ik kan het spel en het paneel niet zien, dus geef ik geen cijfers.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Alleen tekst gezien. Daan keurt het paneel, het venster en `beeld-5.3.png`. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Geen beeld. |
| Zou Thijs er trots op zijn? | niet te geven | Het is een correctie, geen nieuw uiterlijk. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer dat het gratis concept 0.1.16 niet zonder `eerste-knie.patch` wordt uitgebracht. Zonder die patch weigert Place joint volgens de auteur met "too thin" bij een aangewezen plek. Pro neemt deze gratis modules over, dus voor Pro hetzelfde.
2. Hang `toetsen_benen_vast.py` aan de keten (`test_betaald.py` of workflow), zodat de controle bij elke push draait.
3. Haal een groene e2e-run op main na deze commits (de LEESMIJ spreekt zichzelf tegen over de rode run).
4. Meet de tijd van `samen`: een flood-fill in Python over alle vlakken, per poging. Op 200K driehoeken kan dat over de 5 seconden uit `ontwerp.md` gaan (vermoeden, midden).
5. Maak de lange gratis melding BENEN_VAST korter, met de stappen in een venster. Voeg "Undo" toe vóór de stappen na Figure from rig.
6. Werk `architectuur.md` bij voor de gratis patch bij het samenvoegen, en pas de prijs in de rekensom aan of in `ontwerp.md`.
7. Pas de 4 rode gratis toetsen aan op de nieuwe meldingen bij het uitbrengen van 0.1.16.

---
Automatische keurder, model `claude-sonnet-5-5`, 58081 tokens in, 10977 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
