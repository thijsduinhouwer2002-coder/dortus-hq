# X79 · Korte clip "Two characters. One click. Hands that really meet." · vr 25 dec 2026
7,6 seconden, zonder geluid, lus: zwevende handen (render), klik en balk (echte opname, paneel vergroot), handen in elkaar (render op dezelfde plek), en dat vloeit over in het begin.
**Hoofdchat**
1. Kopieer `x79-clip.yml` naar `.github/workflows/` en zet deze regel in `TOEGESTAAN` van `organisatie/controle/opdracht.py`, onder `x48-kijk.yml`:
   `    "x79-clip.yml",                    # 25 dec: korte clip uit opnames van x48-film.yml, artefact en beelden naar de tak schermen (map x79-clip/)`
2. Commit die twee en de map `x79-clip/` en push.
3. Tweede push: `opdracht-voorbeeld.json` als `organisatie/opdrachten/2026-12-26-hoofdchat-x79-1.json`. Geen invoer nodig: de klik komt uit run 51818803987, de renders uit 51825460938. Beide GEZIEN in de lijst van GitHub, ze vervallen op 8 januari 2027.
4. Kijk op de tak `schermen`, map `x79-clip/`: `contactblad.jpg`, `clip-log.txt`, drie mp4's, twee gifs en per maat een stilstaand beeld van de handen in elkaar.
5. Let bij het kijken op: geen bordjes meer over de opname, handen zichtbaar na de klik (vierkant: vlak boven het paneel), geen been onder de rok linksonder, elleboog van het donkerharige figuur klein.
6. Laat clip en `posts.md` apart keuren. Meetlinks `x-touch-clip` en `x-touch-reactie` eerst in `meters/bronnen.py`.

**Waar welke:** vierkant voor X en Gumroad, breed voor de site en nieuwssites, staand voor Shorts en TikTok, gif waar geen video mag.
**Getest op de HP met stukken uit de lange film:** drie maten, 7,6 s, 1,3 tot 2,2 MB, gifs 4,6 en 4,0 MB, laatste en eerste beeld vrijwel gelijk (0,4 op 255), tekst leesbaar op 390 breed. `proefblad.jpg` toont die proef: de bordjes met "3", de halve figuren en losse laarzen komen uit de nagebootste invoer. **Niet getest:** de workflow zelf, de schone opname en het lettertype Inter (hier Segoe).
**Eerlijk:** stilstaande tijd in de balk is eruit, "Waiting time cut" staat erbij; alle balkstanden zijn echt opgenomen. De kring bij de klik is van ons.
**Aanpassen:** tijden, uitsneden en zinnen staan bovenin `clip.py`. De clip stopt met FOUT bij een kleine proefrender, een lus die springt of een uitsnede buiten beeld.
