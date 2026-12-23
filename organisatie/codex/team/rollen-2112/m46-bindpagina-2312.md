# M46 · Click Bind: droom, bewijs, prijs · wo 23 dec 2026
**Uitslag: tekst klaar voor Gumroad en dortus.com, nog keuren.** Niets geplaatst. Patch: `m46-bindpagina-2312.patch`, past op HEAD `5775ac3`, LF, HTML sluit. **Niet met eigen ogen op een scherm bekeken**: na plaatsen op 375 px en breed kijken.
**De opdracht klopte half:** op beide pagina's is de kop al de droom. Op de site begint de zin eronder met de foutmelding, op Gumroad de productnaam. Het bewijs stond op Gumroad pas na de stappen, de garantie bijna onderaan.
## Vijf seconden (GEZIEN met curl en de eerste beelden, 23 dec; Superhive en film niet gekeken)
| | Eerste beeld | Eerste woorden | Bewijs en prijs |
|---|---|---|---|
| Adaptive Auto Skinning (Gumroad, $35) | figuur in felle kleuren, "Weights in one second." | "Select the armature, press Run Skinning, and about a second later the whole rig has clean weights" | 4,8 uit 8; eigen site: knop, dan "free updates · 30-day refund" |
| CatPin (Gumroad) | winkelplaatje is een kat als logo | "Cut. Connect. Print." | doet het met drie woorden; de fout van de koper komt niet voor |
| Click Bind nu | twee keer dezelfde avatar; op de site met rood foutlabel | foutmelding (site), "when Automatic Weights fail" (naam Gumroad) | 0 beoordelingen |

Les: beide openen met wat jij doet en krijgt, niet met wat stuk is. Snelheid of "beter dan" kunnen wij niet beloven; een arm die omhoog gaat wel.
## Gumroad, veld voor veld
| Veld | Oud | Nieuw |
|---|---|---|
| Name | Click Bind: when Blender's Automatic Weights fail | Click Bind: your Blender character moves with its rig |
| Summary | Your character follows its rig, so you can finally pose it. This Blender add-on is for "Bone Heat Weighting: failed to find solution", when Automatic Weights fail. Tested on VRoid avatars. Results vary by model. | Raise an arm, bend a knee and pose your character on the rig you already have. A Blender add-on for when Automatic Weights fail. Tested on VRoid avatars. Results vary by model. Not usable on your character? Full refund within 30 days. |
| Blok 1, kop | You raise the arm bone. The arm finally follows. | *gelijk laten* |
| Blok 1, tekst | Click Bind is a Blender add-on that binds your character to the rig it already has, for when Automatic Weights gives up. / Prices exclude tax. Sales tax or VAT is added at checkout where it applies. | Bend a knee, too, and see your character strike its first pose. Select the body, clothes and hair along with the rig you already have, then click Bind to rig, so you can pose your character. It works offline, with nothing else to download. / *belastingzin naar blok 3* |
| Blok 1, beeld en onderschrift | twee avatars, "Blender renders. ..." | *gelijk laten* |
| Blok 2, kop | "Bone Heat Weighting: failed to find solution" | Stuck in a T-pose. Then the arm goes up. |
| Blok 2, tekst | Your character is modeled, the rig fits, and nothing moves. Click Bind is the step in between. | With Automatic Weights, Blender said "Bone Heat Weighting: failed to find solution for one or more bones" and the arm stayed put. We bound the same character to the same rig with Click Bind. The arms followed the rig and the fingers bent on their own. The shoe still tore when we bent the leg deeply. / The test: a VRoid sample avatar, its weights removed, in Blender 5.3. Automatic Weights left most of the vertices without weights. Click Bind gave all 25,152 a weight. |
| Blok 2, beeld | stond onder "Same character, same rig, two binds." | meetbeeld ("The arm follows the bone.") hierheen. Oude kop en tekst "Same character ..." weg: alles staat nu hierboven |
| Blok 3, kop | Three steps to a character that moves. | $14.99 once. Not usable on your character? Full refund. |
| Blok 3, tekst | (stappen, installeren) | Reply to your Gumroad receipt within 30 days and we refund you in full. No subscription. Prices exclude tax. Sales tax or VAT is added at checkout where it applies. / Not sure you need it? **[Try the free fixes first](https://dortus.com/click-bind/gids/bone-heat-weighting-failed/?utm_source=gumroad-bind-gratis&utm_medium=winkel&utm_campaign=bind)**. They use only Blender. Do Automatic Weights already work? Keep using them. |

Daarna ongewijzigd: "Three steps ...", "First time in Blender?", "How it works." en de rest, met alle grenzen.
## dortus.com/click-bind/ (zit in de patch)
| Plek | Oud | Nieuw |
|---|---|---|
| Kop en beeld | Your character finally moves with its bones. | *gelijk* |
| Onder de kop | "Bone Heat Weighting: failed ..." You raise the arm bone and the arm stays put. Click Bind binds your character to the rig it already has, so you can pose it. | Raise an arm, bend a knee and see your character strike its first pose. **[goedgekeurde zin, letterlijk]** Made for when Blender's Automatic Weights fail. |
| Onder de knop | prijs, belasting, garantie, BOOTH-vragen | $14.99 once, no subscription. Prices exclude tax. Results vary by model. Not usable on your character? Reply to your Gumroad receipt within 30 days for a full refund. *(rest naar blok 3)* |
| Blok 2 | Same character, same rig, two binds / eerst importinstellingen | Stuck in a T-pose. Then the arm goes up. / eerst wat je ziet, met de schoen erbij; de volledige test daaronder |
| Blok 3 | How it works | nieuw blok: prijs, garantie, gratis hulppagina, knop met eigen meetlabel `click-bind-gumroad-prijs`. "How it works" staat er ongewijzigd onder |
## Voor de keurder en de hoofdchat
1. De keuring van M15 liet de foutmelding vóór de goedgekeurde zin staan. Hier staat hij in blok 2, omdat de opdracht "droom eerst" is. De zin zelf is niet veranderd.
2. Bron van elke uitspraak: de huidige pagina's. Arm en knie volgden op drie VRoid-avatars, de vingers en 25.152 op AvatarSample_D. Geen nieuw cijfer.
3. Versie: beide pagina's zeggen 0.2.3. Pas naar 0.2.4 als die zip echt in de winkel staat (site: twee plekken).
4. **Grootste rem in de eerste schermvulling is het beeld op de site**, met rood foutlabel. Het winkelbeeld van Gumroad ("The arm finally follows.") heeft dat niet. Voorstel: dat beeld ook op de site, na de blinde test. Zit niet in de patch.
5. "CC0" bij AvatarSample_D op beide pagina's: volgens M23 staat in het bestand een VRoid Hub-licentie. Eerst uitzoeken; ik heb het woord niet nieuw gebruikt.
