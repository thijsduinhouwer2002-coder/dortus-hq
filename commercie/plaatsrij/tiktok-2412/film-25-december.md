# YouTube-film van 25 december, 15:00: klopt hij nog?
24 dec 2026. Niets gewijzigd of gestopt. Thijs beslist.

**Advies: zet hem op concept en plaats hem op 6 januari, met andere muziek en twee nieuwe teksten.** De gratis uitleg (0:00 tot 4:44) kan blijven. Het verkoopstuk daarna geeft een te mooi beeld.
Film: `Fix "Bone Heat Weighting: Failed to Find Solution" in Blender 5 (Free Fixes)`

Niet bekeken: de film zelf, die opent vanaf hier niet. Ik las de tekst bij de film, het montagebestand met alle teksten in beeld, het keurverslag en de [meting van vannacht](/mnt/project-files/click-bind-meting/uitslag.md).

## Wat er niet meer klopt
**Bijgewerkt op 24 dec met de herstelde telling over 98 figuren.** Eerdere cijfers in dit bestand waren te streng voor Click Bind en zijn weg.

| Waar | Wat er staat | Wat de meting zegt |
|---|---|---|
| Tekst bij de film | "We did not measure fix 3" | Achterhaald. Fix 3 is nu gemeten: Click Bind zat 31 keer dichter bij het origineel, 34 keer gelijk, fix 3 33 keer |
| 5:39 in beeld en in de tekst | "20 characters: 11 better, 5 about even, 4 worse" | Oude, kleine proef zonder fix 3 en zonder Surface Heat, met de strengere telling. Gebruik de 98 figuren |
| 4:44 tot 5:21, VRoid-avatar | 13 foute punten tegen 19 na fix 1 | Waar voor deze avatar, maar geen goed voorbeeld. Van de 13 VRoid- en animefiguren waren er 4 een bruikbaar begin. Bij 2 bleef ruim 90% van de punten zonder gewicht |
| Nergens | niets over Surface Heat | Dat gratis hulpje zat 49 keer dichter bij het origineel, Click Bind 44 keer, 5 gelijk. Click Bind gaf vaker een bruikbaar begin: 45 tegen 30 |

Het pijnlijkste: de film leert in fix 3 een gratis manier die ongeveer even goed werkt als wat we aan het eind verkopen (bruikbaar begin 40 tegen 45). De koper betaalt voor gemak.

## Wat wel klopt
- Titel en miniatuur: die gaan over de gratis oplossingen.
- De ridder: 73 foute punten na fix 1, 0 met Click Bind. Vannacht opnieuw gemeten, zelfde uitslag. Let op: dit figuur gebruikten we al bij het bouwen. Zeg niet dat Click Bind beter is voor losse delen.
- "One button for the idea behind fix 3": dat is wat je koopt, gemak. Niet een beter resultaat.
- "Try the free fixes first."

## Betere teksten
**In beeld** (alleen montage, geen nieuwe opname; bestand `ontwerp/winkelset/lang_bind_knippen.json`, blokken geteld vanaf 0)
- 5:39, blok 31, tweede tekst: `On 98 characters, Click Bind did better than / fix 3 on 31, about even on 34, worse on 33.`
- 6:00, blok 34, tweede tekst: laat staan zoals het is (`Want it with one button? / dortus.com/click-bind`). Mijn eerdere voorstel over harde delen is vervallen.

**Onder de film:** vervang het hele stuk vanaf "How we compared" tot en met "Knight from KayKit ... (CC0)." door:

> How we compared: we removed each character's own weights, bound it again and put it in one pose. A point counts as out of place when it ends up more than 2% of the character's height from where the original weights put it. On the avatar, fix 1 gave 19 per 100 points that should move and Click Bind 0.2.4 gave 13. On the knight it was 73 and 0.
>
> Those are two good examples, not the usual result. We also ran 98 characters in one pose each and looked at which bind came closer to the original weights. Against Automatic Weights, Click Bind came closer on 81, about even on 9 and further off on 8. Against the voxel copy from fix 3, done by a script: 31, 34 and 33. Against Surface Heat Diffuse Skinning, a free add-on we built from its public source code: 44, 5 and 49. A usable start: Click Bind on 45, the voxel copy on 40, Surface Heat on 30, Automatic Weights on 8. On five characters Click Bind left 90% or more of the points without a weight. We used characters like the knight while building the add-on. So try the free fixes first. Click Bind saves you the steps by hand.
>
> Knight from KayKit Adventurers by Kay Lousberg (CC0).

## Keuze voor Thijs
1. **Op concept, plaatsen op 6 januari (mijn advies).** Voor: de muziek moet er toch onder vandaan, dus alles in een keer goed. Tegen: twaalf dagen later online.
2. **25 december laten staan, wel de tekst onder de film vervangen.** Voor: op tijd. Tegen: 5:39 blijft in beeld en de muziek uit code blijft eronder. Dat kan alleen als het AI-vakje bij YouTube op Ja gaat, nu staat het op Nee. Zet dan onder de nieuwe tekst: `The score at 5:39 is from an earlier test that left out fix 3.`
3. **Niets doen.** Raad ik af: we weten nu dat een zin in de tekst niet meer klopt.

Wordt Click Bind eerst gerepareerd, meet dan opnieuw en pas de getallen aan.
