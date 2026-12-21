# PRO-LICENTIE-2112: tegenlezing door Claude

21 dec 2026, 10:40 NL. Alleen gelezen: geen patch toegepast, niets geplaatst. Live pagina's met curl opgehaald om 10:38 NL.

## Uitgangspunt (GEZIEN)

- Openbare telling klopt met Codex: click-joints 7 van 8 Pro/Studio-links met voorselectie, docs 2 van 3, free-kit 1 van 3 (alleen Studio). GEZIEN met curl op https://dortus.com/click-joints/, /click-joints/docs/, /avatar/free-kit/.
- Gumroad heeft drie opties, niet twee: `Personal` ($19), `Studio (commercial licence, up to 5 people)` (+$30) en `Supporter` (+$5). GEZIEN in de productgegevens van https://duinhouwer8.gumroad.com/l/click-joints-pro.
- De Personal-optie zelf zegt op Gumroad: "For one person and your own figures (not for sale). Want to sell what you make later? Upgrade to Studio anytime for the $30 difference". Wie op Personal landt, ziet dus op de afrekenpagina nog dat het niet voor verkoop is en hoe hij naar Studio gaat. GEZIEN.
- Op de site staan al vijf links met linktekst "Get Click Joints Pro, $19" of "Get Pro, $19" die Personal voorselecteren (click-joints regels 95, 117, 144, 231, 301 van de live HTML) en één in de docs ("Click Joints Pro, $19", regel 205). De vier nieuwe keuzes volgen dus een patroon dat al live staat. GEZIEN.

## Per link

### 1. FAQ "I already have the free version" (pro-upgrade.patch:6), plek already-free
Nieuwe linktekst: "Pro Personal for your own use ($19)". Direct erna: "Selling your work? <a href="#compare">Compare Studio ($49) with Personal</a>". Anker `#compare` bestaat live (`<section id="compare"` op regel 203).
(a) Linktekst noemt Personal en eigen gebruik letterlijk; voorselectie volgt de tekst. (b) Studio staat in dezelfde zin met prijs en werkende link.
**Geen bezwaar.** Dit is het voorbeeld hoe de andere drie eruit zouden moeten zien.

### 2. Free-kit boven, onder de download (kit-licentie.patch:6), plek onder-download
Linktekst: "Click Joints Pro, $19". Zin ervoor: "Want to print your own avatar? ... Click Joints Pro can split your own model into STL parts."
(a) De prijs $19 hoort alleen bij Personal, dus de voorselectie stuurt niet verder dan de tekst al doet. Maar het woord Personal staat er niet, en juist deze pagina trekt makers die avatar-merch verkopen (onze outreach-voorrang). (b) Studio staat niet in deze alinea; pas lager op dezelfde pagina in de lijst: "Studio ($49): the same download with a commercial licence ... Studio on Gumroad" (live free-kit regel 89).
**Licht bezwaar.** Wijziging: zet achter de link, net als bij link 1, "Selling prints? <a ...option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D... data-umami-event="koop-gumroad-studio">Studio, $49</a>", of maak de linktekst "Pro Personal, $19".

### 3. Free-kit lijst, "Pro Personal ($19)" (kit-licentie.patch:11)
Het lijstpunt begint met "Pro Personal ($19): make your own figures for personal use", de link heet "Pro on Gumroad". Het volgende lijstpunt is Studio met eigen Studio-link (kit-licentie.patch:12, live regel 89).
(a) Voorselectie past exact bij het kopje. (b) Studio staat er direct onder.
**Geen bezwaar.**

### 4. Docs, bijschrift bij de vergelijkingsvideo (kit-licentie.patch:18), plek docs-gif
Linktekst: "Click Joints Pro,&nbsp;$19". Geen Studio in het bijschrift.
(a) Lezers van de beginnersgids zijn vooral hobbyisten (GOK); $19 is alleen Personal. (b) Studio staat in de inleiding van dezelfde gids: "or sell what you make with Studio, $49" (live docs regel 205) en in "Free, Pro or Studio: full comparison" (regel 577). Dus vindbaar, maar niet in hetzelfde blok.
**Geen bezwaar tegen de voorselectie.** Optioneel dezelfde Studio-aanvulling als bij 2 voor gelijke opbouw.

## Procesbezwaar (zwaarder dan de linkteksten)

Codex stelt voor de vier keuzes **apart van productclaims** te keuren. Dat kan met deze bestanden niet:
- `git apply --check kit-licentie.patch` op de live pagina's faalt: "patch failed: avatar/free-kit/index.html:54" en "patch failed: click-joints/docs/index.html:155". GEZIEN.
- De contextregels van kit-licentie.patch bevatten nieuwe productclaims die nog niet live zijn, onder meer "On a supported rig, it tries to place up to nine joints. Some may be skipped." (regel 5 en 6) en "Figure from rig placed nine joints on this sample. Results vary by model." (regel 10 en 11). Die komen uit kit-pro.patch en kit-belofte.patch. Live staat nog "Click Joints Pro placed all 9 joints of this kit with one button" en "Figure from rig (the whole figure in one click)".
- pro-upgrade.patch past wel los op de live pagina (`git apply --check` zonder fout). GEZIEN.

Wie kit-licentie keurt, keurt dus impliciet ook de nieuwe claims, of het blijft liggen tot die gekeurd zijn.

## Eindadvies

**Keuren met wijziging.**
1. pro-upgrade.patch: keuren zoals voorgesteld.
2. kit-licentie.patch opsplitsen in een pure keuzepatch op de live tekst: alleen `&amp;option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D` toevoegen aan de drie hrefs (free-kit regel 55 en 88, docs regel 156), zonder tekstwijziging. Dan is die echt los van productclaims te keuren en meteen te plaatsen.
3. Bij free-kit boven (link 2) een Studio-link in dezelfde regel, zoals bij link 1. Bij docs-gif (link 4) aanbevolen, niet verplicht.
4. Let op: `toets_licentiekeuze.py` is een toets vóór plaatsing. Na plaatsing faalt hij vanzelf ("Controleer gewijzigde uitgangssituatie", regel 65 en 66), want er valt dan niets meer aan te passen. Controleer na plaatsing met curl dat alle Pro- en Studio-links een `option=` hebben: verwacht 8/8, 3/3 en 3/3 (4/4 op free-kit als de Studio-link erbij komt).

Geen cijfer over koopgedrag: of voorselectie meer verkoop geeft is niet gemeten (GOK dat minder klikken op Gumroad helpt).
