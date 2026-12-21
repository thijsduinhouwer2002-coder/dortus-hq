# PRO-2112-L: bron dortus-vrchat-figure goed indelen in meters/bronnen.py (rol 5, ma 21 dec 2026, 15:12 NL)

Intern correctievoorstel. De diff is niet toegepast, niets gecommit, geen echte export, niets gedownload. Getest op kopieën van HEAD (8ed89f8f81 voor meters/bronnen.py) in een kladmap. Aparte keuring volgt.

## Probleem
- De Pro-kaart op https://dortus.com/avatar/gids/vrchat-avatar-figure/ (dortus-site r168, sinds 7 dec, commit 413df0a) linkt naar Gumroad Pro met `utm_source=dortus-vrchat-figure`. GEZIEN in dortus-site.
- `soort()` in `meters/bronnen.py` (r102 tot 108) kent die bron niet: hij staat niet in `BRONNEN` en begint niet met `dortus-gids-` (`VOORVOEGSELS`). Dus wordt het "andere bron (niet door ons gezet of ouder)" met bestemming `dortus`.
- Gevolg in bronnen.md bij een verkoop: de rij staat bij de vreemde bronnen, en de kolommen "Bezoek dortus.com" en "Vandaag bezoek" tonen "onbekend", terwijl deze link helemaal niet op dortus.com landt (hij gaat rechtstreeks naar Gumroad). Bezoek bestaat hier niet, dus de juiste waarde is "n.v.t.".
- De tweede Pro-knop op dezelfde pagina (r223, `utm_source=dortus-gids-vrchat-figure`) valt wel goed, via het voorvoegsel `dortus-gids-`.

## Voorstel (niet toegepast)
Eén regel in `BRONNEN` met bestemming `gumroad`, plus één regel commentaar. Geen andere code verandert.

`meters/bronnen.py` staat in git als CRLF (python: 353 van 353 regels eindigen op CR LF). De diff hieronder is met `git diff` op de originele bytes gemaakt; de regels eindigen daarom op CR LF, ook in dit bestand (8 CR-tekens). Knip het blok als bytes, niet via een editor.

```diff
diff --git a/meters/bronnen.py b/meters/bronnen.py
index 16aaeff..c3288f7 100644
--- a/meters/bronnen.py
+++ b/meters/bronnen.py
@@ -56,6 +56,8 @@ BRONNEN = {
     "press-kit": ("dortus.com/click-joints/press, links naar Gumroad (11 dec)", "gumroad"),
     "gids-ai3d": ("dortus.com gids Meshy of Tripo, Pro- en gratis-knop (11 dec)", "gumroad"),
     "gids-mixamo": ("dortus.com gids Mixamo, Pro- en gratis-knop en bron (11 dec)", "gumroad"),
+    # PRO-2112-L: Pro-kaart op /avatar/gids/vrchat-avatar-figure/ (live sinds 7 dec); valt niet onder dortus-gids-
+    "dortus-vrchat-figure": ("dortus.com gids VRChat-figuur, Pro-kaart (7 dec)", "gumroad"),
     # vraag aan gratis gebruikers, dortus.com/click-joints/feedback/ (14 dec); de pagina zelf heeft geen Pro-link
     "docs-feedback": ("dortus.com docs, regel naar de vraag aan gratis gebruikers (14 dec)", "dortus"),
     "free-kit-feedback": ("dortus.com/avatar/free-kit, regel naar de vraag (14 dec)", "dortus"),
```

## Proef 1: twee fictieve verkopen, via elk van de twee VRChat-knoppen één
Twee fictieve exportrijen van 19.00 USD op 22 dec: één met `utm_source=dortus-vrchat-figure` (kaart), één met `dortus-gids-vrchat-figure` (onderste knop). Plus de indeling van Mixamo (`gids-mixamo`), AI (`gids-ai3d`) en een onbekende bron (`onbekend-xyz`). Door `gumroad_dagen()`, dan `maak_md()` met de echte bronnen.csv eronder. "oud" is HEAD, "nieuw" is HEAD met de diff. Uitvoer letterlijk:

```
######## oud
soort() per bron:
  dortus-vrchat-figure         -> dortus   | andere bron (niet door ons gezet of ouder)
  dortus-gids-vrchat-figure    -> gumroad  | gidsen op dortus.com, Pro- en gratis-knop (11 dec)
  gids-mixamo                  -> gumroad  | dortus.com gids Mixamo, Pro- en gratis-knop en bron (11 dec)
  gids-ai3d                    -> gumroad  | dortus.com gids Meshy of Tripo, Pro- en gratis-knop (11 dec)
  onbekend-xyz                 -> dortus   | andere bron (niet door ons gezet of ouder)
verkopen per bron (niet 0): {'dortus-vrchat-figure': 1, 'dortus-gids-vrchat-figure': 1}
totaal verkopen 2 omzet 38.0
bezoekregels in de uitvoer: 0
md: | dortus-gids-vrchat-figure | gidsen op dortus.com, Pro- en gratis-knop (11 dec) | n.v.t. | 1 | 19.00 | n.v.t. | onbekend |
md: | dortus-vrchat-figure | andere bron (niet door ons gezet of ouder) | onbekend | 1 | 19.00 | onbekend | onbekend |
md: | 2026-12-22 | dortus-gids-vrchat-figure | omzet Gumroad USD | 19.0 |
md: | 2026-12-22 | dortus-gids-vrchat-figure | verkopen Gumroad | 1 |
md: | 2026-12-22 | dortus-gids-vrchat-figure | verkopen Gumroad licentie personal | 1 |
md: | 2026-12-22 | dortus-vrchat-figure | omzet Gumroad USD | 19.0 |
md: | 2026-12-22 | dortus-vrchat-figure | verkopen Gumroad | 1 |
md: | 2026-12-22 | dortus-vrchat-figure | verkopen Gumroad licentie personal | 1 |
######## nieuw
soort() per bron:
  dortus-vrchat-figure         -> gumroad  | dortus.com gids VRChat-figuur, Pro-kaart (7 dec)
  dortus-gids-vrchat-figure    -> gumroad  | gidsen op dortus.com, Pro- en gratis-knop (11 dec)
  gids-mixamo                  -> gumroad  | dortus.com gids Mixamo, Pro- en gratis-knop en bron (11 dec)
  gids-ai3d                    -> gumroad  | dortus.com gids Meshy of Tripo, Pro- en gratis-knop (11 dec)
  onbekend-xyz                 -> dortus   | andere bron (niet door ons gezet of ouder)
verkopen per bron (niet 0): {'dortus-vrchat-figure': 1, 'dortus-gids-vrchat-figure': 1}
totaal verkopen 2 omzet 38.0
bezoekregels in de uitvoer: 0
md: | dortus-vrchat-figure | dortus.com gids VRChat-figuur, Pro-kaart (7 dec) | n.v.t. | 1 | 19.00 | n.v.t. | onbekend |
md: | dortus-gids-vrchat-figure | gidsen op dortus.com, Pro- en gratis-knop (11 dec) | n.v.t. | 1 | 19.00 | n.v.t. | onbekend |
md: | 2026-12-22 | dortus-gids-vrchat-figure | omzet Gumroad USD | 19.0 |
md: | 2026-12-22 | dortus-gids-vrchat-figure | verkopen Gumroad | 1 |
md: | 2026-12-22 | dortus-gids-vrchat-figure | verkopen Gumroad licentie personal | 1 |
md: | 2026-12-22 | dortus-vrchat-figure | omzet Gumroad USD | 19.0 |
md: | 2026-12-22 | dortus-vrchat-figure | verkopen Gumroad | 1 |
md: | 2026-12-22 | dortus-vrchat-figure | verkopen Gumroad licentie personal | 1 |
```

maak_md oud tegen nieuw (`diff oud nieuw`):
```
31a32
> | dortus-vrchat-figure | dortus.com gids VRChat-figuur, Pro-kaart (7 dec) | n.v.t. | 1 | 19.00 | n.v.t. | onbekend |
43d43
< | dortus-vrchat-figure | andere bron (niet door ons gezet of ouder) | onbekend | 1 | 19.00 | onbekend | onbekend |
```

Lezing:
- Alleen `dortus-vrchat-figure` verandert: van "andere bron" met bezoek "onbekend" naar een eigen regel bij de gidsen, met bezoek "n.v.t.". De rij schuift in de tabel naar de plek van de bekende bronnen.
- `dortus-gids-vrchat-figure`, Mixamo, AI en de onbekende bron blijven precies zoals ze waren. Een onbekende bron blijft "andere bron" met bestemming dortus.
- Totaal verkopen (2) en omzet (38.0) zijn oud en nieuw gelijk. Er komt geen bezoekregel bij (0 oud, 0 nieuw): er wordt geen bezoek verzonnen.

## Proef 2: zonder fictieve verkopen (lokale verkopen.csv alleen gelezen, geen sleutel, geen netwerk)
```
oud: rijen 648 som verkopen 0 som omzet 0.0 bezoekregels 0
nieuw: rijen 672 som verkopen 0 som omzet 0.0 bezoekregels 0
```
maak_md oud tegen nieuw:
```
31a32
> | dortus-vrchat-figure | dortus.com gids VRChat-figuur, Pro-kaart (7 dec) | n.v.t. | 0 | 0.00 | n.v.t. | 0 |
```
- Som verkopen en omzet blijven 0 en 0.0; geen bezoekregels.
- Nieuw is één regel in "Per bron" met 0 verkopen en "n.v.t." voor bezoek. Dat is bedoeld: de kaart is een van onze eigen links en hoort in de lijst te staan, ook zonder verkoop.
- Bijwerking in de csv: 24 rijen meer (12 dagen sinds 10 dec maal "verkopen Gumroad" en "omzet Gumroad USD", alle 0). Zo werkt het voor elke bron in `BRONNEN`. In "Per dag" van bronnen.md verschijnen ze niet, want die tabel toont alleen waarden die niet 0 zijn.

## Toetsen (op kopieën van HEAD, oud en nieuw)
```
## oud
  unittests: Ran 20 tests in 0.007s
 OK
 
  toets_licentiemeting: Geen verkooptelling. Exacte veldwaarden van echte orders blijven onbevestigd.
  toets_bronretour: tt-neck-d vast True bezoek bij retour False [(1.0, 19.0), (1.0, 19.0), (0.0, 0.0)]
  toets_deelretour: 16 proeven goed
  toets_verkoopdag: 14 proeven goed. Afwijkende exportdagen bij geldige tijden: 4
  toets_free_pro: Fictief, vijf knoppen samen onder free-addon: ['panel', 'teller', 'whole-figure-in-one-click', 'knees-and-elbows-that-stop', 'body-part-buttons--no-rig']
## nieuw
  unittests: Ran 20 tests in 0.004s OK 
  toets_licentiemeting: Geen verkooptelling. Exacte veldwaarden van echte orders blijven onbevestigd.
  toets_bronretour: tt-neck-d vast True bezoek bij retour False [(1.0, 19.0), (1.0, 19.0), (0.0, 0.0)]
  toets_deelretour: 16 proeven goed
  toets_verkoopdag: 14 proeven goed. Afwijkende exportdagen bij geldige tijden: 4
  toets_free_pro: Fictief, vijf knoppen samen onder free-addon: ['panel', 'teller', 'whole-figure-in-one-click', 'knees-and-elbows-that-stop', 'body-part-buttons--no-rig']
```
- scorebord_herkomst_test.py en scorebord_codes_test.py: 20 tests OK, oud en nieuw.
- groei: toets_licentiemeting, toets_bronretour, toets_deelretour, toets_verkoopdag en toets_free_pro (met click-joints-free.zip, SHA-256 a40d4067…, uit de kladmap van eerder vandaag) geven oud en nieuw dezelfde uitvoer. De 4 afwijkende exportdagen in toets_verkoopdag bestonden al.
- `toets_free_licentie.py` noemt "bronnen" alleen in een commentaarregel en haalt live productdata op; niet gedraaid (geen netwerk).

## Toepassen getoetst
Lege git-map met `core.autocrlf=false`, `meters/bronnen.py` als bytes uit HEAD, `git apply --check` en `git apply` met de diff hierboven, zonder whitespace-opties: OK. Daarna bytegelijk aan de geteste kopie, 353 van 353 regels CRLF.

## Niet in dit voorstel
- Of er ooit een verkoop via deze kaart was: niet nagekeken in Gumroad (geen echte export). In `organisatie/meten/verkopen.csv` staat geen verkoop met deze bron (proef 2: som 0).
- De andere 11 gidslinks vallen al goed (10 onder `dortus-gids-`, plus `gids-ai3d` en `gids-mixamo` in `BRONNEN`). GEZIEN met grep in dortus-site op /avatar/gids/ en /click-joints/gids/.
