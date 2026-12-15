# Kaart: winkelpagina Click Joints Pro beter laten verkopen (di 15 dec 2026)
STATUS: GEKEURD 15 dec 17:17 NL (aparte keurder als Daan: eerst nee met 3 moet-punten, verwerkt; nakeuring ja, cijfers 8/8/8/8). Hoofdchat plaatst C, B en A en verstuurt D volgens de timing.
Maker: agent winkelpagina. Plaatsen en versturen doet de hoofdchat. Onderzoek: `commercie/vindbaar/2026-12-15-winkelpagina-afkijken.md`. Meting die het aanwees: `commercie/vindbaar/2026-12-15-plek-en-beelden.md` (punt 6).
Hoofdbeeld (cover 1, thumbnail, itch-cover, BOOTH beeld 1) verandert nergens, dus geen blinde test nodig.

## C. Gecorrigeerd bewijsbeeld (moet weg: 140° botst met 135°)
**Wat fout was (GEZIEN, curl 15 dec 17:00 NL):** Gumroad Pro cover 5 (`bewijs-r6`, MakeHuman, Pro 1.2.12) heeft de pil "Elbow: stops at 140°"; cover 4 (paneel, VRoid, Pro 1.2.16) zegt ellebogen en knieen 0 tot 135. Op Superhive staat hetzelfde r6-beeld in 2:1 (galerij, eerste beeld).
**Wat Pro 1.2.29 echt doet (code, GEZIEN):** `click_joints/betaald/figuur.py` PRESETS: Elbow en Knee scharnier met eindstop 135; `betaald/rig.py` regel 9 tot 12 en `kern/botten.py` `eindstop()`: heeft de rig een grens (Limit Rotation of IK), dan neemt Figure from rig die, afgerond tussen 30 en 150; zonder grens het preset 135. De 140 en 120 in r6 kwamen dus uit de grenzen van die MakeHuman-rig (`ontwerp/pro-bewijsbeeld/beelden/b-heel-r5.json`: "0–140° · from rig", "0–120° · from rig"). Beide getallen klopten voor hun figuur, maar naast elkaar lezen ze als een tegenspraak, en 140 is meer dan een preset ooit geeft.
**Nieuw:** de twee pillen zijn vervangen, de rest van het beeld is pixel voor pixel gelijk (zelfde render, zelfde "Rendered in Blender with the add-on's own joints."):
- "Knee stop 120°: taken from this rig" (de gradenboog in het beeld toont die 120)
- "No limit in your rig? 0° to 135°" (zelfde getal als cover 4 en de paneelregel "0–135° · preset")

| Bestand | Maat | Waar |
|---|---|---|
| `commercie/plaatsrij/winkelpagina-2026-12-15/pro-bewijs-r7-1920x1080.jpg` | 1920x1080 | Gumroad Pro: vervangt cover 5 (r6) |
| `commercie/plaatsrij/winkelpagina-2026-12-15/pro-bewijs-r7-2400x1200.jpg` | 2400x1200 | Superhive Pro galerij: vervangt het r6-beeld "One figure. 10 printable parts." (nu eerste in de galerij) |

Gemaakt met `commercie/plaatsrij/winkelpagina-2026-12-15/pillen_135.py` (Pillow, op `ontwerp/pro-bewijsbeeld/beelden/bewijs-r6-*.jpg`, font Inter SemiBold zoals `opmaak.py`). Zelf bekeken op ware grootte en op 670x376 (Gumroad) en 1200x600: pillen leesbaar, geen rand van het oude vlak te zien. itch en BOOTH hebben dit beeld niet (curl: geen 140 op die pagina's).

## B. Beeldvolgorde Gumroad Pro (kant-en-klaar)
Afgekeken bij Cleave: beeld 1 de belofte, beeld 2 en 3 het resultaat op echte figuren, pas daarna Blender. Bij ons komt nu na de droom een grijze Blender-GIF.

| Plek | Nu | Nieuw |
|---|---|---|
| 1 | droom (jpg) | droom, ongewijzigd (hoofdbeeld) |
| 2 | Blender-GIF | `ontwerp/pro-avatar-geposeerd/beelden/geposeerd-1920x1080.jpg` ("Your avatar, in a real pose", VRoid van T-pose naar pose, pillen met stops op 135; staat al op Superhive) |
| 3 | video (schermopname) | `pro-bewijs-r7-1920x1080.jpg` ("One figure. 10 printable parts.") |
| 4 | paneel 1.2.16 (png) | video (schermopname) |
| 5 | bewijs r6 (140°) | paneel 1.2.16 (png) |
| 6 | VRoid T-pose 9 van 9 | Blender-GIF |
| 7 | | VRoid T-pose 9 van 9 |

Superhive: alleen r6 2:1 vervangen door r7 2:1, volgorde laten.

## A. Tekst: het verschil met split-add-ons, en past het bij jou (kant-en-klaar, Engels)
Waar: Gumroad Pro, Superhive Pro en itch Pro, direct onder de alinea "Click Joints Pro turns them into a poseable figure..." (Gumroad) of onder "Real screen recording in Blender." (Superhive, itch). Afgekeken bij CatPin ("A good fit / Not currently supported") en Cleave ("Why not just bisect it by hand?"). Geen namen van anderen.

> **Not a split tool.** Most split add-ons cut your model into pieces with rigid pins: great for a statue, but nothing moves. Click Joints reads your character's rig and gives it joints that move: hinges at the elbows and knees that stop where the rig says (0° to 135° when the rig sets no limit), and ball joints at the shoulders and neck, and at the hips where a ball fits.
>
> **A good fit**
> - A character with two arms and two legs and a rig: VRoid, Mixamo, Rigify, Auto-Rig Pro, Daz and more; VRChat too (tested on our own figure, not yet on a BOOTH avatar)
> - About 25 cm (10 in) tall or more
> - Blender 4.2 or newer, best in 4.5 and newer
>
> **Not yet**
> - Fingers, tails and wings: Pro adds no joints there
> - Every model is different: on the VRoid sample avatar Pro placed 9 of 9 joints, on one buyer's Mixamo model only the two elbows. Not sure? Try the free version first, or send us your model for a free Pro demo.

Bron per regel: "rigid pins" is wat CatPin ("Custom pins must be rigid connectors. Articulated, rotating or movable joints are not currently supported") en Cleave (pegs, dowels, rods, magnets) zelf schrijven (DERDEN, links in het onderzoek). Rig, 135, kogels: `betaald/figuur.py`, `betaald/rig.py`. 25 cm, Blender-versies, 9 van 9, alleen ellebogen, gratis Pro-demo: staat al in de FAQ op Gumroad (GEZIEN). "Fingers, tails and wings": Figure from rig zet standaard alleen schouders, ellebogen, heupen, knieen en nek (enkels via More bones), `rig.py` regel 3 tot 5.

## D. Reviewvraag aan mensen met een gratis code (onder de naam van Thijs, keuring nodig)
Wanneer: pas als de code gebruikt is (curl op de codelink: `valid` false of de klant noemt de download) en hooguit één keer, op zijn vroegst 10 dagen na het ophalen (tijd om te printen). Niet als de klant intussen een probleem meldde: dan eerst dat oplossen. In de bestaande draad, door de hoofdchat. Adressen staan bij Thijs.

| Wie | Code opgehaald? | Taal | Vroegst |
|---|---|---|---|
| 霧狼ハクア | ja (commit "Ronde 16:41: Hakua haalde Pro op", 15 dec) | Japans, mail 1 | ma 28 dec (na Kerst) |
| 凡 / EgoMixer | nog niet gezien (code was 15 dec 07:42 UTC nog valid; codes zijn eenmalig) | Japans, mail 2 | 10 dagen na ophalen |
| lit_lee | pas na gebruik van zijn code | Engels, mail 3 | 10 dagen na ophalen |
| Renato (Heroes and Beasts) | pas na gebruik van zijn code | Engels, mail 3 | 10 dagen na ophalen |

Niet noemen: dat het klikt of past, dat wij printten, v1.3, geld, affiliate. Geen beloning voor een review, geen vraag om 5 sterren.

### Mail 1 (Hakua, in draad "A2Lでハクアさんのフィギュアを")
件名: Re: A2Lでハクアさんのフィギュアを

霧狼ハクア様

その後、Click Joints Pro はいかがでしょうか。
もう印刷や組み立てを試されていましたら、うまくいったところも、うまくいかなかったところも、ぜひ教えてください。困っていることがあれば、このメールにそのままご返信ください。お手伝いします。

ひとつだけお願いがあります。もしよろしければ、Gumroad のライブラリ（https://gumroad.com/library）の Click Joints Pro から、率直なレビューをいただけないでしょうか。星とひとことだけでも、購入を迷っている方の大きな助けになります。良い点も気になった点も、そのまま書いていただければ十分です。無料コードでお受け取りいただいたことも、レビューに一言添えていただけると助かります。

もし印刷されていたら、その写真も見せていただけると幸いです（もちろん任意です）。どこかで紹介する場合は、必ず事前にお伺いします。

無理のない範囲で、どうぞよろしくお願いいたします。

Thijs
Dortus

### Mail 2 (凡 / EgoMixer, in draad "自キャラのフィギュアについて")
件名: Re: 自キャラのフィギュアについて

凡様

その後、Click Joints Pro はいかがでしょうか。
もう試していただけましたら、うまくいったところも、うまくいかなかったところも、ぜひ教えてください。困っていることがあれば、このメールにご返信いただければお手伝いします。

ひとつだけお願いがあります。もしよろしければ、Gumroad のライブラリ（https://gumroad.com/library）の Click Joints Pro から、率直なレビューをいただけないでしょうか。星とひとことだけでも、購入を迷っている方の大きな助けになります。良い点も気になった点も、そのまま書いていただければ十分です。無料コードでお受け取りいただいたことも、レビューに一言添えていただけると助かります。

もし印刷されていたら、その写真も見せていただけると幸いです（もちろん任意です）。どこかで紹介する場合は、必ず事前にお伺いします。

無理のない範囲で、どうぞよろしくお願いいたします。

Thijs
Dortus

### Mail 3 (Engels: lit_lee in "Biggie as a poseable figure?", Renato in zijn draad)
Subject: Re: <bestaande onderwerpregel>

Hi <naam>,

How is it going with Click Joints Pro? If you have tried it or printed a part, I would love to hear what worked and what did not. If something got stuck, just reply here and I will help.

One small favour, only if you feel like it: an honest review on Gumroad would help a lot. Open your library (https://gumroad.com/library), pick Click Joints Pro and leave a few stars and a line. The less good parts are just as useful, to us and to the next person deciding. It helps if you mention you got it with a free code.

And if you have printed it, I would love to see a photo. I will always ask before showing it anywhere.

Thanks either way,
Thijs
Dortus

## E. Later, niet nu (besluit Daan of Lotte en Thijs)
- Prijsanker zoals CatPin ($30 doorgestreept, $19,50 bij het afrekenen). Prijs: niet zonder ja.
- Gumroad en Superhive "What you get": "(or at 90, 115 or 135 degrees)" wordt "(135 when the rig sets no limit; 90, 115 or 135 when you place a hinge by hand)", zodat het past bij blok A (kan-punt keuring A6).
- Feitentabel als Gumroad-velden: Version 1.2.29, Platforms "Windows, macOS, Linux", Updates "Every Pro 1.x update". Klein; mag de hoofdchat zonder keuring als versienummer en feit.
- Eerste review binnen: overal citeren met naam, winkel en datum, ook als hij niet 5 sterren is, en in de winkel kort antwoorden (zoals Cleave).

## Keuring
`commercie/plaatsrij/keuring-2026-12-15-winkelpagina.md`: Akkoord ja na nakeuring.
