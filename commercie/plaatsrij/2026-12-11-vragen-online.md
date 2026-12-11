STATUS: GEKEURD (aparte keurder-agent, keuring-2026-12-11-vragen-online.md; moet-punt VRChat-testfiguur en kan-punt 2 verwerkt). Er valt niets te plaatsen door de hoofdchat; deel 3 is voor Thijs.

# Bestaande vragen online waar onze gidsen het antwoord op zijn

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Geen botcontrole omzeild.

## Uitkomst in één zin
**Ik heb geen 10 draden gevonden die passen, en ook niet één waar wij volgens de regels van dat forum een door ons geschreven antwoord mogen plaatsen.** Hieronder staat waarom, en wat wel kan.

## 1. Waar ik zocht (GEZIEN, vr 11 dec, gewone curl)
| Plek | Bereikbaar met curl? | Wat ik vond |
|---|---|---|
| Reddit (old.reddit.com en www, ook .json en .rss) | **Nee.** old.reddit geeft 302 naar `/login/?reason=lor2`, www geeft 403 | Niets te lezen. Hier staan de meeste vragen (GOK), maar zonder inloggen kom ik er niet in |
| Blender Artists (Discourse search.json, 26 zoektermen, na 1 jan 2026) | ja | 1 echte vraag die past: "Help Creating a Custom Articulated 3D-Printable Figure" (https://blenderartists.org/t/1656400). **Daar antwoordde Thijs-Dortus al op 3 dec.** De rest gaat over splitsen van beelden (Click Cuts, vriezer), mallen, of is geen vraag |
| Blender Stack Exchange (API, tag 3d-printing en titels met articulated, ball joint, poseable, print in place, vroid, mixamo, vanaf 2026) | ja | 18 vragen met tag 3d-printing in 2026, **geen** over gewrichten of figuren. Mixamo- en VRoid-vragen gaan over animatie of import, niet over printen |
| Bambu Lab-forum (Discourse, titels met joints, articulated, poseable, action figure, ball joints, vroid, mixamo) | ja, met 429 bij te snel zoeken | Alleen showcases en "wie heeft dit bestand". Eén oude vraag (feb): schoentjes passen niet op een figuur (https://forum.bambulab.com/t/236886), al 3 keer beantwoord |
| ask.vrchat.com (Discourse) | ja, daarna 429 | Geen vraag over printen; alleen updates en Unity-vragen |
| Yahoo 知恵袋 | **Nee**, 403 | Niets te lezen |
| forum.vroid.com, forums.creality.com, community.bambulab.com | geen antwoord (000) | Niets te lezen |

## 2. Regels die een antwoord van ons verbieden (GEZIEN, met link)
| Forum | Regel | Gevolg |
|---|---|---|
| Blender Artists | "Using AI to write a reply is not [fine] - you did not ideate those words." (staf, https://blenderartists.org/t/1598841). Ook: één zelfpromotie per week, en antwoorden tellen mee (staat al in `commercie/blender-click-joints/lancering.md`, punt 3) | Een antwoord dat wij schrijven mag daar niet. Thijs mag wel zelf antwoorden, in zijn eigen woorden |
| Blender Stack Exchange | "Generative artificial intelligence ... tools may not be used to generate content for Blender Stack Exchange" (https://blender.stackexchange.com/help/gen-ai-policy). Zelfpromotie mag alleen met vermelding en alleen als het antwoord zelf het probleem oplost (https://blender.stackexchange.com/help/promotion) | Idem: alleen Thijs zelf |
| Bambu Lab-forum | Geen AI-regel gevonden; wel "Don't post spam" (https://forum.bambulab.com/guidelines) | Zou mogen, maar er staat nu geen passende open vraag |

Onze eigen regel 5 (eerlijk) en regel 4 (naar buiten onder de naam van Thijs) wegen hier mee: een AI-tekst onder de naam van Thijs plaatsen op een forum dat dat verbiedt, kan niet.

## 3. Wat wel kan
1. **Reddit, door Thijs zelf.** Daar staan de vragen (GOK), en ik kan ze niet lezen. Zoektermen voor Thijs, sorteer op New, dit jaar:
   - r/VRoid: `3d print`, `figure`
   - r/VRchat: `3d print my avatar`
   - r/blender: `ball joint print`, `poseable`
   - r/3Dprinting en r/functionalprint: `articulated figure blender`
   - r/Mixamo: `3d print`
   Lees eerst de regels in de zijbalk (zelfpromotie, AI). Antwoorden in zijn eigen woorden. Gebruik de feiten hieronder, niet onze zinnen.
2. **Feiten per gids, als spiekbriefje voor Thijs** (geen kant-en-klare tekst):
   - **VRoid**: hernoem .vrm naar .glb en importeer met Bone Dir op Temperance; schaal naar ongeveer 300 mm; dunne armen hebben ruimte nodig voor een scharnier. Heupen worden scharnieren, geen kogels. Gids: https://dortus.com/avatar/gids/vroid-vrm-to-3d-print/?utm_source=reddit-thijs&utm_medium=antwoord
   - **VRChat**: VRChat geeft geen bestand; gebruik de .fbx of .blend uit de BOOTH-download of uit het Unity-project. Getest met CATS- en Unity-humanoid-botnamen, op een eigen testfiguur, nog niet op een echte VRChat-avatar. Gids: https://dortus.com/avatar/gids/vrchat-avatar-3d-print/?utm_source=reddit-thijs&utm_medium=antwoord
   - **Mixamo**: FBX in T-pose, schaal naar ongeveer 300 mm, Ctrl+A All Transforms. Eerlijk: op een echt Mixamo-model van een koper gaf Figure from rig op 10 dec alleen de ellebogen. Gids: https://dortus.com/click-joints/gids/mixamo-character-3d-print/?utm_source=reddit-thijs&utm_medium=antwoord
   - **Ball joint**: ongeveer 0,2 mm speling, wand rond de kom minstens ongeveer 1,5 mm, eerst een teststrip printen. Gids: https://dortus.com/click-joints/gids/ball-joint-3d-print-blender/?utm_source=reddit-thijs&utm_medium=antwoord
   - Zeg erbij dat het onze tool is ("I make this add-on").
   - Zet per subreddit `&utm_campaign=<sub>` achter de link (bijvoorbeeld `utm_campaign=r-vroid`), dan zien we welke sub iets oplevert.
3. **Elke maand opnieuw zoeken** op Blender Artists, Stack Exchange en het Bambu-forum met dezelfde zoekopdrachten (die staan in deze kaart). Een vraag op het Bambu-forum mag een kort, door een mens nagelezen antwoord krijgen.

## Wat ik niet deed
Geen inlogpogingen, geen nep-User-Agent, geen tekst voor Blender Artists of Stack Exchange.

## Ook in deze ronde (site)
Docs, stap 1: de hoogte lees je nu af aan de mesh, zoals in de Mixamo-gids: "scale it until the mesh is about 0.3 m tall. To check the height, select the mesh, press N and read Dimensions Z in the Item tab."
