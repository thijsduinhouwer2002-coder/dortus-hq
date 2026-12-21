# REIS-D-2112: uitslag specialist reis-d (21 dec 02:12 NL)

Alleen bestaande logs en git gelezen. Niets gestart, niets gewijzigd.
Bronnen: `python3 organisatie/controle/actions.py 50698169906 --log` en `... 49894228522 --log` (bestanden op tak actions-logs:
`organisatie/actions-logs/week-test-50698169906.txt` en `organisatie/actions-logs/blender-gewrichten-e2e-49894228522.txt`).
Precieze bron (nagekeken 21 dec 02:20 NL): de bestanden staan niet op main maar op de aparte tak `actions-logs` (origin, commit dc9d159cc4).
`actions.py` haalt ze op via `RAW_LOGS` (`organisatie/controle/actions.py:27`, gebruikt op r114). Zelf na te lezen met:
`curl -s https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/actions-logs/organisatie/actions-logs/week-test-50698169906.txt` (HTTP 200, 95677 bytes, 12 regels met "overgeslagen Neck")
en `curl -s https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/actions-logs/organisatie/actions-logs/blender-gewrichten-e2e-49894228522.txt` (HTTP 200, 48626 bytes).
Of: `git fetch origin actions-logs && git show FETCH_HEAD:organisatie/actions-logs/week-test-50698169906.txt`.
De reisproef logt zelf elke gewrichtnaam (`e2e/toetsen_reis_vroid.py` r108 tot 109, `for x in alle: log(...)`), dus de namen staan al in het log.

## 1. Ontbrekend gewricht per maat (alle zes jobs gelijk)

| Maat | Gewrichten | Ontbreekt | Bron (GEZIEN) |
|---|---|---|---|
| Body 300 mm | 8 | **Neck** | week-test 5.2.6: `[cj-reis] Figure from rig (Body 300 mm): {'FINISHED'}, 8 gewrichten, 9 delen, overgeslagen Neck (only a tiny ball fits here (the bone sits near the skin), place it by hand), 292 s`; daarna lijst van 8 zonder Neck; `cj-maat Neck: kogel 4.50 mm ... overgeslagen: only a tiny ball fits here` |
| hele figuur 300 mm | 8 | **Neck** | zelfde regel met "(hele figuur 300 mm) ... 8 gewrichten, 9 delen, overgeslagen Neck"; twee pogingen `cj-maat Neck: kogel 3.00 mm`, beide eindigen op `overgeslagen: only a tiny ball fits here` (volle regel in push-run 49894228522) |
| Body 280 mm | 8 | **Neck** | zelfde regel "(Body 280 mm) ... 8 gewrichten, 9 delen, overgeslagen Neck"; `cj-maat Neck: kogel 2.50 mm` en `3.00 mm`, beide overgeslagen |

Wel geplaatst in alle drie (GEZIEN, lijst onder elke regel): Left/Right elbow, Left/Right knee, Left/Right shoulder, Left/Right hip.
Gezien in week-test 5.2.6, 5.3.1, 5.4.0-alpha en 5.3.0 en push-run 5.2.3 en 5.3.0: per maat steeds 8 gewrichten en Neck overgeslagen.
Zes fouten = 3 maten x 2 eisen (nek geplaatst, minstens 9). Body 300 mm staat dus wel in het log (week-test r266 tot 300 van de --log-uitvoer); "buiten zicht" kwam doordat de foutsamenvatting van actions.py alleen de laatste foutregels per job toont.

Tegenproef in dezelfde jobs (GEZIEN): `[cj-vroid-heup]` op dezelfde avatar, 300 mm, `Watertight copy Body_gesloten made (344584 faces)` (zonder "+ 2 parts") geeft 9 gewrichten met `cj-maat Neck: kogel 9.00 mm ... geplaatst`. De reis gebruikt `from Body + 2 parts` (Body, Face, Hair001) en daar komt de nekkogel op 2,5 tot 4,5 mm.

## 2. Oordeel over de hypothese

**"De gecombineerde eis (r119) bewijst geen ontbrekende nek": weerlegd.** Het log noemt `overgeslagen Neck` met reden en de namenlijst mist Neck in alle 3 maten en alle 6 jobs. Beide eisen falen om dezelfde reden. Het diagnosepatch (`samenwerking/groei/reis-diagnose.patch`) voegt niets toe wat het log nu niet al toont; niet nodig voor de diagnose.

**d6b13b70a als oorzaak: ondersteund (sterk), niet bewezen.**
- GEZIEN: tussen geslaagde run 49632296952 (commit bacb2b21, stap 14 OK op 5.2.3 en 5.3.0) en de eerste mislukte push-run 49894228522 (commit 1ace7855) veranderen in `click_joints/`, `e2e/` en de workflows alleen: `gesloten.py` (+47, d6b13b70a), `betaald/glad.py` (nieuw) en de hash in `e2e/toets_zips.py` (`git diff --stat bacb2b21 1ace7855`). De reisproef en de workflowregel (r275 tot 277) zijn gelijk; de reisproef is laatst gewijzigd in b20179ad0e, al voor bacb2b21.
- GEZIEN: `glad.py` wordt nergens geïmporteerd of geregistreerd (`git grep` op 1ace7855 geeft geen import; `architectuur.md:203`: "nog NIET geregistreerd"). Kan dus de uitkomst niet veranderen.
- GEZIEN: d6b13b70a geeft in `dichte_kopie` elke open mesh een schil van 2 voxels (`SCHIL_VOXELS = 2.0`), ook bij het pad met meerdere delen (`samen_mesh`), precies het pad van de reis ("from Body + 2 parts"). Face en Hair001 zijn open plaatjes die nu dik worden.
- GEZIEN: de keuring van d6b13b70a zelf (`producten/blender-gewrichten/keuring/2026-12-16-watertight-schil.md` A11) zag al nek ±15 in plaats van ±20 en vermoedde "het nu dichte achterhaar (dat tot op de nek doorloopt)". Zelfde richting: rond de nek is minder ruimte.
- GOK: het dik gemaakte haar of gezicht ligt nu tegen het nekbot, waardoor "the bone sits near the skin" geldt en de kogel naar 2,5 tot 4,5 mm zakt (tegen 9 mm zonder de extra delen). De logs van de geslaagde run bevatten geen reisregels (alleen mislukte jobs worden bewaard), dus de nekkogel van vóór d6b13b70a is in de logs niet te zien.
- Onbekend: of Blender-versie meespeelt. Waarschijnlijk niet: 5.2.3 en 5.3.0 slaagden vóór en faalden na, op dezelfde versies.

Beslissende proef (niet uitgevoerd, buiten deze opdracht): reisproef één keer met `SCHIL_VOXELS = 0` (zoals keuring A11 al voorstelt) of met d6b13b70a teruggedraaid. Komt Neck terug in alle 3 maten, dan is het bewezen.
