# Meer halen uit Superhive, BOOTH en Blender Extensions (24 dec 2026)
STATUS: GEKEURD door een aparte keurder op 24 dec, zijn drie moet-punten zijn verwerkt, nakeuring: ja. Niets geplaatst. Voor de HP-chat, in Chrome.
GEZIEN = vannacht zelf gelezen, LOGBOEK = eigen repo, DERDEN = van een ander, GOK = schatting.

**Uitslag:** de winkelpagina's zijn deze week al flink aangepast en er lopen twee metingen. Nu alles tegelijk wijzigen maakt die metingen waardeloos. Daarom: Superhive tekst op 27 dec, BOOTH op 29 dec, Blender Extensions niets. **Verwacht 0 tot 1 extra verkoop per maand (GOK).** Het grote verschil met de goede verkopers zit niet in onze tekst, maar in films die duizenden mensen zien, beoordelingen en een klus waar meer vraag naar is.

**Eerst een correctie:** de meeste verkopen kwamen van Gumroad (7), daarna Superhive (4) en BOOTH (1) (LOGBOEK 22 dec). Blender Extensions verkoopt niets, dat is alleen de gratis versie.

| Datum | Winkel | Wat | Tijd |
|---|---|---|---|
| zo 27 dec, na 07:00 | Superhive Pro | eerst de meting van 28 dec doen (negen termen plus de lijst van 21 dec), dan pas de vier stukken tekst | 20 min |
| ma 28 dec | Superhive Pro | niets, de meting is op 27 dec al gedaan | 0 min |
| di 29 dec | BOOTH Pro | eerst meten, dan naam, tags, tekst en beelden | 45 min |
| zo 3 en 10 jan | Superhive Pro | alleen meten: titel | 10 min |
| na 10 jan | Superhive Pro | titel, tag of hoofdbeeld, maar één tegelijk | 15 min |

---
## 1. Superhive, Click Joints Pro
### Naast makers die wel verkopen
Verkoop, titel, tekst en prijs via Addon Radar, 23 dec (GEZIEN daar, dus DERDEN; afgerond naar beneden).

| | Wij | [Cleave](https://addonradar.com/addon/cleave/) 700+ | [CatPin](https://addonradar.com/addon/catpin/) 600+ | [Split-3DPrint](https://addonradar.com/addon/split-3dprint/) 500+ | [JointLab](https://addonradar.com/addon/jointlab-/) 20+ |
|---|---|---|---|---|---|
| Titel | zie onder | "Smart Model Split & Cut for 3D Printing with Connectors (...)" | "CatPin Blender add-on" | "Split-3DPrint" | "Articulated Joints & Multi-Part Tools for 3D Printing" |
| Prijs | $19 | $23 | $30, nu $19,50 | $22 | $65 |
| Categorie | Modeling | Modeling | Modeling | Modeling | Modeling |
| Beoordelingen | 0 | 6 | 5 | 4 | 3 |
| Belofte | een figuur dat beweegt | te groot model past op je printer | beeld in delen snijden | te groot model in stukken | gewrichten plaatsen |

**Wat ik eruit haal**
- **Titel verklaart weinig.** Twee van de drie grote verkopers hebben bijna alleen een naam. Voor zoeken telt de titel wel zwaar (DERDEN, Superhive-hulp).
- **Categorie en prijs zijn goed.** Niet aankomen.
- **Hun uitleg is een rijtje dingen die het doet.** Bij ons staat dat laag, en staan mislukte gewrichten al in het derde blokje. Eerlijk blijven moet, maar die uitslagen horen bij "Past het bij mijn figuur?", nog steeds voor de koopkeuze.
- **Losse gewrichten zijn een kleine markt:** JointLab 20+ voor $65, [Articulator](https://addonradar.com/addon/articulator---easy-figure-joint-generator/) 30+ voor $1, tegen honderden bij de snijders.

### Titel, tags, korte omschrijving en categorie: nu niets doen
De titel is op 23 dec om 19:59 gewisseld (LOGBOEK) en de categorie op 21 dec. Verander je nu nog iets, dan weten we straks niet wat hielp.
- **Titel nu:** `Click Joints Pro: 3D Print Your VRoid as an Articulated Action Figure with Ball Joints`
- **Meet op 3 en 10 jan ook het woord `poseable`.** Dat woord is uit de titel gehaald en we stonden er op 16 dec op plek 1.
- **Goed is:** `ball joint` op 3 of hoger en `articulated` op 12 of hoger (grenzen uit D31). `poseable` meet je met de hand, die staat niet in `zoekplek.csv`.
- **Alleen als `poseable` of `vroid` lager dan 5 staat, of `action figure` niet meer op 1:** zet deze titel, uit D31 en nog te keuren door Lotte of Daan: `Click Joints Pro: 3D Print Your VRoid as a Poseable, Articulated Action Figure (Ball Joints)`
- **Titel goed, maar `joints` op 10 jan nog lager dan 6:** ruil de tag `blender-addon` voor `joints`. Veel producten op Superhive zijn een Blender-add-on, dus die tag onderscheidt ons waarschijnlijk weinig (GOK). De tag `joints` ging er op 15 dec uit; op 16 dec stonden we nog op 6, op 19 dec op 11. Kijk eerst welke tags er echt staan, ik zag ze niet.

### Tekst: vier wijzigingen op zo 27 dec na 07:00
Dan moet je er toch in, want de kortingsregel moet weg. Deze tekst valt samen met de titelproef. Zakt of stijgt een plek op 3 of 10 jan, dan weten we niet zeker of het de titel of de tekst was. **Zoek steeds de oude tekst op en vervang alleen dat stuk.** Niet de hele pagina plakken: de 14-dagenbelofte staat live, maar niet in ons bestand. Staat een oud stuk er niet letterlijk zo, sla het over en meld het. Bewaar eerst een kopie van de huidige HTML.

**1. Kortingsregel weg**
Voor:
```html
<p><strong>30% off Personal and Studio through December 26.</strong></p>
```
Na: niets.

**2. Rijtje bovenaan.** Waarom: wie klikt, ziet meteen wat het doet, waar het ophoudt en dat je het gratis kunt laten proberen. Vijf nagespeelde testkopers uit de Gumroad-thread vonden dat de grenzen te laat stonden en noemden dat gratis proberen het sterkste punt. Dat zijn geen echte kopers.
Voor:
```html
<p>Click Joints Pro is a Blender add-on that turns your 3D character into a poseable figure you can 3D print.</p>
```
Na:
```html
<p>Click Joints Pro is a Blender add-on that turns your rigged 3D character into a poseable figure you can 3D print.</p>
<ul>
<li><strong>Reads your rig</strong> and places the joints in one click: ball joints and hinges.</li>
<li><strong>Hinges with a stop</strong>, so a knee or elbow with a hinge does not bend backwards.</li>
<li><strong>Shows the bend range</strong> in degrees, before you print.</li>
<li><strong>Makes small fit tests</strong>, so you can pick the clearance for your printer.</li>
<li><strong>Exports one STL per part</strong>, in millimetres.</li>
</ul>
<p>Results vary by model, and some joints may be skipped. On our nine-joint VRoid sample the shoulders tilt about 20°, the arms don't hang straight down, and faces come out coarser than on screen.</p>
<p><strong>Not sure about your character?</strong> Email us your rigged model first. You get pictures with the joints Pro placed, free. Details below.</p>
```

**3. Uitleg zonder uitslagen.** Waarom: de uitslagen verhuizen naar punt 4, ze verdwijnen niet.
Voor:
```html
<p>Pro reads the rig and places the joints in one click. On one VRoid sample avatar (30 cm, Blender 5.3) it placed 9 of 9 joints and made ten parts. On another, the one in our pictures, it placed 8 and skipped the neck, so the head stays fixed. On one buyer's Mixamo model it placed only the two elbows.</p>
```
Na:
```html
<p>One click cuts your character at the joints it can place, into separate parts to print and put together. How many joints fit depends on your model: see our test results under "Is it right for your character?".</p>
```

**4. Uitslagen bij de vraag of het past.**
Voor:
```html
<li><strong>Check first:</strong> some joints may be skipped, so check every joint before you print, even if you see no warning. Test one joint on your printer.</li>
```
Na:
```html
<li><strong>What we saw in tests:</strong> on one VRoid sample avatar (30 cm, Blender 5.3) Pro placed 9 of 9 joints and made ten parts. On another, the one in our pictures, it placed 8 and skipped the neck, so the head stays fixed. On one buyer's Mixamo model, Pro 1.2.24 placed 4 of 9: both elbows and both knees.</li>
<li><strong>Check first:</strong> some joints may be skipped, so check every joint before you print, even if you see no warning. Test one joint on your printer.</li>
```
"Alleen twee ellebogen" bij die koper was een oude meting. Met 1.2.24 waren het er vier (`architectuur.md`); dortus.com zegt dat al.
**Punt 3 en 4 horen bij elkaar:** plaats ze allebei of geen van beide.
**Controle, uitgelogd:** `30% off` 0 keer, `9 of 9 joints` 1 keer in de uitleg, de 14-dagenbelofte staat er nog, prijs $19 en $49.
**Terug:** de bewaarde HTML plakken.

### Eerste plaatje: pas na 10 jan, met een proef
Superhive raadt tekst op het plaatje af (DERDEN, [hulpartikel 41](https://support.blendermarket.com/article/41-how-to-upload-products), mogelijk oud). Bij ons staat er een kop op.
- **Voor:** `1e` met kop "Your character, made to pose."
- **Na:** hetzelfde beeld zonder kop, 2400x1200, figuren groter in het midden. Nog te maken op de HP, want de bronbeelden staan niet in de repo.
- Eerst de blinde test tegen het huidige beeld. Wint het niet, dan blijft het oude staan. `1e` won eerder zelf een blinde test, dus dit is geen zekerheid.

---
## 2. BOOTH, Click Joints Pro (9296907)
### Naast een maker die veel bewaard wordt
BOOTH toont geen verkopen, alleen hartjes. Hartjes zijn geen verkopen. GEZIEN 23 dec.

| | Wij | [まるふし](https://booth.pm/ja/items/9026417) |
|---|---|---|
| Hartjes | 19 | 683 |
| Prijs | ¥3.000 | vanaf ¥800 |
| Naam begint met | de techniek: VRoid en VRM omzetten | wat er met jouw avatar gebeurt |
| Gratis versie | in het eerste blok van de tekst | al in de naam |
| Beelden | 7 | 14 |
| Categorie | 3Dツール・システム | dezelfde |

Hun hulp werkt in VRChat en print niets. Het is dus een voorbeeld van goed uitleggen, geen directe concurrent.

### Wat er moet gebeuren, di 29 dec
Tot 29 dec loopt een zoekproef: **niets wijzigen vóór die meting.** Het volledige plan ligt klaar in `organisatie/codex/team/rollen-2112/m65-boothpro-2312.md`. Volg dat, met deze twee aanpassingen.

**Aanpassing 1, naam**
Voor (live):
```
VRoid・VRMアバターをフィギュア化｜3Dプリントで作る可動フィギュア【Blenderアドオン】Click Joints Pro
```
Na (76 tekens; M65 met "無料版あり", gratis versie beschikbaar, erbij):
```
うちの子を可動フィギュアに｜VRoid・VRMアバターをフィギュア化・3Dプリント【Blenderアドオン・無料版あり】Click Joints Pro
```
Weigert BOOTH de lengte: neem de naam uit M65. Zakt Pro na 7 dagen op twee of meer woorden meer dan 3 plekken: oude naam terug. De gratis versie zet je gewrichten een voor een; dat staat eerlijk op die pagina.

**Aanpassing 2, drie zinnen over uitslagen.** M65 en een ouder blad (`blender42-2212.md`, punt 21 en 22) wijzigen allebei dezelfde zinnen. Neem deze, dan klopt het in een keer:
| Voor (live) | Na |
|---|---|
| `VRoidのサンプルアバター（高さ30 cm）では、9か所すべてに関節が入りました。` | `VRoidのサンプルアバターでは、1体は9か所すべて（高さ30 cm、Blender 5.3）、別の1体は首を除く8か所に関節が入りました。` |
| `VRoidのサンプルアバターでは9か所すべて、` | `VRoidのサンプルアバターでは、1体は9か所すべて（Blender 5.3）、別の1体は首を除く8か所、` |
| `ある購入者の方の Mixamo モデルでは両ひじの2か所でした。` | `ある購入者の方の Mixamo モデルでは、Pro 1.2.24で9か所中4か所（両ひじと両ひざ）でした。` |

**Eerste zinnen (uit M65, blok A)**
Voor: `自分のVRoidキャラを、ポーズを変えられるフィギュアに。` en daarna `腕を上げたり、ひざを曲げたり、首をかしげたり。`
Na: `画面の中の「うちの子」を、机の上でポーズを変えられるフィギュアに。` en daarna `腕を上げたり、ひざを曲げたり。`
Het hoofd schuin houden gaat eruit, want bij het figuur op onze beelden zit de nek vast.

**Tags, beelden en controle:** M65 deel 3, 5 en 7. **Eerste plaatje:** `1e-ja`, na de blinde test tegen `3-ja` en het huidige beeld.
**Open punt:** geen Japanse lezer heeft de teksten gezien. Dat kan ik hier niet oplossen.

---
## 3. Blender Extensions, gratis Click Joints
**Voor en na: niets wijzigen.**
| | Wij | [Easy-Print](https://addonradar.com/addon/easy-print/) | [SnapSplit](https://addonradar.com/addon/snapsplit/) |
|---|---|---|---|
| Downloads | 1K | 9K | 3K |
| Beoordelingen | 0 | 3 | 1 |
| Klus | gewrichten | model in stukken | model in stukken |

- We staan al op 1 bij `ball joint`, `joints`, `figure`, `poseable` en `action figure` (LOGBOEK 10 dec). De ondertitel wijzigen kan dat alleen verslechteren.
- De tekst is op 22 dec verbeterd. Pro noemen mag er niet: dat is een regel van de site.
- **Ons gat is beoordelingen: 0.** In de add-on zit al een knop om te beoordelen. Verzin of ruil er geen.
- **Bij de volgende versie, niet eerder:** tag `Import-Export` erbij (voorstel van 10 dec). Voor alleen een tag maken we geen nieuwe versie.

---
## Wat ik niet zag
- De Superhive-pagina's zelf, ook die van anderen: geen toegang. Onze oude teksten komen uit `ontwerp/winkelset/teksten/superhive-product-page.html` en het logboek.
- De eerste plaatjes van andere makers: die staan op een server die hier dicht is. Over hun plaatjes zeg ik dus niets.
- De live pagina op Blender Extensions en onze huidige tags op Superhive.

## Gumroad
De Gumroad-tekst doet een andere thread. Een feit om gelijk te houden: 9 van 9, 8 zonder nek en 4 van 9 bij een koper moeten op elke winkel blijven staan.

**Afgestemd op 24 dec:** die thread meldde de nieuwe uitslag (4 van 9) en gebruikt dezelfde zin op Gumroad.
