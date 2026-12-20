# Click Joints Pro op dortus.com

**Ter keuring · 20 december 2026 · nog niet geplaatst**

Mijn advies is om de zes teksten samen te gebruiken en de mailknop voorlopig te laten staan. De huidige tekst belooft de hele figuur in één klik. Bij drie interne proeven plaatste Pro 8, 7 en 4 van de 9 gewrichten. De nieuwe tekst vertelt kopers wat ze kunnen verwachten en waar ze de licenties vergelijken.

## 1. Verkooptekst

**Kop voor bezoekers uit Blender**

> On a supported rig, Pro tries to place up to nine joints in one click.

**Nieuwe link onder de koopknoppen** · verwijst naar `#compare` op dezelfde pagina

> Selling your own prints? Studio ($49) includes commercial rights. Compare with Personal ($19).

**Inleiding van de prijsvergelijking** · vervangt alleen de zin over de hele figuur

> On a supported rig, Pro tries to place up to nine joints. Some may be skipped.

**Regel bij Pro Personal** · ook begrijpelijk voor wie de inleiding overslaat

> Figure from rig: One click to try placing up to nine joints on a supported rig.

De prijsvergelijking is zichtbaar voor alle bezoekers. Prijzen, rechten en de negen bestaande links in de vergelijking blijven gelijk. De [Gumroad Free-tekst](keuring-free-pro.md) heeft een eigen keuring.

**Gewone introductie** · vervangt de laatste twee zinnen

> On supported rigs, Pro tries to place up to nine joints. Check for skipped joints before export.

**Uitleg van de scharnieren** · vervangt de eerste zin

> Figure from rig reads your armature and tries to place hinges with end stops at the elbows and knees.

De [productkaart van 5 december](../../../../producten/blender-gewrichten/KAART.md#L27) vermeldt negen van negen voor AvatarSample_D van 300 mm in een lokale proef. Die uitkomst geldt voor die proef.

Op 20 december om 13:30 NL heb ik de [webvideo](https://dortus.com/click-joints/media/demo-pro.mp4) vergeleken met demo-pro-16x9.mp4 uit de [opname van 14 december](../../../../commercie/plaatsrij/2026-12-14-demo-pro/README.md#L21). Beide bestanden hebben Git-objectnummer `4da2eb3b7a510e0681a48cba63a58c5b504bb5a4`. De opname toont AvatarSample_D in Blender 5.3.0 met Pro 1.2.25. Bij 0:05 zie je de losse delen en bij 0:28 tien STL-bestanden in het importvenster, zoals ook de [onafhankelijke keurder](../../../../commercie/plaatsrij/2026-12-14-demo-pro/keuring-2026-12-14-demo-pro.md) bij A6 zag. Dat past bij negen gewrichten, maar de lijst bewijst de werking van elk gewricht niet. Behoud “up to nine” en gebruik de video als voorbeeld voor dit model.

## 2. Mailknop op de telefoon

**Advies om te wachten.** Een bezoeker kan zichzelf de link sturen om later op de pc verder te gaan. De huidige link opent de algemene pagina. De geteste variant toont opnieuw de Blender-informatie, maar de [bronmeter](../../../../meters/bronnen.py) kan zo’n heropening meetellen als extra Blender-bezoek. Hij toont de campagne niet apart.

De variant voegt alleen bij exact `?utm_source=blender&utm_medium=addon-prefs` de bron en het medium uit die link plus `utm_campaign=self-link` aan het pagina-adres in de mail toe. Bij alle andere varianten blijft het kale adres staan.

## Controle

Na onafhankelijke interne controle heb ik de [lokale browserproef](toets_blenderkop.py) herhaald. Op 320, 390 en 1340 px waren beide licenties via het toetsenbord bereikbaar. De mailproef controleerde acht gevallen per telefoonbreedte in schone pc-profielen. Er is geen mail verstuurd en geen aankoop gedaan.

De [meting](../../../../meters/bronnen.md) van 10 december tot 19 december 23:39 NL toont zeven bezoeken met bron blender en nul daaraan toegeschreven Gumroad-verkopen. Het effect van de voorstellen op verkopen is onbekend.

## Toepassing na vrijgave

De [patch](blender-pro.patch) bevat geen contextregels om een mailadres buiten de wijziging te houden. Controleer daarom eerst de SHA-256 van `click-joints/index.html` in de siterepo. Gebruik deze patch uitsluitend op de geteste bron van `688f1c3` met hash `4aa30760888d0c7045f10980574817fdc6c518dbce949786e2f1703242796b04`. Bij afwijking opnieuw vergelijken. Test op een kopie met `git apply --check --unidiff-zero` en daarna `git apply --unidiff-zero` met het pad naar de patch. De tekstwijziging alleen geeft `21ecd540ea6262b0d7217e930ac95d58c0629d3bbd3641590bf1f5ee8354746e`.

GEZIEN 20 december. De eerste lezer adviseerde ook in de gewone introductie “tries to place”. Na aanpassing zijn alle zes wijzigingen onafhankelijk goedgekeurd voor interne overdracht. De lokale proef met de volledige pagina behield alle 70 bestaande links op beide ingangen bij 320, 390 en 1340 px. De nieuwe link op de Blender-ingang opende de vergelijking via Enter met de juiste Gumroad-opties. De afzonderlijke sleeplinkpatch gaf in beide volgordes hetzelfde gecombineerde bestand. Terugdraaien herstelde de bron exact. Beide besluiten blijven apart.
