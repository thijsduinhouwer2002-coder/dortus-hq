# Keuring blender-gewrichten Pro 1.2.14 klaargezet, 04-12-2026, automatische keurder
Wat ik keurde: commits 2aa5b54..9c6e695 (9c6e69566), alleen als tekst gelezen. Architectuur.md kreeg ik niet mee (te groot).
Akkoord: nee

## Deel A: doet het wat beloofd is?
Getoetst tegen `plak-1.2.14.md`, #879 (deelnamen) en #874.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `noem_lid` telt per deel de botpunten onder het gewricht (+1) en erboven (-1) en valt terug op de oude regel van #858 bij gelijkspel. Een mesh "Body" geeft "Body torso". De logica klopt op papier. | Feit (code), vermoeden (werking) | midden | Een groene e2e-run met `namen_kogels` in 4.2.23, 5.2.3 en 5.3.0. |
| 2 | `namen_kogels` meet met `rig.deel_met`, dezelfde functie als de code zelf. Dat is deels een cirkelredenering. | Feit | midden | Een toets die de positie van het deel los meet, of een blik op de VRoid-uitvoer. |
| 3 | De nieuwe toets eist op 4.2 maar 2 kogels, vanaf 4.5 drie. Waarschijnlijk wordt op 4.2 een van nek of schouders niet geplaatst. De winkeltekst zegt wel "Tested on 4.2 LTS". | Vermoeden | midden | Het log van 4.2.23: welke kogel faalt en waarom. |
| 4 | De Knight-elleboogtoets slaat op 4.2 over. De verlies-controle (`verlies.py`) draait alleen met Manifold, dus niet op 4.2. | Feit | hoog | Dit staat in de toetscode. Het is een dekkingsgat op 4.2, geen fout. |
| 5 | KAART zegt "alle 8 delen goed". Plakkaart zegt "6 gewrichten, 7 delen" en noemt toch "Body head". Een hoofd-deel bestaat alleen met een nekgewricht (de variant Temperance). Onduidelijk is op welke import de winkelclaim steunt. | Feit (tegenspraak), vermoeden (oorzaak) | midden | De proeflog `proef_vroid.py` voor beide importvarianten naast elkaar. |
| 6 | Bij de eerste elleboog van de avatar komt de waarschuwing "cut also changed the mesh away from the joint". Plakkaart zegt dat het deel gelijk is en waterdicht. Of dat een vals alarm is of echt verlies, weet ik niet. | Vermoeden | laag | Het aantal ver weggevallen punten (`cj_verlies`) op die avatar. |
| 7 | De voxel-terugval in de gratis `een_lid.py` zit ook in de Pro-zip. De volume-toets (hooguit 6% verlies) staat in `toetsen_tenen.py`. Dat is een los script met een extern .blend en niet in `test_betaald`. Of het in de CI draait, zie ik niet. | Vermoeden | midden | De workflow of een e2e-log met "[cj-tenen] KLAAR 0 FOUT". |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bestaande toets is verzwakt. De `GEKEURD`-hashes voor manifest en `een_lid.py` zijn bijgewerkt, met uitleg in de commentaarregel. De 4.2-drempel uit A3 is nieuw. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | `rig.py` is ruim 1100 regels en kreeg er ±45 bij. `een_lid.py` komt door deze wijziging boven de ±400. Nieuwe code ging wel in kleine bestanden (`verlies`, `kogel_huid`). | Feit (rig), vermoeden (een_lid) | hoog / midden | Bestanden onder ±400 regels |
| 3 | `architectuur.md` staat als gewijzigd, maar de inhoud kreeg ik niet. Ik kan niet zien of `kogel_huid`, `leesbare_maat` en `verlies` erin staan. | Vermoeden | laag | architectuur.md bijgewerkt |
| 4 | Gratis manifest staat op 0.1.3, maar de CHANGELOG zet de tenenfix nog onder "Next". Het commentaar in `toets_zips` zegt "wacht op keuring Daan". De gratis versie mag zo niet naar Extensions. | Feit | hoog | Gratis alleen na keuring |
| 5 | Geen Pro-verwijzing in de gratis bestanden. De Pro-modules staan alleen onder `betaald/`. | Feit | hoog | Extensions 6.1 en 6.3 |
| 6 | Geen persoonsgegevens, sleutels of wachtwoorden gezien. Alleen hashes en winkelnamen. | Feit | hoog | Geen persoonsgegevens |
| 7 | De cijfers dragen GEZIEN of GOK. Zie A5 voor de tegenspraak 7 tegen 8 delen. | Feit | midden | GEZIEN/DERDEN/GOK |
| 8 | Geen AI-beeld of -geluid en geen spelerstekst van Hats in deze wijziging. | Feit | hoog | Steam- en Hats-regel |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Alleen te beoordelen uit de tekst van de plakkaart en de meldingen.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Op de demo-avatar duurt de knop ±4 minuten, met ±6,6 GB piekgeheugen. De winkeltekst zwijgt hierover. Wie 8 GB heeft, kan Blender laten vastlopen (GOK). | Zet "can take a few minutes, 16 GB memory advised" in de tekst of toon voortgang in het paneel. | klein |
| 2 | De waarschuwing zegt "turn the 3D cursor", maar Figure from rig zet de cursor zelf. Die tip helpt de koper daar niet. | Geef bij Figure from rig een eigen zin, bijvoorbeeld "Check the figure, or Undo". | klein |
| 3 | Namen als "Body torso" en "Body left upper arm" in plaats van "Body_A_A_A" zijn merkbaar fijner, ook in de bestandsnamen. | Laat de avatar-pagina de lijst met namen zien. | klein |
| 4 | De 1.2.14-tekst bevat vijf regels, waarvan de avatar-regel het sterkste nieuws is. Hij staat al bovenaan en zegt eerlijk "one sample avatar". | Zet een beeld van de avatar in delen naast de tekst. | midden |

## Deel C: is het goed genoeg?
Er is geen hoofdbeeld, omslag of thumbnail in deze wijziging, dus de blinde test is niet van toepassing. De winkeltekst is wel klantzicht. Ik zie hem alleen als tekst, dus ik geef geen cijfers (ik kan niet vergelijken met een concurrent).

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet gegeven | Alleen tekst gezien. Daan beoordeelt de pagina na het plakken. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet gegeven | Idem. |
| Zou Thijs er trots op zijn? | niet gegeven | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Het bewijs ontbreekt. Er is geen groene e2e-run van deze commit in 4.2.23, 5.2.3 en 5.3.0, en er is geen nieuw ja van Daan op #879. De plakkaart eist zelf beide vóór het plakken (zie ook A1 tot A3). Keur opnieuw met de runnummers erbij.

**Kan**
1. Leg uit waarom de kogeleis op 4.2 lager is (A3), of laat 4.2 uit "Tested on" voor de avatarregels.
2. Toon in de proeflog dat de "away from the joint"-waarschuwing op de avatar een vals alarm is, of verhelp het verlies (A6).
3. Maak de aantallen gelijk: 7 of 8 delen, en op welke importvariant "Body head" steunt (A5).
4. Zet `toetsen_tenen.py` in de CI, of noteer dat hij handmatig draait (A7).
5. Splits `rig.py` en `een_lid.py` (B2). Controleer dat de nieuwe modules in `architectuur.md` staan (B3).
6. Verander in de CHANGELOG "Next" naar "0.1.3" pas als Daan de gratis versie heeft goedgekeurd (B4).
7. Neem geheugen en looptijd op in de avatar-tekst, en geef de waarschuwing bij Figure from rig een eigen zin (Deel C 1 en 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 70718 tokens in, 16301 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
