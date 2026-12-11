# Keuring Pro demo (blok dortus.com/click-joints en zin itch/Gumroad), 2026-12-11, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-pro-demo.md` en de werkkopie van tak `pro-demo` in de site-repo (`click-joints/index.html`, +21 regels, nog niet gecommit). Lokaal bekeken in Edge headless op 1280 px (schermbeeld zelf bekeken), live pagina met curl (blok staat nog niet live, 0 keer "pro-demo").
Akkoord: nee

## Deel A: doet het wat beloofd is?
(opdracht hoofdchat: kort, Engels, droom eerst, eerlijk: beelden van Pro op jouw model, geen belofte dat alles automatisch lukt, meetbaar via onderwerp "Pro demo")
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Droom eerst: "Picture your own character as a figure you can pose." Daarna pas wat je stuurt en krijgt. Kort genoeg (kop, één alinea, drie punten, knop). | feit | hoog | tekst |
| A2 | Eerlijk over de uitkomst: "Not every model gets every joint automatically; we show you that too" en "which ones you would place by hand". Geen print, geen klik, geen v1.3-functie, geen tijdbelofte. Past bij de proeven: Meshy-figuren 1 tot 2 gewrichten (`proeven/ai-figuren-tak-rig-2026-11-24/uitslag.md`), Mixamo-koper 2 gewrichten en een los onderbeen (`bevindingen-mixamo-2026-12-10.md`). | feit | hoog | proeven in repo |
| A3 | Formaten: FBX (Mixamo-koper getest), VRM (via glTF-import, `levering/maak_kit.py`, VRoid-avatars getest), .blend (eigen formaat). Kloppen. Meshy en Tripo leveren vaak GLB; dat staat er niet bij, terwijl Blender het gewoon opent. | feit | hoog | architectuur.md, kitdienst |
| A4 | "VRoid, Mixamo and models made in AI tools like Meshy or Tripo **are fine**" leest als "werkt goed", terwijl Meshy-figuren in onze proef 1 of 2 van 7 gewrichten kregen. Het volgende punt vangt het op, maar "are welcome" is eerlijker. | vermoeden (lezing) | midden | een blinde lezer vragen wat "are fine" betekent |
| A5 | Mailto: onderwerp is precies `Pro%20demo`, `&amp;` staat goed in HTML, regeleinden `%0D%0A`. Maar de body bevat letterlijke spaties en een komma, dubbele punt en haakjes ongecodeerd ("Hi Thijs,", "My character (attached, or a download link):"). Browsers coderen spaties meestal zelf, maar het is geen geldige URL (HTML-validator: "space is not allowed") en de opdracht vroeg om een goed gecodeerde body. | feit | hoog | `git diff`, r. 302 |
| A6 | Umami-event `pro-demo-mail` met `data-umami-event-pagina="click-joints"`, zelfde vorm als de andere knoppen. Goed. | feit | hoog | r. 302 |
| A7 | Meetbaar: onderwerp, event en `utm_source=pro-demo` in het antwoord staan op de kaart; nulmeting staat erin. Goed. | feit | hoog | kaart |
| A8 | Zin voor itch en Gumroad (b): kort, eerlijk, zelfde belofte (beelden, gratis), onderwerp "Pro demo" genoemd. Pro-verwijzing op itch en Gumroad mag (eigen winkels, niet extensions.blender.org). | feit | hoog | kaart, CLAUDE.md |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "AI" in titel; "models made in AI tools like Meshy or Tripo" als soort klantmodel, precies zoals toegestaan. Geen AI-beeld. | feit | hoog | regel 5 |
| B2 | Belofte die Thijs moet waarmaken: "Your model stays yours: we only use it for your demo and never share it." De kaart zegt waar het model komt (`dortus-uitgaven/klanten/`, buiten de repo) maar niet wanneer het weg gaat. Bij de kitdienst staat wel een wisregel. Zonder wisregel blijft klantmodel onbepaald bewaard; dat botst met "stays yours". | feit | hoog | regel 2 en 5, `commercie/kansen/avatar-kit-dienst.md` |
| B3 | Geen tijdbelofte (goed: Figure from rig duurde op het Mixamo-model 745 tot 967 s, en de hoofdchat moet het inplannen). | feit | hoog | bevindingen punt 5 |
| B4 | Mailadres thijs@dortus.com is het zakelijke adres en staat al op de pagina (affiliate-blok). Geen persoonsgegevens. | feit | hoog | regel 2 |
| B5 | Stijl: zelfde opbouw als het blok "For creators" (`head`, `eyebrow`, `lede`, `prose` met `ul`, `btns`, `btn-primary`, `small`). Maar die klassen zijn gemaakt voor een lichte band; in `band-deep` hebben `.eyebrow` (violet-deep), `.prose li` en `.btn-primary` geen donkere variant in `styles.css` (alleen `p`, `.lede`, `.small`, `.btn-line`, `.rows`, `.facts`, `.card`). Zie C1. | feit | hoog | `styles.css` r. 214 tot 261, 513 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | **Op het scherm (1280 px, zelf bekeken) zijn drie dingen bijna onleesbaar op de donkerblauwe band:** het label "Free Pro demo" (paars op donkerblauw), alle drie de punten (donkergrijs op donkerblauw) en de knop zelf: `btn-primary` is donkerblauw op donkerblauw, je ziet alleen losse witte tekst zonder knopvorm. De belangrijkste knop van het blok ziet er dus niet uit als knop. | Of het blok als gewone lichte `band` (dan is het identiek aan "For creators" en werkt alles), of in `band-deep` met de klassen die daar wel kloppen: `btn btn-light` (zoals de hero) en `.rows` of `p` in plaats van `.prose ul`, eyebrow zonder violet-deep. Opnieuw kijken met een schermbeeld. | klein |
| C2 | "Free Pro demo" als label kan klinken als een gratis proefversie om te downloaden. De kop maakt het meteen goed, dus klein. | Eventueel "Free: Pro on your own character". | klein |
| C3 | Na het blok "For creators" en "Privacy": de privacy-tekst zegt "Nothing is sent to Dortus". Dat gaat over de add-on en klopt, maar wie net een model mailt kan even schrikken. | Niets nodig; eventueel in het blok "only if you choose to email it". | klein |
| C4 | Op 390 px niet bekeken (schermbeeld lukte niet goed op die breedte). | Bouwer kijkt zelf ook op telefoonbreedte na de stijlreparatie. | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld, dus geen blinde test nodig.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 4 | Tekst is sterk, maar op het scherm is de knop onzichtbaar als knop en de punten zijn haast niet te lezen (C1). Vergeleken met het eigen blok "Install" en de hero op dezelfde pagina, die in donker wel goed leesbaar zijn. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als tekst: ja, een persoonlijke proef op je eigen model haalt de grootste twijfel weg ("werkt het op mijn personage?"). |
| Zou Thijs er trots op zijn? | 5 | Niet met een knop die je niet ziet. Na C1 verwacht ik 8 of hoger. |

## Moet (blokkeert akkoord)
1. **Leesbaarheid en knop in de donkere band (C1, B5):** label, de drie punten en de knop zijn op 1280 px nauwelijks te zien; `btn-primary` is donker op donker. Maak het blok een lichte `band` of gebruik in `band-deep` klassen met een donkere variant (`btn-light`, gewone `p` of `.rows`). Daarna een schermbeeld bekijken (breed en 390 px).
2. **Mailto-body volledig coderen (A5):** spaties als `%20` (en bij voorkeur `,` `:` `(` `)` ook), bijvoorbeeld `body=Hi%20Thijs%2C%0D%0A%0D%0AMy%20character%20(attached%2C%20or%20a%20download%20link)%3A%0D%0A%0D%0AWhat%20I%20want%20to%20make%20with%20it%3A%0D%0A`. Onderwerp `Pro%20demo` blijft zo.
3. **Wisregel op de kaart (B2):** zet bij "Wie doet wat" dat het model na het antwoord gewist wordt (zoals bij de kitdienst), zodat "we only use it for your demo and never share it" waar blijft.

## Kan (mag later)
1. "are fine" vervangen door "are welcome" (A4), want Meshy- en Mixamo-modellen krijgen in onze proeven vaak maar een paar gewrichten.
2. GLB toevoegen aan de formaten ("an FBX, GLB, .blend or VRM"), want Meshy en Tripo leveren vaak GLB (A3).
3. In de werkwijze op de kaart: de agent die de demo draait kijkt zelf naar de beelden op losse stukken, want het paneel meldde het losse onderbeen bij de Mixamo-koper niet (bevindingen punt 1). Anders sturen we een koper een beeld met een fout die we niet noemen.
4. Bestaand, buiten deze wijziging: ook de privacy-tekst in de donkere band is erg zwak van kleur (`.prose` in `band-deep`); het blok "Install" laat zien hoe het wel leesbaar kan.

## Nakeuring (2026-12-11, zelfde keurder, alleen Moet 1 tot 3 en Kan 1 tot 3)
Wat ik keurde: werkkopie tak `pro-demo` (`git diff`), de kaart, en de schermbeelden `pd-blok.png` (1280 px) en `pd-blok-smal.png` (smal) in de scratchpad, zelf bekeken.
Akkoord: ja

| # | Punt | Uitslag |
|---|---|---|
| Moet 1 | Blok is nu een lichte `band` met lijn erboven (`var(--line)` bestaat in `styles.css`). Label, punten en knop goed leesbaar; de knop is een echte donkere knop, gelijk aan "Become an affiliate" eronder. Smal staan knop en kleine regel netjes onder elkaar. Rechts afgekapte tekst op het smalle beeld komt ook bij het bestaande creators-blok voor, dus de headless-breedte, niet het blok. | opgelost |
| Moet 2 | Body nu `Hi%20Thijs%2C%0D%0A%0D%0AMy%20character%20%28attached%2C%20or%20a%20download%20link%29%3A%0D%0A%0D%0AWhat%20I%20want%20to%20make%20with%20it%3A%0D%0A`, onderwerp `Pro%20demo`, `&amp;` ertussen. Volledig gecodeerd. | opgelost |
| Moet 3 | Kaart r. 31: model wordt na het antwoord gewist. | opgelost |
| Kan 1 | "are welcome" staat op site en kaart. | gedaan |
| Kan 2 | "FBX, GLB, .blend or VRM" op site en kaart. | gedaan |
| Kan 3 | Kaart r. 30: agent kijkt zelf naar losse stukken en noemt wat hij ziet. | gedaan |

Cijfers deel C na reparatie: 8, 8, 8. Over: de zin voor itch en Gumroad was al goed. Kan 4 (privacy-tekst zwak in de donkere band) blijft open, buiten dit blok. Op een echte telefoon nog één keer kijken na live zetten (curl plus oog).
