# Keuring outreach reply-first ronde 2, 10 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-10-outreach-ronde2.md` (4 Engelstalige eerste mails, Click Joints)
Getoetst aan: masterplan deel 4.1 (regels 55 tot 63), `organisatie/lat/click-joints-pro.md`, `commercie/onderzoek/2026-12-10-feiten-masterplan.md`, CLAUDE.md regel 4 en 5. Alles hieronder met curl gelezen op 10 dec 2026.
Akkoord: nee (mail 4 moet eruit; mail 1, 2 en 3 zijn akkoord en mogen zo de deur uit)

## Oordeel per mail
| # | Maker | Oordeel | Kort waarom |
|---|---|---|---|
| 1 | Alpha Nerd Tech | akkoord | Video, titel, datum (28 jun 2026), weergaven (15.229) en AlphaFox via Tripo tot echte print kloppen. Zakelijk adres staat onder "Business inquiries" in de beschrijving. |
| 2 | 3D Printscape | akkoord | Video, datum (15 sep 2026), weergaven (11.962) en het citaat "This started as a photo. Meshy AI built the model. Then I 3D printed it." kloppen. Contactpagina noemt het adres onder "Partnerships and project inquiries". |
| 3 | Hauke Scheer | akkoord | Site zegt letterlijk "professional action figure designer with more than 15 years of experience", "fully articulated action figures designed for both posing and display", eigen ontwerpen, maakt op bestelling, verkoopt exemplaren. Past goed bij Studio. |
| 4 | Eldritch Foundry | **niet versturen** | Hun grootste maat is 68 mm (2X, FAQ), gewone maat 34 mm. Onze eigen winkeltekst: werkt best vanaf ±200 mm, bij 150 mm zijn armen te dun voor een scharnier. "For your larger sizes it could be an extra option" klopt dus niet. Ze raden ook resin aan en leveren geen rig mee. |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle vier: geen link, geen prijs, geen bijlage; "reply and I'll send you a free Pro/Studio license"; ondertekening "Thijs, Dortus (dortus.com)". Voldoet aan het masterplan. | feit | hoog | tekst gelezen |
| A2 | Geen holle BJD-kanalen, display stand of swap faces genoemd; geen "even if you've never rigged anything"; Meshy/Tripo niet als geteste invoer genoemd. Goed ingekort. | feit | hoog | tekst naast sjabloon 3 en 4 |
| A3 | Productbeweringen (snap-fit kogels en scharnieren uit de rig, scharnier dat stopt waar de rig stopt, speling in mm, buigcheck in graden vóór print, commerciële licentie bij Studio) staan alle in de lat. Niets gaat verder. | feit | hoog | lat, tabel "Product" en "Ons voordeel" |
| A4 | Mail 4: maat past niet. Eldritch Foundry: "34mm heroic scale ... Our 2X size miniatures double sized (68mm)" (GEZIEN, https://eldritch-foundry.com/faq/). Onze tekst: "about 200 mm tall or more ... at 150 mm the arms are too thin for a hinge" (`producten/blender-gewrichten/winkel/plak-itchio.md` r. 68). De zin over "larger sizes" belooft iets wat niet werkt. | feit | hoog | FAQ van Eldritch Foundry |
| A5 | Mail 1 en 2 zeggen "takes a rigged character". Een Tripo- of Meshy-model is na genereren meestal niet gerigd; AlphaFox is een vos-mascotte (geen mensenrig). De mail zegt niet dat het met hun model werkt, dus geen onwaarheid, maar de kans is groot dat ze direct tegen "No rig found" aanlopen. | vermoeden | midden | AlphaFox in Blender openen, of hun antwoord afwachten |
| A6 | Mail 1: "Fun to see a channel mascot end up on a desk." De beschrijving zegt "all the way from AI generation to a real 3D print", niet "op een bureau". Klein, maar een detail dat ik niet kon zien. | feit (niet gezien) | midden | video bekijken |
| A7 | Mail 3: onderwerp "A question about the joints in your figures" belooft een vraag over zijn gewrichten die in de mail niet komt. "Instead of building every joint by hand" neemt aan dat hij met de hand in Blender werkt; zijn site noemt geen programma. | feit / vermoeden | midden | zijn antwoord |
| A8 | Alle drie de overblijvende kanalen zijn openbare, zakelijke contactplekken op de eigen site of in de videobeschrijving (Hauke: het adres op zijn eigen bedrijfssite als contact voor opdrachten; eenmanszaak). Geen adres in het repo-bestand. | feit | hoog | adressenbestand buiten de repo naast de pagina's gelegd |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens in het repo-bestand (alleen het bedrijfsadres van Dortus); `check.py` geeft "Controle openbare repo: OK". Voornamen staan als "[voornaam, staat bij Thijs]". | feit | hoog | regel 2 |
| B2 | Cijfers in het bestand (weergaven, datums) kloppen met de pagina's en zijn als GEZIEN gemerkt. | feit | hoog | regel 5 |
| B3 | Geen AI in titels of onderwerpregels, geen bewering dat wij printten of dat het klikt, geen "not print tested". "AI-generated characters" in de tekst gaat over het soort model van de ontvanger: mag. | feit | hoog | regel 5 |
| B4 | Klaargezet, niet verstuurd; versturen door de hoofdchat vanaf thijs@dortus.com, binnen 20 per dag, één herinnering na 5 dagen. | feit | hoog | regel 4 |
| B5 | Mail 4 belooft meer dan getest is ("beloof niet meer dan getest is"). | feit | hoog | regel 5 |
| B6 | Bestand bevat geen gedachtestreepjes in de Nederlandse tekst; de Engelse mails ook niet. | feit | hoog | regel 8 |

## Deel C: zou een ontvanger het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Mail 3 is het minst persoonlijk: hij herhaalt de verkoopzin van Hauke's eigen site, geen figuur bij naam. Zijn site toont er tientallen. | Noem één figuur, bijv. "The Coo" of "Glyptodor" (alt-teksten op zijn site), en waarom die je opviel. | klein |
| C2 | Mail 2: "Clear and to the point." is een leeg compliment. | Eén echt detail uit de video (wat werd er geprint, welke printer) in plaats van het compliment. | klein |
| C3 | Mail 1 en 2: wie een ongerigd AI-model heeft, leest "rigged" en haakt af. | Halve zin erbij: "a rigged character (or you click the knee on a plain mesh)", wat de lat toestaat (6 presets / cursor op knie). | klein |
| C4 | Mail 3: onderwerp wekt een vraag die niet komt. | Onderwerp als "Joints for your next custom figure?" of stel de vraag echt ("how do you build the joints now?"). | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Op niveau van een goede reply-first mail (kort, één echt detail, één vraag, geen druk)? | mail 1: 8, mail 2: 8, mail 3: 8, mail 4: 3 | Vergeleken met masterplan sjabloon 3 en 4: korter en eerlijker. Mail 4 valt door de maat. |
| Zou ik als maker antwoorden? | mail 1: 8, mail 2: 8, mail 3: 8, mail 4: 4 | 1 en 2 raken hun eigen onderwerp (AI-model dat als stijf beeld uit de printer komt). 3 is relevant voor zijn vak, Studio is de juiste licentie. 4: een miniaturenbedrijf ziet direct dat 34 tot 68 mm niet kan. |
| Zou Thijs er trots op zijn? | 1 tot 3: 8, mail 4: 3 | Rustig, persoonlijk, niets overdreven. Mail 4 zou ons als niet-weters neerzetten bij een bedrijf. |

## Moet (blokkeert akkoord)
1. **Mail 4 (Eldritch Foundry) niet versturen.** Hun grootste maat is 68 mm, onze gewrichten werken pas goed rond 200 mm; de zin "for your larger sizes it could be an extra option" klopt niet. Schrappen, of vervangen door een maker met figuren van 150 mm of groter (en dan opnieuw keuren).

Na het schrappen van mail 4 zijn mail 1, 2 en 3 akkoord en mag de hoofdchat ze versturen.

## Kan (mag later, maakt het beter)
1. Mail 3: noem één figuur bij naam (C1) en maak het onderwerp eerlijk (C4).
2. Mail 1 en 2: halve zin over de route zonder rig (C3), zodat een ongerigd Tripo- of Meshy-model niet direct afvalt.
3. Mail 1: "end up on a desk" vervangen door "end up as a real print" (A6), tenzij iemand het bureau in de video zag.
4. Mail 2: leeg compliment vervangen door een echt detail (C2).

## Nakeuring (10 dec 2026, zelfde keurder, één keer)
Wat ik keurde: de nieuwe versie van `commercie/plaatsrij/2026-12-10-outreach-ronde2.md` (mail 1 tot 3 aangepast, mail 4 eruit, mail 5 tot 9 nieuw). Alles met curl gelezen op 10 dec; VRoid Hub alleen via de API.
Akkoord: nee (alleen mail 6; de andere zeven zijn akkoord)

| # | Maker | Akkoord | Wat ik zag |
|---|---|---|---|
| 1 | Alpha Nerd Tech | ja | Kan-punten verwerkt. Route zonder rig ("a plain mesh where you click the joints yourself") valt binnen de lat (cursor op knie, presets). Kleine kan: "real print" staat nu twee keer achter elkaar; de tweede zin kan weg. |
| 2 | 3D Printscape | ja | Leeg compliment weg, route zonder rig erbij. Spatie aan het eind van regel 39 is onschuldig. |
| 3 | Hauke Scheer | ja | "The Coo" en "Glyptodor" staan als prototypes in de galerij op zijn site (alt-teksten). Onderwerp nu eerlijk. |
| 4 | Eldritch Foundry | n.v.t. | Geschrapt, ook in het adressenbestand. Goed. |
| 5 | meetme_ 3D | ja | VGen-pagina heet "Uriel's Custom 3D Model" ("Uriel Judge, made for VRM, Warudo"). Carrd: "Creating 1:1 3D models for vtubing & vrchat", $700+, Magica Cloth 2, ARKit Blendshapes, levert een Blender-bestand. Alles in de mail klopt. Kanaal: adres onder CONTACT op de commissiepagina, openbaar en voor opdrachten. Let op (kan, besluit hoofdchat): de prijslijst biedt ook NSFW-uitbreidingen aan; een Studio-licentie maakt het verkopen van zulke prints mogelijk. Geen regel verbiedt het, wel iets om bewust te kiezen. |
| 6 | Bunnairry | **nee** | Ghosty is een lakenspook: ronde body, losse handbolletjes, geen ellebogen of knieën (hoofdbeeld van de Gumroad-pagina zelf bekeken; tekst: "Floaty and stretchy physbone body"). Precies dat figuur kan geen beweegbare print met scharnieren worden, en de mail zet het juist in het onderwerp ("Ghosty as a poseable 3D print?"). De pagina staat ook op "(UNDER MAINTENANCE)". De maker zelf past wel: carrd toont avatars vanaf nul ($900+), modelleren, rigging, Blender. |
| 7 | fuku368 | ja | VRoid Hub API: model "fuku (oc)", tags OC, girl, white_hair, fox_ears, fox_tail, gepubliceerd 11 dec 2025, niet R15/R18. Carrd: VRoid op bestelling $30 tot $80, levert VRM + VROID "fully rigged". VRoid-zin ("official 3D print service (with pixivFACTORY) has ended, and it only made static figures anyway") valt precies binnen het feitenbestand (geen datum, geen "recently", en het mag gezegd worden dat het een vast beeldje was). Kanaal: "email" naast Discord op de commissiepagina; niet als zakelijk gelabeld maar wel de openbare plek om opdrachten te vragen. Acceptabel. |
| 8 | Chipiku | ja | Carrd: "A shy dog girl who likes to bake! Owning a bakery shop", "Bachelor of 3D & VFX", Maya en ZBrush, adres bij "for business inquiries". Mail is eerlijk dat er nog geen gerigd 3D-model is ("If she ever gets a rigged 3D or VRoid version"). "One button" klopt met de lat (Figure from rig, één knop als er een rig is). Kans op een ja is laag (geen 3D-model, geen Blender), maar de mail belooft niets wat niet bestaat. |
| 9 | Anyu | ja | VGen: "fruit bat Vtuber \| digital artist \| model artist \| emote artist \| Live2d rigger", item "Anyu's ANIMATED CHIBI BOOM!!". Commissiecarrd: "VROID models", base 200 euro, adres onder "send me an E-mail to". VRoid-zin ("VRoid's own 3D print service has ended") valt binnen het feitenbestand. |

**Vraag (b), rig en one button:** "reads a character's rig and places snap-fit ball joints and hinges" (6, 7) en "one button" (8) vallen binnen de lat: "Rig lezen, één knop voor heel figuur: ja" en VRoid is getest (CHANGELOG: AvatarSample_D, 9 van 9 gewrichten in Blender 5.2 en 5.3; in 4.2 kunnen er een paar overgeslagen worden, met reden in de lijst). Geen bewering gaat verder.

**Deel B (regels):** geen persoonsgegevens in het repo-bestand (aanhef "[voornaam, staat bij Thijs]", adressen alleen buiten de repo). Geen link, geen prijs, ondertekening klopt in alle mails. Geen concurrent bij naam. Acht mails, binnen 20 per dag.

### Moet (nakeuring)
1. **Mail 6 (Bunnairry): niet over Ghosty.** Ghosty heeft geen armen of benen met gewrichten; als poseerbare print kan het niet. Vervang het onderwerp en de eerste alinea door een humanoïde avatar die ze **zelf vanaf nul** maakten (niet een "Avatar Edit" op de basis van een ander, zoals Ember van FoxiPaws of Aria/Karasuma van BOOTH: daar ligt het recht bij de basismaker). Of noem hun werk in het algemeen ("your from-scratch avatars"). Daarna is mail 6 akkoord zonder nieuwe keuring, mits verder niets verandert.

### Kan (nakeuring)
1. Mail 1: de dubbele "real print" weghalen (tweede zin schrappen).
2. Mail 5: hoofdchat kiest bewust of een Studio-licentie naar een maker met NSFW-aanbod gaat; zo ja, niets aan de mail veranderen.
3. Mail 6: als er een avatar-edit van een ander als voorbeeld komt, liever een eigen ontwerp kiezen (zie moet-punt).
