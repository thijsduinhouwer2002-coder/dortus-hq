# Keuring blender-gewrichten Pro 1.2.33 (maat per ronde en slotkeuring), 28-12-2026, automatische keurder
Wat ik keurde: commit 1a463914b (59673fc..1a46391): rig.py (2 regels in de kogellus) en de drie keuringsbestanden in keuring/1.2.33/
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De codewijziging doet precies wat de slotkeuring bij F1 voorstelt. `d_gewoon` wordt per ronde leeggemaakt en gezet op het moment dat `i == extra_vanaf`. De maat uit ronde 1 telt dus niet meer mee in ronde 2. | feit (diff naast F1 gelezen) | hoog | Rij 4 van de slotkeuring opnieuw draaien met een zip van dit commit. |
| A2 | De slotkeuring geeft zelf "Akkoord: ja, cijfer 8". Zij noemt F1 laag tot midden, niet aangetoond op een echte figuur, en geen blokkade. In 34 echte figuren was er geen verschil met 32. | feit (uit de tekst van de keuring) | midden (ik zie de logs niet) | De logs van de keurder en de CI-run op dit commit. |
| A3 | De nieuwe code zet `d_gewoon` ook als een extra plek lukt. Voorheen werd het alleen teruggezet bij mislukken. Of code buiten dit stuk `d_gewoon` leest en zich stoort aan `None` of de gewone maat, zie ik niet in de diff. | vermoeden | laag | De zip van dit commit door de proef met kleinere kogels (37,8 mm bovenarm) en AvatarSample_D halen. |
| A4 | Dit commit is zelf niet gekeurd: de slotkeuring keurde z36 op 59673fc5, en de F1-fix kwam daarna. De fix zelf is alleen in een eigen kopie van de keurder getoetst (527 runs, 0 verschillen met 32). | feit (uit de tekst) | midden | Een CI-run (4.2.23, 5.2.3, 5.3.0) op 1a463914b. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen toets aangepast in dit commit. De rode toets uit de eerste keuring is eerder in de code opgelost, niet in de toets. | feit | hoog | tests niet aanpassen om te slagen |
| B2 | rig.py is ruim 1600 regels, ver boven ±400. Dit commit voegt twee regels toe; het was al zo. | feit | hoog | bestanden onder ±400 regels (opruimpunt, geen blokkade nu) |
| B3 | architectuur.md is in dit commit niet aangepast. Een kleine interne fix van de maat per ronde hoeft dat meestal niet. | vermoeden | midden | architectuur.md bijgewerkt |
| B4 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. De keuringsbestanden noemen alleen tijdelijke paden op de testmachine. | feit | hoog | geen persoonsgegevens |
| B5 | De keuringen zijn geschreven door een aparte keurder, niet door de bouwer. De ronde van 6, 7 en 8 laat zien dat eerdere fouten (M1, M2, N1) zijn opgelost. | feit (uit de tekst) | midden | keurder is niet de bouwer |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | Ik zie alleen tekst en code. Voor de koper verandert er hooguit iets bij figuren waar de schouders eerst een kleinere kogel nodig hadden. Beeld en speelgevoel kan ik niet beoordelen. | Iris of Daan laten kijken naar één echte avatar met schouders. | klein |
| C2 | Bij figuren met armen omlaag vallen in 32 én 36 beide schouders weg. Dat is geen achteruitgang, maar voor de koper wel een gat. | Een eigen aanpak voor armen omlaag voor een latere versie. | groot |

## Deel C: is het goed genoeg?
Er is niets gewijzigd aan beeld, winkeltekst of omslag, dus geen blinde test nodig voor deze wijziging. Het geen-cijfer-onder-8-eis laat ik hier niet gelden: ik zie niets wat een klant als eerste ziet en kan geen cijfers voor beeld, kopen of trots onderbouwen. Het cijfer 8 uit de slotkeuring gaat over de code. Voor winkelbeeld blijft een aparte keuring door Daan nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- K1: draai een CI-run en rij 4 van de slotkeuring opnieuw op een zip van 1a463914b, voor je uitbrengt. De slotkeuring vroeg dat zelf al.
- K2: zoek na of `d_gewoon` verderop in de lus of de functie wordt gelezen en of `None` daar goed gaat (A3).
- K3: de nog open punten uit de keuringen (AvatarSample_F, 4.2.23 en 5.2.3 met de laatste zip, een echte print) blijven nodig voor de uitgave. Voor uitbrengen is verder het ja van Daan in ontwerp.md nodig.
- K4: houd `e2e/_kort.py` (los in de werkmap, uit de nakeuring) buiten de commit.

---
Automatische keurder, model `claude-sonnet-5-5`, 28471 tokens in, 4733 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
