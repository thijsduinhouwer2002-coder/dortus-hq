# Gumroad-koperteksten Click Joints Pro (V2 Klantrelaties), di 22 dec 2026

Aanleiding: `koperronde-2212.md` punt 1, 3, 4 en 8. Niets geplaatst, niets gecommit, geen kassa geopend, geen Blender gestart. Oude teksten: letterlijk uit curl van 22 dec, ongeveer 02:20 NL (Gumroad Pro en bundel, HTTP 200). Plaatsen doet de hoofdchat.

## 1. Bewijs voor de hoeken
**Is de gratis kit met Pro 1.2.30 gemaakt? Nee, niet precies.**
- Verkocht: `click_joints_pro-1.2.30.zip`, code van commit `bacb2b21eb` (15 dec 20:51), live op Gumroad en Superhive sinds 15 dec 22:14 (`commercie/geplaatst.md` r826).
- Kit: workflow-run 49894467333 op commit `eb48e31528` (16 dec 21:14), dus na `d6b13b70a0` (16 dec 21:10).
- Verschil in de add-on tussen die twee (GEZIEN, `git diff bacb2b21eb d6b13b70a0`): `gesloten.py` (Make watertight krijgt een schil van 2 voxels) en `betaald/glad.py` (niet geregistreerd). In de verkochte zip zit die schil niet en `glad.py` ook niet. `rig.py`, `figuur.py`, `maat.py` en `nek_ruim.py` zijn in de zip gelijk aan beide commits.
- De schil verandert twee hoeken: nek 20 naar 15, linkerheup 56 naar 60 (`proef/2026-12-16-watertight/verslag.md`).

**Er is wel een eigen meting van de verkochte zip**, dus er ontbreekt niets. AvatarSample_D, 30 cm, Blender 5.3.0, 17 dec: `commercie/filmpjes/pilot-pro/bron-controle.json` en, los daarvan, `dortus-lokaal/week-1218/werk/d/bouw.json`. Allebei dezelfde uitslag:

| Gewricht (figuur D, 30 cm) | Verkochte 1.2.30 | Gratis kit (nieuwere code) | In onze tekst |
|---|---|---|---|
| Knieën, scharnier | 0 tot 135 | 0 tot 135 | up to 135 |
| Ellebogen, scharnier | instelling 135, in de praktijk van het model ongeveer 130 | ongeveer 130 | about 130 |
| Heupen, scharnier, alleen naar voren | links 56, rechts 60 | 60 en 60 | about 55 |
| Nek, kogel | 20 elke kant | 15 elke kant | 15 to 20 |
| Schouders, kogel | 20 elke kant | 20 elke kant | about 20 |

- Ellebogen: 129,8 graden volgens `commercie/filmpjes/week-1218/A1/bron.md`; op de kit raakt de onderarm bij 130 (`organisatie/codex/hoekmeting-2026-12-17/LEESMIJ.md`).
- Andere VRoid-figuren met de verkochte zip: E (30 cm) schouders 20 en 25, nek 30, heupen 58; F (25 cm) schouders 20, nek 4, heupen 57 (`week-1218/werk/e` en `f`). Dus het verschilt per model.
- Alles is in Blender gemeten, niets geprint. Dat een geprinte figuur blijft staan is niet bewezen; de tekst zegt daarom "standing and walking poses" (staat al live op dortus.com/avatar/), niet dat hij blijft staan.

## 2. Wat waar is over de armen
- **Klopt:** de VRoid-figuren staan in T-houding. Zelf uitgelezen uit de VRM-bestanden D, E en G: de bovenarm staat 2,7 graden onder horizontaal. Met 20 graden kantelen komt hij op ongeveer 23 graden onder horizontaal. Langs het lichaam hangen is ongeveer 90. Dat kan dus niet.
- **Eerst in A-houding zetten: niet getest op VRoid, dus niet noemen.** Pro leest de rig zoals hij staat (docs: "The rig is read as it is posed"; `rig.py` gebruikt `pose.bones`), dus het kan in theorie. De enige proef met armen 45 graden omlaag, op het T-houding-model van een koper (1.2.27), ging mis: schouders "too close to another joint" (`commercie/antwoorden/2026-12-13-everret-tpose.md`). Een MakeHuman-figuur die al in A-houding stond kreeg wel beide schouders (1.2.25 en 1.2.26, 25 graden), maar dat is geen VRoid.
- **Armen omlaag als vast beeldje** (Make figurine) is wel getest, 70 graden omlaag, figuur D, 20 cm (`architectuur.md`, `maak_beeldje.sh`). Dat beweegt niet, dus het is geen antwoord op deze vraag. Niet genoemd.
- **Open proef voor de bouwer:** figuur D, bovenarmen 45 en 60 graden omlaag in Pose Mode, dan Make watertight en Figure from rig met 1.2.30. Lukt dat, dan wordt "do not hang down" een tip in plaats van een grens.

## 3. Teksten
### (a) Beweging: nieuwe FAQ-vraag
**Plek Gumroad Pro:** kop "Questions before you buy", als tweede vraag, na "Does it work with my character?" en voor "Are the joints strong enough to assemble?".

**Oud 1 (staat er niet):** nieuwe vraag. **Nieuw 1:**
```
<p><strong>How far do the joints move?</strong><br>On our VRoid sample figure (30 cm, measured in Blender) the knees bend up to 135 degrees and the elbows to about 130. Each leg swings forward up to about 55 degrees, not back or sideways. The head tilts 15 to 20 degrees each way, the shoulders about 20. Good for standing and walking poses with bent arms. This figure starts in a T-pose, so its upper arms stay out to the side and do not hang down. Every model is different: a ball joint bends 30 degrees at most, sometimes only a few. Pro lists a range for each joint it placed, but a limb or clothing can get in the way sooner, so drag Bend and look at every joint before you print.</p>
```
**Oud 2 (in "Are the joints strong enough to assemble?"):**
```
A ball bends up to 30 degrees; knees and elbows that bend one way and stop are a Pro hinge (90, 115 or 135 degrees). How well a joint holds
```
**Nieuw 2** (de zin over buigen verhuist naar de nieuwe vraag; de standen 90, 115 en 135 staan al onder "What you get"):
```
How well a joint holds
```
**Beperking bij de eerste uitleg over bewegen** (afspraak hoofdchat en Codex, 02:30). Dit vervangt de eerdere regel in "Not yet": de beperking staat een keer kort hier, de getallen staan in de FAQ.

**Oud 3 (Gumroad Pro, derde alinea):**
```
Bend the knees. Swing an arm. Turn the head.
```
**Nieuw 3:**
```
Bend the knees. Bend an arm. Turn the head.
```
**Oud 4 (Gumroad Pro, einde alinea "Not a split tool."):**
```
and ball joints at the shoulders and neck, and at the hips where a ball fits.</p>
```
**Nieuw 4:**
```
and ball joints at the shoulders and neck, and at the hips where a ball fits. On our VRoid sample the knees and elbows bend, the head tilts, the shoulders tilt a little and each leg swings forward. It starts in a T-pose, so its upper arms do not hang down along the body. The degrees are in the FAQ below.</p>
```
**Superhive Pro, beschrijving:** zelfde twee wijzigingen in dezelfde alinea's, met als laatste zin `The degrees are on the FAQ tab.` De live tekst is met curl niet te lezen (403): zoek de oude zinnen eerst in Chrome op. Op 15 dec stonden ze er (`commercie/geplaatst.md` r809), op 21 dec is de pagina gewijzigd.
**itch Pro:** Oud 3 en Oud 4 staan er ook (curl); zelfde wijzigingen, met "in the FAQ below".
**Bundel, eerste alinea.** Oud: `with knees that bend and arms that swing.` Nieuw: `with knees and elbows that bend.`

**Bewijs voor de laatste zin van Nieuw 1:** `scharnier_beweeg.py` r274 (zelfde code in de verkochte zip): een scharnier kleurt pas rood voorbij het bereik uit de lijst. Raakt de onderarm de bovenarm eerder, dan wordt niets rood. Daarom staat er "look at every joint" en geen belofte over rood.

**Superhive Pro, tab FAQ:** nieuwe vraag met dezelfde tekst als Nieuw 1 zonder HTML, direct na het antwoord op "Does it work with my character?". Superhive geeft 403 op curl: de hoofdchat kijkt eerst in Chrome of er al iets over graden staat en haalt een zin "up to 30 degrees" dan weg.
**itch Pro (extra):** daar staat Oud 2 ook letterlijk (curl 200). Zelfde wijziging.
**27 dec:** niets terug, blijft staan.

### (b) Optie Personal tijdens de actie
**Plek:** Gumroad Pro, versie "Personal", veld beschrijving.
**Oud:**
```
For one person and your own figures (not for sale). Want to sell what you make later? Upgrade to Studio anytime for the $30 difference: email your order number to thijs@dortus.com.
```
**Nieuw tot en met 26 dec:**
```
For one person and your own figures (not for sale). Planning to sell what you make? Studio is $34.30 through Dec 26, $21 more than Personal. Upgrading later costs $30: email your order number to thijs@dortus.com.
```
**27 dec, 07:00 NL terug:** de oude tekst hierboven, letterlijk.
**Bewijs:** curl: Personal 1900 cent, Studio 3000 cent erbij, XMAS30 30% op beide opties, geldig tot 2026-12-27T05:59Z (27 dec 06:59 NL). $49 min 30% is $34.30, $19 min 30% is $13.30, verschil $21.00. Later opwaarderen: $13.30 plus $30 is $43.30, dus $9 duurder dan nu Studio.

### (c) Bundelzin
**Plek:** Gumroad, pose-and-print-bundle, kopje in de beschrijving.
**Oud:** `Click Joints Pro, Personal licence ($19 on its own)`
**Nieuw:** `Click Joints Pro, Personal licence (regular price $19)`
**27 dec:** niets terug; klopt ook na de actie.
**Bewijs:** Pro kost los nu $13.30; de gewone prijs is $19. Click Bind blijft $14.99, dus dat kopje klopt.

### (d) Kenmerk Blender
**Plek:** Gumroad Pro, kenmerk "Blender" naast de prijs.
**Oud:** `4.2 LTS, 5.2 LTS, 5.3`
**Nieuw:** `4.2 or newer (best in 4.5 and newer)`
**27 dec:** niets terug.
**Bewijs:** dezelfde woorden staan al in de beschrijving ("Blender 4.2 or newer, best in 4.5 and newer"). De vaste tests draaien op 4.2.23, 5.2.3 en 5.3.0; 4.5 zelf zit daar niet in.

## 4. Voorstel voor Thijs: 30% op de bundel (geen besluit)
| | Koper betaalt | Wij houden ongeveer over |
|---|---|---|
| Bundel nu | $27.00 | $22.72 |
| Bundel met 30% | $18.90 | $15.66 |
| Alleen Pro in de actie | $13.30 | $10.78 |
| Pro en Click Bind los in de actie | $28.29 | $23.04 |

- Per bundelverkoop scheelt het **$8.10** aan prijs en ongeveer **$7.06** na kosten. Kosten: 10% plus $0.50 (GEZIEN, gumroad.com/pricing, eerder vastgelegd in de repo) en 2,9% plus $0.30 kaartkosten (DERDEN, https://checkoutpage.com/blog/gumroad-fees). Btw, affiliates en Discover niet meegerekend.
- Nu scheelt de bundel de koper maar $1.29 ten opzichte van los kopen. Met 30% wordt dat $9.39.
- Wie anders alleen Pro kocht, levert met de bundel ongeveer $4.88 meer op. Wie anders beide los kocht, levert ongeveer $7.38 minder op.
- **Advies: ja, tot en met 26 dec**, met XMAS30 ook op de bundel. Tweede punt: de bundel belooft 30 dagen geld terug, Pro los 14 dagen.

## 5. Keuring
Aparte keurder, alles in `gumroad-koperteksten-2212-keuring.md`.
- (b), (c), (d): **ja**, 8/8/8.
- (a) Nieuw 1 en 2 (FAQ): eerst nee, nakeuring **ja**, 8/8/8.
- (a) Nieuw 3 en 4, Superhive-variant en bundelalinea: **ja**, 8/8/8. Superhive alleen als de oude zinnen er in Chrome echt staan.
- Na die keuring toegevoegd aan Nieuw 4, op voorstel van de keurder en niet opnieuw gekeurd: "the shoulders tilt a little".
- Jaagt (a) kopers weg? Oordeel keurder: nee, wekt eerder vertrouwen (niet gemeten).

## 6. Volgorde van plaatsen
1. Gumroad Pro in een keer opslaan: (b), (a) Nieuw 1 tot 4, (d).
2. Bundel: (c) en de eerste alinea.
3. Superhive Pro: Nieuw 3 en 4 in de beschrijving, Nieuw 1 op de FAQ-tab.
4. itch Pro: (a) Nieuw 1 tot 4.
5. **27 dec 07:00 NL, hoofdchat:** alleen (b) terug naar de oude tekst.

Controle met curl op Gumroad Pro: "How far do the joints move", "do not hang down along the body" en "through Dec 26" minstens 1; "Swing an arm", "A ball bends up to 30 degrees" en "4.2 LTS, 5.2 LTS" 0. Op 27 dec: "through Dec 26" 0.
