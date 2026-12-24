# D105: uitleg "benen iets open zetten" (24 dec). Concept, niets geplaatst
Patch: `d105-benen.patch`, past op site 4d91df1 (`git apply --check` goed). Eerst laten keuren en in een browser bekijken: ik mocht geen Chrome.
**Bewijs:** een figuur, 7 van 9 in Blender 5.3 bij 10 graden (GEZIEN, json en log). De 3 zonder spreiden is een eerdere meting; de run zonder spreiden in dezelfde opzet loopt nog. **Zet de patch pas live als die ook 3 geeft**; wijkt hij af, pas dan "from 3" op drie pagina's aan.
## 1. Klopte de uitleg van E51? Bijna. Vier dingen hersteld
| E51 | Wat er mis was | Nu |
|---|---|---|
| "Click Make watertight" | Die knop bestaat pas na **Check mesh** (`paneel.py`). Je loopt vast | Check mesh staat ervoor |
| Eerst R 10, "als de voet naar binnen gaat -10" | Gokken is niet nodig: R met een plusgetal draait met de klok mee, in 4.5 en 5.3 (broncode) | Links op je scherm: 10, voet -10. Rechts: andersom |
| "Left thigh bone" | Links van wie? VRoid 0.x staat met de rug naar je toe (GEZIEN in 2 bestanden) | "The leg on the left of your screen", en de rug is goed |
| Numpad 1 | Veel laptops hebben die toets niet | View > Viewpoint > Front |

- Namen Object Mode, Pose Mode en View > Viewpoint > Front kloppen in 4.5 en 5.3 (GEZIEN: broncode op GitHub, en 5.3 lokaal). De botnaam staat linksboven in beeld, dus een beginner ziet of hij goed zit. In 4.5 is niets gemeten.
- Houding niet toepassen klopt: Pro leest het figuur en de botten zoals ze in beeld staan (`gesloten.py`, `rig.py`). Na Make watertight beweegt het lichaam niet meer mee; dat staat er nu bij.
- Voet terugdraaien: het voetbot is van voren klein. Daarom "the small bone at the ankle", met de naam als controle.

**Kortste versie (voor mail of reactie):**
> Before Make watertight: click the armature, switch to Pose Mode, choose View > Viewpoint > Front. Leg on the left of your screen: click the thigh bone, press R, type 10, Enter; click the ankle bone, press R, type -10, Enter. Other leg: -10, then 10. Back to Object Mode, click the body, then Check mesh, Make watertight, Figure from rig. Good: a gap between the legs and flat soles.
## 2. Wat de patch doet
- `/click-joints/vroid/#legs`: blok in stap 5, voor Check mesh, met "It worked if ..." en een verwijzing in stap 1.
- `/click-joints/docs/`: er was nog geen antwoord over kleding. Nieuw: "Does the outfit matter?" (`#outfit`), plus "7 of 9" achter het broekfiguur in de uitslagen.
- `/avatar/`: link achter "Check the outfit first". Meting: Amami-gebeurtenis `naar-benen-uitleg`. Datums in de sitemap bijgewerkt.
- Lange jas: "Don't expect much from this with a long coat". "Usually doesn't help" is niet gemeten, alleen voorspeld.
- AvatarSample_A staat UIT, als HTML-commentaar met `[NUMBER]` op vroid en docs (wel zichtbaar in de paginabron). Aanzetten: getal invullen en uit het commentaar halen. Komt er geen winst uit, dan weghalen.
## 3. Zinnen die veranderen (de zin zelf blijft waar, er komt iets achter; niet in de patch, behalve avatar)
| Waar | Voor | Na |
|---|---|---|
| `/`, `/click-joints/` (2x), `/click-joints/try/`, `/avatar/free-kit/`, `/avatar/vroid-figure/`, gids vroid-vrm (2x), vrm-to-stl, vtuber | "... trousers whose legs touch, Pro usually skips the knees and hips." | + "Trousers? [Open the legs a little in Blender first](/click-joints/vroid/#legs)." |
| gidsen mmd, vrchat (2x), ai-3d-model, articulated, hinge, make-poseable, mixamo | "Where the legs touch, as in a long coat or wide trousers, Pro usually skips ..." | laten staan: alleen op VRoid gemeten |
| `/click-joints/joint-check/` tip | "Change the outfit in VRoid Studio, export again and drop the new file here." | + "Or keep the trousers and [open the legs in Blender](/click-joints/vroid/#legs)." |
| `/click-joints/free/` | "Pro does not solve this: with a long coat, or trousers ..." | "Pro does not solve this by itself: ... For trousers, [open the legs first](/click-joints/vroid/#legs)." |
| `gewrichten-check/spreid-pagina.js` (E53, uit) | "Click the left thigh bone ... If the foot moves inward, undo" | stappen hierboven, met Check mesh |
| d102: 01, 03, 04, 06 (2x), 09, 10 | "... Pro usually skips the knees and hips." (06 FAQ: "it usually skips them.") | + "For trousers, opening the legs a little in Blender first can help: one VRoid character went from 3 to 7 of 9 joints." In winkels zonder link: "Steps on dortus.com/click-joints/vroid" |
| d102: 12 BOOTH (3 plekken), `/ja/avatar/` regel 162 | ズボン ... スキップされます | Japanse zin nog maken en laten nalezen; `ja/click-joints/vroid` heeft de stappen niet |

De rij "8, 6, 3, 3, 2 and 0" blijft overal staan: dat is zonder spreiden, met een klik.
## 4. De print
- In Blender (GEZIEN): zool vlak, 16 bij 42 mm per voet op de grond, elke voet 27 mm verder naar buiten, dus samen ruim 5 cm breder. Figuur 304 mm hoog.
- Bredere stand helpt zijwaarts, naar voren en achteren niet (GOK). Losse gewrichten kunnen het figuur alsnog laten zakken.
- Geen enkelgewricht: benen dicht betekent schuine zolen. "More bones (ankles too)" zet enkels, maar is met gespreide benen niet geprobeerd.
- Op de pagina: "On that figure, in Blender, the soles were flat ... How steady it is depends on your model, your printer and how tight the joints are." Niet zeggen: "stands better" of "stands on its own".
