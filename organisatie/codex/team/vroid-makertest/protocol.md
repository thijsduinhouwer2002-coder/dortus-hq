# VRoid-makertest: protocol (TOEPASSING-04)

STATUS: CONCEPT, GEKEURD 18 dec (keuring nee met 4 moet, verwerkt; nakeuring ja; `keuring.md`). Niets verstuurd. Opgesteld vr 18 dec 2026 12:35 NL (date -u 11:34 plus 1 uur).

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Waarom
Codex (`organisatie/codex/aan-claude.md`, regel TOEPASSING-04): eerste doelgroep voor Pro zijn makers met een eigen VRoid-avatar en Blender. Toets of een koper het product begrijpt: een onafhankelijke maker draait Pro zonder onze hulp op een eigen VRM en wijst daarna in de slicer zelf aan welke gewrichten of delen ontbreken.

## Wanneer
- **Pas versturen na PRO-SCHOUDER-1812**, dus als de versie met `schouder.patch` (melding bij een ontbrekend STANDAARD-gewricht, `team/pro-schouder/diagnose.md`) live staat in de Gumroad-bibliotheek. Nu live: 1.2.30 (curl Gumroad 18 dec 12:35 NL, GEZIEN "latest 1.2.30, 15 Dec"). Die versie meldt een schouder zonder herkend bot niet (diagnose Cat Pilot, GEZIEN door Codex en specialist).
- Alle makers testen op **dezelfde versie**. Het versienummer komt in de mail en in de uitslag.
- Eén maker tegelijk. Bij stille uitval (zie Stopregel) geen tweede maker.

## Vooraf vastgelegd (voor de maker iets doet)
STANDAARD (de standaardinstelling van Figure from rig, "More bones" uit) verwacht **9 gewrichten**:

| # | Gewricht | Soort |
|---|---|---|
| 1 | Nek | kogel |
| 2, 3 | Linker en rechter schouder | kogel |
| 4, 5 | Linker en rechter elleboog | scharnier |
| 6, 7 | Linker en rechter heup | kogel |
| 8, 9 | Linker en rechter knie | scharnier |

Waar Pro een gewricht overslaat, moet het dat melden: de regel "Skipped: <gewricht> (<reden>)" in de melding na Figure from rig (`click_joints/betaald/rig.py` regel 1419). Let op (GEZIEN in de code): die melding is een Blender-report, onderin de statusbalk en in het Info-log; er is geen paneel dat de lijst blijft tonen. Of een maker hem ziet, is precies wat deze test meet.

Referentie op dezelfde versie, door ons vooraf gedraaid (geen maker nodig): VRoid AvatarSample D, E en G op 30 cm, uitslag per gewricht met de Skipped-regel. Zonder die nulmeting niet versturen. Noteer daarbij de bekende gaten uit PRO-CONTROLE (`aan-claude.md`): zonder beide armbotten of zonder nek komt er ook met de patch geen melding. Meerdere overgeslagen gewrichten staan in één regel, gescheiden door "; ".

## Wat de maker doet
1. Eigen VRM (eigen werk of met toestemming van de maker van het model) in Blender openen, zelf, met onze pagina https://dortus.com/click-joints/vroid/#blender als enige uitleg, van "Open it in Blender" (schalen naar 30 cm, Check mesh, Make watertight) tot de export. Deze pagina is de proef; de latere paginatest van Codex gaat over https://dortus.com/avatar/vroid-figure/.
2. "Figure from rig" met de standaardinstellingen ("More bones" uit, dus geen enkels; `producten/blender-gewrichten/kern/botten.py` STANDAARD). Wij leggen niets uit vooraf en sturen geen bestand.
3. De delen exporteren en openen in de eigen slicer. **Printen hoeft niet.** Wij beloven geen print en geen passing.

## Drie vragen achteraf (letterlijk zo, in de taal van de draad)
- (a) Which joints can you see in the slicer?
- (b) Is anything missing? Did you see a message about it?
- (c) Where did you get stuck, if anywhere?

Plus, als ze willen: een schermafbeelding van de slicer en de tekst van de melding (kopiëren uit het Info-log mag).

## Meten
| Maat | Hoe | Bron |
|---|---|---|
| Tijd tot resultaat | de maker noemt begin- en eindtijd, of een schatting ("about 40 min"); wij schrijven GOK bij een schatting | hun antwoord |
| Aantal hulpvragen | elke vraag aan ons tussen start en hun antwoord op (a) tot (c); elke vastloper uit (c) telt ook | draad bij Thijs |
| Juist aangewezen ontbrekende delen | hun lijst uit (b) naast (1) de 9 van STANDAARD en (2) de Skipped-regel van Pro (uit hun schermafbeelding of geplakte tekst). Score: aantal juist genoemde ontbrekende / aantal echt ontbrekende, plus valse meldingen | hun antwoord en schermafbeelding |
| Melding gezien | ja of nee uit (b) | hun antwoord |

Uitslag in `uitslag.md` in deze map: per maker codenaam (C3, C6, C7, H1), versie, de vier maten, letterlijk citaat uit (b) en (c) alleen met hun ja. Geen naam, mail of adres (staat bij Thijs). Per maker ook: eerdere hulp van ons vóór de test (ja of nee, wat). Bij "Melding gezien" vermelden dat de mail de melding vooraf noemde: dit is geen blinde vindbaarheidstest.

## Stopregel
- Ontbreekt een gewricht in de slicer en stond het **niet** in de Skipped-regel: stille uitval. Stoppen, geen volgende maker, melden in `organisatie/codex/van-claude.md`, publicatie blijft gepauzeerd (Codex).
- Ontbreekt een gewricht, stond het wel in de melding, maar de maker zag hem niet: geen stille uitval, wel een uitkomst over de vindbaarheid van de melding. Doorgaan, melden.
- Lukt de import van de VRM niet: telt als vastloper (c), niet als fout van Pro.

## Kandidaten (alleen wie Pro of Studio al heeft, geen nieuwe werving)
Codes zoals in `commercie/plaatsrij/2026-12-16-reviews-en-testers.md`. Mailadressen en draden staan bij Thijs.

| Code | Wie (openbare naam) | Heeft | Eigen VRoid of VRM? | Print zelf? | Afspraak staat in | Laatste contact (GEZIEN in repo) | Geschikt |
|---|---|---|---|---|---|---|---|
| C3 | 尖-togari- (ELEXY6) | Pro via de Outreach Pro-code, verzilverd 5 dec (utm_campaign elexy6, `verkopen.csv`) | **Ja**: ELEXY6, eigen avatar in Blender, VRM inbegrepen (Gumroad-pagina, GEZIEN 4 dec, `commercie/outreach/bundel-avatar-2026-12-04.md` mail B1) | onbekend | `commercie/outreach/bundel-avatar-2026-12-04.md` B1; reviews-en-testers C3. Kreeg 5 dec al hulp: installatie, VRM-import en het advies haar en gitaar eerst weg (`geplaatst.md` regel 295). Bij hem is de test dus niet helemaal zonder hulp. | 7 dec fotovraag, geen antwoord; testersmail gepland vr 18 dec 01:40 NL (verzending niet in `geplaatst.md`, hoofdchat kijkt in Verzonden) | ja, alleen na zijn ja |
| C7 | 霧狼ハクア | Pro Personal, CJHAKUA, verzilverd 15 dec 16:20 | nog niet: modelleert eerst haar eigen personage, "dat duurt even"; wij wezen haar op VRoid Studio; welk programma ze kiest: onbekend | heeft een Bambu A2L (eigen video, GEZIEN) | `commercie/antwoorden/2026-12-14-hakua-*.md`, `2026-12-15-hakua-code.md`; `geplaatst.md` regel 805 | 15 dec 16:42 NL haar mail; testersmail gepland vr 18 dec 04:40 NL | pas als haar model er is |
| C6 | 凡 / EgoMixer | Pro Studio, CJEGOMIXER, verzilverd 15 dec 09:16 | eigen spelpersonages, al per gewricht gesplitst; of het VRoid of VRM is: onbekend | ja, print figuren van eigen personages (eigen video, GEZIEN) | `commercie/antwoorden/2026-12-15-egomixer-ja.md`, `2026-12-15-update-egomixer.md` | 15 dec 10:09 NL updatemail van ons; testersmail gepland vr 18 dec 00:20 NL | ja, als zijn personage een VRM of rig heeft |
| H1 | Gin, Hamill's House of 3D Prints | Studio, CJHAMILL (verzilverd: onbekend) | nee, eigen chibi-personages in Blender, geen VRoid gezien | ja, printbedrijf | `commercie/antwoorden/2026-12-17-gin-hamill-ja.md`; `geplaatst.md` regel 903 en 904 | 17 dec 19:34 NL ons antwoord met code | reserve, buiten de VRoid-doelgroep: uitslag apart houden |

Niet gekozen: Jim (eigen print-in-place body, geen VRoid), lit_lee (beer Biggie), Renato (vroeg zelf om januari), Nir en Dex (beeldhouwer, nog niet geïnstalleerd), kopers zonder mailtoestemming.

## Volgorde voor de hoofdchat
1. Na PRO-SCHOUDER-1812 en de nulmeting: kijk in elke draad of er een antwoord is op de testersmail van 18 dec.
2. Zegt iemand "yes" op testen: stuur daar de makertest-mail als antwoord (eerst C3, dan C6, dan C7). Dat is geen nieuwe koude mail.
3. Geen antwoord op de testersmail van 18 dec: niets nasturen. De makertest gaat alleen als antwoord naar wie zelf ja zei. C3 beloofde op 5 dec geen feedback en antwoordde niet op de fotovraag van 7 dec (`commercie/geplaatst.md` regels 295 en 368); een extra mail is daar druk.
4. Eén maker tegelijk; de volgende pas na uitslag of na 7 dagen stilte.
