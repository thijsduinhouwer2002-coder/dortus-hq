# PRO-2112-K: is de gratis pasproef te vinden, en klopt hij?

Rol 4 Product, ma 21 dec 15:45 NL. Alleen gelezen en gemeten. De docs en de productpagina zijn met curl gelezen. Ons eigen STL-bestand is met curl gedownload naar een tijdelijke map buiten de repo. Geen Blender, geen forumreactie, het vrijgegeven bericht is niet gewijzigd, niet gecommit.

Getoetste zin (Bambu-antwoord, `forum-kopers.md`): "There's a free fit test strip STL on the Click Joints site with joints from 0.10 to 0.30 mm: print it and use the clearance that turns without wobble."

## 1. Vindbaar en te downloaden zonder Pro? Ja (GEZIEN)
- https://dortus.com/click-joints/docs/ (curl 200). Onder "Ready-made fit test strip (free STL)": "No Pro yet? Download the fit test strip (STL, 3 MB): five ball joints, from 0.10 to 0.30 mm clearance, 140 × 52 × 45 mm, 10 parts, made with Click Joints Pro." Daar staat een link `href="/click-joints/fit-test-strip.stl"`. Daarnaast twee links naar `/click-joints/#fit-test`; dat anker bestaat op de productpagina (`id="fit-test"`, met dezelfde STL-link).
- `curl -sI https://dortus.com/click-joints/fit-test-strip.stl`: `HTTP/1.1 200 OK`, `Content-Length: 2991284`, `Content-Type: application/vnd.ms-pki.stl`. Geen login, geen kassa.
- Het bestand is hetzelfde als de bron: sha256 begint met 5c196e43174b6d6f, zowel live als `dortus-site/click-joints/fit-test-strip.stl` (6aeb0ea, 25 nov) en `commercie/blender-click-joints/testprint/fit-test-strip.stl` (b3d85df5a2, 22 nov). Het bestand is gemaakt door `testprint/maak_strip.py` met de Pro-knop "Fit test: ball" van toen.

## 2. Maten, eenheid en speling (GEZIEN)
Script: `organisatie/codex/team/verkoop-2112/fit_meet.py` (trimesh en numpy, bolpassing op de punten van elk deel, `python -I fit_meet.py <stl>`).

- Geheel: 59.824 vlakken, 140,00 × 52,39 × 44,47 mm, onderkant op z 0. De docs zeggen 140 × 52 × 45 mm, dus de eenheid is mm (44,47 afgerond is eerder 44 dan 45; verwaarloosbaar).
- 10 losse delen, alle 10 waterdicht. 5 kogeldelen (20 × 20 × 44,5 mm, kogel r 6,000 mm, dus 12 mm) en 5 komdelen (20 × 20 × 29 mm).
- Kom-straal per paar, van links naar rechts: 6,100 / 6,150 / 6,200 / 6,250 / 6,300 mm. De speling (straal kom min straal kogel) is dus 0,10 / 0,15 / 0,20 / 0,25 / 0,30 mm. Dat klopt met "0.10 to 0.30 mm" in de zin en in de docs.
- Mond van de kom: 10,19 tot 10,20 mm, dus **0,849 tot 0,850 × de kogel**, in alle vijf de paren.

## 3. Dekt deze proef "breekt of klemt het bij een echte FDM-print"? Nee

Tegengas: de strip toetst één ding, de draaispeling. Over klemmen bij het indrukken of breken zegt hij weinig, en over de gewrichten van de huidige gratis versie nog minder.

1. **Hij is gemaakt met een gewricht dat we niet meer maken.** Op de strip is de mond van de kom 85% van de kogel (gemeten). De gratis 0.1.13 en 0.1.14 maken 98% (`eigenschappen.py:30-33`, standaard `opening` 0.98). In `CHANGELOG.md` 0.1.13 staat: "After the first customer print, where the ball would not go into the socket, the rim of the socket now opens to 98% of the ball instead of 85%". Ook de steel is sinds 0.1.13 dikker, en 0.1.14 voegt de kraagspleet toe. De strip is van 22 nov, van voor al die wijzigingen.
2. **Juist dit gewricht faalde in de enige echte klantprint die we kennen.** De kogel ging er niet in en de nek brak (commit 316fdc8ec7, changelog 0.1.13). Iemand die de strip print, krijgt dus de oude, te strakke rand. Dan klemt het bij het indrukken of breekt de steel, en de koper denkt dat Click Joints dat doet.
3. **Speling is niet hetzelfde als indrukkracht.** Welke speling soepel draait, hangt af van de straal (0,10 tot 0,30). Of de kogel erin gaat zonder te breken, hangt af van de rand en de steel. Die zijn op de strip niet te kiezen. In de app kan dat alleen met Pro ("Fit test: opening", `paneel.py:134`, de docs noemen het onder PRO).
4. **Wij hebben de strip niet geprint.** Er is ook geen printfoto van de strip binnen. Wat er bij een echte FDM-print gebeurt, is dus GOK.
5. De strip is een losse proef met staven van 20 mm. Een gewricht op een figuur heeft een andere wand en steel. Ook dat dekt hij niet.

Advies (niet uitgevoerd): maak de strip opnieuw met de huidige code (`maak_strip.py`, opening 0.98, steel en kraagspleet van 0.1.14). Zet hem daarna op dortus.com. Dat vraagt een Blender-run en een keuring. Tot dan de correctie hieronder gebruiken.

## 4. Engelse correctie (alleen intern, voor aparte keuring)

In plaats van de laatste alinea over de strip:
```
There's a free fit test strip STL on the Click Joints site, five ball joints from 0.10 to 0.30 mm clearance. It was made with an older version whose socket rim is tighter (85% of the ball, now 98%), so use it to pick the clearance that turns without wobble, not to judge how hard the ball pushes in.
```
Onderbouwing: de maten zijn gemeten in de STL (punt 2), de 98% komt uit de code en de changelog (punt 3). Er staat geen print- of klikclaim in. Het vrijgegeven bericht is niet aangepast.
