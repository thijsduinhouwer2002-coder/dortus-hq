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
