# Keuring M55, kniezin Click Bind, wo 23 dec 2026 (aparte keurder)
**Uitslag: GOEDGEKEURD MET VERBETERINGEN.** Gebruik `keuring-m55.patch`, niet die van M55. Voor Gumroad en BOOTH alleen de tekst hieronder.
## Wat ik zag (GEZIEN: D, E en F in `schoen-53/` en `proef/breedte/v023/`, plus de json)
- **Knie 80, bovenbeen 40:** bij alle drie een diepe knik vlak boven de knie. **Knie 85, bovenbeen 60:** het bovenbeen is daar bij alle drie plat. M55 heeft gelijk.
- **De schoen scheurt niet, hij rekt uit.** Bij D, E en F is hij tot een lange punt getrokken. "Tore" is nu "stretched out of shape", in alle talen.
- **M55 was op één punt te licht:** bij een kleine stap (30 en 20 graden) rekt de schoen ook al, op de ergste plek 614 tot 704%. Alleen gemeten, geen beeld. Staat nu bij de grenzen op de site.
- "The raised arm and the leg followed the rig" klonk als goedgekeurd been. Nu volgt alleen de arm, en staat het been er met zijn grens bij.
- **Opening van de site:** daar stond live "Raise an arm, bend a knee" zonder grens (curl). M55 liet dat staan; ik niet. Nieuw: **"Raise an arm, bend the fingers and see your character strike its first pose."** Arm en vingers zijn allebei in beeld bewezen.
## Patch
Past op HEAD 1535905 (`git apply --check`, zelf nagekeken met fetch). 8 bestanden, 15 regels, alles LF voor en na. HTML sluit. Gaat samen met M53 en M56. **Vergelijkpagina: ja, ook aangepast.** M55 miste de **Spaanse en Portugese gids**; die zitten er nu in. Niet in een browser bekeken; geen moedertaalspreker las de vijf talen. "Bend a knee" als controletip in de gidsen en de KayKit-zinnen blijven.
## Gumroad: ÉÉN tekst (vervangt de velden in `keuring-m46m40-2312.md`)
**Naam:** Click Bind: pose your character when Automatic Weights fail
**Samenvatting:** Raise an arm, bend the fingers and pose your character on the rig you already have. A Blender add-on for when Automatic Weights fail with "Bone Heat Weighting: failed to find solution". Tested on VRoid avatars. Results vary by model. Not usable on your character? Full refund within 30 days.

**Blok 1**, kop, beeld en onderschrift blijven; de twee alinea's ertussen worden:
> Bend the fingers, too, and see your character strike its first pose. Click Bind is a Blender add-on for when Automatic Weights fail. Select the body, clothes and hair along with the rig you already have, then click Bind to rig. It works offline.

**Blok 2**, vervangt de kop "Bone Heat Weighting: failed to find solution" en de tekst eronder. Kop: **Stuck in a T-pose. Then the arm goes up.**
> With Automatic Weights, Blender said "Bone Heat Weighting: failed to find solution for one or more bones" and the arm stayed put. We bound the same character to the same rig with Click Bind. The arms followed the rig and the fingers followed their own bones. In a deep knee bend, the thigh flattened just above the knee and the shoe stretched out of shape.
>
> The test: a VRoid sample avatar, its weights removed, in Blender 5.3. Automatic Weights left most of the vertices without weights. Click Bind gave all 25,152 a weight.

Eronder het beeld "The arm follows the bone." De oude kop "Same character, same rig, two binds." met tekst en beeld gaat weg.

**Blok 3**, nieuw, boven "Three steps to a character that moves." Kop: **$14.99 once. Not usable on your character? Full refund within 30 days.**
> Reply to your Gumroad receipt within 30 days and we refund you in full. No subscription. Prices exclude tax. Sales tax or VAT is added at checkout where it applies.

**How it works, "A report every time."** wordt:
> **A report every time.** It shows how many vertices have no weight and which bones got nothing. It also checks a raised arm and a bent knee, and tells you where a part stretches far. It does not catch every pinch, so try a knee bend yourself.

**Is it right for your character, "Check first:"** wordt:
> **Check first:** shoulders, fingers, knees, skirts and shoes. You may still need to paint some weights by hand: an arm can pull the torso along, and clothing can follow the wrong bone.

**What we tested, eerste punt** wordt:
> **Three VRoid sample avatars** where Automatic Weights failed: every vertex got a weight and the raised arm followed the rig. With the knee bent about 80 degrees, the leg pinched just above the knee and the shoe stretched out of shape, so expect some weight painting there.

**Before you buy**, als eerste vraag:
> **Can I fix the error for free?**
> Try that first: [our free guide](https://dortus.com/click-bind/gids/bone-heat-weighting-failed/?utm_source=gumroad-bind-gratis&utm_medium=winkel&utm_campaign=bind) uses only Blender.

**Onderste regel "Pictures: ..."** wordt:
> **Image credits:** AvatarSample_D by VRoid Project, a sample avatar from an early VRoid Studio alpha, listed as CC0 on [OpenGameArt](https://opengameart.org/content/vroid-studio-cc0-models).

CesiumMan heb ik weggelaten: de live tekst noemt hem niet. Staat hij wel in een beeld van deze pagina, voeg dan toe: "CesiumMan by Cesium, from the Khronos glTF Sample Models, licensed CC BY 4.0." De rest blijft.
## BOOTH 9410457
**Testdeel**, "ただし、ひざを深く曲げると靴が裂けました。" wordt:
> ただし、ひざを深く曲げると、ひざのすぐ上がつぶれ、靴も伸びて形が崩れました。

**注意**, het hele VRoid-punt wordt:
> ・VRoidのサンプルアバター3体では、「自動のウェイトで」が失敗して数千の頂点にウェイトが入りませんでしたが、Click Bind ではすべての頂点にウェイトが入り、上げた腕がリグについて動きました。ただし、ひざを約80度曲げると、3体ともひざのすぐ上がつぶれ、靴も伸びて形が崩れました。ひざ、靴、スカート、肩は確認して、必要ならウェイトを手で直してください
## Concepten die nog de oude zin hebben
- **M56 perskit** (niet live zetten zonder dit). Test results: "On three VRoid sample avatars where Automatic Weights failed, every vertex got a weight and the raised arm followed the rig. With the knee bent about 80 degrees, the leg pinched just above the knee and the shoe stretched out of shape." Limits: "In a deep knee bend, the thigh flattened just above the knee and the shoe stretched out of shape."
- **M2, M11, M13, M14, M52, CGDive v1c:** gebruik bovenstaande Gumroad-zinnen, niet zin S en V uit M55. Superhive niet gekeken.
## Volgorde
Site, dan Gumroad, dan BOOTH, daarna met curl nakijken.
