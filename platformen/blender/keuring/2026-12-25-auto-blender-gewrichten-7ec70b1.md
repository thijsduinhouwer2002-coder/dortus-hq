# Keuring Pro 1.2.31 kandidaat 2 (uitleg vaste benen), 25-12-2026, automatische keurder
Wat ik keurde: commit 7ec70b11b (3fe877e..7ec70b1): architectuur.md, benen_vast.py, figuur.py, rig.py
Akkoord: ja

## Deel A: doet het wat beloofd is?
(De commit belooft: korte melding in de statusbalk, de stappen in een venster. Dit is een bugfix aan 1.2.31 en geen onderdeel van de opdracht in ontwerp.md.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `MELD` en `MELD_VOETEN` zijn nu één korte zin. De stappen staan in `UITLEG`, met de stappen als laatste. | Feit | Hoog | Dit staat zo in de diff. |
| 2 | `figuur.py` (Hip, Shoulder en de andere presets) zet via `met_uitleg` de hele tekst met stappen in `self.report`. De statusbalk krijgt dus daar nog steeds de lange tekst, wat de commit juist wilde voorkomen. Misschien is dat bedoeld, omdat Blender een ERROR-melding van een knop als venster toont. | Vermoeden | Midden | Een scherm van Blender 4.2 of 5.x na Hip op een broek: zijn de stappen leesbaar en niet in het midden afgeknipt? |
| 3 | In `rig.py` zoekt `next(m for m in UITLEG if m in self._uitslag[1])` de melding als deeltekst. Verpakt `redenen.leesbaar` de melding (bijvoorbeeld met een gewrichtsnaam ervoor), dan past dat nog. Wordt de tekst herschreven, dan komt er stil geen venster. | Vermoeden | Laag | Een test die Figure from rig op een rig met vastzittende benen draait en controleert dat `toon_uitleg` wordt aangeroepen. |
| 4 | `bewaak` roept `toon_uitleg` aan als `LICHAAMSDEEL[0] is None`. Probeert Figure from rig meerdere plekken achter elkaar, dan kan dat per poging een venster geven, plus nog één aan het eind in `rig.py`. | Vermoeden | Midden | Een run of schermafbeelding van Figure from rig op zo'n figuur: komt er één venster of komen er meer? |
| 5 | Het venster is een `popup_menu` met alleen labels. Een zo'n menu sluit meestal zodra de muis wegbeweegt. | Vermoeden | Midden | Zelf proberen in Blender: blijft het venster lang genoeg staan om vier regels te lezen? |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is bijgewerkt (korte melding, stappen in een venster). | Feit | Hoog | architectuur.md bijgewerkt: voldaan |
| 2 | Er zit geen testbestand in de wijziging. `met_uitleg`, `toon_uitleg` en de nieuwe MELD-teksten staan niet in `toetsen_benen_vast.py`. Bestaande toetsen die op de oude tekst letten (bijvoorbeeld "Place joint" of "midway" in de melding) kunnen nu falen. Dat zie ik niet. | Vermoeden | Midden | Tests moeten kloppen. Een groene e2e-run op deze commit zou het bevestigen. |
| 3 | Er is geen test aangepast om te slagen. | Feit | Hoog | voldaan |
| 4 | `rig.py` en `figuur.py` zijn waarschijnlijk al ruim boven de ±400 regels (regel 1056 in `rig.py`). De commit voegt maar 2 en 1 regels toe. | Vermoeden | Midden | Bestanden onder ±400 regels: bestaande overschrijding, niet nieuw |
| 5 | Er staan geen persoonsgegevens, sleutels of cijfers zonder bron in de wijziging. Hats en Steam zijn niet aan de orde. | Feit | Hoog | voldaan |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De korte melding is veel duidelijker dan de oude lap tekst. De bewuste uitweg (cursor tussen de benen, Place joint) staat bovenaan in het venster. | Niets nodig. | klein |
| 2 | Een `popup_menu` verdwijnt snel als de muis beweegt. Voor stappen die je moet nalezen is een venster met een OK-knop (bijvoorbeeld `invoke_props_dialog`) rustiger. | Vervang het menu door een dialoog en toets het in Blender. | klein |
| 3 | Een gebruiker kan meer dan één venster achter elkaar krijgen (zie A4). Dat voelt rommelig. | Eén venster per knopdruk. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Ik zie alleen tekst en geen scherm, en er is geen blinde test of vergelijking met een concurrent. Daan keurt het venster op beeld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Het is een foutmelding, geen winkelbeeld. Dit is dus niet te beoordelen. |
| Zou Thijs er trots op zijn? | geen cijfer | Dat hangt af van hoe het venster eruitziet en reageert. |

Dit is een tussenversie (kandidaat 2) en geen uitbrenging, dus de cijfers zijn niet verplicht. Voor uitbrengen moet Daan het venster zien.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets.

**Kan:**
- Laat zien dat de e2e-run groen is, met `toetsen_benen_vast.py` bijgewerkt voor de nieuwe teksten. Voeg een toets toe voor `met_uitleg` en `toon_uitleg` en voor de koppeling in `rig.py` (B2, A3).
- Controleer dat er maar één venster komt bij Figure from rig met meerdere pogingen (A4).
- Bekijk of een dialoog met OK beter werkt dan `popup_menu` (A5, C2).
- Maak een scherm in Blender van de melding in de statusbalk en van het venster voor Daan (A2).

---
Automatische keurder, model `claude-sonnet-5-5`, 24698 tokens in, 4935 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
