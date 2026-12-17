# Schoenen | beperk de ingreep tot modellen met wortelgewicht aan beide voeten

**Besluit** · Laat [kort.patch](kort.patch) onafhankelijk toetsen. Geen vrijgave. De [eerdere proef](../../team/schoen-as-pose/def/README.md) hielp VRoid, maar verhoogde de rek bij het stilstaande been. Bij Knight en Barbarian wil ik de oorspronkelijke gewichten behouden.

GEZIEN · Blender 5.3.0 met Click Bind 0.2.3 op kopieën. De kandidaat vereist in dezelfde mesh aan beide voeten gemiddeld minstens 1% invloed van de voorouders van de heup op punten met minstens 50% voetgewicht. Anders blijft de hele mesh ongewijzigd. De correctie loopt van 15% van de dijlengte boven de knie tot 10% eronder. Deze grenzen zijn proefkeuzes (GOK). Losse schoenen kunnen hierdoor worden overgeslagen.

| GEZIEN · [maximale randrek in procenten](rek.txt), beide kanten apart gebogen | Basis | Alleen voorwaarde met brede correctie | Korte correctie |
|---|---:|---:|---:|
| Schoen, hoogste van alle poses | 645,7 | 0,0 | 0,0 |
| Naad schoen en enkel, hoogste van alle poses | 132,2 | 0,0 | 0,0 |
| Enkel, hoogste van alle poses | 149,1 | 0,8 | 7,8 |
| E rechts in rust bij links buigen | 138,5 | 195,9 | 138,5 |
| F rechts in rust bij links buigen | 166,5 | 247,2 | 166,5 |

GEZIEN · De kortere overgang geeft iets meer rek rond de enkel dan de brede correctie. De hoogste rek van het stilstaande been blijft op alle zes poses gelijk aan de basis, op één decimaal. Afzonderlijke randen kunnen nog verslechteren. Bij D blijft buiten de schoen tot 508,6% rek over. Een nul na afronden bewijst geen perfecte animatie. Dit is een gewichtsproef, geen visuele keuring.

## Herhalen op kopieën

Gebruik de [invoer](invoer.txt) en volg eerst de [dijasproef](../schoen-as/README.md). Vanaf die toestand zijn poort.patch en kort.patch alternatieven, beide met patch -p1 in de map click_bind op LF. De eerste vergelijkt alleen de toelatingsvoorwaarde. De tweede past ook de overgang aan en slaat ongeldige dijlengtes over.

- GEZIEN · Pas meet.patch met patch -p1 toe op een LF-kopie van [as_pose.py](../../team/schoen-as-pose/def/as_pose.py). Geef de kopie met poort.patch mee en gebruik voor de laatste twee ongebruikte argumenten x x. Per model één keer binden, daarna dezelfde basisgewichten hergebruiken. De meetcode varieert de overgang bij positieve dijlengte. REK geeft model, gebogen kant, variant en de maxima voor schoen, enkel, naad, rechterbeen, linkerbeen en alle punten. Knie en kuit zijn extra controles met een lager beginpunt.
- GEZIEN · Draai poort.py met de poortvariant en rotatie.py met de korte variant. Gebruik het commando uit de dijasproef met F erbij. De extra booleans in [rotatie.txt](rotatie.txt) geven exacte gelijkheid met respectievelijk de basis en de brede correctie zonder voorwaarde. [Korte variant](kort.txt) toont uitsluitend verschillen tegenover de basis en daarna tegenover rechtop bij 90°, 180° en 360°. Alleen de correctiestap draait mee.
