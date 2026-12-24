# Keuring V31 · BlendKit-plakblad V30 · do 24 dec 2026
**Akkoord: JA na zes tekstwissels (W1 tot W6), daarna geen nieuwe keuring nodig.** Beelden en zip: zo plaatsen. GEZIEN = zelf bekeken, gelezen of met curl opgehaald. Geen Blender of Chrome gebruikt, het uploadformulier zelf niet gezien.

| Onderdeel | Oordeel | Waarom |
|---|---|---|
| Zip Click Bind | JA 9 | sha 571f574c...4db94b, 13 bestanden, manifest leesbaar (click_bind, 0.2.5, 4.2.0, GPL), COPYING erin, geen vreemde bestanden, geen netwerkcode, ruimt op bij uitzetten |
| 5 beelden Click Bind | JA 8 | geen tekst weg in kop of bijschrift, bijschriften kloppen, 1, 3, 4 en 5 melden "3D render", 2 "Blender screenshot" |
| 5 beelden Pro | JA 8 | alles leesbaar; 1, 2, 4 en 5 melden "3D render", 3 "Stills from a Blender recording". Niet voor printfoto's aan te zien |
| Naam Click Bind | NEE 6 | "Another Way to Bind" verkoopt de techniek: W1 |
| Korte regel, 01, 02, 16 | JA 8 | in vijf tellen duidelijk: figuur beweegt niet mee, dit kan het oplossen. Feiten gelijk aan de site |
| Blok 05 | NEE 7 | "Click Bind to rig" leest als productnaam: W2 |
| Blok 08 | NEE 7 | het sterkste punt ontbreekt, de eigen houdingstest: W3 |
| Blok 11 | NEE 7 | raadt eerst iets anders aan, zonder te zeggen waar alleen Click Bind werkte: W4 |
| Blok 14 | NEE 7 | alleen de tijdregel, W5; de rest klopt |
| Pro korte regel, B1, B3, B4 | JA 8 | droom eerst, cijfers gelijk aan de site, versie 1.2.30, geen printclaim, korting of teruggave |
| Pro B2 | NEE 6 | "hinges at the hips" klopt niet altijd: robot en hond in de beelden hebben daar kogels, onze docs zeggen kogel of scharnier: W6 |
## Wissels, letterlijk plakken
**W1, Name:** `Click Bind: Pose Your Character When Automatic Weights Fail` (zelfde belofte als op Gumroad)

**W2, blok 05, punt 2 en 3:**
```
2. **Press "Bind to rig".** Press **N** in the 3D Viewport and open the **Click Bind** tab. You can also use Object > Parent > Click Bind: bind to rig.
3. **Pose.** Read the report, then try the pose that gave you trouble. The knight below has no separate fingers, so "Hands: not found" is normal there.
```
**W3, blok 08: deze twee zinnen bovenaan, dan een lege regel. De zes punten blijven; vervang alleen het laatste.**
```
Click Bind does more than make a voxel copy: it also tries to keep separate parts with their own bones, leaves out control bones it recognizes and saves your old weights first. Then it tests its own work: in the background it raises the arms, bends the elbows, wrists and knees it finds, and names the spot where the mesh stretches far or a limb doesn't move.
```
```
- **A report every time:** vertices without weight, bones that got nothing, and what the pose test found. It does not catch every problem, so pose the character yourself too.
```
**W4, blok 11: de eerste alinea en de drie punten blijven. Alles daarna wordt:**
```
On the same 98, Automatic Weights gave a usable start on 8, Click Bind on 45, a voxel copy (made by a script) on 40, and the free add-on Surface Heat Diffuse Skinning on 30. On 10 characters, three of which we used while building Click Bind, only Click Bind gave a usable start. On 17, a free route did and Click Bind didn't. We used eight of the 98 while building it. We ran this test with version 0.2.4; for characters without old weights, 0.2.5 calculates the same weights.

You pay for the voxel copy route in one click, with a pose test and a report, not for a closer match. The free routes are worth trying first, certainly with a VRoid or anime avatar: separate the loose parts, or weight a voxel copy by hand. Each gave a usable start on 6 of those 13. If an arm and a knee pose well after that, you don't need Click Bind.
```
**W5, blok 14, het punt "On our laptop" wordt:**
```
- No fixed vertex limit, but detail takes time. The avatar in the main image has 25,152 vertices, and each one got a weight. On our laptop, about 17 seconds was typical. One character with about 39,000 vertices had not finished after 15 minutes.
```
**W6, Pro B2, het punt "Figure from rig" wordt:**
```
- **Figure from rig:** hinges with end stops at the elbows and knees, ball joints at the neck and shoulders, and a ball joint or a hinge at the hips.
```
## Hun regels (uploadpagina en richtlijnen, GEZIEN 24 dec)
- **Voldoet:** extensieformaat, geen maximumversie, vierkant hoofdbeeld boven 1024, voor en na in beeld, Engels, een eigen tab, handleiding en mailadres in de tekst, niets te downloaden. Hulplink, docs-anker en YouTube-video werken (curl).
- **Zwak punt 1:** "one-function add-ons will only be accepted if they are proved to be crucial", en uitleggen waarom het nuttiger is dan wat Blender zelf kan. W3 en W4 geven dat antwoord: 8 tegen 45, en 10 figuren waar alleen Click Bind werkte.
- **Zwak punt 2:** zij vragen een test in de nieuwste LTS. 0.2.5 draaide in 4.2 LTS en 5.3, niet in 5.2 LTS. Onze tekst is daar eerlijk over. Aanrader: `draai_025.py` ook in 5.2 LTS draaien, tijdens hun keuring mag ook. Pas daarna 5.2 noemen.
- **Kans op nee: ongeveer 1 op 4 (GOK).** Grootste gevaar: de keurder pakt een zwaar of gelaagd figuur en ziet Blender lang stilstaan. Bij "On Hold" herstellen en terugsturen, niet opnieuw uploaden.
## Naast SkinReady Lite (hun pagina, GEZIEN; de add-on zelf niet geprobeerd)
- **Aantoonbaar meer: een ding.** Lite weigert boven 15.000 punten; wij bonden een avatar van 25.152 punten, elk punt kreeg gewicht (logboek 0.2.5 in 5.3).
- Wij hebben getest en hun Lite-pagina noemt niet: kopie van oude gewichten die na sluiten blijft, lijst met hulpbotten om terug te zetten, fijnere huid per hand. Een houdingstest (Test Pose) zit daar alleen in de volle versie. Niet genoemd is geen bewijs dat het ontbreekt.
- **Zij sterker:** gratis, voortgangsbalk, stoppen met Esc, en zij beloven gewicht op elk punt. Bij ons bleven 5 van 98 bijna leeg.
- SkinReady niet noemen in onze tekst: we hebben hem niet geprobeerd.
## Kan later (houdt niets tegen)
- Beeld 2 tot 5 van Click Bind hebben onderaan een lege donkere strook; blokbeelden mogen niet-vierkant zijn, dus die mag eraf. In beeld 2 kort Blender zelf twee rapportregels af; dat is echt zo, W2 vangt de vraag op.
- Naast vijf andere add-ons daar (op 300 breed) vallen beide hoofdbeelden niet weg: rustiger dan Bro Car, verzorgder dan SkinReady Lite en KeyFix. De knie en schoen in beeld 5 staan er eerlijk bij, laten staan.
- Vraag over AI in het formulier: blijft zoals op het plakblad, niet invullen en eerst Thijs.
