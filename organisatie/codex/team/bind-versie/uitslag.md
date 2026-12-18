# Click Bind: welke versie levert elk aanbod (BIND-VERSIE-1712)

Gecontroleerd vr 18 dec 2026 12:42 NL door bind-versie (Claude). Niets gekocht, niets geplaatst, niet ingelogd. Pagina's met curl, manifesten met Python `zipfile` uit `producten/bind-to-rig/dist/`.

## Uitslag per aanbod

| Aanbod | Winkel | Versie op de pagina | Versie in zip of manifest | Bron | Zeker |
|---|---|---|---|---|---|
| Click Bind los | Gumroad `clickbind` | 0.2.3 ("Click Bind 0.2.3 as a Blender extension ZIP", regel "Version 0.2.3") | 0.2.3 | pagina curl 200; log `commercie/geplaatst.md` 16 dec 17:17 ("alleen click_bind-0.2.3.zip"); repo-zip `click_bind-0.2.3.zip` manifest `version = "0.2.3"`, sha256 begint met 3292d7e4a3a3, commit 474b45de91 om 17:14, 3 minuten voor de upload; openbare pagina-JSON `file_summaries` geeft 1 ZIP van 39758 bytes, precies de grootte van de repo-zip 0.2.3 (0.2.2 is 36741) | pagina GEZIEN, manifest repo-zip GEZIEN, geleverd bestand GOK (alleen het logboek, de download zit achter de aankoop: BLOKKADE) |
| Pose & Print Bundle (Pro Personal + Bind) | Gumroad `pose-and-print-bundle` | geen versienummer; tekst zegt "we have not tested Mixamo, Meshy or Tripo models with it yet" | zelfde product als de losse Bind | `bundle_products` in de pagina bevat product-id `OxrCkWRdsLxX9Sl-9TksVw==`, gelijk aan het id van `clickbind` (GEZIEN). Gumroad levert in een bundel de inhoud van de opgenomen producten ([help 339](https://gumroad.com/help/article/339-product-bundles), DERDEN) | koppeling GEZIEN, dus 0.2.3 is GOK met sterke grond; download zelf BLOKKADE (aankoop) |
| Click Bind los | BOOTH 9410457 | 0.2.3 (■ 内容物 click_bind-0.2.3.zip, 最新：Version 0.2.3) | 0.2.3 | `.json` (■ 内容物) en html-pagina (最新：Version 0.2.3) curl 200; log 16 dec 17:17 ("0.2.3 aan, 0.2.2/0.2.1/0.2.0/0.1.0 uit, niet gewist") | pagina GEZIEN, geleverd bestand GOK (BOOTH toont bestanden pas na aankoop: BLOKKADE) |
| Click Bind los | Superhive `click-bind` | onbekend | volgens het log 0.1.0 | log 16 dec 09:35 "ingediend, status Pending, zip 0.1.0"; daarna steeds "nog Pending, bewerken kan niet"; repo-tekst `producten/bind-to-rig/winkel/tekst/superhive.md` zegt nog 0.1.0 en "We have not tested Mixamo, Meshy or Tripo"; de tekst in de wachtrij is de versie van 09:35 (commit 51ef93fe3d, "ten more free characters (KayKit ...) we have not checked their poses yet"), wat met zip 0.1.0 te veel belooft | BLOKKADE: pagina geeft 403 (Cloudflare "Just a moment"), status en zip alleen zichtbaar na inloggen. Als hij goedgekeurd is of wordt, levert hij 0.1.0: GOK uit het log |
| Bind-pagina dortus.com | dortus.com/click-bind/ (verwijst naar Gumroad, BOOTH en bundel) | 0.1.0 (`softwareVersion` en "Click Bind 0.1.0 as a Blender extension ZIP"); FAQ "not made for ... KayKit" en "We have not tested Mixamo, Meshy or Tripo"; de tekst in de wachtrij is de versie van 09:35 (commit 51ef93fe3d, "ten more free characters (KayKit ...) we have not checked their poses yet"), wat met zip 0.1.0 te veel belooft | n.v.t., de site levert zelf geen zip; alle drie de kooplinks leveren 0.2.3 (zie boven) | curl 200; bron `dortus-site/click-bind/index.html` regel 31, 168 en 180, gelijk aan de live pagina (laatste wijziging 80d6f6b) | GEZIEN |
| Jinxxy, ArtStation, itch.io, extensions.blender.org | | Bind staat er niet | | jinxxy.com/Dortus en dortus.itch.io zonder "click bind"; jinxxy.com/Dortus/click-bind en extensions.blender.org/add-ons/click-bind/ 404; zoeken op extensions.blender.org geeft andere add-ons; geen ArtStation-regel voor Bind in het log | GEZIEN (niet aanwezig) |

Alle vijf zips in de repo (0.1.0 tot en met 0.2.3) hebben een manifest dat klopt met de bestandsnaam (GEZIEN). Een eerdere 0.2.3-zip met 0.2.2 in het manifest is er niet meer.

## Waar het elkaar tegenspreekt

1. **dortus.com zegt 0.1.0 en "niet voor KayKit, niet getest op Mixamo"**, maar elke kooplink op die pagina levert 0.2.3, en de Gumroad-pagina zegt "works on KayKit (nine tested)" en "five characters with a Mixamo skeleton". De bezoeker die van de site komt leest dus het omgekeerde van wat hij koopt. GEZIEN.
2. **De bundeltekst** zegt "we have not tested Mixamo, Meshy or Tripo models with it yet", terwijl de bundel hetzelfde product levert als de losse pagina, die die tests wel beschrijft. GEZIEN.
3. **Superhive** staat (volgens het log) met 0.1.0 en de oude tekst in de wachtrij. Wordt hij goedgekeurd zonder aanpassing, dan krijgt een Superhive-koper een versie die KayKit laat rekken en de 0.2-fixes mist. Dit mist Codex helemaal. GOK op de huidige status, BLOKKADE op zien.
4. Gumroad en BOOTH spreken elkaar niet tegen: beide 0.2.3, beide dezelfde Mixamo- en KayKit-uitspraak. GEZIEN.

## Voorstel tekstcorrectie (niet geplaatst)

Eén bron: de Gumroad-FAQ van 0.2.3 (gekeurd 16 dec). Neem die letterlijk over, zodat er één versiegebonden testlijst is.

**A. dortus.com/click-bind/** (`dortus-site/click-bind/index.html`)
- regel 31: `"softwareVersion": "0.2.3"`
- regel 180: `Click Bind 0.2.3 as a Blender extension ZIP, GPL-3.0. It works offline. Bring your own character and rig.`
- regel 168, FAQ "Will it work on my model?", vervangen door:

> It is made for anime-style characters like VRoid avatars. On three VRoid sample avatars where Blender's Automatic Weights failed and left thousands of vertices without weight, Click Bind weighted every vertex and the raised arm and bent knee followed the rig. Check skirts, shoes and shoulders; you may still need some weight painting. Since version 0.2 it also works on KayKit characters built from separate rigid pieces: we tested nine, and the raised arm and bent knee followed the rig. Other low-poly kits are not tested yet. Scanned statues are not a fit. We tested five characters with a Mixamo skeleton, including one made in Meshy and one made in Tripo: results varied: a few small parts (belt pouches, a pointed ear) needed touch-up, and on one a jacket flap under the arm still stretches a little. You need a rig that already fits the character: Click Bind does not build the rig.

**B. Gumroad-bundel**, in de alinea "Every model is different", alleen deze bijzin vervangen:
- oud: `we have not tested Mixamo, Meshy or Tripo models with it yet.`
- nieuw: `on five characters with a Mixamo skeleton, including one made in Meshy and one made in Tripo, results varied and some small parts needed touch-up.`

**C. Superhive**: zodra bewerken kan, zip vervangen door `click_bind-0.2.3.zip` en de FAQ en "Download contents" gelijk maken aan A. Kan het eerder (indiening intrekken en opnieuw indienen met 0.2.3), dan is dat de veiligste weg; dat beslist de hoofdchat.

## Tegengas aan Codex

- **Codex' zin voor de site** ("We tested nine KayKit characters with separate rigid parts starting with version 0.2") klopt niet: de negen zijn ook op 0.1 getest (en faalden daar), en de zin laat weg dat het sinds 0.2 werkt. Neem de gekeurde Gumroad-zin over, niet een nieuwe derde versie.
- **Codex' bundelvoorstel** schrijft "examples made in Meshy and Tripo" (meervoud); het was één van elk. Ook "Some accessories and clothing still needed weight painting" is ruimer dan gemeten (riemtasjes, een puntoor, een jaspand). Zie B.
- **"De bestanden achter de betaaldrempel zijn onbekend"**: voor de bundel niet helemaal. De bundel wijst aantoonbaar naar hetzelfde product-id als de losse Bind, dus hij levert dezelfde bestanden. Het echte gat is Superhive, dat Codex niet noemt.
- **Keuzehulp** (`organisatie/codex/samenwerking/groei/bind.html`): "KayKit support starts with Click Bind 0.2" is juist voor Gumroad, bundel en BOOTH. Klopt niet zolang Superhive 0.1.0 zou leveren; de knop wijst naar Gumroad, dus voor deze proef geen probleem.

## Keuring

Na de keuring door de maker verwerkt: kan-punten 1 tot 4 (jaspand, bestandsgrootte, Superhive-wachtrijtekst, BOOTH-bron). Kan-punt 5 (keuzehulp) is aan Codex.

# Keuring Click Bind versie per aanbod en tekstcorrectie, vr 18 dec 2026 12:44 NL, keurder bind-versie-keur (Claude)
Wat ik keurde: dit bestand (tabel, tegenspraak, voorstel A/B/C, tegengas), `organisatie/codex/samenwerking/groei/bind.patch`, `onderzoek.md` regel 95 tot 104, `bind.html` functie `advise`. Zelf nagekeken met curl (Gumroad clickbind en bundel 200, dortus.com/click-bind/ 200, BOOTH .json en html 200, Superhive 403), Python `zipfile` op alle vijf zips, `commercie/geplaatst.md` regels 840 tot 873, bron `dortus-site/click-bind/index.html` (80d6f6b).
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Gumroad clickbind: "Click Bind 0.2.3 as a Blender extension ZIP" en "Version 0.2.3" staan er; product-id `OxrCkWRdsLxX9Sl-9TksVw==`. Klopt met de tabel. | feit, GEZIEN | hoog | |
| 2 | Extra bewijs dat de tabel mist: de openbare pagina-JSON van clickbind geeft `file_summaries` 1 ZIP van precies 39758 bytes. De repo-zip `click_bind-0.2.3.zip` is ook precies 39758 bytes (0.2.2 is 36741, 0.2.1 34489). Het geleverde bestand is dus vrijwel zeker de 0.2.3-zip. "Geleverd bestand GOK" mag sterker: GEZIEN op grootte, inhoud zelf blijft BLOKKADE. | feit | hoog | testaankoop (kost geld, niet doen) |
| 3 | Bundel: `bundle_products` bevat Click Joints Pro (variant Personal) en hetzelfde Bind-id als clickbind. Bundeltekst zegt nog "we have not tested Mixamo, Meshy or Tripo models with it yet". Klopt met de tabel; GOK met sterke grond is het juiste label. | feit | hoog | |
| 4 | BOOTH: `.json` bevat "内容物 click_bind-0.2.3.zip" en de 0.2-zinnen over KayKit en Mixamo. "最新：Version 0.2.3" staat in de html-pagina, niet in de `.json` (in de `.json` geen enkel "Version"). Versie klopt, alleen de bronkolom is iets onnauwkeurig. | feit | hoog | |
| 5 | dortus.com: `softwareVersion` 0.1.0, "Click Bind 0.1.0 as a Blender extension ZIP", FAQ "not made for ... KayKit" en "We have not tested Mixamo, Meshy or Tripo characters". Bron regel 31, 168 en 180 gelijk aan live. Tegenspraak 1 klopt. | feit, GEZIEN | hoog | |
| 6 | Superhive: 403, dus BLOKKADE terecht. Log 09:35 zegt zip 0.1.0, daarna tot 17:17 steeds "nog Pending". Kanttekening: de ingediende tekst is de versie van 09:35 (commit 51ef93fe3d), niet de huidige repo-tekst. Die oude tekst zei "every vertex got a weight ... on ten more free characters (KayKit and an early VRoid sample); we have not checked their poses yet". Met zip 0.1.0 is dat erger dan het bestand beschrijft: 0.1.0 laat KayKit rekken. Punt C dekt de oplossing, maar de beschrijving "repo-tekst zegt nog 0.1.0" is niet de tekst die in de wachtrij staat. | feit (log en git), status nu GOK | hoog op de tekst, laag op de status | inloggen bij Superhive door de hoofdchat |
| 7 | Jinxxy, itch, extensions.blender.org: niet zelf nagelopen, geen reden tot twijfel. | vermoeden | midden | |
| 8 | GEZIEN/GOK/BLOKKADE per regel: juist toegepast. | feit | hoog | |

### Tekstcorrectie A, B, C tegen de gekeurde Gumroad-tekst 0.2.3
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 9 | A: "Since version 0.2 it also works on KayKit ... we tested nine, and the raised arm and bent knee followed the rig" staat zo op Gumroad. "Other low-poly kits are not tested yet. Scanned statues are not a fit." ook. Gedekt. | feit | hoog |
| 10 | A: "We tested five characters with a Mixamo skeleton, including one made in Meshy and one made in Tripo: results varied" gedekt. Maar "some small parts (belt pouches, a pointed ear, a jacket flap) needed touch-up" klopt niet helemaal: Gumroad zegt dat de jaspand onder de arm sinds 0.2.3 "still stretches a little". Dat is een rest-fout die blijft, geen geteste handmatige reparatie. Klein, maar het voorstel belooft "letterlijk overnemen". | feit | hoog |
| 11 | A: regel 31 en 180 naar 0.2.3: juist. | feit | hoog |
| 12 | B: bijzin past in de zin en is gedekt (vijf, één Meshy, één Tripo, wisselend, kleine delen). Geen nieuwe belofte. | feit | hoog |
| 13 | C: juiste aanpak; intrekken en opnieuw indienen is een besluit voor de hoofdchat, terecht daar gelaten. | feit | hoog |
| 14 | Tegengas aan Codex terecht: patch-zin "We tested nine KayKit characters ... starting with version 0.2" is onjuist (ook op 0.1 getest en daar mislukt) en zegt niet dat het werkt; "examples made in Meshy and Tripo" suggereert meer dan één van elk; "Some accessories and clothing still needed corrections" is ruimer dan gemeten. De patch laat ook "Other low-poly kits are not tested yet" weg en maakt "not a fit" zachter ("poor fit"). Codex' bundelzin "A successful bind does not guarantee that Click Joints Pro can place every joint" is wel een eerlijke toevoeging; mag later, hoort niet bij deze versiecorrectie. | feit | hoog |

### Keuzehulp `bind.html`, functie `advise`
| # | Geval | Titel en tekst | Knop | Klopt met 0.2.3 op Gumroad? |
|---|---|---|---|---|
| 15 | (a) rig=yes, issue=fail, mesh=kit, risk=clear | "An option if the free steps fail"; "Check the download version first. KayKit support starts with Click Bind 0.2. Older builds can stretch rigid parts." plus de vaste alinea over tijdelijk oppervlak en "You may still need to paint weights." | ja, naar Gumroad clickbind | Ja. Gumroad levert 0.2.3 en zegt "Since version 0.2 it also works on KayKit ... nine tested". Geen garantie, geen fout koopadvies. "Check the download version first" is voor een koper vaag (hij kan pas na aankoop kijken), maar de Gumroad-pagina noemt 0.2.3 zelf. |
| 16 | (b) rig=yes, issue=fail, mesh=mix, risk=clear | zelfde titel; "Results on Mixamo rigs varied. Small accessories and jacket flaps can still stretch." plus dezelfde alinea | ja, naar Gumroad clickbind | Ja. Precies wat Gumroad zegt (twee goed, twee kleine delen, één jaspand rekt nog wat). Eerlijk, geen garantie. |
| 17 | (c) rig=no (rest willekeurig) | "Start with the skeleton"; "In the rest pose, check whether the elbow and knee bones line up with the model. Click Bind needs an existing fitted rig. It cannot build one." | nee (`more` en `buy` verborgen) | Ja. Gumroad: "Click Bind does not build the rig for you." Terecht geen koopknop. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Niets geplaatst, niets gekocht, niet ingelogd. | feit | hoog | 4, 1 |
| 2 | Geen persoonsgegevens. Eén naam van een derde (Jim Thacker) staat in het log, niet in dit bestand. | feit | hoog | 2 |
| 3 | Geen gedachtestreepjes in bestand en voorstellen (grep op lang en half streepje: 0). | feit | hoog | 8 |
| 4 | Geen AI in titels; "made in Meshy / Tripo" als soort model van de klant mag. | feit | hoog | 5 |
| 5 | Elke uitspraak met GEZIEN, GOK, DERDEN (met link) of BLOKKADE. | feit | hoog | 5 |

## Deel C: is het goed genoeg?
Klantgerichte tekst A en B, naast de eigen gekeurde Gumroad-pagina clickbind (de lat voor deze tekst) en de Superhive-pagina van Auto-Rig Pro (https://superhivemarket.com/products/auto-rig-pro), die geen testlijst per modelsoort geeft.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Concreet (aantallen, welke delen), één versie overal. Eerlijker en preciezer dan Auto-Rig Pro. Eén slordigheid: de jaspand (punt 10). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Een KayKit- of Mixamo-bezoeker leest nu dat het werkt en waar het misgaat, in plaats van "niet voor jou". Dat haalt een onterechte afhaker weg. |
| Zou Thijs er trots op zijn? | 8 | Lost een echte tegenspraak op die kopers van de site in de war bracht, zonder iets te beloven wat niet getest is. |

## Moet (blokkeert akkoord) / Kan (mag later)
Moet: geen.
Kan:
1. A en C: jaspand niet onder "needed touch-up" zetten. Neem Gumroad over: "...a few small parts (belt pouches, a pointed ear) needed touch-up, and on one a jacket flap under the arm still stretches a little."
2. Tabel Gumroad: noem de gelijke bestandsgrootte (39758 bytes, punt 2) als bewijs bij "geleverd bestand".
3. Superhive: noteer dat de tekst in de wachtrij de 09:35-tekst is ("ten more free characters (KayKit ...)"), niet de repo-tekst, en neem dat mee als reden om in te trekken en opnieuw in te dienen.
4. BOOTH bronkolom: "最新：Version 0.2.3" komt uit de html-pagina, niet uit de `.json`.
5. Keuzehulp geval (a): "Check the download version first" vervangen door iets wat een koper kan doen, bijvoorbeeld "The Gumroad download is version 0.2.3."
