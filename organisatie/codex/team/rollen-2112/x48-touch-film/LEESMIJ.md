# X48 · Film "Hold Hands" opnieuw met AvatarSample_G en D · vr 25 dec 2026
Vervangt https://youtu.be/UtrFjU8r1aY. Proefrun 51818803987: alle opnames en renders goed, montage viel om op een bordje dat korter dan 1 seconde stond. Hersteld; de stap Film is daarna op de HP nagespeeld met dezelfde mappen en een nagebootste stem.
**Starten (hoofdchat)**
1. Kopieer `x48-film.yml` en `x48-kijk.yml` naar `.github/workflows/`; zet beide namen in `TOEGESTAAN` van `organisatie/controle/opdracht.py`.
2. Commit die drie en de map `x48-touch-film/` en push. Nodig op main: `x46-touch-set/bron/D.glb`, `x46-touch-set/houdingen/`, `x31-film/bron/avatar.glb` (sha256 wordt gecontroleerd).
3. Tweede push, in `organisatie/opdrachten/`: `{"workflow": "x48-film.yml", "invoer": {}, "van": "hoofdchat", "waarom": "film handen vasthouden met G en D"}`. Eerst goedkoop kijken: `"invoer": {"proef": true}`.
4. Bekijken: `{"workflow": "x48-kijk.yml", "invoer": {"run": "<runnummer>", "film": true}, "van": "hoofdchat", "waarom": "film bekijken"}` geeft tak `schermen`, map `x48-film/`. Lees `nakijken.txt`, bekijk `contactblad.png`.
5. **Nu, alleen T2 en montage (kijkversie, kleine renders):** `"invoer": {"alleen": "T2", "vorige": "51818803987", "proef": true}`. Montage draait altijd mee.
6. **Beter, meteen de echte film:** `"invoer": {"alleen": "T2,T6,beelden,draai", "vorige": "51818803987"}`. In T6 draaiden beide hoofden niet goed met de muis (twee keer NOOD), dus die moet ook over. Zonder `proef` is de run rood zolang er nog een kleine proefrender in zit.
7. `vorige` haalt alleen op wat in die ene run zelf is gemaakt: neem dus steeds 51818803987 en noem alles wat over moet. Bij alleen tekst of montage: `"alleen": "montage"`.

**Duur:** de proefrun duurde ongeveer 7 minuten; GOK 15 tot 35 op volle grootte, 0 euro. Film ongeveer 2:50 (nagebootste stem), was 3:42.
**Per scene:** alle opnames en renders toonden de oude figuren, dus alles is nieuw. Resultaat staat in beeld vanaf 0:00. IK-hoofdstuk (0:38 tot 1:16) eruit, staat nu kort in de beschrijving. "Twelve seconds" wordt de gemeten tijd uit T3 (proefrun: 10 s; HP: 35 tot 67 s) plus "A slower computer can need a minute". Zin voor de pagina: "10 seconds to about a minute, depending on your computer. Hugs take longer." (in `x46-touch-set/1-touch-en.patch` regel 106 staat nu "about a minute per pose"). "This other pair: not quite" weg: met G en D raakte handen vasthouden 4 van 4 keer. "2 of 4 pairs" en "both VRoid pairs" worden: knuffel lukte in 5 minuten, arm op schouder mislukt. Been bewegen wordt hoofden draaien (G draagt een lange jurk).
**Log:** `film-log.txt` in artefact film, ook als er iets omvalt; `x48-kijk.yml` neemt het mee, met `T*-film.json` en `T*-nood-*.jpg`.
**Zelf bekijken:** elke `LET OP` (dan deed python de klik), T1 (pijltje is een vast punt), vingers in T4, hoofden in T6. Past een meting niet bij de stem, dan heet de film `CONCEPT-niet-plaatsen` en is de run rood.
**Teksten:** `tekst/titel.txt` (gelijk gebleven), `beschrijving-en.txt` en `-ja.txt` en beide .srt komen met de juiste tijden uit de run. Japans niet door een moedertaalspreker gelezen. Alles nog keuren.
**Oude video vervangen**
1. Nieuwe uploaden: miniatuur uit X46 (`youtube/miniatuur.jpg`), Altered content Yes (computerstem), Howto, niet voor kinderen, Engelse en Japanse ondertitels, Japanse titel. Vaste reactie uit `x33-yt-reacties/teksten.md` opnieuw plaatsen.
2. Openbaar en uitgelogd gezien? Dan pas de oude op niet-openbaar (weergaven gaan niet mee; reacties eerst nalezen). Een niet-openbare video blijft voor iedereen met de link te zien; helemaal weg kan alleen met prive.
3. Links: op dortus.com staat de oude video nergens (/touch/, /touch/help/, /ja/, /avatar/, /ja/avatar/ met curl gezien). Wel aanpassen voor ze live gaan: `x46-touch-set/2-touch-ja.patch` regel 159, `x36-touch-ja/index.html` regel 130, `x36-touch-ja/booth.md` regel 65.
4. `meters/bronnen.py`: bij de vijf `yt-touch-*` het nieuwe videonummer zetten; meetlinks blijven gelijk. Regel in `commercie/geplaatst.md`. Bestanden in `touch-lang/` tonen nog de oude figuren (miniatuur) en makersnamen (`video.md`).
