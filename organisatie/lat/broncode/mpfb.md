# MPFB (gratis Blender-add-on: mensen maken en riggen, van MakeHuman)

Afkijker, ma 30 nov 2026 ±09:50 NL, issue #20. Waarom deze: Click Joints Pro wint op "Figure from rig", en wie in Blender een mens met rig wil zonder zelf te modelleren, pakt MPFB: met 356.067 downloads de grootste rig-add-on op Extensions die ik zag. Vraag: herkent onze knop de rigs die MPFB maakt, en wat doet MPFB slim. GitHub valt buiten de toegang van deze taak, dus de code komt uit de zip van Extensions.

## Feiten (curl, GEZIEN 30 nov ±09:30)
- Zip 2.0.18 van https://extensions.blender.org/add-ons/mpfb/ (sha256 c075b3e9b94b8e55..., 46,0 MB), Blender 4.2 en nieuwer, maker Joel Palmius (MakeHuman-gemeenschap). Niets uitgevoerd, alleen gelezen. ±80.000 regels Python.
- Licentie code **GPL-3.0-or-later** (manifest). De modellen en vormen van MakeHuman zijn **CC0 1.0** (DERDEN, LICENSE.md van github.com/makehumancommunity/makehuman, letterlijk in onze repo: `producten/blender-gewrichten/proeven/studio-figuren-2026-11-23/makehuman-base-LICENTIE.md`).
- **356.067 downloads, 38 reviews, gemiddeld 5,0** (https://extensions.blender.org/add-ons/mpfb/reviews/). Ter vergelijking op dezelfde site: CloudRig 121.305 en 37, EasyWeight 64.494 en 32 (GEZIEN).
- Tags: Add Mesh en Rigging (manifest).

## Wat ze slim doen (bestand en regels)
1. **Acht rigs om uit te kiezen, met een eigen standaard.** `ui/rigging/standardrig/properties/standard_rig.json`: Default, **Default (no toes) is de standaard**, Game engine, Game engine with breast, CMU MB, Mixamo, Mixamo unity, OpenPose. Plus Rigify (`data/rigs/rigify/`). Zo past de mens op elke pijplijn.
2. **Echte buiggrenzen in de rig.** Met de helpers (standaard "Lower + upper", `helperproperties/leg_helpers_type.json` en `arm_helpers_type.json`) zet MPFB IK-grenzen om de X-as: knie `lowerleg01` X -5 tot 150, elleboog `lowerarm01` X -40 tot 125, schouder `upperarm01` X -45 tot 90 (`entities/rigging/righelpers/leghelpers/defaultleghelpers.py` r. 9 tot 30, `armhelpers/defaultarmhelpers.py`). Precies wat Click Joints Pro leest (`grens_x` in `betaald/rig.py`: `use_ik_limit_x`).
3. **Botten in twee stukken tegen draaien.** De Default-rig splitst elk lid: `upperarm01` en `upperarm02`, `lowerarm01` en `lowerarm02`, `lowerleg01` en `lowerleg02`; het tweede stuk is alleen voor draaien (X en Z op slot, r. 38 tot 50). Het gewricht zit dus op de kop van het `01`-bot.
4. **Scriptbaar als belofte.** De maker antwoordt op reviews en wijst naar voorbeeldscripts; "all the 834 unit tests passes" (Joel-Palmius op een review "does not work", 4.5). Zelfde les als FLIP Fluids en Booltron: snel en zakelijk antwoorden op een slechte review.
5. **Klein houden wat je downloadt.** De zip heeft een kleine set; huid, haar, kleren en houdingen zijn losse gratis pakketten (tekst op de pagina).

## Wat gebruikers zeggen (38 reviews, GEZIEN)
- Lof: "Probably my most used add-on" (Michael-Grande), "MPFB is overwhelmingly the most pain-free and satisfying" van de gratis makers van personages (Wilskyler, die ook schrijft "Rigging (very smooth). Only tested Rigify/Mixamo side").
- Klachten: kleren en haar beperkt ("The clothing is a bit limited, and the hairstyles are not great", petersen1973), werkt niet op een bepaalde versie (twee keer), en de vraag om dieren (Bradley-Hardenbrook).

## Wat dit betekent voor ons (het gat)
**Click Joints Pro herkent de standaardrig van MPFB niet.** Ik heb de botnamen uit alle rigbestanden van MPFB door onze eigen herkenning gehaald (`herken` en `knie_kanten` uit `producten/blender-gewrichten/click_joints/betaald/rig.py`, regels 1 tot 274, zonder Blender gedraaid; GEZIEN):

| Rig in MPFB | Botten | Standaardgewrichten herkend (van 9) |
|---|---|---|
| **Default (no toes), de standaard** | 137 | **1: alleen de nek** (`neck01`) |
| Default | 163 | 1: alleen de nek |
| OpenPose | 24 | 5: ellebogen, knieën, nek (geen schouders en heupen: `LShoulder` en `LHip` zijn gewrichtspunten, geen kernnaam) |
| Game engine, Game engine with breast | 53 en 55 | 9 |
| CMU MB, Mixamo, Mixamo unity | 31, 52, 64 | 9 |
| Rigify human, human toes | 185 en 213 | 9 |

Oorzaak: `kant_en_kern("lowerarm01.L")` geeft kern `lowerarm01`, en die staat niet in `KERNEN`. Het afknippen van een volgnummer werkt alleen met een liggend streepje (`_1`, CloudRig), niet met `01` er direct aan vast. Zo vallen `upperarm01`, `lowerarm01`, `upperleg01` en `lowerleg01` weg; `neck01` staat er wel los in.

Waarom dit telt: wie een MPFB-mens maakt en op "Add rig" klikt zonder iets te veranderen, krijgt de Default (no toes). Klikt hij daarna Figure from rig, dan krijgt hij alleen een nek (GOK voor wat hij precies ziet: ik heb geen Blender in deze taak; de herkenning zelf is GEZIEN). Dat is onze sterkste knop op de populairste rig-add-on, en de lat zegt al "Rig lezen, één knop voor heel figuur: ons voordeel". Met de helpers aan geeft MPFB zelf de eindstop (knie 150, elleboog 125), dus na de fix zegt ons paneel "from rig" in plaats van "preset": precies het verhaal van de winkel ("elbows and knees stop where your rig stops").

Onze tests gebruiken de MakeHuman-mens wel, maar met Mixamo-namen (`e2e/scherm_mens.py` r. 3, `e2e/proef_mens.py`), dus dit gat zag geen test.

**Fix (issue bij Bram):** bij een kern met `01` achteraan die zonder `01` een kern is, het `01` weghalen; een `02` niet meetellen (dat is het draaistuk midden in het lid). Voor OpenPose ook `shoulder` en `hip` als kern van schouder en heup (alleen als er geen `arm` of `upleg` is; GOK of dat elders botst). Test: de botlijst van MPFB Default (no toes) geeft 9 van 9, en met de IK-grenzen van de helpers staat bij knie en elleboog "from rig".

**Kleiner, voor later:**
- MPFB-mensen zijn CC0, dus een gedetailleerd personage voor winkelbeelden kan eruit komen zonder AI en zonder licentiezorg (de blinde test vroeg om "gedetailleerd personage in plaats van tekenpop", kaart Click Joints Pro). Mag alleen als het eruitziet als een echt figuur en de blinde test hem GESLAAGD noemt.
- Een zin op de winkelpagina "Works with rigs from MPFB, Mixamo, Rigify, Auto-Rig Pro, ..." pas als de fix live is en een test groen is (regel 5: niets beweren wat niet klopt).
- Een filmpje "MPFB mens in 1 minuut naar een printbaar figuur" is een zoekterm met eigen publiek (GOK), na de fix.
