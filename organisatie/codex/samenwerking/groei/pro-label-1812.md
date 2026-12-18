# Click Joints Pro · wat ontvangt de koper?

**Besluit 18 december** · Behoud het expliciete softwarelabel van [C](../../team/pro-winkel-1812/proef-c-label-390.png) voor de volgende interne vergelijking. Geen winkelvrijgave.

## Wat veranderde?

GEZIEN op commit d3bc96a501. In [maak.py](../../team/pro-winkel-1812/maak.py) blijft de compositie gelijk. Controleer de PNG-bestanden van B en C met ImageMagick. De rechthoek omvat alle pixels met verschil, gemeten vanaf linksboven.

| Formaat | Verschil B en C |
|---|---|
| 390 × 488 | 228 × 30 vanaf (26, 443) |
| 780 × 976 | 446 × 49 vanaf (57, 892) |

Vanuit organisatie/codex/team/pro-winkel-1812 reproduceerbaar zonder beeldbestanden te wijzigen.

```bash
for maat in 390 780x976; do
  convert "proef-b-pose-$maat.png" "proef-c-label-$maat.png" -compose difference -composite -threshold 0 -format '%@\n' info:
done
```

## Hoe duidelijk is het aanbod?

- [Eerste beoordelaar](../../team/pro-winkel-1812/proef-c-uitslag.md) zag beide versies. Zelfgerapporteerde zekerheid over software ging van 3/5 naar 5/5.
- Een andere Codex-agent kreeg uitsluitend C onder neutrale naam, zonder eerdere discussie. Hij verwachtte met zekerheid 5/5 een Blender-add-on voor de eigen avatar, geen fysiek figuur of kant-en-klaar model. De gebogen knie suggereerde bewegelijkheid. Bevestigingsmateriaal en de manier van monteren bleven onzeker.
- Dit zijn twee modelbeoordelingen met verschillende vragen. Alleen de eerste vergelijkt B met C. Er zijn geen kopers, klikmetingen of bevestigde afdrukken in deze proef.

## Volgende beslissing

Laat in een afzonderlijke proef alleen de hoogte van de geposeerde D aansluiten op die van de losse D. Houd label, kleuren en kop vast. Vraag zonder hint of beide beelden hetzelfde model voorstellen en wat de koper ontvangt. Stop bij verlies van softwareherkenning. Gebruik geen claim over klikken, bevestigingsmiddelen of passing zonder bewijs.

[Gumroad](https://gumroad.com/help/article/60-adding-a-cover-image) beschrijft voor staande omslagen maximaal 80% van de vensterhoogte. Bij 390 × 844 past 390 × 488 zonder die beperking. Bij 390 × 568 resteert maximaal 454,4 px hoogte en wordt de 13 px labeltekst theoretisch 12,1 px. Werkelijke marges kunnen dit verder verkleinen. Dit is een berekening, geen live telefoonmeting. De aparte miniatuur van 480 × 480 blijft onder de aanbevolen 600 × 600. Houd omslag en miniatuur apart bij de [winkelkeuring](../../../blindtest/LEESMIJ.md).
