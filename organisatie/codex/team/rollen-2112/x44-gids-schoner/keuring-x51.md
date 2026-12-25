# Keuring X51: gidsen vrm-to-stl (EN, JA) en MMD, vr 25 dec 2026
**Mag live met de bijgewerkte `gidsen.patch`** (past op 7454b65; live was gelijk aan die versie). Door mij nagelezen en verbeterd; mijn eigen zinnen las niemand anders na.

| Pagina | X44-versie | Na mijn verbetering |
|---|---|---|
| EN vrm-to-stl | nee, 7 | **ja, 8** |
| JA vrm-to-stl | nee, 6,5 | **ja, 8** (geen moedertaalspreker) |
| EN mmd-model-3d-print | ja, 7,5 | **ja, 8** (één zin korter) |

**Verbeterd**
- Getallen klopten met uitslag.md (300,6 tot 301,1 mm, 13 tot 19 kruimels, 0 open randen, 2 van 3 ogen). Toegevoegd: "It does not look good on every model", met per deel wat lukte en wat niet (plooirok en wijde broek blokkerig, derde model holle, ruwe ogen).
- Fout advies weg: mouwen stonden op "begin met Complex", maar de jurk en beide truien gaven daar pieken (X30, logs X44). Nu Simple voor alles met mouwen; broek erbij bij Complex.
- Gezicht opschonen stond in één lap tekst; nu losse stappen, met het menu als andere weg voor de toets /.
- Volgorde: opslaan onder een nieuwe naam is een eigen stap vóór omzetten; 0,5 mm en Volume uit staan vóór de klik op Voxel Remesh; terug via dat bestand in plaats van één keer Ctrl Z. JA miste de waarschuwing voor 0,1 mm en keek pas na de kruimels of er iets weg was.
- "Whole face" werd "face": de meting zegt 60% van het gezicht.
- Zin over voxel 0,3 mm in EN weg: X38 zag daar nog blokjes en een vol geheugen.
**Gecontroleerd:** Japanse termen in ja-main.po (保護, ボリューム, リピート, スムーズ, 変形, 幅), JSON leesbaar en EN-stappen gelijk aan de tekst, html heel, interne links en ankers heel, 360 breed goed.
**X50:** geen bestand gemeen; beide patches passen na elkaar.
**Niet gedaan:** klikken in Blender, printen. EN is wat langer dan de live versie, door de losse stappen.
