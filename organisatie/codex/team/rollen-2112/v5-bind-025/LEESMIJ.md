# V5 · Click Bind 0.2.5 plakklaar · do 24 dec 2026, 09:47 live nagekeken · NIETS geplaatst
Teksten: d98 met V1 tot V8 (keuring-d107: JA). Terug staat bovenaan elk bestand; altijd zip en tekst samen terug.

**Volgorde**
1. `gumroad.txt`: zip, dan tekst (hele plak of 6 losse wissels). Zes, niet vijf: V3 zit erbij.
2. `bundel.txt`: eerst kijken of de bundel de nieuwe zip geeft (niet gezien), dan 2 wissels.
3. `booth.txt`: zip, 4 wissels. Rest van blad 13 mag in dezelfde beurt.
4. Site, pas na 1. `v5-bind-025.patch` (BOOTH nog op 0.2.3) OF `v5-bind-025-met-booth.patch`. Staat de eerste al live en volgt BOOTH later: `v5-bind-025-booth-erna.patch`.
5. `changelog.txt` (V1). 6. `superhive-na-goedkeuring.txt`: nu laten liggen; ook de herinnering voor 30 dec met 0.2.5.

**Getoetst (GEZIEN)**
- Alle 12 OUD-zinnen op Gumroad, bundel en BOOTH staan precies een keer live, de NIEUW-zinnen nul keer. Superhive alleen tegen onze eigen bestanden.
- Site: basis 4d91df1, daarna met ls-remote nog de nieuwste main. `git apply --check` goed voor beide patches; `d57-controle.py links` op beide: 174 pagina's, 0 fouten. Alleen de datum van /click-joints/press/ in de sitemap moet nog: `python d57-controle.py sitemap MAP 4d91df1 2026-12-24`. Niet in een browser bekeken.
- Zip-sha klopt met keuring-d107. `controle.py` op een nagemaakte pagina met alle wissels erin: alles GOED.

**controle.py nu, klopt tot de plaatsing**
- "nog oud": 2.4 tot 2.9, 3.5 en 3.6 (wachten op 0.2.5); 13.1, 13.2, 13.15, 13.16 (wachten op BOOTH); 13.3 tot 13.5 en 13.7 tot 13.10, 13.13 (blad 13 is nog nooit geplaatst).
- "staat er nog niet": 13.6, 13.11, 13.12. GOED: 2.1, 2.2, 3.1 tot 3.4. "Met de hand": 2.3, 3.7, 13.14 en heel 08. KIJKEN hoort nergens meer te staan.

**Afwijkingen en open punten**
- M6 tot M8 uit keuring-d104 stonden nog niet in blad 13; nu wel, ook in `velden.json`.
- BOOTH, van mij en dus niet letterlijk gekeurd: "4.3" weg uit de versieregel (volgt uit V3). De regel voor 更新履歴 is NIET gekeurd. Het 注意-punt over weigeren noemt gelinkte meshes en een tweede rig nog niet; niet onwaar, wel onvolledig.
- `undo.py` is niet op 0.2.5 gedraaid, dus V4 is de korte zin zonder redo.
- `d102-plakpakket/LEESMIJ.md` niet aangepast: regel 2 ("na zip 0.2.5") is achterhaald.
