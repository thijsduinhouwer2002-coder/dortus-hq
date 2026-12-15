# Welke Blender-extensie verdient een verkoopproef?

Dortus · 15 december 2026 · Intern voorstel op basis van openbare gegevens

**Advies.** Test bij verpakkingsstudio's of ze betalen om na een correctieronde exact de gewijzigde productfoto's opnieuw te maken. Begin met een eenmalige opdracht. Besteed maximaal vier uur aan de verkoopproef. Laat Click Joints en Click Cuts beschikbaar. Voor een derde add-on is er nog geen koopbewijs.

[Alle 50 kansen met bron, tijd en onderhoud](50-kansen.md) · [Downloadbare tabel](kansen.csv) · [Blender-proef](proef.jpg)

## Waar zit de zakelijke waarde?

**DERDEN.** Een [verpakkingsmaker](https://blender.stackexchange.com/q/50271) beschreef circa 50 etiketten met 25 tot 30 minuten rendertijd per stuk. Een [andere gebruiker](https://blender.stackexchange.com/q/98771) wilde één model met 50 verschillende texturen en bestandsnamen renderen zonder zelf scripts te schrijven. Die vragen zijn oud. Ze tonen de taak, niet hoe vaak een studio nu revisies krijgt of ervoor betaalt.

**GEZIEN.** [Variant Batch Render](https://github.com/litwinowkirill2026-coder/blender-variant-batch-render) beschrijft CSV-invoer, controle vooraf, een contactblad en het overslaan van bestaande beelden. [Batch Product Renderer](https://github.com/pratyushganguly/Blender-Batch-Product-Renderer) maakt combinaties van materialen en camera's. [Threekit](https://www.threekit.com/virtual-photographer) biedt grootschalige beeldproductie aan. De eerste versie van Click Variants zou daarmee te veel overlappen. Aanwezigheid van broncode zegt niets over de kwaliteit of adoptie.

**GOK.** De interessante vraag is wat er gebeurt als het etiket wijzigt terwijl artikelnummer en bestandsnaam gelijk blijven. Een bestand overslaan omdat het al bestaat kan een verouderd beeld opleveren. Vraag om de laatste twee versies van één niet-vertrouwelijke opdracht. Vergelijk inhoud, niet uitsluitend bestandsnamen. Toon welke beelden opnieuw moeten en waarom. Laat bij gewijzigde belichting, gedeelde materialen of onbekende afhankelijkheden de hele betreffende reeks opnieuw maken. Onderzoek eerst of de studio dit al met een script oplost.

![Blender-proef met een gewijzigd etiket](proef.jpg)

**GEZIEN in eigen proef.** Blender 4.3.2, Cycles, CPU, twee threads, 320 × 320 pixels, 20 samples, vaste seed. Drie fictieve verpakkingen met elk drie camerastanden. Na wijziging van één expliciet ingestelde labelkleur duurde de volledige tweede reeks 12,77 s en de selectie 4,31 s. Alle negen RGB-beelden kwamen pixel voor pixel overeen. Een herhaling met het meegeleverde script gaf 13,88 s en 4,34 s, opnieuw negen gelijke beelden. Beide metingen zonder opstarttijd. De proef bewijst alleen dit simpele geval. Geen herkenning van willekeurige Blender-bestanden, geen klantdata, geen gemeten loonbesparing. [Proefscript](proef.py).

## De vijf verkoopvragen

**GOK.** De volgorde weegt een aantoonbare taak, relevante betaalde software, een concreet verschil met gratis hulpmiddelen, proefduur en onderhoud. De eerste vijf hebben alle een praktijkvraag én een afgebakende vergelijking. Bij de overige 45 is het onderscheid kleiner of het bewijs dunner. Geen van de vijf heeft een bevestigde Dortus-koper. Test ze achter elkaar.

|Nr|Wie en wat|Tegenbewijs en kleinste proef|Testprijs en reden om af te haken|
|---|---|---|---|
|1|Verpakkingsstudio met herhaalde etiketcorrecties|Zie proef boven. Vraag hoeveel minuten handwerk en welke correctiefouten de laatste ronde kostte.|€99 voor één revisie van maximaal 10 artikelen met 3 vaste hoeken. Stop als een bestaande taaklijst hetzelfde doet.|
|2|Webshopbureau met [verkeerde kleuren](https://blender.stackexchange.com/q/238581) of [ontbrekende texturen](https://blender.stackexchange.com/q/242552) na GLB-export|[Validator](https://github.com/KhronosGroup/glTF-Validator) en [Model Viewer](https://modelviewer.dev/editor/) bestaan. Vergelijk 10 bronbeelden met het webresultaat onder vaste belichting. Laat een mens verschillen beoordelen.|€149 per controleronde. Stop als kleurbeheer meer valse meldingen dan echte fouten oplevert.|
|3|Animatiestudio die een [onvolledige beeldreeks](https://blender.stackexchange.com/q/75122) ontvangt|[Frameguard](https://github.com/Poyframe/frameguard) en [Frame Ledger](https://github.com/yct8964-web/frame-ledger) dekken ontbrekende beelden. Test of een bureau ook verkeerde camerastanden of bevroren beelden bij externe leveranciers wil laten markeren.|€79 voor één reeks met rapport. Stop als alleen ontbrekende nummers tellen.|
|4|Gamebureau met [dubbele texturen in meerdere exports](https://blender.stackexchange.com/q/260833)|[GLB External Textures](https://extensions.blender.org/add-ons/glb-external-textures/) en [web-preflight](https://github.com/Jinkieyz/blender-web-preflight) bestaan. Meet identieke bestanden en verspilde bytes over een hele oplevermap zonder iets te wijzigen.|€59 voor een maprapport. Stop als de engine dit bij import al oplost.|
|5|Studio die [simulaties uitbesteedt aan een renderfarm](https://blender.stackexchange.com/q/319214)|[Project Packer](https://extensions.blender.org/add-ons/blend-project-packer/) en [Geo Bake Batch](https://extensions.blender.org/add-ons/geo-bake-batch/) bestaan. Controleer of een kopie zonder toegang tot de bronmap dezelfde testframes oplevert.|€149 voor één project. Stop als de renderfarm dit al controleert of vertrouwelijkheid overdracht verhindert.|

## Welke prijs past bij terugkerend werk?

**GEZIEN bij leveranciers.** [Kitsu Agency](https://www.cg-wire.com/pricing) toont €20 per gebruiker per maand bij jaarbetaling voor studiowerk. [Zakeke Starter](https://www.zakeke.com/pricing/) toont $59 per maand bij jaarbetaling plus kosten afhankelijk van gebruik. [Filestage](https://filestage.io/pricing/) biedt ook een gratis route voor goedkeuring. Deze pakketten doen meer dan één Blender-functie. Hun tarieven zijn geen bewijs dat een abonnement voor Dortus werkt.

**GOK.** Bij €60 aan arbeidskosten per uur moet een opdracht van €99 ongeveer 99 minuten handwerk besparen om via arbeid alleen uit te kunnen. Reken de tijd van een onbemande render apart tegen de werkelijke machinekosten. Een test met twee betaalde opdrachten levert €198 bruto op. Als vier uur verkoop en twee uur uitvoering nodig zijn, is dat €33 per uur vóór kosten. Geen schaalbaar resultaat zolang de uitvoering niet korter wordt.

Vraag na een betaalde proef of dezelfde klant in de volgende maand opnieuw bestelt. Pas bij twee onafhankelijk terugkerende klanten een gedeeld revisielog en controle per team voor €49 per maand toetsen. Voor incidenteel gebruik eerst een lokale eenmalige licentie testen. Geen abonnementsplatform bouwen op basis van interesse alleen.

## Uitvoering voor de hoofdchat

1. Selecteer tien onafhankelijke studio's die Blender gebruiken, productfamilies met meerdere etiketten tonen en zelf revisies uitvoeren. Gebruik bestaande contacten of toegestane oproepen. Geen gegevens van klanten in deze repo.
2. Vraag eerst naar de laatste correctieronde, aantal beelden, bestaande oplossing, menselijke minuten en eventuele foutleveringen. Laat daarna de proef zien. Alleen na akkoord via het bestaande publicatieproces naar buiten.
3. Vraag een concrete opdracht van €99 onder voorbehoud van een haalbaarheidscheck. Lever alleen met toestemming en heldere afspraken. Tel uitsluitend werkelijk betaalde pilots als omzet.
4. Binnen 14 dagen na de eerste gesprekken twee onafhankelijke betalende klanten en maximaal één uur uitvoering per opdracht als drempel voor de volgende technische proef. Bij één koper eerst herhaling toetsen. Bij nul uit tien passende gesprekken stoppen. Minder dan tien gesprekken betekent dat het bereik onbeslist is. Na vier uur acquisitie pauzeren. Geen extra contentronde starten.

**Conceptvraag voor een gesprek**

> Wanneer veranderde voor het laatst één etiket nadat alle productbeelden al klaar waren? Hoe controleerden jullie toen of alle juiste beelden opnieuw waren gemaakt? Hoeveel tijd kostte dat iemand van het team?

## Bronnen en beperkingen

**GEZIEN.** In de [archieftag](https://github.com/thijsduinhouwer2002-coder/dortus-hq/tree/voor-opruimen-2026-12-08/onderzoek) staan 442 bestanden. De 304 Markdown-bestanden zijn op relevante termen doorzocht. De eerdere [nieuwkomersmeting](https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/voor-opruimen-2026-12-08/onderzoek/verkenner/kansen/blender-nieuwkomers-en-vloed.md) telde 729 vermeldingen in de jongste 30 dagen. De kolom betaald met 10+ verkopen kwam uit op 7%. Niet ieder product was 30 dagen te koop. Dit is geen slagingspercentage. Het aanbod groeide in die steekproef. Groei van betalende vraag is niet vastgesteld. De [oude kansenlijst](https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/voor-opruimen-2026-12-08/onderzoek/zoeker/kansen.md) dekt onder meer rigging, animatie en printmallen.

**GEZIEN.** Naast de 477 geselecteerde bestsellers zijn in de [Blender-API](https://extensions.blender.org/api/v1/extensions/) 1.289 unieke add-on-ID's op naam en omschrijving doorzocht. Acht Superhive-pagina's zijn opnieuw bekeken. [SimpleBake](https://superhivemarket.com/products/simplebake---simple-pbr-and-other-baking-in-blender-2) toonde 18.500+ en [Animation Layers](https://superhivemarket.com/products/animation-layers) 10.000+. De andere zes toonden dezelfde afgeronde klasse als op 27 november. Verschillen zijn geen exacte verkopen. Bestaande tools zijn op documentatie en winkeltekst beoordeeld, niet geïnstalleerd of onafhankelijk getest. De 50 voorstellen zijn een eerste selectie, geen 50 gevalideerde markten.
