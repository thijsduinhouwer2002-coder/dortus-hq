# Keuring Blender 4.2-teksten Click Joints Pro (blender42-2212.md), 22 dec 2026, 10:45 NL, aparte keurder

Wat ik keurde: `blender42-2212.md`, `blender42_maak.py`, `blender42-A.patch`, `blender42-B.patch` en de worktree `scratchpad/v5-bl42` (basis dortus-site origin/main dd96a3b). Er was niets live.

| Deel | Oordeel |
|---|---|
| **Site** | **Akkoord: ja**, voor variant B ({V} = 5.2). Variant A pas na een meting in 4.5 LTS |
| **Winkels en README** | **Akkoord: ja**, voor variant B. Superhive alleen als de oude zinnen in Chrome letterlijk zo live staan |
| **BOOTH** | **Akkoord: nee**, een moet-punt: een tweede Blender-regel op de live pagina is gemist |

## Moet (blokkeert alleen BOOTH)

**M1. BOOTH Pro 9296907, blok 動作環境｜System Requirements.** De maker schrijft: "Verder staat er op die pagina niets over 4.2, 4.5 of 9 van 9." Dat klopt niet. De `.json` geeft alleen de beschrijving; de losse tekstblokken staan alleen in de HTML-pagina (GEZIEN met curl, https://dortus.booth.pm/items/9296907, 22 dec). Met alleen ② op {V} spreekt de pagina zichzelf tegen: boven "5.2以降", lager "おすすめは4.5以降" en "4.2 LTS でテスト済み" zonder waarschuwing.

- Oud (live): `・Blender 4.2以降（4.2 LTS、5.2 LTS、5.3でテスト済み。おすすめは4.5以降）。Windows・macOS・Linux。`
- Nieuw: `・Blender {V}以降をおすすめします。4.2でも動きますが、多くの関節がスキップされることがあります。Windows・Linux。`
- Terugvertaling: "Blender {V} of nieuwer raden we aan. Het werkt ook in 4.2, maar daar kunnen veel gewrichten worden overgeslagen. Windows, Linux."
- macOS valt weg: nooit getest (bord 03:35 NL). Dat bordbericht zegt ook dat BOOTH geen macOS noemt; in dit blok staat het wel.

De regel ② van de maker (`② Blender {V}以降（無料）`) blijft daarnaast zoals hij is.

**Voor de hoofdchat:** bord 05:08 NL zegt "Tot 29 dec niets anders aan deze pagina wijzigen" (zoekproef ドール). ② en M1 samen nu doen of samen na 29 dec, niet een van de twee. Mijn advies: nu. Het zijn twee regels zonder zoekwoord van de proef, en een koper met 4.2 koopt anders op een verkeerd advies. Schrijf het tijdstip bij de proef.

## Deel A: doet het wat beloofd is?

| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| A1 | **2 van 9 in 4.2.0 staat inmiddels wel in de repo.** `click-joints-3mf-2212.md`: Pro 1.2.30, "Alleen linkerelleboog en linkerknie"; vier sneden zonder gesloten delen, voor drie gewrichten geen plek. Zin 8 (docs) klopt letterlijk. De tabel van de maker noemt nog de chat als bron | feit | hoog | commit 67c5f41bd4 |
| A2 | `architectuur.md` r192: 9 van 9 in 5.3.0 en 5.2.5, en in 4.2.23 met 1.2.23 maar 2 | feit | hoog | gelezen |
| A3 | `toetsen_reis_vroid.py` r115 tot 120: 9 geeist vanaf 4.5, daaronder alleen log. Workflow r273 slaat deze toets in 4.2 over. "Daarom bleef hij groen" klopt | feit | hoog | gelezen |
| A4 | Run 49632296952: de e2e-jobs 4.2.23, 5.2.3 en 5.3.0 zijn groen, ook stap 14 met de reistoets op drie maten. De run als geheel staat op failure, alleen door de job beeldbericht. Dus 9 van 9 in 5.2.3 met 1.2.30 is waar | feit | hoog | Actions-API met curl; het log zelf is niet bewaard |
| A5 | `redenen.py` r16 en `gewricht.py` r31 tot 36 kloppen. In `redenen.py` staat zelfs dat 5.2 genoemd wordt omdat 4.5 niet gemeten is | feit | hoog | gelezen |
| A6 | **Variant B mag nu, variant A niet.** De live tekst "best in 4.5 and newer" heeft geen meting. B zegt hetzelfde als de melding in het product zelf. Ook als 4.5 straks een keer 9 haalt, blijft B het sterkst: 5.2 zit in elke CI-run, 4.5 niet | feit, laatste zin advies | hoog | A3 tot A5 |
| A7 | **Gemist in de feitentabel:** 4.2 wisselt. `winkel/plak-42-eerlijk.md` (5 dec, 4.2.23): dezelfde avatar 6 van 9 zonder haar en 8 van 9 met haar. `architectuur.md` r186: MakeHuman 9 van 9 op Linux 4.2.23. Dit steunt het woord "can" en verbiedt "skips most joints" of "does not work" | feit | hoog | gelezen |
| A8 | "can skip many joints": niet te zwaar (2 van 9 is gemeten, in twee 4.2-versies) en niet te licht. Een koper met 4.2 begrijpt: het draait, maar neem een nieuwere. Een koper met een andere figuur houdt "results differ per model" of "check every joint" | oordeel | hoog | A1, A2, A7 |
| A9 | "in Blender 5.3" is waar en zegt niet dat 5.3 nodig is, want het advies {V} staat erbij | oordeel | hoog | A4 |
| A10 | "installs next to your old one": de handleiding zegt "perfectly possible to have multiple versions installed side by side" | feit | hoog | curl docs.blender.org |
| A11 | 25 cm: 9 van 9 op twee metingen rond 25 cm, bij 17 cm 4. "Make your figure about 25 to 30 cm tall" klopt als startadvies | feit | hoog | `vroid-17cm-2212.md` |
| A12 | Claimlijst: geen botsing. A2: nergens een belofte dat elke overslag gemeld wordt. A3: elke "9 of 9" houdt het voorbeeld en de beperking. A6: "placed by hand" verdwijnt juist | feit | hoog | alle 56 plus 21 zinnen |

**Volledigheid.** Zelf gezocht op alle html, js, txt en json van origin/main, inclusief JSON-LD en alle talen. Geen "4.5" en geen "manual placement" meer over na B. Geen gemiste moet-plek op de site.

**Oude winkelzinnen.** Alle zinnen van Gumroad Pro (ook het kenmerk naast de prijs), bundel, Gumroad Free, itch Pro, itch Free, BOOTH ② en README staan letterlijk zo live (GEZIEN met curl). Superhive: niet gezien (403).

**"Bewust laten staan"** is terecht voor `operatingSystem`, `HowToTool`, "4.2+ add-on", alt-teksten en onderschriften, `/yt/`, `/tt/`. Een reden is achterhaald, zie K1.

## Techniek
- Beide patches passen met `git apply --check` op origin/main dd96a3b (na `git fetch` nog steeds de nieuwste). B: 33 pagina's, A: 32 (de Japanse docs zeggen al 4.5). A en B verschillen verder alleen in het versienummer.
- Worktree is bytegelijk aan `blender42-B.patch`.
- Tags in balans zoals ervoor, enige extra: een `li` met `strong` in de docs. JSON-LD blijft geldig. Regeleinden gelijk. Geen regel met `sale` geraakt. Geen nieuw gedachtestreepje, geen macOS in nieuwe tekst.
- 16 schermbeelden gemaakt, 7 bekeken (home, docs, avatar en Frans op 1280; docs, /click-joints/ en Japans op 390): tekst loopt goed om, nergens zijwaarts scrollen, niets verschoven.

## Taal, met terugvertaling
Engels: goed, kort, zelfde toon.

| Taal | Nieuwe zin in het Nederlands terug | Oordeel |
|---|---|---|
| Duits | Voor Pro raden we {V} of nieuwer aan: in 4.2 kan Pro veel gewrichten overslaan | goed |
| Spaans | Voor Pro raden we {V} of hoger aan: in 4.2 kan Pro veel gewrichten weglaten | goed |
| Frans | Voor Pro raden we {V} of recenter aan: in 4.2 kan Pro veel gewrichten negeren | begrijpelijk, zie K5 |
| Portugees | Voor Pro raden we {V} of nieuwer aan: in 4.2 kan Pro veel gewrichten overslaan | goed |
| Indonesisch | Voor Pro raden we {V} of nieuwer aan: in 4.2 kan Pro veel gewrichten overslaan | goed |
| De vijf onderschriften | "... Blender 5.3." | goed |
| Koreaans | "Click Joints Pro 1.2.25 (Blender 5.3.0)" / "Blender (gratis, 4.2 of hoger, voor Pro {V} of hoger aangeraden)" | goed |
| Chinees, vereenvoudigd | "in Click Joints Pro 1.2.25 (Blender 5.3.0)" / "(gratis, 4.2 of nieuwer, voor Pro {V} of nieuwer aanbevolen)" | goed |
| Chinees, traditioneel | zelfde, met 建議 (geadviseerd) | goed |

| Japans | Terugvertaling | Oordeel |
|---|---|---|
| 42, 46: （Blender 5.3.0） | (Blender 5.3.0) | goed |
| 43: Blender 5.3で試したところ | toen we het in Blender 5.3 probeerden | goed |
| 44: 4.2以降で使えますが、おすすめは {V}以降です。4.2では、多くの関節がスキップされることがあります。新しいBlenderは無料で、今お使いのバージョンを残したまま追加できます。 | Bruikbaar vanaf 4.2, maar we raden {V} of nieuwer aan. In 4.2 kunnen veel gewrichten worden overgeslagen. Een nieuwe Blender is gratis en kun je toevoegen terwijl je huidige versie blijft staan | natuurlijk, desu/masu als de rest |
| 45: （おすすめは{V}以降） | (aanbevolen: {V} of nieuwer) | goed |
| 47: （Pro は{V}以降がおすすめです。4.2では、多くの関節がスキップされることがあります） | (voor Pro raden we {V} of nieuwer aan. In 4.2 kunnen veel gewrichten worden overgeslagen) | goed |
| 48: Blender 5.3で9か所すべて入りました | in Blender 5.3 kwamen alle 9 erin | goed |
| 49, 50: （Click Joints Pro には{V}以降がおすすめ） | (voor Click Joints Pro is {V} of nieuwer aanbevolen) | goed |
| BOOTH ②: Blender {V}以降（無料） | Blender {V} of nieuwer (gratis) | goed |

**BOOTH, alleen het getal:** eerlijk ja, genoeg nee. "必要なもの: {V}以降" is iets strenger dan de techniek (4.2 draait ook), maar belooft niets te veel en stuurt de koper goed. Zonder M1 blijft het oude advies lager op de pagina staan.

## Deel B: regels
Geen persoonsgegevens, geen printclaim, geen "not print tested", geen AI-beeld, geen gedachtestreepjes, geen kerstregel geraakt. Bronnen genoemd. In orde.

## Deel C: goed genoeg?
| Vraag | Site | Winkels | BOOTH |
|---|---|---|---|
| Ziet het er goed uit | 8 | 8 (alleen tekst) | 6 (spreekt zichzelf tegen) |
| Zou ik kopen op basis hiervan | 8: het advies is gratis op te volgen | 8 | 6 |
| Zou Thijs er trots op zijn | 8 | 8 | 6 |

Niet naast een concurrent gelegd: het zijn losse vervangzinnen, geen nieuw beeld of nieuwe pagina.

## Kan (mag later, houdt niets tegen)
- **K1. Free in 4.2, voor de hoofdchat.** De reden "de proef lukte ook in 4.2.0" is achterhaald: `click-joints-3mf-2212.md` vond vandaag in Free 0.1.14 in 4.2.0 bij één klikpositie losse beenresten in de romp en een laaggat van 3 mm, terwijl het paneel Good fit meldde. Een klein stukje hoger klikken gaf het niet. Wacht op Codex; blijft het staan, dan hoort bij Free hetzelfde advies.
- **K2. BOOTH, 9 van 9 zonder versie, twee keer.** `VRoidのサンプルアバター（高さ30 cm）では、9か所すべてに関節が入りました。` wordt `VRoidのサンプルアバター（高さ30 cm、Blender 5.3）では、9か所すべてに関節が入りました。` En `VRoidのサンプルアバターでは9か所すべて、` wordt `VRoidのサンプルアバターでは9か所すべて（Blender 5.3）、`. Met M1 erbij mag dit na 29 dec.
- **K3. /avatar/gids/mmd-model-3d-print/ r140** heeft dezelfde verouderde maatzin. `We test figures at about 30 cm; on a smaller figure the elbows may be skipped, and the list says so.` wordt `Start at about 25 to 30 cm; on a smaller figure the elbows may be skipped, so check every joint.`
- **K4. itch Pro, versielijst 1.2.25:** `all 9 joints were placed.` wordt `all 9 joints were placed (Blender 5.3).`
- **K5. Frans:** `dans 4.2, Pro peut ignorer beaucoup d'articulations` wordt `avec la 4.2, Pro peut sauter beaucoup d'articulations` (de pagina zegt zelf "sautées").
- **K6. /ja/click-joints/merch/** mist 4.2, de Engelse heeft het wel. `キャラクターによっては入らない関節があります。` wordt `キャラクターによっては、また Blender 4.2 では、入らない関節があります。`
- **K7. /ja/avatar/:** spatie weg in `おすすめは {V}以降です`, dus `おすすめは{V}以降です`.
- **K8. Docs, zin 7:** `A newer one installs next to it.` wordt `A newer one installs next to it; install Click Joints there too.`
- **K9. Plakvolgorde Gumroad Pro:** doe zin 5 (FAQ) voor zin 2, want de oude zin 2 zit letterlijk in de oude zin 5.
- **K10. Feitentabel:** bron van 4.2.0 bijwerken naar `click-joints-3mf-2212.md` en de metingen uit A7 toevoegen.

## Niet gecontroleerd
Superhive live, Jinxxy, ArtStation, BlendKit en CGTrader. Geen Blender gedraaid. De negen overige schermbeelden heb ik niet bekeken, alleen hun overloopmeting.

## Nakeuring
22 dec 2026, zelfde keurder, alleen de gewijzigde punten. Hiermee is de keuring af (een keuring, een nakeuring).

| Deel | Oordeel |
|---|---|
| **Site** | **Akkoord: ja**, variant B |
| **Winkels en README** | **Akkoord: ja**, variant B. Superhive pas na letterlijk vergelijken in Chrome |
| **BOOTH** | **Akkoord: ja**, regel 19 en 20 samen of geen van beide |

- **M1 opgelost.** De tekst van het blok 動作環境 staat letterlijk goed, met de noot dat hij samen met regel ② moet. Het besluit over 29 dec ligt bij de hoofdchat en staat er goed bij.
- **K1 tot en met K10 verwerkt** en letterlijk goed. K8 staat alleen in de docs, zoals gevraagd.
- **Site:** 58 zinnen op 33 pagina's. Tegenover de gekeurde versie zijn precies vijf regels anders: MMD-gids, docs, Frans, /ja/avatar/ en /ja/click-joints/merch/. Alle wijzigingen op de 33 pagina's zijn precies de zinnen uit `blender42_maak.py`, verder niets.
- **Patches:** A (32 pagina's) en B (33) passen op origin/main dd96a3b, nog steeds de nieuwste. De worktree is bytegelijk aan B. A en B verschillen alleen in het versienummer. HTML-tags gelijk op de ene extra docs-regel na, JSON-LD geldig, geen nieuwe gedachtestreepjes.
- **Winkels:** de oude zinnen van Gumroad, itch, BOOTH en README staan nu letterlijk zo live (opnieuw met curl), ook de drie BOOTH-tekstblokken en de itch-regel van 1.2.25. Superhive niet gezien (403).
- **Moet:** geen. **Kan:** de regel "Status: concept, wacht op keuring" bovenaan `blender42-2212.md` bijwerken.
- Niet opnieuw gedaan: schermbeelden. De vijf wijzigingen zijn alleen korte tekst.
