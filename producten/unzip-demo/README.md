# Zipper Anything: demopagina

Eén webpagina waarop je een 3D-model openritst: de koe, avocado of pompoen, of je eigen bestand (GLB, STL, OBJ, FBX, PLY). Het is een lokker voor de Blender-add-on, geen product dat we verkopen. Er gaat niets naar een server.

**Nog niet openbaar zetten.** Eerst moet Thijs naam en prijs goedkeuren en moet de winkelpagina er zijn. Zet dan de link, met een eigen `utm_source`, in `SHOP_URL` bovenin `src/app.ts`. Zolang die leeg is staat er "The add-on is coming soon."

- Bouwen: `npm ci`, dan `npm run build`. Het resultaat is één bestand: `dist/index.html`.
- Testen: `npx tsc && npx vitest run`.
- Herkomst en licentie van de modellen: `modellen/BRONNEN.txt` (allemaal CC0).

Hoe het werkt: `cut.ts` snijdt het model aan de voorkant in tweeën en legt er voering, vulling en een naad in. `warp.ts` draait de twee helften open tot aan de schuiver. Die formule staat er twee keer in, voor de videokaart en voor de tandjes. Verander je de ene, verander dan ook de andere.

Zwakke plekken: platte of heel dunne modellen, en modellen van veel losse stukken (een soldaat met uitrusting). Niet getest: echte telefoons, Safari, en FBX- en PLY-bestanden.
