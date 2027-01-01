# Keuring blender-gewrichten Pro 1.2.38 (testversie), 01-01-2027, automatische keurder
Wat ik keurde: commit 5f2a48dc2 (7be109e..5f2a48d), alleen de tekst van de wijziging
Akkoord: ja (alleen als testversie; niet uitbrengen voor een groene e2e-run)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het Sketchfab-punt wordt in de code aangepakt: `_lid_kinderen` bepaalt de rollen nu met het hele skelet (`_rollen`, `knie_kanten`), dus "Bip001_L_UpperArm_007" wordt herkend. | Feit (code), werking vermoeden | midden | Een groene run van `sleutelbeen_aan_nek` met de hernoemde botten. |
| 2 | `_door_romp` heeft nu een vaste toets met twee geweigerde en twee doorgelaten sneden (`door_romp`). | Feit (toets staat erin) | hoog | Uitslag van die toets in het e2e-log. |
| 3 | In rig.py staat in de diff geen import van `ouders_van` en `knie_kanten`. Ze kunnen al bovenin staan, want de diff toont alleen de gewijzigde stukken. | Vermoeden | laag | De e2e-run (een NameError zou direct zichtbaar zijn) of de import-regels in rig.py. |
| 4 | De bouwer zegt dat de toets op 7be109e6 faalde en nu slaagt. Er is geen log of run-id bijgevoegd. | Vermoeden | midden | Het log van de e2e-run op 5f2a48d met regels "sleutelbeen aan nek, Sketchfab-namen" en "door de romp". |
| 5 | "ValveBiped." wordt alleen herkend in `kern/botten.py`. Of Pro (`betaald/rig.py`) dezelfde regex gebruikt, is uit de diff niet te halen. | Vermoeden | laag | De plek waar `herken` in rig.py vandaan komt, en een toets in de Pro-e2e met ValveBiped-namen. |
| 6 | De hernoemlus in de toets laat de zijde weg bij namen die niet op L of R eindigen (bijvoorbeeld "Left shoulder"). De toets controleert alleen de nek, dus dat hindert niet. | Feit (code) | midden | Niet nodig; alleen goed om te weten als de toets later uitgebreid wordt. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een toets bijgekomen (botnamen en `door_romp`). Geen bestaande toets is verzwakt. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | `architecture.md` is bijgewerkt met 1.2.38, `_rollen`, `_door_romp` en de toetsnamen. | Feit | hoog | architectuur.md bijgewerkt |
| 3 | rig.py is veel groter dan 400 regels en de wijziging maakt hem groter. De bouwer noemt "rig.py opdelen" zelf als open punt. | Vermoeden (afgeleid van de zwaarte van het bestand) | midden | Bestanden onder ±400 regels |
| 4 | "Op 17 figuren weigert de nieuwe controle alleen de foute snede" in keuring.md heeft geen GEZIEN/DERDEN/GOK-label. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | In de diff staan geen persoonsgegevens, sleutels of wachtwoorden. Er is geen speltekst van Hats en geen AI-beeld of -geluid. | Feit | hoog | Geen persoonsgegevens, Steam-regel |
| 6 | De toets `door_romp` ruimt wel objecten op maar laat de meshes achter. Dit is onschuldig in een wegwerpscène. | Feit | midden | Geen regel, alleen netheid |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De wijziging is onzichtbaar voor de gebruiker: een neksnede die niet meer door de borst loopt en betere herkenning van botnamen. Ik kan niets zien of spelen. | Een voor-en-na-beeld van de neksnede op een Biped-figuur, ter beoordeling door Daan. | klein |
| 2 | De melding van `_door_romp` zegt niet waar de cursor dan heen moet (de bouwer noemt dit zelf als open punt). Een gebruiker weet dan niet wat hij moet doen. | Een melding met een richting ("zet de cursor in de nek, boven de schouders"). | klein |

## Deel C: is het goed genoeg?
Er is geen beeld, winkeltekst of thumbnail die een klant als eerste ziet, en ik kan niets zien. Ik geef daarom geen cijfers en maak er geen vergelijking met concurrenten van. Dit deel is voor deze testversie niet beslissend. Beeld en speelplezier keuren Daan en Iris nog.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen, voor een testversie.

**Voorwaarde voor uitbrengen (zoals de keuring zelf ook zegt):** eerst een groene e2e-run op 5f2a48d in 4.2, 5.2 en 5.3, met de twee nieuwe toetsen zichtbaar in het log. Zonder die run kan ik ook punt A3 en A4 niet bevestigen.

**Kan:**
- Controleer of "ValveBiped." ook in de Pro-build werkt en zet daar een toets voor (A5).
- Zet GEZIEN, DERDEN of GOK bij het getal "17 figuren" in keuring.md (B4).
- Maak de melding van `_door_romp` concreter (C2).
- Splits rig.py op, zoals de bouwer zelf al noemt (B3).
- Ruim de meshes in `door_romp` ook op (B6).
- Nog niet gecontroleerd volgens de bouwer: een echte print, Windows, Mac en een echte Sketchfab-Biped.

---
Automatische keurder, model `claude-sonnet-5-5`, 29138 tokens in, 5865 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
