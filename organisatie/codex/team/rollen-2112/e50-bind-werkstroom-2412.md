# E50 · Click Bind in de werkstroom · do 24 dec 2026
**Voor Thijs.** Wie Click Bind al heeft, kunnen we op het goede moment helpen, maar nieuwe kopers komen alleen als een ander ons noemt. Dat de concurrent goed verkoopt door zijn plek in Auto-Rig Pro is een vermoeden: hij stond binnen vier weken na zijn start ook in een video die 123.000 keer is bekeken. Het beste begin is Rigify, dat gratis in elke Blender zit: daar laten zien dat het werkt, en dan de maker van CGDive vragen het te noemen. Ik reken op ongeveer 4 extra verkopen in 60 dagen (gok), en niets hiervan gaat door als versie 0.3 de proef op 98 figuren niet haalt.
GEZIEN = zelf gelezen of nagerekend, DERDEN = van een ander, GOK = schatting. Niets in Blender gedraaid. AR = [Addon Radar](https://addonradar.com/guides/rigging-add-ons/), 24 dec. 9 zoekvragen.
## 1. Waar komen ze vandaan?
**Alleen de eerste drie laten het binden aan Blender over.** De rest levert een figuur dat al gewichten heeft; daar zijn wij pas nodig als die slecht zijn of als er kleding bij komt.
| Gereedschap | Gebruik (24 dec, tenzij anders) | Kan een andere add-on erbij? |
|---|---|---|
| **Auto-Rig Pro** | [73.000+ verkocht](https://addonradar.com/addon/auto-rig-pro/) (AR, DERDEN) | Geen openbare haak gevonden. Vier vaste keuzes onder [Bind Engines](https://www.lucky3d.fr/auto-rig-pro/doc/auto_rig.html), twee van anderen, met partnerlink (GEZIEN). Alleen de maker kan ons toevoegen |
| **Rigify** | zit in Blender, geen teller | Haak voor nieuwe rigsoorten, niet voor gewichten. Het paneel verdwijnt bij het gemaakte skelet ([broncode](https://github.com/blender/blender/blob/main/scripts/addons_core/rigify/ui.py), GEZIEN). Wij kunnen het wel herkennen, aan `rig_id` |
| **CloudRig** | [127.000 downloads](https://addonradar.com/addon/cloudrig/) (AR, DERDEN) | Niet gekeken: hun code staat op een site die onze agents weigert |
| Mixamo | geen recent getal gevonden; hulpje [Mixamo Rig 97.000 downloads](https://addonradar.com/addon/mixamo-rig/) (AR, DERDEN) | Nee, website. Wel het bestand openen en opnieuw binden |
| AccuRig | "200.000+ makers", juli 2025 (eigen opgave, uit een zoekresultaat, DERDEN) | Nee, los programma; geen haak gevonden |
| Tripo en Meshy | Tripo 6,5 miljoen, maart 2026 (zoekresultaat, niet nagelezen); Meshy: bronnen spreken elkaar tegen | Nee, websites |
| VRM-add-on | nieuwste versies: [30.487 downloads van 4.10.5](https://github.com/saturday06/VRM-Addon-for-Blender/releases) sinds 11 nov (GEZIEN) | Ja, een haak bij openen en opslaan (E10). Maar een VRM heeft al gewichten |

**Over de concurrent:** Auto-Rig Pro noemt hem als bindkeuze sinds [versie 3.78](https://www.lucky3d.fr/auto-rig-pro/doc/updates_log.html) (GEZIEN, zonder datum). Hij begon 14 juli en stond op 9 aug in de grote video (M15). Wat hoeveel verkocht, is niet te scheiden.
## 2. Wat kunnen we zelf?
**Eerst een misverstand: Click Bind staat niet in het Ctrl+P-lijstje, en dat kan ook niet.** Dat lijstje zit vast in Blender zelf ([broncode](https://github.com/blender/blender/blob/main/source/blender/editors/object/object_relations.cc), `parent_set_invoke_menu`, GEZIEN). Wij staan al wel onder Object > Parent en rechtermuisknop > Parent. De toets overnemen: niet doen.
**Al aanwezig (0.2.5 en 0.3):** alleen vervormbotten, stuurbotten eruit, handen zoeken op vorm. Rigify zet Deform zelf alleen aan op zijn DEF-botten, dus "alleen de vervormbotten" werkt daar in principe al. Niets herkent Rigify of Auto-Rig Pro bij naam, en ik vond geen proef op een van beide.
**Fout gevonden:** ik bootste het skelet van een Rigify-mens na (322 botten, uit hun broncode) en liet onze eigen code erop los. Rigify knipt armen en benen in twee stukken; onze houdingscontrole ziet dat knippunt als elleboog en knie (`DEF-upper_arm.L.001`, `DEF-thigh.L.001`). Hij buigt dus halverwege de bovenarm: kans op valse waarschuwingen, en de echte elleboog wordt niet getest. De gewichten zelf raakt dit niet. Handen: 2 van 2 goed gevonden. Nog niet in Blender bevestigd. Script: kladmap zwerm/E50/`rigify_sim.py`.
| Idee | Agentwerk (GOK; ijkpunt E2: kern bouwen en meten 80 min) | Risico |
|---|---|---|
| **A. Rigify goed maken:** elleboog en knie over de knip heen zoeken; bij een skelet dat nog niet gemaakt is: "Click Generate Rig first, then select the new rig" | 1 tot 2 uur plus een Blender-ronde | laag; na de 98, want de code verandert |
| **B. Proef op 5 figuren met Rigify en 5 met CloudRig**, uitslag met missers op de hulppagina | 2 tot 3 uur | uitslag kan tegenvallen; dan niet noemen |
| **C. Melding na mislukte Automatic Weights:** "[aantal] vertices got no weight. Try Click Bind?" Kijkt na het binden of er punten leeg zijn; eenmaal per keer, uit te zetten | 2 tot 3 uur, met vensterproef in 4.2 en 5.3 | middel: loopt steeds mee en kan storen. Blender geeft de foutmelding zelf pas vanaf 5.2 door, dus lege punten tellen |
| **D. Knop in het Weights-menu en bij Vertex Groups** | een half uur | laag |
| E. Regel in het paneel van Auto-Rig Pro zetten | half uur | technisch mogelijk, zonder vragen niet netjes: **niet doen** |

**C en D brengen geen nieuwe kopers**, want alleen wie al betaalde ziet ze. Ze schelen terugvragen en slechte beoordelingen. C is pas zinvol na 10 verkopen.
## 3. Twee makers (CONCEPT, eerst keuren; niets voor 28 dec)
**1. CGDive**, eigenaar van de add-on-gids. Verkoopt zelf [Game Rig Tools](https://addonradar.com/addon/game-rig-tools-blender-addon-game-rigs/) ($14,99, 1.100+, DERDEN) en schrijft in de gids dat Voxel Heat bij Rigify voorligt door zijn eigen Rigify-stand (GEZIEN). Heeft eraan: een getest antwoord voor lezers met Rigify, en een partnerlink als Thijs die aanzet (staat nu uit). Wij staan nog niet in de gids (GEZIEN, sitemap). **Als antwoord in de lopende draad**, pas na de correctie van D56 en na proef B.
> **Click Bind on Rigify rigs: want to pick the hard one?**
> Hi, thanks again for taking the Bone Heat article. Your page on Adaptive Auto Skinning compares the options for Rigify users, so I tested Click Bind on generated Rigify rigs. The results, misses included, are here: [LINK]
> Is there a Rigify character that always gives you trouble? Send me the name or a link and I'll run it and tell you what happened, good or bad. It doesn't do faces well, so I'd leave those out.
> If you find it useful, would it fit under Weight Paint & Vertex Groups in your directory?
> Thijs, Dortus

**2. De maker van Auto-Rig Pro.** Heeft eraan: een vijfde keuze die geen videokaart nodig heeft, en partnergeld zoals bij de andere twee. Eerlijk: met vier keuzes is de nood klein, en E10 zei nee. Daarom alleen als 0.3 slaagt. E10 heeft ook een bericht over Click Joints klaar: **stuur er een, niet allebei.** Het contactadres is voor kopers en de site is Frans: eerst nakijken of een koud bericht daar mag (`mails-regels-2212.md`).
> **Click Bind as a bind engine in Auto-Rig Pro?**
> Hi, I'm Thijs, maker of Click Bind, a small Blender add-on that binds a character when heat maps leave parts without weights. I saw that Auto-Rig Pro can use two skinning add-ons from other makers, and I'd like to ask if a third would be welcome.
> It runs on the processor, so it needs no graphics card. Your side would be one call with the meshes and rig selected: `bpy.ops.object.click_bind()`. It writes normal vertex groups and an Armature modifier. I haven't tested it on an Auto-Rig Pro rig yet. If you're open to it, I'll do that first and send you the results, including what went wrong.
> If it's not a fit, no problem at all.
> Thijs, Dortus

**Niet vragen:** CloudRig (gratis studioproject; een betaald product past daar slecht, GOK), kleine rigmakers als RigForge en BlenQuick (0 tot 80+ verkocht, met eigen bindknop).
## 4. Rangorde, extra verkopen in 60 dagen (GOK; zonder dit rond 4)
| # | Wat | Extra | Stopgrens |
|---|---|---|---|
| 1 | A en B, daarna CGDive | 2 (kans op vermelding 4 op 10, dan rond 5) | B: minder dan 5 van 10 bruikbaar, dan niet noemen en niet mailen. Geen antwoord in 14 dagen: klaar, geen herinnering |
| 2 | Auto-Rig Pro vragen | 1 tot 2 (kans 1 op 20, dan rond 30) | een bericht; stil na 21 dagen: klaar |
| 3 | Hulppagina "Rigify: Bone Heat failed" uit B | 1 | 30 dagen en minder dan 20 bezoeken: niet uitbreiden |
| 4 | D, later C | 0 | C alleen na 10 betaalde verkopen |

**Boven alles:** haalt 0.3 de 98 niet (GRENS.md), dan vervalt deze hele lijst. Dag 14 onder 5 verkopen: ook stoppen (D72).
