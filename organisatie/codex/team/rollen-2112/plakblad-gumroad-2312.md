# Plakblad Gumroad, alles in één ronde · wo 23 dec 2026 · eindredactie, gekeurd, NIETS geplaatst
Vervangt voor Gumroad de losse voorstellen M17, M31, M46, M47, M55, M58 en M59. Oude teksten: letterlijk uit curl van 23 dec, 09:40 NL (GEZIEN).

## Volgorde van belang
1. **Pro, versie Personal** (afgekapte zin boven de koopknop). Apart opslaan, dan staat het belangrijkste vast goed.
2. **Click Bind** (knie en schoen eerlijk, 30 dagen zichtbaar, nieuwe zip).
3. **Click Cuts**, de 3MF-zin. itch wacht hierop.
4. **Pro**, de rest.
5. **Bundel**, terugbetaalvakje en titel.
6. **Gratis versie en gratis figuur**, titel en tags.

Hangt Chrome weer? Stop na een opgeslagen product, niet halverwege.

## Regels voor elke stap
- Per product eerst tab **Share** (tags), opslaan, **pagina herladen**, dan tab **Product**, opslaan. Op 16 dec zette opslaan op Share een oude titel terug. Controleer de titel daarom altijd als laatste.
- Nergens aankomen: prijs, covers, tegel, URL, versienamen, categorie, sterren (blijven aan), PayPal. Geen mail aan kopers sturen.
- `vet:` betekent vet zetten. Links staan tussen < >.
- Eerst dit in Git Bash plakken. Het getal is hoe vaak de zin op de pagina staat; "weg" is 0, "er" is 1 of meer:
```bash
G=https://duinhouwer8.gumroad.com/l
zie(){ local s=$1 p; shift; p=$(curl -sSL "$G/$s"); for z in "$@"; do printf '%3s  %s\n' "$(grep -oF -- "$z" <<<"$p" | wc -l)" "$z"; done; }
```

---
## 1. Click Joints Pro, stap A: alleen Personal (tab Product > Versions > Personal > Description)
**Oud (255 tekens, afgekapt):**
```
Joints from your rig, hinges with stops and fit tests for your printer. All 1.x updates included. 14-day money back guarantee. For one person and your own figures: please do not sell the STLs, prints or figures you make with it. Want to sell later? Upgrad
```
**Nieuw (245 tekens, nageteld, grens 255):**
```
The full add-on: joints from your rig, hinges with stops and fit tests for your printer. All 1.x updates included. 14-day money back guarantee. For one person and your own figures. Selling the STLs, prints or figures you make? That needs Studio.
```
**Niet veranderen:** Studio (138 tekens) en Supporter (66 tekens) zijn goed. "Automatically apply discount code" blijft aan op XMAS30.
**Opslaan, dan:**
```bash
zie click-joints-pro 'That needs Studio.' 'Want to sell later' 'XMAS30' '30% off Personal and Studio'
```
Goed: er, **weg**, er, er.

## 2. Click Bind (/l/clickbind)
**2a. Share > Tags.** Oud: automatic weights, auto weights, bone heat weighting, weight painting, skinning, rigging, armature, vroid, mixamo, blender addon. Nieuw:
```
blender, blender addon, blender 3d, rigging, skinning, weight painting, weight paint, auto weights, armature, vroid
```
Opslaan, herladen.

**2b. Content.** `click_bind-0.2.3.zip` vervangen door `C:\Users\thijs\Projects\dortus-hq\producten\bind-to-rig\dist\click_bind-0.2.4.zip` (38.470 bytes, sha256 begint met 916269c2). Getest in Blender 5.3.0 en 4.2.23 (bord, 23 dec 07:17). De oude zip blijft bewaard in de repo.

**2c. Product > Name.** Oud: `Click Bind: when Blender's Automatic Weights fail`. Nieuw (76 tekens):
```
Click Bind (Blender add-on): pose your character when Automatic Weights fail
```
"(Blender add-on)" is mijn toevoeging op de gekeurde naam: anders verdwijnt het woord Blender uit de titel.

**2d. Description, van boven naar beneden**

1. Kop "You raise the arm bone. The arm finally follows.", beeld "The arm finally follows." en het onderschrift blijven. De **twee alinea's ertussen** weg:
   - oud: `Click Bind is a Blender add-on that binds your character to the rig it already has, for when Automatic Weights gives up.`
   - oud: `Prices exclude tax. Sales tax or VAT is added at checkout where it applies.` (komt terug bij punt 3)

   Nieuw, één alinea:
```
Bend the fingers, too, and see your character strike its first pose. Click Bind is a Blender add-on for when Automatic Weights fail. Select the body, clothes and hair along with the rig you already have, then click Bind to rig. It works offline.
```
2. Oude kop `"Bone Heat Weighting: failed to find solution"` en oude tekst `Your character is modeled, the rig fits, and nothing moves. Click Bind is the step in between.` weg. Nieuwe kop:
```
Stuck in a T-pose. Then the arm goes up.
```
   Nieuwe tekst, twee alinea's:
```
With Automatic Weights, Blender said "Bone Heat Weighting: failed to find solution for one or more bones" and the arm stayed put. We bound the same character to the same rig with Click Bind. The arms followed the rig and the fingers followed their own bones. In a deep knee bend, the thigh flattened just above the knee and the shoe stretched out of shape.

The test: a VRoid sample avatar, its weights removed, in Blender 5.3. Automatic Weights left most of the vertices without weights. Click Bind gave all 25,152 a weight.
```
   Daaronder het beeld **"The arm follows the bone."** Dat staat nu lager, onder "Same character, same rig, two binds.": knip het daar uit en plak het hier. Lukt knippen niet, laat het oude blok dan staan tot het beeld hier zichtbaar is.
3. Direct daaronder, boven "Three steps to a character that moves.", nieuwe kop:
```
$14.99 once. Not usable on your character? Full refund within 30 days.
```
   Tekst:
```
Reply to your Gumroad receipt within 30 days and we refund you in full. No subscription. Prices exclude tax. Sales tax or VAT is added at checkout where it applies.
```
4. "Three steps" en "First time in Blender?" blijven. Daarna de kop `Same character, same rig, two binds.` en de alinea `We imported a VRoid sample avatar, [...] when we bent the leg deeply.` helemaal weg.
5. "How it works", laatste punt. Oud: `A report every time. It shows [...] tells you where a part stretches far.` Voeg achteraan toe:
```
It does not catch every pinch, so try a knee bend yourself.
```
6. "Is it right for your character?", punt vet: **Check first:** Oud begin: `shoulders, fingers, skirts and shoes.` Nieuw:
```
shoulders, fingers, knees, skirts and shoes.
```
7. "What we tested", eerste punt. Oud: `Three VRoid sample avatars where Automatic Weights failed: every vertex got a weight, and the raised arm and bent knee followed the rig.` Nieuw (eerste vier woorden vet):
```
Three VRoid sample avatars where Automatic Weights failed: every vertex got a weight and the raised arm followed the rig. With the knee bent about 80 degrees, the leg pinched just above the knee and the shoe stretched out of shape, so expect some weight painting there.
```
   De punten over KayKit en Mixamo blijven.
8. "Before you buy", als **eerste** vraag erbij (vraag vet):
```
Can I fix the error for free?
Try that first: our free guide uses only Blender.
```
   Link op "our free guide": <https://dortus.com/click-bind/gids/bone-heat-weighting-failed/?utm_source=gumroad-bind-gratis&utm_medium=winkel&utm_campaign=bind>
9. Versieregel: `Version 0.2.3` wordt `Version 0.2.4`, alleen als 2b gelukt is.
10. Laatste regel. Oud: `Pictures: VRoid AvatarSample_D (CC0, VRoid Project).` Nieuw (eerste twee woorden vet):
```
Image credits: AvatarSample_D by VRoid Project, a sample avatar from an early VRoid Studio alpha, listed as CC0 on OpenGameArt.
```
   Link op "OpenGameArt": <https://opengameart.org/content/vroid-studio-cc0-models>. CesiumMan hoeft er niet bij: ik heb alle vier de beelden bekeken en daar staat alleen dit VRoid-figuur in.

**2e. Product info > Summary.** Oud: `Your character follows its rig, so you can finally pose it. [...] Results vary by model.` Nieuw:
```
Raise an arm, bend the fingers and pose your character on the rig you already have. A Blender add-on for when Automatic Weights fail with "Bone Heat Weighting: failed to find solution". Tested on VRoid avatars. Results vary by model. Not usable on your character? Full refund within 30 days.
```
**2f. Settings > "Specify a refund policy for this product":** aan, periode **30-day money back guarantee**, kleine lettertjes leeg. Nu leeg; de pagina belooft al 30 dagen, dus geen nieuwe belofte.

**Opslaan, dan:**
```bash
zie clickbind '(Blender add-on): pose your character' 'Bend the fingers, too' 'Stuck in a T-pose' 'Full refund within 30 days' 'It does not catch every pinch' 'fingers, knees, skirts' 'stretched out of shape' 'gumroad-bind-gratis' 'opengameart.org' 'Version 0.2.4' 'total_size&quot;:38470' '30-day money back guarantee' 'tfa6ou5ibf02plb3rwl5xzmhxr31' 'price_cents&quot;:1499'
zie clickbind 'The shoe still tore' 'Same character, same rig' 'Your character is modeled' 'AvatarSample_D (CC0' 'Version 0.2.3' 'total_size&quot;:39758'
```
Goed: eerste rij alles er, tweede rij alles **weg**. Een nieuw geplakt beeld kan een andere naam dan `tfa6...` krijgen: kijk dan of het zichtbaar is en of er twee beelden in de tekst staan.

## 3. Click Cuts (/l/click-cuts)
**3a. Share > Tags.** Oud: 3d printing, stl, blender, connectors, cosplay, magnet, pins, printer bed, split, split model. Nieuw:
```
blender, blender addon, 3d printing, 3d print, split model, model splitting, 3d model cutting, connectors, cosplay prop, stl
```
Opslaan, herladen.
**3b. Product > Name.** Oud: `Click Cuts: split 3D models for your printer bed`. Nieuw (65 tekens):
```
Click Cuts (Blender add-on): split 3D models for your printer bed
```
**3c. Description**, "Pick your printer. Click once.", vierde punt. Oud: `Export one STL per part, or one 3MF with the parts laid out on your bed. Print, then glue in number order.` Nieuw (Export vet):
```
Export one STL per part, plus the pins. Keep the format on STL (the default). Print, then glue in number order.
```
**Niet veranderen:** Summary, versies, Japans deel, 14 dagen geld terug.
**Opslaan, dan:**
```bash
zie click-cuts 'plus the pins. Keep the format on STL' '3MF' 'Click Cuts (Blender add-on): split' '14-day money back guarantee'
```
Goed: er, **weg**, er, er.

## 4. Click Joints Pro, stap B: de rest (/l/click-joints-pro)
**4a. Share > Tags.** Oud: vroid, vrchat, mixamo, action figure, poseable figure, articulated figure, ball joint, stl, 3d printing, blender addon. Nieuw:
```
blender, blender addon, 3d printing, 3d print, action figure, articulated figure, anime figure, figurine, vroid, vrchat
```
Opslaan, herladen. **De titel moet hierna nog `Click Joints Pro (Blender add-on): your VRoid character as a poseable 3D print` zijn.**

**4b. Description**
1. Nieuwe alinea direct onder `Prices exclude tax. Sales tax or VAT is added at checkout where it applies.` en boven het eerste beeld:
```
Read about it in Digital Production: "The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints." The free version has 1,300+ downloads on Blender Extensions.
```
   Link op "Digital Production": <https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/>
2. Onder "You know them. Now hold them.", tweede alinea. Oud: `The gallery shows our own dog, robot and artist's mannequin, with a VRoid sample avatar. Pro placed 8 joints on that avatar and skipped the neck.` Nieuw (vraag vet):
```
Will it work on yours? Pro is made for characters with two arms, two legs and a rig, about 25 cm or taller. On the VRoid avatar in the gallery it placed 8 joints. The neck has no joint, so the head stays fixed.
```
3. Het losse citaat boven de kop "Your character, in parts that move." weg, inclusief de link erachter (het staat nu bovenaan).
4. Onder "Your character, in parts that move.": de alinea blijft. Voeg **voor** de laatste zin (`On one buyer's Mixamo model [...]`) toe:
```
On our test figure with a Mixamo rig it placed 7 of 9 joints and skipped both hips.
```
**4c. Product info > Additional details**, regel erbij. Naam `You get`, waarde:
```
One ZIP with the add-on. All 1.x updates included.
```
**Niet veranderen:** titel, eerste twee zinnen, kortingszin (t/m 26 dec), Summary, "Before you buy", versies, XMAS30, 14 dagen, de regels Blender en Output.
**Opslaan, dan:**
```bash
zie click-joints-pro 'Read about it in ' 'Will it work on yours?' 'it placed 7 of 9 joints' 'only the two elbows' 'One ZIP with the add-on' 'That needs Studio.' 'XMAS30' '30% off Personal and Studio' '(Blender add-on): your VRoid character as a poseable 3D print' '14-day money back guarantee'
zie click-joints-pro 'The gallery shows our own dog' 'Want to sell later'
zie click-joints-pro 'settles the clearance question'
```
Goed: eerste rij alles er, tweede rij **weg**, derde precies 2 (net als nu; 4 betekent dat het oude citaat er nog staat). `winkelset-controle-gumroad.py live` geeft hierna een tekstverschil: dat klopt, hij kent de oude tekst.

## 5. Bundel (/l/pose-and-print-bundle)
**5a. Share > Tags.** Oud: vroid, action figure, poseable figure, ball joint, automatic weights, weight painting, stl, 3d printing, blender addon, bundle. Nieuw:
```
blender, blender addon, 3d printing, action figure, articulated figure, figurine, ball joint, rigging, weight painting, vroid
```
Opslaan, herladen.
**5b. Product > Name.** Oud: `Pose & Print Bundle: Click Joints Pro + Click Bind`. Nieuw (62 tekens):
```
Pose & Print Bundle: Click Joints Pro + Click Bind for Blender
```
**5c. Settings > "Specify a refund policy for this product":** aan, **30-day money back guarantee**, kleine lettertjes leeg. De pagina belooft dit al.
**Niet veranderen:** tekst, Summary, prijs $27, de twee producten erin (Pro op Personal).
**Opslaan, dan:**
```bash
zie pose-and-print-bundle 'Click Joints Pro + Click Bind for Blender' '30-day money back guarantee' 'price_cents&quot;:2700'
```
Goed: alles er.

## 6. Gratis versie (/l/click-joints-free) en gratis figuur (/l/free-vroid-figure)
**6a. Gratis versie, Share > Tags.** Oud: ball joint, ball joints, poseable figure, action figure, articulated, stl, 3d printing, blender addon, blender, free. Nieuw:
```
blender, blender addon, free addon, 3d printing, 3d print, action figure, articulated figure, poseable figure, figurine, ball joint
```
**6b. Gratis versie, Product > Name** (na herladen). Oud: `Click Joints Free: ball joints for 3D printed figures`. Nieuw (70 tekens):
```
Click Joints Free (Blender add-on): ball joints for 3D printed figures
```
**6c. Gratis figuur, Share > Tags.** Oud: vroid, anime figure, anime, poseable figure, action figure, articulated, stl, 3d print, 3d printing, free. Nieuw:
```
stl file, stl, 3d printing, 3d print, 3d model, action figure, anime figure, articulated figure, figurine, free
```
**Niet veranderen:** de tekst van beide, prijs 0, titel van het figuur, en bij de gratis versie nog niet de kerstzin.
```bash
zie click-joints-free 'Click Joints Free (Blender add-on): ball joints' 'Pro is 30% off through December 26'
zie free-vroid-figure 'Free VRoid Figure STL: poseable anime figure to 3D print'
```
Goed: alles er.

## Tags van alle zes samen nakijken
De tags staan opgeteld in elke productpagina. Nu gelijk aan de oude lijsten hierboven (GEZIEN). Na de ronde, zo nodig een paar minuten later:
```bash
curl -sSL "$G/click-joints-pro" | sed 's/&quot;/"/g' | grep -oE '"key":"[^"]*","doc_count":[0-9]+' | sort -u
```
Goed: `blender addon` 5, `blender` 5, `3d printing` 5, `figurine` 4, `3d print` 4, `action figure` 4, `articulated figure` 4, `vroid` 3. **Weg:** mixamo, bundle, anime, magnet, pins, printer bed, split, cosplay, ball joints, automatic weights, bone heat weighting, articulated.

---
## Zondag 27 dec, 07:00 NL: dit moet weg
XMAS30 stopt om 06:59 vanzelf. Doe dit meteen daarna: een verlopen code die blijft aanstaan gaf eerder "Sorry, the discount code ... inactive".
1. **Pro > Product > Pricing:** "Automatically apply discount code" **uit**. De code zelf laten bestaan.
2. **Pro > Description, derde alinea weg:** `30% off Personal and Studio through December 26. Already applied at checkout.` De belastingzin eronder blijft.
3. **Gratis versie > Description, onder "See Click Joints Pro", regel weg:** `Pro is 30% off through December 26. Already applied at checkout.` De belastingzin eronder blijft.
```bash
zie click-joints-pro 'XMAS30' '30% off' 'December 26' 'That needs Studio.'
zie click-joints-free '30% off' 'December 26'
```
Goed: overal **weg**, alleen "That needs Studio." er. Op de andere Gumroad-pagina's en het profiel staat geen kerstregel (GEZIEN). dortus.com gaat apart met `m61-kerst-weg-2312.py`; Superhive, itch en Metricool staan niet op dit blad.

---
## Besluit van Thijs, niet zelf doen
1. **Eigen social account koppelen** (Settings > Social connections): welk account?
2. **Terugbetaling:** dit blad verlengt niets. Pro en Click Cuts blijven 14 dagen, Click Bind en bundel 30, zoals de pagina's al beloven. Alles gelijk maken is een los besluit; M58 en M59 vragen er niet om.

## Niet in deze ronde
- Gratis figuur: zip zelf op Gumroad zetten (M58 punt 4). Eerst de juiste zip en de Content-tekst nakijken.
- Bundel naar drie covers: eerst beelden kiezen en keuren.

## Uitslag keuring
| Voorstel | Oordeel | Wat ik veranderde |
|---|---|---|
| M59 A, Personal | **goed** | niets; 245 tekens klopt |
| M59 B, citaat bovenaan | **goed** | niets. Citaat staat al live; 1.300+ volgens twee andere rollen (1.308 en 1.309), zelf niet gekeken |
| M59 C, twee alinea's | **aangepast** | M59 zette 9, 8, 7 en "only the two elbows" allemaal in het droomblok. Nu bovenaan alleen voor wie het is en het figuur in beeld; de rest blijft lager staan, met de 7 van 9 erbij (staat zo op dortus.com/click-joints/) |
| M59 D, "You get" | **goed** | punt in plaats van komma |
| M58 tags | **goed** | alle zes 10 tags, hooguit 18 tekens; elk oud zoekwoord staat nog in titel, tekst of tags (zelf nagerekend) |
| M58 titels gratis, bundel, Cuts | **goed** | niets |
| M58 titel Click Bind "blijft" | **vervangen** | de gekeurde nieuwe naam, met "(Blender add-on)" |
| M58 vakje 30 dagen | **goed** | gelijk aan wat de pagina's beloven |

**Niet gezien:** het bewerkscherm zelf (volgorde uit de openbare code van Gumroad), de kassa, het artikel (die site weert onze agents), de grens van het Summary-veld. Kapt Summary af, laat bij Click Bind dan de laatste twee zinnen weg.
