# Keuring Click Joints Pro 1.2.41 (testversie, 2 jan 2027)

Alleen een testversie, niet uitgebracht. De score van ronde 3 komt hieronder na de meting.

Nieuw:
- `betaald/nek_taille.py`: bij een groot hoofd ligt de neksnede in de hals onder de kin. Een snede door het gezicht wordt geweigerd. Toets: `e2e/toetsen_nek_taille.py`.
- `betaald/heup_schuin.py`: heup met een schuin vlak op een kort, dik been, met een draaiproef. Toets: `e2e/toetsen_heup_schuin.py`.
- `betaald/nek_kaak.py`: blijft de onderkaak aan de romp zitten, dan snijdt hij onder de kaak of maakt hij geen nek. Toets: `e2e/toetsen_nek_taille.py`.
- `betaald/los_vast.py`: haarpunten die de naad los snijdt gaan terug naar de kant waar ze vandaan komen. Toets: `e2e/toetsen_losse_lok.py`.
- `betaald/geheugen.py`: een proef die al mislukte wordt niet nog eens gesneden.
- Een arm die een stuk van het hoofd meeneemt, wordt geweigerd.

Toetsen in 5.3.0 op deze computer: nek_taille, heup_schuin, losse_lok, korte_arm, rig_omhoog, rig_armen, rig en benen_vast, alle acht 0 fout. Kern: 23 goed, 3 overgeslagen.
In `toetsen_rig_armen.py` stond bij de allerkortste benen dat de heup wordt overgeslagen. De nieuwe code maakt die heup wel. De oude eis blijft getoetst met de nieuwe heupen uit, en daarnaast is er een eis bij met de nieuwe heupen aan.
Niet gecontroleerd: een echte print, Windows, Mac, Blender 4.2 en 5.2 (de grote test op GitHub moet nog).
