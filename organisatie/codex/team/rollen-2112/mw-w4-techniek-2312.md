# MW W4 · Techniek voor een printprogramma in de browser · wo 23 dec 2026 · niets gebouwd of geplaatst
**Uitslag: het kan zonder server en zonder vaste kosten, en ongeveer de helft ligt er al (GOK).** De beste vondst: een sleutelhangermaker met naam, twee kleuren als losse STL's en een keurder-ja van 9 dec. Hij ging nooit live (dortus.com/tools/keychain/ geeft 404, GEZIEN). **Eerste versie: een beweegbare naam**, letters op schakels met een scharnier ertussen. Tandwielen (Spin Name, G8) kunnen later: daar hebben we geen regel code voor. Of er al gratis beweegbare namen zijn, heb ik niet gekeken.
**De rem is niet de code maar een echte print**, plus de AI-vraag uit `mw-w2-regels-2312.md`.
Alles GEZIEN in code, eigen test of openbare pagina, tenzij er iets anders staat.

## 1. Wat we hebben
"Rekenproef" = in Node of Chromium nagerekend. Niets hieronder is door ons geprint.
| Onderdeel | Browser? | Getest | Omzetten |
|---|---|---|---|
| **Sleutelhanger met naam** (tak `webtool-keychain`, ook in `webtool-alles-live`) | ja | 33 van 33 bestanden dicht, keurder ja; vandaag 6 namen, ook met accenten: elk 0,14 tot 0,33 s, 0 foute randen | klein: basis van versie 1 |
| **Tekst op of in een STL** (tak `webtool-text`) | ja | 15 van 15 dicht, keurder ja | geen, zelfde lettercode |
| **Scharnierdoos** (live, `tools/hinge-box`) | ja | vandaag 0 tot 180 graden per graad, speling 0,15 / 0,3 / 0,5: overlap 0, vanaf 10 graden overal minstens de speling | klein; patroon voor bouwen, draaien en meten |
| **Kogelgewricht in eigen STL** (live, `tools/joint`) | ja | 16 richtingen: vrij tot 30 graden, stopt daarna, kogel blijft vast | klein, wel handwerk per snede |
| **Scharnier met eindstop, kogel, teststrip** (`producten/makerworld-gewrichten`, OpenSCAD) | nee, draait in MakerLab | dicht bij alle uitersten, stop klopt op ongeveer 1 graad | **middel: het scharnier overschrijven naar JavaScript** |
| Knippen, pennen, passingsblok, spiegelen, wegen (live) | ja | zwaard en helm dicht, 0 platte driehoeken | geen |
| Schroefdraad, hol maken, foto als lamp (takken) | ja | rekenproeven goed | later, als extra |
| 3MF schrijven in de webknipper (`tools/split/formats.js`) | ja | schoon: 0 platte driehoeken, lib3mf leest hem | klein: kleur ontbreekt (punt 4) |
| Dummy 13-klemmen | nee, kant-en-klare STL's | overlap nagerekend | niet gebruiken: vorm van een ander |
| Click Joints, Click Cuts (Blender) | nee, vast aan Blender | uitgebreid | niet omzetten; alleen maten en lessen |

**De bekende 3MF-fout zit alleen in de Blender-code** (`drie_mf.py`), niet in de webcode (`m47-3mf-2312.md`). Neem dat bestand dus niet over.

## 2. Mag het in een betaald programma?
- **Eigen webcode:** ja. Geschreven voor Dortus, geen licentiebestand gevonden. GPL op onze add-ons bindt anderen, niet de eigenaar, zolang er geen code van buiten in zit. De webcode is apart geschreven en neemt alleen maten over. Laat Thijs bevestigen dat niemand van buiten meeschreef (de webtools staan in git alleen op naam van Claude). Of je kopiëren van zulke code juridisch kunt tegenhouden, is onzeker.
- **Bibliotheken:** manifold-3d Apache-2.0, three.js MIT, opentype.js MIT, letter Poppins OFL. Betaald gebruik mag; licentieteksten meeleveren.
- **Liever niet:** OpenSCAD zelf in de pagina (GPL). Overschrijven is schoner.
- **Dummy 13:** CC BY met naamsvermelding; de MakerWorld-kopie is niet-commercieel. Niet nodig.
- **Let op:** de site-repo is openbaar. Betaalde code hoort in een aparte besloten repo, en codes van kopers nooit in git.

## 3. Opzet
1. **Eén gewone webpagina, alles op het apparaat van de koper.** Manifold (0,54 MB) rekent in een aparte werker, zodat het scherm niet hapert. Bibliotheken zelf meeleveren in plaats van via jsdelivr, versie vastzetten op 3.5.4 (4.0.0 is er, niet getest).
2. **Rekenkern los van de pagina:** `ontwerp(instellingen)` geeft delen, kleuren, assen en toegestane hoeken. Dezelfde kern draait in de test, het voorbeeld en de download. Een volgend product is dan een nieuwe module.
3. **3D-voorbeeld** met three.js: een schuif beweegt de schakels om precies dezelfde assen als de test.
4. **Letters:** Poppins kent Şükrü en Łukasz, maar geen Russisch, Japans of Arabisch; nu komen er zonder melding verkeerde blokjes uit. Versie 1 weigert die tekens met uitleg. Later een Noto-letter erbij.
5. **Maat vast vóór de download.** Verkleinen in de slicer verkleint ook de speling. Een [forumgebruiker](https://forum.bambulab.com/t/stl-models-into-articulated-prints-flexyslicestl/259062) vroeg FlexySliceSTL precies dit. Dus: maat in de pagina kiezen, speling blijft in mm.

## 4. Kleur in 3MF voor Bambu Studio (broncode Bambu Studio gelezen, niet geopend in het programma)
- Schrijf een **gewone 3MF met `m:colorgroup`**, voorvoegsel letterlijk `m`, en geef elk deel `pid` en `pindex`. Gevonden in alle 8 gecontroleerde versies van 2.8.1 (14 jul) tot 2.9.2 (8 dec). `basematerials` pas vanaf 2.9.1 (3 nov): niet gebruiken.
- Zet plaat en letters als **onderdelen in één object**. Als losse objecten kunnen de letters naar het bed zakken.
- **Niet doen alsof het bestand van Bambu Studio komt.** Gevolg: de koper ziet "not from Bambu Lab, load geometry data and color data only". Zet dat in de uitleg.
- Weiger de download bij platte driehoeken, open randen of een verkeerd aantal delen, geteld ná afronden. Altijd ook STL per kleur als reserve.
- Tot Bambu Studio hem echt heeft geopend en gesneden, beloven we alleen STL.

## 5. Toegangscodes
| Weg | Kosten | Voor wie | Zwak punt |
|---|---|---|---|
| **Gumroad-code** (werkt al, `pro.js`; antwoord aan de browser vandaag toegestaan) | alleen Gumroad-deel per verkoop | kopers na de actie | werkt niet voor MakerWorld-steuners |
| **Lijst met vingerafdrukken**: willekeurige codes, op de site staat alleen SHA-256 | €0 | MakerWorld-steuners | code delen kan; intrekken = regel weghalen |
| Cloudflare Worker, gratis 100.000 aanvragen per dag | €0 | pas bij misbruik | extra onderhoud en account |

**Advies:** beide eerste wegen, één invoerveld. Begin met één code per trede in het bericht voor steuners; [City Model](https://makerworld.com/en/crowdfunding/413-city-model-3d-map-generator) doet dat ook (DERDEN). Proberen en draaien gratis, downloaden met code. Eerlijk: wie JavaScript kent, komt eromheen.

## 6. Bewijzen dat het past, zonder printer
Elke combinatie van uiterste maat, speling en naamlengte moet slagen: (1) dicht en juist aantal losse delen; (2) per graad bewegen: overlap 0; (3) overal minstens de gekozen speling; (4) voorbij de stop botst het wél; (5) uit elkaar trekken in alle richtingen botst; (6) alles 0,1 mm dikker en de eerste lagen 0,2 mm breder: nog steeds los; (7) snijden met 0,4 mm spuitmond en per laag kijken of de lijnen van twee delen elkaar niet raken; (8) wanden minstens 1,2 mm, geen overhang onder 45 graden. **Plus een expres fout model dat moet zakken.** Punt 1 tot 5 kunnen we al, 6 tot 8 zijn nieuw. De draaiproef van de doos duurde 2,6 tot 3,4 seconden: die hoort in de test, niet in de download.
**Niet te bewijzen zonder print:** of het vastplakt, hoe soepel het draait, of het breekt of slijt, of de eerste laag houdt, hoe kleuren eruitzien, en verschil per printer en filament.
**Zo lossen anderen het op:** FlexySliceSTL schrijft dat het met echte prints is getest en toont een foto naast de render. Een maker [zonder meerkleurenprinter](https://forum.bambulab.com/t/photo-to-cartoon-3d-printing-would-you-use-it-testers-needed/261192) vroeg 17 okt om testprinters; op 22 en 23 okt boden twee mensen zich aan. Wij: drie tot vijf testers met verschillende printers, elk een teststrip met vijf spelingen plus één naam, terug: foto, filmpje, printer, filament, beste speling. Eerst onze codehouders. De oproep plaatst de hoofdchat.

## 7. Bouwplan
Basis voor de tijd: onze tekstmaker en sleutelhangermaker werden op 8 dec een uur na elkaar vastgelegd (18:18 en 19:17). Het bouwen is dus agentwerk van uren (GOK); de testers bepalen de kalender.
| Dag | Werk | Klaar als |
|---|---|---|
| 1 | Besloten repo, sleutelhangercode erin, scharnier uit de .scad naar JavaScript, naam op schakels, 3D-schuif, STL | tien namen van 2 tot 12 letters halen test 1 tot 5; Emma beweegt op het scherm |
| 2 | Kleur-3MF, test 6 tot 8, Bambu Studio op de HP, weigeringen bij vreemde tekens en te kleine maat | 3MF opent met twee kleuren, zelfde lagen als de STL, fout model zakt |
| 3 | Codes, telefoon en laptop, aparte keuring, teststrip, pakket voor testers | keurder ja; hoofdchat kan de oproep plaatsen |
| 4 tot 10 | Testers printen (wachttijd van mensen, GOK); wij passen speling en maat aan | **ja:** bij minstens 3 van 5 beweegt elke schakel zonder gereedschap. **Nee:** anders scharnier wijzigen, één tweede ronde |
| 11 | Foto's en filmpje van testers met hun toestemming, pagina voor de aanvraag | Thijs besluit over AI-melding en aanvraag |

**Stoppen na dag 2** als korte namen (2 of 3 letters) er niet leuk uitzien of kleur-3MF niet opent. **Eerst nodig van Thijs:** ja of nee op de openbare AI-melding. Dag 1 en 2 kunnen zonder dat antwoord, want het programma kan ook via Gumroad verkocht worden; verwacht daar zonder MakerWorld weinig van (Split Pro: 0 verkocht, G8).
