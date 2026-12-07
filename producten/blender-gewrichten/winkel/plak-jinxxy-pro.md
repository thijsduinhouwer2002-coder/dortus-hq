# Plakkaart Jinxxy: Click Joints Pro voor avatar-bezitters (Verspreider, zo 6 dec 2026, #976)

**Status: klaar voor keuring (Daan).** Plaatsen doet alleen de hoofdchat, pas na het ja van Thijs op een Jinxxy-account (gevraagd zo 6 dec 07:3x) en na Daan ja op deze kaart. Account, uitbetaling (PayPal of Stripe) en de voorwaarden van Jinxxy: alleen Thijs.

**Waarom (geld):** Jinxxy is de Westerse winkel waar VRChat-spelers avatars en spullen kopen (13K+ actieve makers, $10M+ uitbetaald, eigen cijfers van Jinxxy, DERDEN: https://jinxxy.com/about/selling). Maker houdt 92% bij Standard (5% platform plus 3% betaling, $1,50 per uitbetaling), Jinxxy regelt btw (GEZIEN, zelfde pagina, curl zo 6 dec 08:25). Er is een eigen hoekje Scripts & Tools > Blender Addons met een filter op de tag `vroid` (GEZIEN, https://jinxxy.com/market/scripts?type=blender_addon): precies wie we met de zet zoeken. Effect op verkoop: GOK.

**Meten:** een verkoop op Jinxxy loopt niet via Gumroad, dus telt niet onder `utm_medium=avatar`. Tellen in het verkoopoverzicht van Jinxxy (na login, alleen hoofdchat). Links naar buiten in de tekst krijgen `utm_source=jinxxy`.

## 1. Velden zoals Jinxxy ze heeft
Gelezen met curl (zo 6 dec 08:25 tot 08:40) uit de openbare productgegevens van drie pagina's: twee Blender-add-ons (https://jinxxy.com/Hyroe/shapekeytool, https://jinxxy.com/Meshwright/fingerrig) en een avatar (https://jinxxy.com/idbi/WillowAvi). Het formulier zelf zit achter login: hoe het heet en in welke volgorde: GOK. Wat hieronder staat zijn de velden die een product openbaar heeft (GEZIEN).

| Veld (zoals in de gegevens) | Wat het is | Wij vullen in |
|---|---|---|
| `name` | titel, lang mag (FingerRig: 95 tekens) | zie 2a |
| `url` | eigen kort adres achter de winkelnaam | `click-joints-pro` |
| `description` | opgemaakte tekst (rich text; GOK welke opmaak het venster heeft) | zie 2b |
| `category` | hoofdsoort; tools heten `scripts` (op de site "Scripts & Tools") | **Scripts & Tools** |
| `type` | subsoort; gezien: `blender_addon`, `unity_addon` (op de site ook Script, Creator Tool) | **Blender Addon** |
| `tags` | kleine letters, met `-` of `_` (gezien: `blender`, `vrchat`, `blendshape`, `face_tracking`) | zie 2c |
| `platforms` | gezien: `vrchat`, `vrc_quest`, `chilloutvr`, `resonite`, `vseeface`, `warudo`, `vrm`; beide add-ons laten het leeg | **leeg** (keuring #977, moet 2: zoals beide add-ons op Jinxxy). VRM en VRoid staan al in titel en tags. Niet VRChat of VRM aanvinken: het is geen bestand dat in die apps werkt |
| `gender` | alleen bij avatars | leeg |
| `restrictions` | volwassen inhoud | niets |
| `base_price` (centen) en `pwyw_pricing` | prijs, of "betaal wat je wilt" | **$19.00**, geen pwyw |
| `versions` | varianten met eigen prijs (de avatar heeft er 4, de add-ons 0) | zie 2d |
| `cover` en `previews` | hoofdbeeld en galerij; jpeg, png, gif en mp4 gezien. Beide gemeten hoofdbeelden zijn vierkant (1200x1200 en 1307x1308, GEZIEN) | zie 3 |
| `files` | downloadbestanden, met versiebeheer ("version management", about/selling) | zie 5 |
| `generative_ai_disclosure_enabled` en `generative_ai_disclosure` | AI-meldveld: aan/uit plus eigen tekst. Bij FingerRig aan met een eigen zin, bij de twee andere uit | **aan**, zie 4 |
| tier | Standard (5%) of Supporter (10%, meer zichtbaarheid) | **Standard** (Supporter kost 5% extra per verkoop; besluit hoofdchat) |

Goed om te weten (GEZIEN, filterbalk op de lijstpagina): kopers kunnen **"Hide AI-Generated Listings"** aanzetten. Of een add-on met een ingevuld AI-meldveld daardoor verborgen wordt: GOK. We vullen het toch eerlijk in (besluit 3 dec 15:48).

## 2. Tekst (Engels, letterlijk plakken)
**Bron per zin:** de gekeurde avatar-pagina https://dortus.com/avatar/ (Daan ja #866 en #873) en de live Gumroad-pagina van Pro, beide gelezen met curl zo 6 dec 08:24. Nieuw zijn alleen de titel en de twee kopjes "Who it is for" en "What you get"; elke zin daaronder staat al live. Geen print- of klikbelofte, geen AI.

### 2a. Titel
```
Click Joints Pro: Turn Your VRoid Avatar Into a Poseable 3D Print Figure (Blender Add-on, VRM)
```
(94 tekens.) Bron: titel van dortus.com/avatar/ "Your VRoid avatar as a poseable 3D print figure". VRChat staat bewust niet in de titel: we testten alleen avatars uit VRoid Studio; de tekst zegt "also the one you wear in VRChat", zoals de gekeurde pagina.

### 2b. Beschrijving
```
Your avatar, as a poseable figure on your desk.

Made in VRoid Studio, also the one you wear in VRChat. Your avatar already has a rig. Click Joints Pro reads it and turns your character into a printable, poseable figure: hinges at the elbows, knees and hips that stop where your rig stops, and ball joints at the shoulders.

Click Joints Pro is an add-on for Blender (4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3). You need Blender, which is free.

HOW IT WORKS
1. Import your avatar. Open your VRM in Blender with the glTF importer (rename .vrm to .glb first: the import window only shows .glb and .gltf) and Bone Dir set to Temperance, so the bones point the right way.
2. Scale it to about 30 cm. Thin anime arms need room for a hinge.
3. Press Figure from rig. Pro reads the VRoid bone names and places the joints.
4. Check every joint. You see how far each joint bends, in degrees, before you print. A joint that does not fit is skipped, and the list tells you why.
5. Export every part as STL or 3MF, in millimetres.

WHAT WE TESTED (HONEST)
On the free VRoid sample avatar AvatarSample_D at 30 cm, version 1.2.14 gave 7 joints in 8 watertight parts: both elbows, both knees, both shoulders and the neck. With version 1.2.15 the hips get a hinge too, from 0 to 60 degrees: on the same avatar that gave 8 joints in 9 parts, with the neck skipped. Since version 1.2.16 each leg is always its own part: tested on four VRoid avatars at 300 mm in Blender 5.2, and one went from 6 to 8 joints. Thin clothing such as a skirt is lost when the mesh is made watertight. Every avatar is different: a joint that does not fit is skipped, and the list Pro gives you says why.

WHAT YOU GET
- Figure from rig. One button reads your armature. Elbows and knees become hinges with an end stop, shoulders and neck become ball joints. On VRoid avatars each hip gets a hinge that swings the leg forward (0 to 60 degrees).
- Every range in one view. A small degree arc at each joint with its number, and a list in the panel: name, type, range and where the range came from.
- Honest when it can not. A joint that does not fit is skipped, and the list tells you why and what to try.
- Fit test strip. Print this first: five joints from 0.10 to 0.30 mm clearance, each with its number, so you know which gap fits your printer.
- Also for other rigs: Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, 3ds Max Biped and Daz.

FOR AVATAR CREATORS
Made your own avatar? Offer your buyers a printable, poseable figure of it, as an extra. Only for avatars you made yourself or whose licence allows it.
Bought your avatar? Check that its terms allow a print for yourself.

Print the Fit test strip first: every printer is different.

TRY IT FREE FIRST
The free Click Joints on Blender Extensions makes ball and pin joints, one at a time, and shows how far each ball joint bends. Hinges with end stops, Figure from rig and the Fit test strip are in Pro only.
https://extensions.blender.org/add-ons/click-joints/?utm_source=jinxxy

AFTER YOU BUY
Install: in Blender 4.2 or newer, go to Edit > Preferences > Get Extensions, open the drop-down menu at the top right and choose Install from Disk. Pick click_joints_pro-1.2.16.zip (do not unzip it).
Open the panel: in the 3D viewport press N and open the Click Joints tab.
All Pro 1.x updates included.

Support: thijs@dortus.com or https://github.com/thijsduinhouwer2002-coder/click-joints/issues
Made by Thijs at Dortus. Blender is a trademark of the Blender Foundation. VRoid and VRChat are trademarks of their owners. Dortus is not affiliated with the Blender Foundation, pixiv (VRoid) or VRChat.
```
Afwijkingen van de bron (graag apart keuren):
- "You need Blender, which is free." is nieuw. Op Jinxxy kopen mensen vooral Unity-spullen; zonder die zin denkt een koper misschien dat het in Unity of VRChat werkt.
- "Pick click_joints_pro-1.2.16.zip from your Gumroad library" werd "Pick click_joints_pro-1.2.16.zip": op Jinxxy is er geen Gumroad-bibliotheek.
- "Also for other rigs:" staat op Gumroad als "Recognises common bone names:". Zelfde lijst.
- Punt "Figure from rig": op Gumroad staat "shoulders, hips and neck become ball joints", maar sinds 1.2.15 krijgen VRoid-heupen een scharnier (Gumroad, blok 1.2.15: "each hip gets a hinge that swings the leg forward (0 to 60 degrees)"). Hier dus zo geschreven dat het met de eerste alinea klopt.
- "Every range in one view" zonder "(from rig, mirror or preset)" aan het eind, om kort te blijven.
- Weggelaten met opzet: de kit-dienst ($29) met de link naar Gumroad, en de prijs van Gumroad. Of Jinxxy links naar een andere winkel toestaat: GOK (niet gelezen, de voorwaarden zitten in https://jinxxy.com/terms-of-service; hoofdchat leest dat met curl vóór het plaatsen als hij de kit-regel er toch bij wil).

### 2c. Tags (10; maximum: GOK)
`vroid`, `vrm`, `vrchat`, `blender`, `blender-addon`, `3d-printing`, `figure`, `avatar`, `rigging`, `tool`

`vroid`, `vrchat`, `blender`, `blender-addon`, `rigging`, `tool` staan al in de tagbalk van Blender Addons (GEZIEN); `vrm` is ook een platform daar. `3d-printing`, `figure`, `avatar`: GOK of die al bestaan; een nieuwe tag is geen probleem (GOK).

### 2d. Varianten (zoals Gumroad, GEZIEN in de productgegevens van Gumroad)
| Naam | Prijs | Omschrijving (letterlijk Gumroad) |
|---|---|---|
| Personal | $19 | License for one person. |
| Supporter | $24 | Same download as Personal, for one person. Helps us keep building. |
| Studio (up to 5 people) | $59 | License for a team or studio of up to 5 people. |

Alle drie hetzelfde bestand. Laat het venster geen varianten toe bij een add-on: alleen $19.

## 3. Beelden (allemaal bestaand, gekeurd, renders in Blender van wat de add-on echt maakte, CC0-avatar)
| # | Bestand | Waar het staat | Waarom deze plek |
|---|---|---|---|
| Hoofdbeeld (cover) | `ontwerp/pro-avatar-geposeerd/beelden/vierkant-en-1200x1200.jpg` | nog nergens (nieuw, #978) | Engelse variant van het BOOTH-vierkant (keuring #977, moet 1): zelfde render en opmaak, kop "Your avatar, in a real pose.", onderschriften "VRoid avatar" en "The figure Pro makes (posed)". Hoofdbeelden op Jinxxy zijn vierkant (GEZIEN, 2 van 2). Pas als cover na blinde test GESLAAGD (set `click-joints-pro-avatar-jinxxy`) en nakeuring; tot dan niet het Japanse BOOTH-vierkant gebruiken maar wachten |
| 1 | `ontwerp/pro-avatar-geposeerd/beelden/geposeerd-1920x1080.jpg` | 6e cover op Gumroad, Superhive | Engelse kop "Your avatar, in a real pose.", knie 120 graden, ellebogen 130 graden; Daan ja #894, GESLAAGD |
| 2 | video `avatar-figuur-40s.mp4` (https://dortus.com/avatar/avatar-figuur-40s.mp4, 540x960, 37,8 s, **zonder geluid**, sha256 begint met `fbcaee02bd717c2d`, GEZIEN zo 6 dec 08:26) | dortus.com/avatar/ | Schermopname in Blender 5.3 met Pro 1.2.15 op de sample-avatar. Jinxxy toont mp4 in de galerij (GEZIEN bij Hyroe). **Niet** de YouTube-Short 6-5rpiggTlg gebruiken: die heeft een gemaakte stem (ElevenLabs) en dat past niet bij het AI-meldveld hieronder |
| 3 | `figuren.jpg` (https://dortus.com/avatar/figuren.jpg, 1080x830) | dortus.com/avatar/ | Avatar naast de figuur uit elkaar, "8 parts, 7 joints, pulled apart"; gekeurd met de pagina (Daan #873) |
| 4 | `ontwerp/pro-avatar-hoofdbeeld/beelden/avatar-1920x1080.jpg` | Gumroad | Hoofdbeeld avatar, blinde test GESLAAGD (`uitslag/click-joints-pro-avatar-hoofdbeeld-2026-12-04-1904.md`) |

Geen foto's van prints (die hebben we niet), geen AI-beelden.

## 4. AI-meldveld: aan, met deze tekst
```
AI-assisted: AI coding assistants helped write parts of Click Joints Pro's Python code, its automated tests, the documentation and the store text, and the scripts that render the store pictures. Every picture is a Blender render of the add-on's own result on a free CC0 VRoid sample avatar, and the video is a screen recording in Blender without sound. No generative image, video, voice or music model was used for anything on this page.
```
Waarom zo: besluit Thijs 3 dec 15:48 ("wees gewoon eerlijk", waar een site vraagt of AI is gebruikt, eerlijk ja). Op itch.io staat bij Pro en Click Cuts "AI Assisted (Text, Code)" (`commercie/geplaatst.md`, vr 4 dec 10:48); itch heeft alleen vinkjes, geen eigen tekst. Jinxxy wil een zin, dus dezelfde inhoud uitgeschreven, in de vorm die FingerRig gebruikt (GEZIEN). Elke zin klopt: beelden zijn Blender-renders (`ontwerp/pro-avatar-*/LEESMIJ.md`: "Geen AI-beeld"), de video is de stille schermopname van dortus.com/avatar/. Alleen in dit veld staat AI; in titel en beschrijving niet.

## 5. Bestand
`click_joints_pro-1.2.16.zip`, dezelfde zip als op Gumroad en Superhive. Bouwen en nakijken zoals in `plak-1.2.16.md` deel 1 (inhoud-hash `e7340872...0565`, script moet "GELIJK aan de geteste zip" zeggen). De zip komt nooit in de repo (besluit Thijs 15 nov 19:52). Bij een nieuwe versie: nieuwe zip als versie bij hetzelfde bestand op Jinxxy (versiebeheer, GOK hoe dat venster werkt), en de installzin in 2b aanpassen.

## 6. Volgorde voor de hoofdchat (stopt bij de eerste fout)
1. Thijs ja op een Jinxxy-account, en Daan ja op deze kaart. Zo niet: stop.
2. Nieuw product: velden uit deel 1, tekst uit deel 2, beelden in de volgorde van deel 3, AI-veld uit deel 4, zip uit deel 5. Eerst als concept bekijken als dat kan.
3. Openbaar zetten. Controle met curl op de productpagina: titel, prijs 1900, `"generative_ai_disclosure_enabled":true`, category `scripts`, type `blender_addon`, tags. Daarna een regel in `commercie/geplaatst.md`.

## Kan (niet nodig om te plaatsen)
- (Engels vierkant hoofdbeeld: gemaakt in #978, staat nu in deel 3.)

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 7. Stand ma 7 dec ±11:05 NL (hoofdchat) en één zin ter keuring
**Staat als concept op Jinxxy (UNPUBLISHED), product-id 4046801305769871202:** titel 2a, categorie Script or Creator Tool > Blender Addon, prijs en varianten 2d ($19/$24/$59, letterlijk), hoofdbeeld vierkant-en-1200x1200.jpg, galerij (4: geposeerd, video 40 s, figuren, avatar-hoofdbeeld; volgorde nog niet als deel 3), tekst 2b letterlijk, AI-meldveld aan met tekst deel 4, automatische promoties uit (kortingen = besluit Thijs).
**Tags:** Jinxxy neemt er maar 4 (GEZIEN; FingerRig heeft er ook 4): `vroid`, `vrm`, `vrchat`, `blender`.
**Bestand:** Jinxxy weigert .zip ("Compressed files are not accepted", GEZIEN). Daarom de 52 losse bestanden uit click_joints_pro-1.2.16.zip geüpload in map `click_joints_pro-1.2.16/` (met submappen betaald/ en betaald/iconen/), zoals FingerRig het doet. Toegang: alle 52 voor alle versies. Controle: de zip die Jinxxy zelf maakt (knop Download All Files, in de pagina opgevangen, niet opgeslagen) heeft 52 bestanden met dezelfde namen, CRC en grootte als de geteste zip (GEZIEN, vingerafdruk 5c3a62fbc7c2 aan beide kanten). Dezelfde vorm (alles in één map) installeert en zet aan in Blender 4.2.23 en 5.2.3 (`extension install-file`, GEZIEN: "Installed click_joints", add-on aan, 3 panelen).
**Daardoor klopt één zin in 2b niet meer.** Nu: `Pick click_joints_pro-1.2.16.zip (do not unzip it).` Voorstel:
```
Pick the zip file you downloaded from Jinxxy (do not unzip it).
```
Openbaar zetten pas na ja op deze zin.
