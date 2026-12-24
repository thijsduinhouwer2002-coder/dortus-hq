# D94 · Droge controle uitgave gratis Click Joints 0.1.15 op di 29 dec · do 24 dec, 07:15 NL
**Uitslag:** de zips kloppen, het draaiboek nog niet. Twee scripts zouden stoppen; het herstel staat klaar in `d94-scripts.patch`. Daarmee lopen stap 1, 3 en 4 schoon op kopieën. **Nog open: stap 0b in Blender, daarvan vond ik geen uitslag of log** ("8 van 8" was een andere toets), en het ja van Thijs. Niets geplaatst, gepusht of gecommit.

## 1. Droge controles (GEZIEN, letterlijk)
| Controle | Uitslag |
|---|---|
| sha's van beide zips tegen `d47-zips.json`, draaiboek en toets | gelijk: gratis `daca3e72`, direct `c68fc691`; de 0.1.14-zips kloppen ook |
| `keuring-d47-toets.py droog` | `GOED: zips en Blenders staan klaar` |
| `d47-bouw-direct.py` naar mijn map | `GOED: beide zips gelijk aan d47-zips.json` |
| `bouw_zip.py kijk` | `GOED: 21 bestanden, alleen blender_manifest.toml en gewricht.py en paneel.py anders` |
| wissel `hq` op main ae69deaf | goed, precies 3 bestanden, yaml geldig, notes 662 tekens (grens 1024) |
| wissel `site1` op site f5670e1 (nieuwste) | **`FOUT: er blijft 0.1.14 staan in click-joints/docs/index.html`, einde 1** |
| `site1` met herstel, na m61, plus D45-patch | goed, 12 bestanden; m61 `SCHOON`; 174 pagina's, 5.538 links, geen fout gemeld |
| `site2`, `readme`, `nood`, terugdraaien na stap 4 | goed; na terugdraaien staat zip `a40d4067` er weer |
| `kijk run` | werkt; tag 0.1.15 bestaat nog niet; mappen uitgave-0115, site-0115 en cj-repo zijn vrij |

**Fout 1, stap 3:** D89 zette vandaag "In version 0.1.14 or older" op de site en het script weigert elk oud nummer. Het laat die zinnen nu staan en weigert de rest nog steeds.
**Fout 2, stap 0b:** `keuring-d47-toets.py` tekent het paneel van de winkelzip via Blenders verzamelaar en krijgt dan `'Nep' object has no attribute 'operator_context'` (nagedaan zonder Blender, met de code van 4.2.23). Dezelfde fout als om 05:36 in `toets_0115`. Het zou op 28 dec onterecht `NIET UITGEVEN` geven. Zelfde herstel als toen; geen eis soepeler. Zelf niet in Blender gedraaid.

## 2. Waar staat nog een versienummer? (hele site doorzocht)
- **Wisselt vanzelf in stap 3:** /click-joints/ (knop en softwareVersion), /press/, meetlabels op /docs/ en zes gidsen. **In stap 4:** de sleeplink op /click-joints/.
- **Blijft staan en blijft waar:** "0.1.14 or older" op /docs/, /free/, /vroid/, en hetzelfde in /ja/click-joints/vroid/, /ko/avatar/, /zh-hans/avatar/ en /zh-hant/avatar/. De Duitse, Spaanse en andere taalpagina's noemen geen nummer.
- **Nieuw in het script:** achter stap 6 op /free/ de al gekeurde zin "From free version 0.1.15 you can leave it on." Staat de Japanse gratis pagina (D57) er dan ook, zet er met de hand bij: `無料版0.1.15以降は、オンのままでも大丈夫です。`
- **Tot de goedkeuring niet waar:** het perskit zet 0.1.15 naast "On Blender Extensions". Duurt dat dagen, zet er dan "(on Blender Extensions shortly)" achter.

## 3. Teksten
Elke zin in CHANGELOG, release notes en nieuws over 0.1.15 klopt met de code van c en de metingen van E18; de zinnen over oudere functies keurde D34. **Maar het herstel van het tweede gewricht staat in de changelog pas onderaan en ontbreekt in T4 en alle drie de nieuwsberichten.** Alles staat in `d94-teksten.patch` (past op de repo, raakt geen zip of sha, 759 tekens, `ALLES GOED: 43 toetsen` zonder Blender, **nog keuren**):
- **CHANGELOG en release notes, nu bovenaan (gaan vanzelf mee naar Blender Extensions):** The second joint: with the parts shown apart (Exploded view, on by default) or bent (Bend), Place joint often refused your next joint with "Too close" or "Too thin", even on a good spot. Now you can leave both on. Set the 3D cursor on the joint where you see it now, and the cut goes there.
- **T4:** Also fixed: the second joint. With the parts shown apart (Exploded view) or bent, it was often refused, even on a good spot. Now it cuts where you see the joint.
- **BlenderNation, voor "Then try your own character":** This version also fixes the second joint. With the parts shown apart, as you see them right after a cut, the add-on often refused the next joint, even on a good spot. Now it cuts where you see the joint.
- **CGPress:** It also fixes a bug that often refused the second joint while the parts were shown apart. **3DPrint.com:** It also fixes a bug that often refused the second joint.
- **Met de hand in Chrome, niet in het draaiboek:**
  - **Beschrijving op Blender Extensions, pas na goedkeuring** (oude zin uit onze notitie van 22 dec, niet live gekeken): "Before the next joint, turn off Exploded view and click the part you want to cut." wordt `Before the next joint, click the part you want to cut, then put the 3D cursor on the joint where you see it now.`
  - **Gumroad gratis, samen met de zip** (GEZIEN live): "Next joint? Turn off Exploded view, click the part you want to cut, and pick the next spot." wordt `Next joint? Click the part you want to cut, then set the 3D cursor on the next spot, where you see it now.`

## 4 en 5. Volgorde, met controle en weg terug
Blok = het codeblok in `d47-uitgave-0115-2312.md`, altijd met de regel variabelen erboven. G = git, kan zonder Chrome. C = Chrome nodig.
| # | Wanneer | Opdracht of plek | Goed als | Terug |
|---|---|---|---|---|
| 1 | nu | vanuit dortus-hq `git apply organisatie/codex/team/rollen-2112/d94-scripts.patch`; `d94-teksten.patch` na keuring | geen melding | `git apply -R` |
| 2 | voor 28 dec | ja van Thijs op uitgave, tag en drie nieuwsberichten | genoteerd in `besluiten.md` | geen ja: stoppen |
| 3 | 27 dec 07:00 | m61 `--schrijf` en push (`m61-kerst-weg-2312.md`, deel A) | `--live` zegt SCHOON | regel met de hand |
| 4 | uiterlijk 28 dec | blok 0b in Blender (kan eerder, als het Blender-slot vrij is) | `GOED: beide zips`, `UITSLAG: GOED`, `2 van 2 goed` | niet uitgeven |
| 5 | 29 dec 09:00 | G: blok 1 | 3 bestanden; `kijk run`: main, completed success | regel "Terug" onder blok 1 |
| 6 | daarna | G: blok 2, de tag | `kijk run`: click-joints-v0.1.15 success | **geen**, alleen 0.1.16 |
| 7 | meteen na 6 | prijzen nakijken, dan G: blok 3 | 12 bestanden; na 10 min `kijk site` 4 keer GOED | regel "Terug" onder blok 3 |
| 8 | na 7 | C: Gumroad gratis: zip, T4 en de zin hierboven | zip downloaden, sha `c68fc691` | 0.1.14-zip terug |
| 9 | na 7 | C: itch en BOOTH gratis | `kijk winkels` alles GOED | 0.1.14-zip terug |
| 10 | na 7 | C: BlendKit en Superhive Lite, **gewone** zip | sha `daca3e72` | 0.1.14-zip terug |
| 11 | elk halfuur | is het goedgekeurd? Hoofdchat, Get Extensions in een schone Blender (geen Chrome nodig) | toont 0.1.15 | wachten |
| 12 | direct na 11 | G: blok 4, sleeplink en openbare repo | `kijk sleeplink` GOED, link een keer slepen | `git revert` per map |
| 13 | na 11 | C: beschrijving op Blender Extensions | zelf bekeken | oude zin terug |
| 14 | na 12, voor 17:00 | C: nieuws, D33 deel 4 (reCAPTCHA: Thijs) | bevestiging in `geplaatst.md` | **geen** |
| 15 | erna | `geplaatst.md`, `scorebord.md`, kopieën weg; dan `e18-exploded.patch` op main, voor PR 1269 | patch past | revert |

**Chrome werkt niet:** 1 tot en met 7, 11 en 12 gaan door. 8, 9, 10, 13 en 14 schuiven op; de winkels houden dan een werkende 0.1.14.
**Goedkeuring duurt dagen** (0.1.13 duurde ongeveer een kwartier, maar dit is tussen de feestdagen): 5 tot en met 10 blijven gewoon staan. Wel wachten: 12, 13 en 14; de oude sleeplink zolang laten staan. Niet opnieuw taggen en geen 0.1.16 insturen. Nieuws op de ochtend na goedkeuring, niet op 31 dec of 1 jan. Na 3 werkdagen kijkt de hoofdchat op de pagina naar een vraag van de moderator.
**Afgekeurd:** reden lezen, herstel als 0.1.16 (PR 1269 schuift dan door). Site en winkels blijven op 0.1.15 als de reden alleen het platform raakt.
**Niet gecontroleerd:** stap 0b in Blender, de echte upload, Extensions, BlendKit en Superhive (pagina's niet opgevraagd), D46 en D57 (nog niet live, dus niet samen getest). Zijn die er op 29 dec wel, draai dan eerst `site1` op een kopie.
**Buiten dit werk:** de README van de openbare repo zegt nog "Pro: the whole figure in one click" en raadt de teststrip aan. Beide zijn op 21 dec van dortus.com gehaald; neem ze mee bij stap 12.
