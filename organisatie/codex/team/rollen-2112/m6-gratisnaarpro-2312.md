# M6: van gratis naar Pro, de weg op dortus.com (wo 23 dec 2026)

**Uitslag:** het lek zit vóór dortus.com, en wie wel komt vindt geen hulp voor de gratis versie. Patch met drie wijzigingen klaar: `m6-gratisnaarpro-2312.patch`. Concept: eerst apart keuren en in een browser bekijken.

## De weg, stap voor stap
1. **Platformpagina:** 1.305 downloads, 0 beoordelingen, versie 0.1.14 (GEZIEN, curl 23 dec). De teller telt downloads, geen personen: elke versie heeft een eigen teller (0.1.14: 249). Er is maar één klikbare link naar ons, het veld Website, zonder utm.
2. **In Blender komt niemand rechtstreeks bij ons.** "Visit Website" neemt eerst het adres uit de lijst van het platform. Dat is de platformpagina zelf (GEZIEN: `website` in de [API](https://extensions.blender.org/api/v1/extensions/) en [Blender 5.2, bl_extension_ui.py](https://raw.githubusercontent.com/blender/blender/v5.2.0/scripts/addons_core/bl_pkg/bl_extension_ui.py) r43 en r1992). Het paneel zelf opent alleen de beoordelingen en GitHub (`meld.py`).
3. **Bron `blender` meet dit publiek niet.** Alleen 0.1.4 en 0.1.5 hadden die utm (GEZIEN, alle zips). Het platform stuurt ook geen verwijzer mee (`Referrer-Policy: same-origin`, GEZIEN). Bezoekers van nu tellen dus als direct. De 10 bezoeken zijn 1 per dag op 10 dagen; van wie weten we niet. Het echte aantal is onbekend.
4. **Landing:** het blok "Coming from the free version" opent alleen bij `utm_source=blender`, dus bijna nooit. Iedereen ziet de Pro-pagina. Quick Start leert Figure from rig, een knop die de gratis versie niet heeft.
5. **In de add-on** loopt men vast bij de tweede knie (GEZIEN in de proef `free-hulp-proef-2212.md`; hoe vaak is onbekend).

## Regels ([voorwaarden](https://extensions.blender.org/terms-of-service/), 10 aug 2026, GEZIEN)
- 6.1: "Advertisements (links to commercial and funding websites, donation buttons, images or text labels prompting users to purchase anything) are not allowed inside the Blender UI. Linking to external funding platforms is allowed on the platform (in the extension's description)."
- 6.2: "The description and images on the platform should only showcase features that are available in the version that is available on the platform. Showcasing features from commercial versions will be considered an advertisement and is not allowed."
- 6.3: "Extension must not use Blender's UI elements to promote its updates, commercial versions, or other extensions."
- Het verbod voor de pagina staat dus in 6.2, niet in 6.1 of 6.3. 4.4 noemt knoppen als "Online Manual, Report a Bug" die de browser openen. Mag wel: handleiding, voorbeeldfiguur, probleem melden. Een vraag om een beoordeling wordt niet genoemd; onze knop zit in goedgekeurde versies.

## De drie wijzigingen (alleen dortus.com)
1. **Nieuwe hulppagina `/click-joints/free/`.** Kop: "Your first figure with knees that move". Negen stappen uit de gekeurde 0.1.15-hulp, een tekening met de klikplekken, "Stuck?" en een vraag om een beoordeling. Daarna pas Pro: "Does your character have a rig? Skip the rounds." en "Click Joints Pro reads it and adds the joints in one click, with end stops on the knee and elbow hinges. Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." Knop: "Get Click Joints Pro, $19". Volledige tekst in de patch.
2. **Ingang voor iedereen, onder de koopknop op `/click-joints/`:** "Already have the free version? Make two moving knees in 9 steps." Ook als knop in het blok voor `utm_source=blender`: "First steps with the free version".
3. **Quick Start eerlijk:** "No Blender experience needed. These steps are for Pro and a character with a rig. On the free version? Start with the sample character." Stap 4 heet "Figure from rig (Pro):". In de docs bij stap 3: "Practise first: two knees on the sample character, in 9 steps."

## Getest
Op een schone kopie van 996fe7e (`/click-joints/` live was gelijk): `apply --check`, toepassen en `-R --check` goed. HTML-tags sluiten in de drie pagina's, sitemap en tekening zijn geldig, links geven 200 (de nieuwe pagina nog 404). De negen stappen zijn gelijk aan `free-0115.patch`, op de cijfers van de tekening na. Tekening los nagetekend en bekeken. **Niet gedaan:** de pagina's in een browser bekijken (regel: geen Chrome).

## Verwachting en meting
- Basis: 108 weergaven voor heel Click Joints in 14 dagen, ongeveer 8 per dag (GEZIEN, `meter-nulmeting.md`). Hulppagina: 5 tot 15 bezoeken per 14 dagen, 0 tot 2 koopkliks, waarschijnlijk 0 verkopen (GOK). Dit lost het kleine verkeer niet op.
- Meten: bezoek aan `/click-joints/free/`, klik `naar-gratis-hulp` per plek, `koop-gumroad-pro` plek `gratis-hulp`, verkoop met `utm_source=dortus-gratis-hulp`.
- **Grootste hefboom, buiten deze opdracht:** het veld Website op het platform naar `/click-joints/free/` zetten. Het pad is dan zelf de meting, zonder utm. Kan het veld niet los, dan bij de volgende versie. Risico: onderaan die pagina staat Pro, net als nu op de pagina waar het veld heen wijst.
