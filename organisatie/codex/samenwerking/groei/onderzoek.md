# Dortus | Van een Blender-probleem naar een betaalde bestelling

GEZIEN · 17 december 2026 · intern onderzoek, proefmateriaal en besluit. GEZIEN staat voor gecontroleerde bestanden of pagina’s, DERDEN voor meldingen van anderen en GOK voor een voorstel of verwachting. Geen publicatie, nieuwe commissie, prijswijziging of verkoopclaim.

**Besluit.** Herstel eerst de tegenstrijdige informatie over Click Bind. Benut bij Pro als eerste de bestaande partnerroute zodra de getoonde uitvoer reproduceerbaar is. Laat de prijs staan. Beoordeel een route op betaalde orders na retouren en het bedrag per bezoek met dezelfde herkomst. Bereik alleen geeft geen uitsluitsel.

## 4 · Welke mensen willen nu al kopen?

### Welk kanaal eerst?

**GOK | Begin bij Blender-makers die al via Superhive doorverwijzen.** Laat in een bestaande tutorial zien hoe je een eigen personage in Blender van beweegbare gewrichten voorziet. Gebruik daarvoor de bestaande partnerroute naar Click Joints Pro. Van alle onderzochte bronnen voor Pro is dit de enige waar twee betaalde verkopen expliciet aan een externe verwijzer zijn gekoppeld. De aantallen zijn te klein om te zeggen welk kanaal het best converteert.

**GEZIEN | Wat de bestellingen vertellen.** Tot en met 16 december 2026 waren er negen bekende betaalde bestellingen, waarvan zeven voor Click Joints Pro. Superhive registreerde op 26 november en 10 december een partnerverkoop. Alleen bij de tweede is de partner genoemd. Op Gumroad kwamen drie Pro-bestellingen binnen als direct en twee met een Gumroad-profiel als verwijzer. Geen van de vijf bevat een campagnecode in het veld `utm_source`. Direct kan ook betekenen dat de verwijzer verloren ging. De twee bestellingen met dortus.com als verwijzer betroffen allebei Click Cuts. Welke pagina of video daaraan voorafging is onbekend. BOOTH en itch.io ontbreken in het verkooptotaal. Bestellingen zijn geen telling van unieke klanten.

**GEZIEN | Bereik en koopgedrag.** Op 17 december stond de gratis Blender-extensie op 1.126 downloads, 266 meer dan een week eerder. Van 11 tot en met 16 december registreerde de site 62 bezoeken in de categorie Click Joints, vier bezoeken met broncode `blender` en drie klikken op de Pro-knop naar Gumroad voor de hele site. De tabellen koppelen die klikken niet aan de bezochte pagina of aan een order. Een conversie van drie op 62 of zeven op 1.126 zou dus misleidend zijn. Ook de elf Gumroad-uitgiften van Pro omvatten zes gratis exemplaren.

**GOK | Zo toets je de partnerroute.** Controleer eerst of de bestaande partnerlink nog bij het juiste product uitkomt en of de partner klikcijfers per plaatsing kan delen. Kies één tutorial en houd prijs en winkelpagina gelijk. Noteer gedurende twee weken per plaatsing de klikken en de door Superhive bevestigde betaalde Pro-bestellingen na terugbetalingen. Bereken alleen bestellingen per klik als beide tellingen bij dezelfde plaatsing en meetperiode horen. Zonder klikcijfers blijft het bij aantallen per partner. Geen klikken geeft aanleiding de plaatsing te herzien. Bij klikken zonder orders controleer je eerst de toeschrijving en daarna of de winkelpagina hetzelfde resultaat laat zien als de tutorial. Herhaal een eerste succes bij een tweede maker voordat je uitbreidt.

**DERDEN | Controle voor de eigen site.** Volgens [Gumroad Analytics](https://gumroad.com/help/article/74-the-analytics-dashboard) telt een aankoop binnen zeven dagen mee voor een meetlink. Gebruik voor de bestaande Pro-knop op de eigen Click Joints-pagina een aparte productlink uit Gumroad Analytics. Controleer de klikregistratie en wacht na afloop nog zeven dagen. Houd de Blender Extensions-versie vrij van verkoopknoppen en laat Click Cuts volgens de huidige koers ongemoeid.

**GEZIEN · hertelling.** De [Gumroad-regels](../../../meten/verkopen.csv) geven voor Pro USD 105,75 bruto, de [Superhive-regels](../../../meten/verkopen-superhive.csv) USD 18,83 opbrengst. Verschillende grootheden. Het Superhive-bestand mist retourstatus. Geen optelling. [Winkelmeter](../../../../meters/stand.md) en [scorebord](../../../scorebord.md) zijn momentopnames met andere definities. De rij Split op het scorebord is geen extra betaalde order zonder bevestiging in het verkoopregister. Herhaal vanuit de hoofdmap met onderstaande opdracht. De telling veronderstelt één regel per bestelling en stopt bij identieke regels. Controle op unieke ordernummers en gedeeltelijke retouren vraagt de besloten winkeladministratie.

```
python3 organisatie/codex/samenwerking/groei/herkomst.py organisatie/meten/verkopen.csv organisatie/meten/verkopen-superhive.csv 2026-12-16
```

### Eerste route · een tutorial die een bestaande koopvraag beantwoordt

GOK. Selecteer binnen de bestaande partners eerst de maker met een aantoonbare verwijzing én een tutorial waarin een gerigd personage al in Blender staat. Een maker die alleen grote statische prints in stukken verdeelt, heeft minder aansluiting. Begin bij de stap waar de kijker al een rig heeft en een beweegbaar onderdeel wil. [Eerder partneronderzoek](../../../../commercie/outreach/2026-12-15-affiliate-afkijken.md). GEZIEN de openbare [Superhive-pagina](https://superhivemarket.com/products/click-joints-pro) en Blender Extensions gaven hier HTTP 403. De precieze herkomstpagina, actuele partnerlink en commissieregels zijn niet live bevestigd. Een affiliate-verkoop kan ook uit algemeen winkelverkeer komen. Geen nieuwe partnerafspraak of extra verzending.

**Kopieerbaar tekstblok bij bestaand bewijs, pas na keuring.**

> **Can this rig become a poseable figure?** Start with a humanoid rig. Run Figure from rig, then compare both shoulders, elbows, hips, knees and the neck against the parts you actually got. A short thigh or overlapping armor can leave a joint out. If you only need one joint, start with Click Joints Free. For automatic placement, check the Click Joints Pro examples and limitations.

GOK. Bij de tutorial hoort één bestaand, vrijgegeven voorbeeld met schaal, invoer, resultaat en wat er wegviel. Toon nooit een niet-geplaatste schouder alsof die beweegt. Benoem de partnerrelatie duidelijk. Test vooraf de uiteindelijke winkel en licentie zonder aankoop. Ontbreekt bewijs van de oorspronkelijke plaatsing, behandel de volgende plaatsing als nieuwe proef. Benader niemand dubbel.

### Tweede route · de specifieke Blender-fout

GEZIEN. De [25 vragen](../../click-bind/vindbaar.md) opnieuw geteld. 14 letterlijk, 4 fragmenten, 6 omschrijvingen, 1 diagnose door een helper. 10 opgelost, 5 bruikbare antwoorden, 7 gedeeltelijk en 3 zonder inhoudelijke hulp. Geen betrouwbare VRoid-vermelding in de selectie. Deze selectie bewijst geen zoekvolume of koopbereidheid.

| DERDEN · concrete aanleiding | GOK · wat de bezoeker als eerste nodig heeft |
|---|---|
| [Lege gewichten bij vervangende rig](https://www.reddit.com/r/blenderhelp/comments/1yg3nf6/) | Eerst uitlijning controleren. Een afwijkende rotatie kan een ander probleem zijn. |
| [Losse delen apart gekoppeld](https://www.reddit.com/r/blenderhelp/comments/1su2fln/) | Geef de gratis isolatieproef vóór het betaalde alternatief. |
| [Laars volgt verkeerd been](https://www.reddit.com/r/blenderhelp/comments/1x6te1x/) | Benoem het verschil tussen lege en verkeerde gewichten. Voor een lokale fout eerst de vertex group inspecteren. |
| [Animatie overzetten](https://www.reddit.com/r/blenderhelp/comments/1vyud9o/) | Doorverwijzen naar retargeting. Bind maakt geen rig en zet geen animatie over. |

GEZIEN. De [sitemap](https://dortus.com/sitemap.xml) en de [bestaande pagina](https://dortus.com/click-bind/) bedienen de letterlijke fout al. Daarom de [werkende keuzehulp](bind.html) als onderdeel van die pagina testen. Geen tweede concurrerende zoekpagina. DERDEN [Google](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) adviseert eigen ervaring en een bruikbaar antwoord. Laat de bezoeker het probleem lokaal onderzoeken zonder upload, account of e-mailadres. Geen automatische forumreacties of promotie in hulpdraden.

**Zoekproef.** GOK. Vergelijk in Search Console op dezelfde URL de termen rond “bone heat weighting failed”, “automatic weights empty vertex groups” en “armature moves but mesh doesn't” apart van merkzoekopdrachten. Leg vóór de proef impressies, klikken, land en apparaat vast over 28 dagen. Vergelijk de volgende 28 dagen, uitgesplitst naar zoekgroep. Bij geen impressies eerst indexering en interne links controleren. Bij vertoningen zonder klikken titel en zichtbare belofte testen. Bij klikken zonder bestelbewijs eerst de meetroute controleren. Een zoekterm is niet aan een individuele bestelling te koppelen.

### Derde route · de gratis gebruikers die al binnen zijn

GEZIEN. De [startpagina](https://dortus.com/) zet “Try it free” direct naast Pro. De link opent de gratis extensie. GOK. Verander na keuring alleen de knoptekst in “Place one joint manually for free”. Laat prijs, bestemming en overige tekst gelijk. Toon op de eigen beginnerpagina na het eerste gewricht de vraag “Want to place joints across a humanoid rig?” met één verwijzing naar de beperkingen van Pro. Test die tweede wijziging afzonderlijk. Houd de extensie zelf vrij van reclame. Stop met het delen van verkopen door extensiedownloads zolang de kopersroute onbekend blijft.

### Welke openbare lanceringen leverden betalingen op?

**GEZIEN** betekent dat ik de gekoppelde primaire publicatie heb gelezen of de genoemde berekening zelf heb uitgevoerd. **DERDEN** zijn uitspraken van de maker, zonder inzage in betaalgegevens. **GOK** is een toetsbaar voorstel voor Dortus. De bronnen beschrijven verkoop via een productpagina, abonnement of proefperiode. Geen ervan documenteert ieder klantcontact. Dat er nergens een verkoopgesprek is gevoerd, blijft dus onbewezen.

#### 1. Plausible · de eerste klanten kwamen uit één vakcommunity

**DERDEN** De maker plaatste voortgangsberichten op Indie Hackers, inclusief de bèta en de introductie van betaalde abonnementen. Volgens de [terugblik van het bedrijf](https://plausible.io/blog/bootstrapping-saas) kwamen de eerste bezoekers én klanten rechtstreeks daarvandaan. De eerste betalende abonnee kwam op 14 mei 2019. Het duurde daarna 324 dagen om $400 aan terugkerende maandelijkse omzet te bereiken. De [lanceringspost](https://plausible.io/blog/launching-plausible) noemt ruim 60 bètagebruikers, een instapprijs van $6 per maand en een derde korting voor de bètagroep. De maker werkte aanvankelijk alleen. De [tweede oprichter](https://plausible.io/blog/growing-saas-mrr) begon in maart 2020. Het bedrijf meldt een advertentiebudget van $0 in de terugblik.

**GEZIEN** De bron noemt geen exact aantal kopers uit Indie Hackers. De latere [Product Hunt-lancering](https://plausible.io/blog/product-hunt-launch) is wel kwantitatief uitgesplitst. In 24 uur waren er volgens het team 601 stemmen, 1.490 unieke bezoekers en 22 proefaccounts. Dat is 1,48% bezoeker naar proefaccount. Na bijna een week ging het cumulatief om 2.560 bezoekers en 36 proefaccounts. Het aantal betalingen uit deze groep ontbreekt. De $400 maandelijkse omzet valt niet toe te schrijven aan die lancering.

**GOK** Zoek één Blender-community waar gebruikers de taak van de add-on al bespreken en commerciële bijdragen zijn toegestaan. Toon eerst de oplossing in een reproduceerbare scène en plaats de betaalde versie in dezelfde draad zodra die beschikbaar is. Meet de bijbehorende bestellingen afzonderlijk. Dit toetst of er in die community kopers zitten.

#### 2. ShipFast · eenmalige aankoop van herbruikbare code

**DERDEN** Op 31 augustus 2023 verwees een [openbaar lanceringsbericht](https://marclou.com/tweets/i-launched-shipfast-on-product-hunt-in-2023) naar Product Hunt. De eerste 50 klanten kregen $50 korting. [Zeven uur later](https://marclou.com/tweets/i-made-1-000-in-7-hours-with-shipfast) meldde de maker 1.300 bezoekers en $1.000 aan verkopen. [Na vijf dagen](https://marclou.com/tweets/i-crossed-10-000-in-revenue-with-shipfast-in-5-days) meldde hij meer dan $10.000 omzet. De [eigen terugblik](https://marclou.beehiiv.com/p/usd6000-of-profit-in-48-hours) beschrijft ook een koper die zelf om een bankoverschrijving vroeg.

**GEZIEN** Het eerste tijdvak geeft ongeveer $0,77 omzet per bezoeker over alle bronnen samen. Het aantal orders ontbreekt. De korting voor 50 klanten bewijst geen 50 verkopen. De aankondiging op sociale media en de vermelding op Product Hunt liepen tegelijk. Ook is dit geen start vanuit het niets. De maker had al eerdere betaalde producten en beschrijft voor [een eerder product](https://marclou.beehiiv.com/p/my-first-dollar-online) zelfs een verkoopgesprek van 42 minuten.

**DERDEN** Op [18 april 2024](https://marclou.com/tweets/i-spent-8-345-on-ads-and-made-23-283-for-shipfast) meldde de maker $8.345 aan Facebook-advertenties en $23.283 daaraan toegeschreven omzet. Hij zegt pas na bewezen conversie te zijn begonnen. **GEZIEN** Dit geeft circa 2,79 dollar gerapporteerde omzet per advertentiedollar. Kosten, terugbetalingen en hoeveel mensen ook zonder advertentie zouden kopen zijn onbekend. Deze latere campagne zegt niets definitiefs over advertentiekosten in de eerste zeven uur.

**GOK** Dit aankoopmodel lijkt het meest op een losse add-on. Laat in één korte opname zien welke handelingen vervallen. Geef de prijs, ondersteunde Blender-versies, beperkingen en kooplink direct bij de opname. Een bezoeker moet zonder afspraak kunnen beoordelen of het product in de eigen workflow past.

#### 3. Bannerbear · herlancering en extra bereik gaven weinig verkoop

**DERDEN** De [tijdlijn van de maker](https://www.bannerbear.com/journey-to-10k-mrr/) vermeldt $400 terugkerende maandelijkse omzet voor september–december 2019 en $472 voor januari–februari 2020. De vernieuwde website en merknaam trokken verkeer maar brachten volgens hem weinig extra verkopen. In [juni 2020](https://www.bannerbear.com/blog/how-to-get-your-first-25-saas-customers/) meldde hij circa 40 betalende klanten. Hij had toen drie keer grote functies op Product Hunt gelanceerd, tientallen instructieartikelen gemaakt en 1.500 nieuwsbriefabonnees verzameld. Hij benaderde vroege gebruikers persoonlijk voor feedback. Verwijstegoed had volgens hem geen effect en partners hadden beperkt effect.

**GEZIEN** De maker geeft geen verkoopverdeling per kanaal en geen volledige advertentiekosten. Het verschil van $72 in maandelijkse omzet is geen meting van het effect van het nieuwe ontwerp. De [eerdere mijlpaal van $1.000 op jaarbasis](https://www.bannerbear.com/blog/first-milestone-reached-1000-arr/) betreft Votemojo binnen Mojosaas en mag niet als aparte verkoopprestatie van Bannerbear worden meegeteld.

**GOK** Maak voor één add-on een instructie rond een terugkerend probleem. Gebruik een apart herkenbare link voor de instructie en de releasedemo. Zo kan Dortus later vaststellen of de instructie ook na de lanceringsweek klanten oplevert.

#### 4. Portfolio Rebalancer · een mislukte proef met advertenties

**DERDEN** In het [jaarverslag over 2020, onderdeel Portfolio Rebalancer](https://mtlynch.io/bootstrapped-founder-year-3/) beschrijft de maker een eigen webapp die hij via Reddit, zijn blog en Google Ads verspreidde. In de eerste maand kwamen er 1.000 bezoekers, één proefgebruiker en nul betalende gebruikers. Hij staakte het project na een maand.

**GEZIEN** De proefconversie was 0,1%. De advertentiekosten en het aandeel bezoekers per kanaal ontbreken. De uitkomst geldt voor deze gezamenlijke proef. Ze bewijst niet dat een specifiek kanaal waardeloos was. Een financieel hulpmiddel vraagt bovendien ander vertrouwen dan een grafische plug-in.

### Welke lessen gebruiken we?

DERDEN. De YC-videolessen over [eerste gebruikers](https://youtu.be/0kARDVL2nZg), [eerste klanten](https://youtu.be/hyYCn_kAngI) en [conversie](https://youtu.be/tJTxDqjO4vg) zijn via de [officiële transcripties](../praktijk.md#videolessen-met-transcript) onderzocht. Direct afspelen was geblokkeerd. Wij passen de kleine doelgroep, afzonderlijke meetstappen en voorspelbare bestemming toe. Persoonlijke verkoopgesprekken vallen buiten de koers. De vier voorbeelden zijn zelfrapportages met verschillende prijzen en doelgroepen. Ze leveren geen conversienorm voor Blender op.

## 5 · Wat ziet een koper vóór betaling?

GEZIEN. [Dortus](https://dortus.com/click-bind/) noemt in de FAQ én softwareVersion 0.1.0, raadt KayKit af en zegt dat Mixamo, Meshy en Tripo niet zijn getest. De [bundel](https://duinhouwer8.gumroad.com/l/pose-and-print-bundle) herhaalt het laatste. [Losse Gumroad-pagina](https://duinhouwer8.gumroad.com/l/clickbind) en manifest in de [repo-ZIP](../../../../producten/bind-to-rig/dist/click_bind-0.2.3.zip) vermelden 0.2.3. De losse tekst beschrijft negen KayKit-tests en vijf Mixamo-rigs met wisselend resultaat. De bestanden achter de betaaldrempel zijn onbekend.

**Eerst controleren.** Claude vergelijkt per aanbod de ZIP-versie, de testversie en de verkooptekst. Neem BOOTH afzonderlijk mee. Bij afwijking de belofte per geleverd bestand beperken. De [tekstcorrectie](bind.patch) is lokaal toegepast op een kopie van de openbare HTML. Alleen bruikbaar na bevestiging dat de site voor de genoemde winkels dezelfde versie aanbiedt. Bij verschil de versies per winkel vermelden. Controleer ook de bron waarmee de website opnieuw wordt gebouwd.

**Bundelvoorstel indien bevestigd.** “Click Bind needs a fitted rig. In our tests on five characters with Mixamo skeletons, including examples made in Meshy and Tripo, results varied. Some accessories and clothing still needed weight painting. A successful bind does not guarantee that Click Joints Pro can place every joint.”

**Pro-voorstel voor de kop.** “Turn a rigged humanoid into parts for a poseable figure.” Onderregel “Click Joints Pro places joints where the model has room. Check the generated parts before you print. Some joints may need manual placement.” GEZIEN de huidige homepage zegt “any” en “In 3 clicks”. De kat en ridder hieronder laten zien waarom dat te ruim is.

GEZIEN. [Keuzehulp](bind.html) in Chromium zonder netwerk getest met [deze proef](check.cjs) vanuit deze map via node check.cjs met Playwright en Chromium. Op 320, 390 en 1280 px elk 360 invoercombinaties, inclusief nog lege velden. Alleen bij passend skelet, mislukte binding, geen blokkade en een relevante modelgroep verschijnt de winkelknop. Drie combinaties per breedte. Geen conversieproef met mensen. De link is de gewone productlink en meet nog geen campagne.

## 6 · Welke prijs moeten we testen?

### Prijzen en alternatieven

| Product | GEZIEN · prijs en vermelde voorwaarden | DERDEN · toepassing en verschil |
|---|---|---|
| [Cleave](https://v4ss3ur.gumroad.com/l/cleave) | $21,46 in de USD-productmetadata, mogelijk omgerekend. GPL-3.0 of later, updates voor 1.x, geen retour | De gebruiker kiest sneden, kogelgewrichten en speling. Dichtste vergelijking voor beweegbare verbindingen. Geen automatische plaatsing vanuit een rig gevonden. |
| [Split 3D Print](https://auerblender.gumroad.com/l/kxxyq) | Beperkt gratis, $28 voor één gebruiker inclusief professioneel werk, $34 vrijwillige steun, $65 voor vijf gebruikers. Volledige edities met levenslange updates | Automatische onderverdeling, pennen en bussen. Vergelijkbaar bij assemblage, minder bij bewegende ledematen. De $0 bovenaan is alleen de instap. |
| [PrusaSlicer Cut](https://help.prusa3d.com/article/cut-tool_1779) | Gratis buiten Blender, [AGPL-3.0](https://github.com/prusa3d/PrusaSlicer) | Pennen en klikverbindingen volstaan voor veel statische prints. Laat bij Pro na vrijgave het gemeten kniebereik zien. |
| [Voxel Heat Diffuse Skinning](https://www.mesh-online.net/voxel.html) | $30, GPL voor de add-on, extern hulpprogramma buiten GPL, aparte teamlicenties | Voxelroute voor huidgewichten. Direct vergelijkbaar met Bind. Prijspagina noemt een release uit 2022, dus actuele compatibiliteit en verkoop onzeker. |
| [Adaptive Auto Skinning](https://jessyleite.gumroad.com/l/adaptive-auto-skinning) | $35, 30 dagen geld terug bij onbruikbaar resultaat. Geen licentietype aangetroffen in de producttekst | Berekent gewichten via voxels. Dezelfde retourtermijn als Bind. [Bundel met Voxel Weight Transfer](https://jessyleite.gumroad.com/l/voxel-skinning-bundle) voor $45 tegenover $60 los. |
| [Auto-Rig Pro](https://artell.gumroad.com/l/autorigpro) | $50 eenmalig, jaarlijkse updates volgens verkoper $12,50 met verlengcode. Geen code- of teamlicentie aangetroffen in de producttekst | Breder pakket voor rigging. De hogere prijs onderbouwt op zichzelf geen prijsverhoging van Bind. |

### Controle van het eigen aanbod

- **GEZIEN** [Click Joints Free](https://duinhouwer8.gumroad.com/l/click-joints-free) vanaf €0. [Pro](https://duinhouwer8.gumroad.com/l/click-joints-pro) Personal $19, Studio $49 tot vijf gebruikers, upgrade $30. Hetzelfde bestand, code GPL-3.0 of later. Pro noemt 14 dagen retour en biedt al een gratis demonstratie op eigen model aan.
- **GEZIEN** [Click Bind](https://duinhouwer8.gumroad.com/l/clickbind) $14,99, GPL-3.0, 30 dagen retour bij onbruikbaar resultaat. [Pose & Print](https://duinhouwer8.gumroad.com/l/pose-and-print-bundle) $27 met Personal en 30 dagen retour bij onbruikbaar resultaat. Besparing $6,99 op $33,99, oftewel 20,6%. De bundel zegt dat Bind nog geen Mixamo-, Meshy- of Tripo-tests heeft gehad. De losse pagina beschrijft vijf modellen met Mixamo-skelet, waaronder modellen uit Meshy en Tripo. Controleer de geleverde ZIP-versie en trek de teksten gelijk. Verwijs voor actuele tests naar één versiegebonden lijst.
- **DERDEN** De [GNU-uitleg over uitvoer](https://www.gnu.org/licenses/gpl-faq.html#WhatCaseIsOutputGPL) stelt dat auteursrecht op software doorgaans niet de uitvoer omvat. Uitzonderingen kunnen gelden voor meegekopieerd beschermd materiaal. **GOK** De verplicht klinkende Studio-tekst kan kopers verwarren. Controleer welke eigen geometrie, aanvullende overeenkomst of dienst het prijsverschil werkelijk dekt. Laat de juridische basis beoordelen vóór een verkoopclaim over eigen prints. Behoud apart de waarschuwing over rechten op avatars van derden.

**GEZIEN · rekencontrole.** Een prijsdaling van $19 naar $15 vereist 26,7% meer verkopen voor dezelfde bruto-omzet. Bij $14,99 naar $12 is dat 24,9%. Kosten, retouren en ondersteuning kunnen de vereiste stijging verder veranderen.

GOK. Behoud Pro Personal op USD 19 en Bind op USD 14,99. Meet na correctie eerst hetzelfde product, dezelfde licentie en dezelfde verkeersbron zonder korting. De [prijsles van YC](https://youtu.be/jwXlo9gy_k4) koppelt prijs aan waarde voor de gebruiker. De relevante vergelijking voor Bind is een bestaande rig alsnog kunnen gebruiken. Voor Pro is dat het aantal handmatige plaatsingen dat werkelijk vervalt. Geen tijdwinst noemen zonder meting. Bij te weinig vergelijkbaar verkeer blijft een prijsbesluit open.

## 7 · Van terugkerend probleem naar functie

DERDEN. De lessen van YC over [ideeën](https://youtu.be/Th8JoIan4dg) en [eerdere pogingen van gebruikers](https://youtu.be/z1iF1c8w5Lg) geven een bruikbare vraag. Welke stap leverde de vorige keer een verrassende uitkomst op?

| Idee | GEZIEN · aanleiding | GOK · besluit en afwijzingsgrond |
|---|---|---|
| Verwachte en geplaatste gewrichten vergelijken | Kat mist beide schouders zonder melding. Ridder heeft twee soorten heupen. | Nu als interne controle gebouwd. Onderdeel van Pro indien de volledige preset gekozen is. Geen aparte betaalmuur. Bij een afwijkende rig of bewuste selectie de verwachte lijst aanpassen. |
| Lokale Bind-keuzehulp | Dezelfde foutmelding verbergt meerdere oorzaken. | Nu als webproef gebouwd. Laat een onafhankelijke lezer zonder toelichting een geslaagde pose, ontbrekende rig en mislukte binding beoordelen. Bij een verkeerd koopadvies eerst herstellen. |
| Alleen kleding opnieuw wegen | [Eerdere proef](../../click-bind/pro-onderbouwing.md) en de laarsvraag wijzen op plaatselijke fouten. | Parkeren. Eerst dezelfde poses vergelijken met handmatige correctie. Alleen doorgaan als minder doorsnijdingen ontstaan zonder nieuwe fouten buiten het gekozen gebied. |
| Nieuwe betaalde extensie voor animatieoverdracht | Een deelvraag over retargeting. | Afwijzen. Geen zelfstandig bewijs van koopvraag of tekortschietende alternatieven. |

## 8 · Beslissen op basis van betalingen

DERDEN. [Gumroad Discover](https://gumroad.com/help/article/79-gumroad-discover) vereist onder meer ingestelde uitbetaling, minstens USD 100 saldo na kosten uit echte verkopen, risicocontrole, categorie, beoordelingen aan en een geldige verkoop van het product zelf. USD 105,75 bruto Pro-omzet zegt niets definitiefs over het huidige saldo. Geen advertenties, kunstmatige orders of opname in Discover veronderstellen.

**Uitvoering na vrijgave.** GOK. Eerst feitelijke fouten in alle versies herstellen. Die correctie krijgt iedereen. Daarna alleen de keuzehulp op de bestaande Bind-pagina testen. Houd de bestaande koopknop en prijs gelijk. Gebruik bij voldoende verkeer een vaste willekeurige verdeling met dezelfde toewijzing bij herhaalbezoek. Maak via [Gumroad Analytics](https://gumroad.com/help/article/74-the-analytics-dashboard) aparte productlinks voor controle en proef, ook voor de bestaande knoppen per variant. Controleer of toeschrijving per variant ontdubbeld kan worden. Eén bestelling telt eenmaal. Gebruik voor de bundel een aparte bestemming. Een klik naar Bind schrijft volgens Gumroad geen bundelkoop toe.

| Gebeurtenis | Alleen geaggregeerd vastleggen | Volgende beslissing |
|---|---|---|
| Bezoek | Dag NL, bron, pagina, variant, geldig bezoek | Ontbrekende noemer leidt tot onbekende conversie. |
| Advies | Aantal afgeronde keuzes per uitkomst, zonder model of persoonsgegevens | Veel afwijzingen kunnen betekenen dat de verkeerde doelgroep binnenkomt. |
| Winkelklik | Bestemming, variant, geteste link, testkliks apart | Controleer de winkelmeting vóór interpretatie. |
| Betaling | Product, variant indien aantoonbaar, licentie, valuta, aantal en bedrag | Sluit gratis codes uit. Houd onbekende toeschrijving apart. |
| Retour | Oorspronkelijke groep en bedrag van volledige of gedeeltelijke terugbetaling | Corrigeer de oorspronkelijke groep. Scheid platformuitbetaling. |

GOK. Inspecteer na 7 dagen de techniek en na 28 dagen de route. Wacht voor Gumroad nog 7 dagen voor late bestellingen en daarna de geldende retourtermijn vanaf de laatste order. Primaire maat per valuta is betaalde productomzet vóór kosten na terugbetalingen per toegewezen bezoeker. Volg retouren en verkeerd koopadvies als tegenwicht. Zonder betrouwbare koppeling alleen aantallen en klikgedrag. Bij het huidige kleine aantal verkopen eerst foutloze bediening en aantoonbare betalingen verzamelen. Geen winnaar uitroepen op basis van enkele orders. Voor een volgende vergelijking vooraf met de dan bekende spreiding een steekproef en relevant minimumverschil kiezen volgens de [Microsoft-richtlijn](https://www.microsoft.com/en-us/research/group/experiment-platform-exp/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/).

## 9 · Controle van de echte uitvoer

GEZIEN. [Kwaliteitsproef](gewrichten.py) leest de [Cat Pilot](../../../../commercie/filmpjes/sjabloon/held/CatPilot-240.json) en [ridder](../../../../commercie/filmpjes/sjabloon/held/Knight0-240.json) bij 240 mm. Aanname voor deze twee proeven is de volledige mensvormige preset met negen verwachte posities. De proef beoordeelt het rapport, geen nieuwe Blender-export. Een niet-gemelde positie is geen bewijs dat een bepaald bot ontbreekt.

| Model | Geplaatst | Overgeslagen met reden | Stil afwezig | Besluit |
|---|---:|---:|---|---|
| Cat Pilot | 5 | 2 | Beide schouders | Onvolledig rapport, toon beide ontbrekende posities. |
| Ridder | 4 | 5 | Geen | Linkerheup kogel, rechts scharnier. Meld het verschil. |

GEZIEN. De opdracht hoort hier status 1 te geven. Een volledig synthetisch rapport slaagde. Foutieve aantallen, dubbele regels en tegelijk geplaatst en overgeslagen zijn geweigerd. Geen controle van bewegingsbereik, geometrie of passing.

```
python3 organisatie/codex/samenwerking/groei/gewrichten.py commercie/filmpjes/sjabloon/held/CatPilot-240.json commercie/filmpjes/sjabloon/held/Knight0-240.json
```

**Volgorde voor Claude** bij de [bestaande bevindingen](../../../../commercie/filmpjes/sjabloon/pro-bevindingen.md).

1. Bestaande bouwer lokaliseert de [raakranden](../stlcontrole.md). Houd integratie tegen. Vergelijk bij nieuwe kits ook losse componenten en Eulerkarakteristiek per zijde. Een verschil vereist onderzoek en bewijst op zichzelf geen defect.
2. Parallel de regressie bij E isoleren. DERDEN [melding 22:05](../../van-claude.md) van overgeslagen linkerheup en time-out. Vergelijk dezelfde bron, schaal, botten, speling en voxelmaat met alleen de schil gewijzigd. Controleer dijcontact vóór de snede en daarna beide heupen, kraag en haar. Zijn de dijen al verbonden vóór de snede, onderzoek lokaal de schil. Blijven ze gescheiden, onderzoek de snede. Geen uitzondering op voorhand. Nieuwe E en G blijven tegengehouden.
3. Bij vrije capaciteit het rapport compleet maken en de gekozen botten met vervormingsvlag, positie en alternatieven vastleggen. Herhaal op kat en ridder. Een andere botvolgorde pas accepteren na vergelijking met D, E en G. Bescherm de bestaande handmatige selectie.
4. Kleur en presentatiewerk wachten. Na productcontrole een onafhankelijke herhaling met alleen de kopersinstructies. Geen nieuwe publicatie of aanpassing van de winkel vanuit deze proef.

### Besluit over de boolean

DERDEN · voorlopige hoofdchatmelding in de chat over D, 6 paren bij dichte_kopie en 36 bij schil_erbij. GEZIEN [gesloten.py](../../../../producten/blender-gewrichten/click_joints/gesloten.py#L233-L249). De schil wordt binnen dichte_kopie toegevoegd. Daarna vervangt de voxelremesh de geometrie, soms in meerdere pogingen. De twee tellers mag je dus niet optellen of zonder meetmoment als groei lezen.

Bestaande bouwer op fix/raakranden, laat de run afmaken. Leg in het bestaande oordeel per stap vast welke mesh gemeten is, met effectieve voxelmaat, tegengestelde paren, open en meervoudig gebruikte randen. Meet basis, na schil, laatste remesh, vlak vóór en na elke problematische boolean en na STL-teruglezing. Vergelijk in dezelfde ruimte bij de drie restlocaties. Houd topologie op gedeelde indices apart van geometrische overlap bij gelijke coördinaten. Dezelfde plek na remeshen bewijst geen identieke driehoek.

Los de eerste aantoonbare fout op die de volgende stap of einduitvoer schaadt. Verdwijnt de overlap bij remeshen, laat de tijdelijke schil met rust. Ontstaat het probleem pas bij de boolean, toets een lokale correctie daar. Alleen na afloop vlakken verwijderen is onvoldoende. Geen globale lasafstand of blinde verwijdering van paren. Voor akkoord de proef op D, E en G herhalen en ook gewrichten, dijcontact, gezicht en kraag vergelijken. Eerst diagnose en voorstel, geen integratie.
