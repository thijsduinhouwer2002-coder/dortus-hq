# D56 · Click Bind: teksten rechtgezet op de meting met 98 figuren · do 24 dec 2026
**Uitslag:** 11/4/5 en 11/5/4 staan nergens meer in onze klaarstaande teksten; alles rust nu op de 98 figuren. Alles is CONCEPT, niets live gezet. Eerst apart keuren.
Tijdens het werk veranderde de basis twee keer: dortus.com ging naar 98271e2 en de telling op 20 figuren verviel. De eerste patch op 39bd2ea paste daardoor niet meer en is vervangen.

## Nagerekend
Uit de 98 ruwe json's op `origin/ct-7f0jvz` met onze eigen `maat.py`, plus de drie groepen van `hertelling.txt` opgeteld (30 + 34 + 34). Alles klopt (GEZIEN), Click Bind 0.2.4:
| Tegen | dichterbij / gelijk / verder | bruikbaar begin |
|---|---|---|
| Surface Heat (gratis) | 44 / 5 / 49 | 45 tegen 30 |
| Voxelkopie (gratis) | 31 / 34 / 33 | 45 tegen 40 |
| Automatic Weights | 81 / 9 / 8 | 45 tegen 8 |

- 90% of meer leeg bij vijf: vroid-a, vroid-victoria, warrior, akj-lead, ch-tripo. Per soort: glad 9 van 13, robot en harde delen 22 van 46, wezens 4 van 9, lagen 6 van 17, VRoid en anime 4 van 13.
- **Let op:** tps-soldaat (niet klaar op onze laptop) en vroid-d (de avatar op al onze beelden) zitten NIET in de 98.

## Wat is aangepast
| Waar | Wat |
|---|---|
| `ontwerp/winkelset/bind-hoofdbeeld/superhive-beschrijving.html`, `superhive-faq.txt` | Begint met de foutmelding. Drie gratis wegen, 98 figuren, vijf mislukte, kansen per soort. "73 tot 91" is weg: de knight is gebruikt bij het bouwen en E12 meet dat nog. Soldaat van 15 minuten staat bij "How long" |
| `lang_bind_knippen.json`, `langbind/vol/bone-heat-2312-181151-youtube.txt` en `.srt` | Teksten uit `film-25-december.md`. Zelf veranderd: "did better than" werd "came closer than", en toegevoegd: uitleg van "usable", twee VRoids bij de vijf, "not after fix 2" |
| `d56-clickbind-2412.patch` (dortus.com, basis 98271e2) | Zie hieronder. Past na D46, d57-japans, d57-gidsen en D45 (git apply, GEZIEN); JSON en sitemap geldig |
| `d56-gumroad-2412.txt` | 10 stukken oud en nieuw, plus 1 voor de bundel. Elke oude zin staat 1 keer live (GEZIEN) |

## Live zinnen die een te mooi beeld geven
- **/click-bind/:** noemt 45 tegen 30 en 8, maar niet de 40 van de voxelkopie. Verder: "put a weight on every vertex" zonder "on this avatar", de gratis fix die op dezelfde avatar ook alles vulde, en de soldaat die niet klaar was. Alle vier in de patch. 0.2.4 stond er al goed; BOOTH levert nog 0.2.3 en dat staat er ook.
- **Gids Bone Heat:** zegt niet dat stap 6 (gratis) even goed deed als onze knop. In de patch.
- **Gids alternatieven:** eerlijk. Alleen toegevoegd dat Surface Heat in de meting van AAS alle 202 bond (DERDEN, zelf gelezen).
- **Gumroad, het slechtst:** "Yes: anime-style characters like VRoid avatars", terwijl die soort het laagst scoort; "Each piece keeps to its own bones"; drie gelukte VRoids zonder de twee lege.
- **BOOTH 9410457 (niet gevraagd, niet aangepast):** beveelt VRoid en kleding in lagen aan en noemt de 98 niet.

## Open voor de hoofdchat
1. **Film:** de mp4 toont op 5:39 nog "11 better, 5 about even, 4 worse" in beeld, en de .srt zegt nu iets anders. Opnieuw monteren (met nieuwe muziek) voor hij van concept gaat.
2. **CGDive-artikel** is op 23 dec 13:47 verstuurd met "better on 11, about equal on 5 and worse on 4". Correctie sturen, na keuring; niet wachten tot de herinnering van 28 dec.
3. **Hoofdbeeld Superhive:** hoofd-1 is een uitgekozen figuur waar wij op bijstelden. Het bijschrift zegt dat nu, het beeld zelf niet. Opnieuw opnemen na merge doubles blijft nodig (keurder D44).
4. **Niet meer gebruiken:** `bind-d6-2312/superhive` en deel A van `plakblad-bind-2312.md`, `itch-bind-def/plak.html`, `gumroad-bind-klaar.html`: oude beloftes over VRoid en "clean test models".

Gezocht met grep (repo, uitgavenmap, sitekopie, live Gumroad, bundel en BOOTH): 0 keer een oude telling of "refused to bind", behalve in het verstuurde artikel en in beeld in de mp4.
