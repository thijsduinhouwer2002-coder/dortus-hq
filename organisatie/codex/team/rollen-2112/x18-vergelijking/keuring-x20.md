# Keuring X20 · vergelijkingspagina gewrichten
Vr 25 dec 2026, 12:07 tot 12:16 NL. Ik heb de pagina niet geschreven, wel zelf verbeterd.

**Uitslag: JA, mag live met deze index.html en links.patch.** Feiten 9, tekst 8, techniek 9.
Kijk na het plaatsen nog één keer op 1100 en 360 breed: beeld en sectie-indeling zijn nieuw en niet in een browser bekeken (geen Chrome in de opdracht).

## Feiten
- GEZIEN vandaag, met curl op de eigen pagina: Cleave ($21,42), CatPin ($30, geen bewegende gewrichten), SlicerJoint Pro ($20), Action Joint Generator (€12), PrintSplit (README, geen releases), Bambu, Prusa, Orca, JLC3DP (0,5 en 0,6 mm). Alles klopt en is niet kleinerend.
- Dummy 13: Printables gaf 403, niet omzeild. Steunt op onze notitie van 3 dec; een zoekresultaat van vandaag noemt ook CC BY 4.0 en "Why no PLA?". De datum 3 dec staat op de pagina.
- Over ons: gelijk aan /click-joints/, docs en gewrichtencheck. Nergens "alleen wij" of dat wij printten.

## Veranderd in index.html
1. Nieuwe sectie "When Click Joints Pro is the right pick": 4 punten plus 14 dagen geld terug, voor de tekortkomingen.
2. Beeld: grijs testfiguur weg, `/click-joints/media/droom-hero-1280.jpg` erin (staat al live, 200), onder "Pick your start". Bijschrift: 3D-render, geen foto van een print, kleur schilder je zelf. Ook in og:image en structuurgegevens.
3. Keuzelijst: ook VRChat en Mixamo, en een regel voor een beeld zonder rig (Cleave of gratis add-on).
4. Eerlijker: gezichten verliezen detail, Mixamo 7, 3 en 2, VRChat alleen op ons eigen testlichaam, zonder rig mislukten heupen meestal, Studio $49 voor wie verkoopt.
5. SlicerJoint Pro: nieuwe naam per 1 januari staat erbij. "Loose joints" werd "separate ball joints" (las als slap).
6. Beschrijving noemt nu "action figure joints" (148 tekens, titel 53).

## Techniek
- HTML sluit, koppen in volgorde, ankers kloppen, canonical goed, structuurgegevens gelijk aan de kop. Alle links 200, behalve Printables (403 voor curl).
- Tabel: onder 600 breed stapelt hij per rij, dus niets schuift zijwaarts (uit de CSS gelezen).
- **Kerstregel: ja, zelfde kenmerk** (`class="sale-xmas"`, plek `xmas-30`, bron `dortus-kerst-gids`). Script van 27 dec gedraaid op een proefkopie met deze pagina erin: regel en script weg, uitslag SCHOON.
- links.patch: `git apply --check` goed op 56acd4a; de vijf bestanden zijn gelijk aan live. Linktekst werd "Action figure joints: 6 ways compared".
- Meten: `dortus-gids-compare` valt onder het voorvoegsel `dortus-gids-` en alle knoppen staan in bronnen.py; daar hoeft niets bij. Wil je de pagina apart zien, voeg in `meters/nieuwe_paginas.py` bij PAGINAS toe:
  `"/click-joints/gids/action-figure-joints-3d-print": ("gids-compare", (), ("naar-gratis",), (*KOOP, "naar-click-joints")),`
