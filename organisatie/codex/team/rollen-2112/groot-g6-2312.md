# GROOT G6 · Gebouwen, steden en plekken in Blender · wo 23 dec 2026
**Uitslag: Photo to Building, 6,6. Goed voor een proef van een dag, nog geen bouwbesluit.** "Take a photo of a building front, mark one window, and it becomes a 3D building." Een gewone stadsgenerator raad ik af: te vol en te goedkoop.
Bronnen: verkoop, leeftijd en prijs van [Addon Radar](https://addonradar.com/for/architecture/) (DERDEN, afgerond, alles sinds de start). Gumroad en YouTube GEZIEN met curl. Superhive niet gekeken. Geen enkel product van een ander zelf gebruikt.
## 1. De verkoper en zijn markt
**[Archipack](https://blender-archipack.gumroad.com/l/ZRMyP)**, €49, 4,7 uit 296, teller verborgen, geen geld terug (GEZIEN). Eerste beeld is een YouTube-film. Tempo onbekend: er zijn maar 17 teksten, waarvan 6 sinds 18 dec 2025; vijf daarvan geven 1 tot 3 sterren. Hoe kopers hem vinden: niet gemeten.
Geprezen: gemak. Gemist: stabiel werken, versie 5.x en uitleg. Letterlijk, alle op die pagina:
- 15 sep 2026, 3 sterren: "Lots of Blender-crashing, operations that can't be undone"
- 25 jul 2026, 1 ster: "not working with the latest versions of blender (5.x) , crashing"
- 9 jun 2026, 1 ster: "Tutorials are years out of date."
- 19 dec 2025, 1 ster: "it doenst work for more than 5 minutes without crashing..."
- 5 dec 2025, 5 sterren: "was able to make cool looking interiors."
- 23 mei 2024, 5 sterren: "I am a complete beginner on Blender and I found it very easy to use"

| Andere verkopers (DERDEN) | Prijs | Verkocht | Sinds | Wat dit zegt |
|---|---|---|---|---|
| [iCity](https://addonradar.com/addon/icity/) | $79 | 3.700+ | ruim 2 jaar | stad met verkeer, sterkste verkoper hier |
| [Auto-Building](https://addonradar.com/addon/auto-building/) | $20 tot $45 | 2.400+ | ruim 3 jaar | losse gebouwen verkopen |
| [Archviz Pro](https://addonradar.com/addon/archviz-pro/) | $15 | 300+ | 22 dagen | wint met 1.250+ meubels; zo'n bibliotheek hebben wij niet |
| [Real City Generator](https://addonradar.com/addon/real-city-generator/) | $17,40 | 300+ | 24 dagen | nieuwkomer kan snel lopen |
| [Perspective Plotter](https://addonradar.com/addon/perspective-plotter/) | $18 | **11.500+** | bijna 5 jaar | bouwen op een foto is betaald werk, ongeveer 200 per maand gemiddeld |
| [OCD](https://addonradar.com/addon/ocd/), schade | $20 | 17.800+ | bijna 5 jaar | groot, maar nu een [gratis nieuwkomer](https://addonradar.com/addon/project-damage--procedural-destruction-toolkit/) met 1.500+ standen; daarom niet gekozen |

**Kans van slagen voor nieuwkomers:** van 137 betaalde add-ons in deze groep van hooguit ongeveer een jaar oud toont er 10 een teller van 100+; 88 tonen geen teller (eigen telling op Addon Radar, 9 pagina's misten).
## 2. Ons product
**Photo to Building, $25.** Je trekt een foto van een gevel recht met vier punten en zet een kader om één raam. De add-on zoekt de andere ramen, duwt ze naar binnen, geeft ze glas en licht, en maakt zijkanten en dak. Hoger of breder: verdiepingen en ramen herhalen. Meer foto's naast elkaar worden een straat.
**Voor wie:** makers van korte films, games en decors die een echte plek willen zonder stad van standaardblokken. **Groep:** "World Building in Blender", over goedkoop decors bouwen, heeft [2.233.858 weergaven](https://www.youtube.com/watch?v=whPWKecazgM) (GEZIEN); plus de 11.500+ kopers hierboven. Hoeveel daarvan gebouwen uit foto's willen, is GOK.
## 3. Het filmpje van 5 seconden
Platte gevelfoto. Kader om één raam. Alle ramen zakken tegelijk naar binnen. Camera draait: het is een gebouw. Avond, de lichten gaan aan.
Tien andere: 1 vijf foto's worden een straat · 2 drie verdiepingen worden dertig · 3 eigen huis als filmdecor · 4 dag naar nacht · 5 foto links, 3D rechts, raad welke echt is · 6 regen in een straat van foto's · 7 oude ansichtkaart wordt 3D · 8 met de hand tegen één kader, met klok · 9 winkelpui met licht binnen · 10 figuur loopt langs de gevel. Alleen eigen of vrij te gebruiken foto's.
## 4. Waarom ons
**Het ene punt: één raam aanwijzen in plaats van elk raam zelf uitsnijden.** Dichtste rivaal: [ReferenceMesh](https://addonradar.com/addon/refmesh/), $15, 20+ verkocht in 3 maanden. Die snijdt gevels uit foto's per vlak. Of hij ramen herhaalt, is niet nagekeken.
**Proef, 1 dag, €0:** 20 gevels vooraf vast uit de [CMP-gevelset](https://cmp.felk.cvut.cz/~tylecr1/facade/) (606 rechte foto's, ramen al met de hand gemerkt; CC BY-SA, alleen om te meten). Kies per foto één raam. **Ja** als bij minstens 14 van de 20 minstens 80% van de ramen gevonden wordt met hooguit 10% fout, binnen 60 seconden, én 3 eigen foto's in een draaiende film niet als platte foto ogen voor een aparte keurder. **Anders nee.** Daarna pas ReferenceMesh kopen en met dezelfde foto's vergelijken (regel 16, vraagt een ja op $15).
## 5. Bouwtijd en risico
**10 tot 12 werkdagen van een agent (GOK):** rechttrekken en ramen zoeken 3, net en diepte 2, glas, licht, zijkanten en dak 3, straat en herhalen 1, testen en uitleg 2. Alleen Python en numpy, geen AI-model, geen download.
**Kan misgaan:** bomen, auto's en schuine schaduw voor ramen; verschillende ramen per verdieping; zijkant past niet bij de foto; licht en schaduw zitten al in de foto; van heel dichtbij blijft het vlak. Het is een decor, geen hoofdgebouw.
## 6. Rekensom na drie maanden (GOK)
Laag 3, midden 15, hoog 70 per maand, dus $75, $375 en $1.750 omzet voor kosten. Laag: zoals ReferenceMesh (ongeveer 7 per maand) met minder bereik. Midden: een paar overzichtsvideo's nemen het op. Hoog: tempo van Auto-Building (ongeveer 67 per maand). **€20.000 haalt dit alleen in de hoge stand, en dan pas na ruim een jaar.**
## 7. Sterkste reden om het NIET te doen
De enige directe rivaal verkocht 20+ in drie maanden, voor $15. Het geld bij foto's zit bewezen in de camera goed zetten, niet in gevels. Ook gewone beeld-naar-3D ([2.700+ in 2 maanden](https://addonradar.com/addon/imageto3d/)) kan een deel van de vraag opeten.
## 8. Cijfers
Betaalbewijs 5 · groep 7 · zichtbaar in film 9 · wij kunnen het 6 · beter dan de rest 6. **Gemiddeld 6,6.** Haalt de proef het niet, dan stoppen en uit deze markt niets anders bouwen.
