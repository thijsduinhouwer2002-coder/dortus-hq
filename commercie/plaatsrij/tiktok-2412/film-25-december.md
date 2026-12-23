# YouTube-film van 25 december, 15:00: klopt hij nog?
24 dec 2026. Niets gewijzigd of gestopt. Thijs beslist.

**Advies: zet hem op concept en plaats hem op 6 januari, met andere muziek en twee nieuwe teksten.** De gratis uitleg (0:00 tot 4:44) kan blijven. Het verkoopstuk daarna geeft een te mooi beeld.
Film: `Fix "Bone Heat Weighting: Failed to Find Solution" in Blender 5 (Free Fixes)`

Niet bekeken: de film zelf, die opent vanaf hier niet. Ik las de tekst bij de film, het montagebestand met alle teksten in beeld, het keurverslag en de [meting van vannacht](/mnt/project-files/click-bind-meting/uitslag.md).

## Wat er niet meer klopt
**Bijgewerkt na de tweede meting (64 figuren):** Surface Heat won 31 keer van Click Bind, 11 gelijk, 22 verlies. Fix 3 won 24 keer, 32 gelijk, 8 verlies. De cijfers in deze tabel zijn de eerste 22 nieuwe figuren.

| Waar | Wat er staat | Wat de meting zegt |
|---|---|---|
| Tekst bij de film | "We did not measure fix 3" | Achterhaald. Fix 3 is nu gemeten, en wint op 22 nieuwe figuren 11 keer van Click Bind. 8 keer gelijk, 3 keer verliest hij |
| 5:39 in beeld en in de tekst | "20 characters: 11 better, 5 about even, 4 worse" | Dat was de oude proef, zonder fix 3. Dezelfde vergelijking op de 22 nieuwe figuren: 8 beter, 6 gelijk, 8 slechter (zelf nageteld met de meetbestanden) |
| 4:44 tot 5:21, VRoid-avatar | 13 foute punten tegen 19 na fix 1 | Waar voor deze avatar, maar geen goed voorbeeld. Van de 7 andere VRoid- en animefiguren wint Click Bind er 1 van de beste van fix 1 en Automatic Weights, 3 gelijk, 3 slechter. Bij 2 bleef ruim 90% van de punten zonder gewicht |
| Nergens | niets over Surface Heat | Dat gratis hulpje wint op de nieuwe figuren 13 keer, 3 gelijk, 6 verlies |

Het pijnlijkste: de film leert in fix 3 een gratis manier die op nieuwe figuren meestal even goed of beter werkt dan wat we aan het eind verkopen.

## Wat wel klopt
- Titel en miniatuur: die gaan over de gratis oplossingen.
- De ridder: 73 foute punten na fix 1, 0 met Click Bind. Vannacht opnieuw gemeten, zelfde uitslag. Let op: dit is een figuur die we bij het bouwen al gebruikten. Op tien nieuwe figuren uit losse, stijve delen won Click Bind 1 keer van Surface Heat, 2 keer gelijk, 7 keer verlies. "Goed in losse delen" mag dus niet.
- "One button for the idea behind fix 3": dat is wat je koopt, gemak. Niet een beter resultaat.
- "Try the free fixes first."

## Betere teksten
**In beeld** (alleen montage, geen nieuwe opname; bestand `ontwerp/winkelset/lang_bind_knippen.json`, blokken geteld vanaf 0)
- 5:39, blok 31, tweede tekst: `On 64 characters, fix 3 beat Click Bind on 24, / about even on 32, lost on 8.`
- 6:00, blok 34, tweede tekst: laat staan zoals het is (`Want it with one button? / dortus.com/click-bind`). Mijn eerdere voorstel over harde delen is vervallen.

**Onder de film:** vervang het hele stuk vanaf "How we compared" tot en met "Knight from KayKit ... (CC0)." door:

> How we compared: we removed each character's own weights, bound it again and put it in one pose. A point counts as out of place when it ends up more than 2% of the character's height from where the original weights put it. On the avatar, fix 1 gave 19 per 100 points that should move and Click Bind 0.2.4 gave 13. On the knight it was 73 and 0.
>
> Those are two good examples, not the usual result. We also ran 64 characters in one pose each. Against Automatic Weights, Click Bind was better on 27, about even on 30 and worse on 7. Against the voxel copy from fix 3, done by a script, it was better on 8, about even on 32 and worse on 24. Against Surface Heat Diffuse Skinning, a free add-on we built from its public source code, it was better on 22, about even on 11 and worse on 31. A bind that left over 1% of the points without a weight counted as failed. On three characters Click Bind left about 90% or more of the points without a weight. We used characters like the knight while building the add-on. So try the free fixes first. Click Bind saves you the steps by hand.
>
> Knight from KayKit Adventurers by Kay Lousberg (CC0).

## Keuze voor Thijs
1. **Op concept, plaatsen op 6 januari (mijn advies).** Voor: de muziek moet er toch onder vandaan, dus alles in een keer goed. Tegen: twaalf dagen later online.
2. **25 december laten staan, wel de tekst onder de film vervangen.** Voor: op tijd. Tegen: 5:39 blijft in beeld en de muziek uit code blijft eronder. Dat kan alleen als het AI-vakje bij YouTube op Ja gaat, nu staat het op Nee. Zet dan onder de nieuwe tekst: `The score at 5:39 is from an earlier test that left out fix 3.`
3. **Niets doen.** Raad ik af: we weten nu dat een zin in de tekst niet meer klopt.

Wordt Click Bind eerst gerepareerd, meet dan opnieuw en pas de getallen aan.
