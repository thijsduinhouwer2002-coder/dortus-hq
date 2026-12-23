# M42: bezoek en koopkliks op dortus.com, 9 tot en met 22 dec 2026
**Uitslag:** 456 bezoeken en 10 kliks op een Pro-koopknop (8 Gumroad, 1 Superhive, 1 BOOTH), dus 2,2 per 100. **Losse pagina's zijn niet te zien:** de meter bewaart alleen paginagroepen. De tabel telt dus groepen. Bron: `organisatie/scorebord-data.csv`, `organisatie/scorebord.md` met oude versies, `meters/bronnen.csv`. Getallen GEZIEN, tenzij er GOK staat.
**Hoe echt is het?** Van 389 bezoekers op 13 dagen met landcijfers (15 dec ontbreekt) kwamen er 171 uit China, Hongkong en Singapore, bijna alles op een laptop met Chrome. Sinds 19 dec is dat 110 van 160. Waarschijnlijk vooral automaten (GOK). 24 kwamen uit Nederland, daar zitten eigen controles bij (GOK). Er blijven ongeveer 200 mensen over, zo'n 15 per dag (GOK).

## 1 en 2. De tien drukste groepen
| # | Groep | Bezoek | Herkomst | Weg naar kopen |
|---|---|---|---|---|
| 1 | Overig: Atlassian, /ja/, /ko/, /click-bind/, /tools/ | 183, waarvan 74 op 21 en 22 dec | meest automaten (GOK); Atlassian-verwijzers 3 | verschilt; **Click Bind en Japans zitten hierin verstopt** |
| 2 | /click-joints/ met gidsen, talen, perskit | 106, waarvan 30 op 14 dec | Mogura VR 18, vooral 14 en 15 dec | hoofdpagina goed; **gratis-blok en perskit zwak** |
| 3 | Voorpagina | 70 | meest zonder verwijzer | goed, maar **"Try it free" stuurt weg van de site** |
| 4 | /avatar/ met gidsen | 41 | vrm-dev: 10 op 22 dec, over /avatar/ en /ja/avatar/ | goed |
| 5 | /tools/split/ | 24 | vooral onbekend, itch 2 | alleen Split Pro en Click Cuts |
| 6 | /click-cuts/ met gidsen | 19 | lange YouTube-video 10 | goed; geen campagne |
| 7 | /yt/ | 17 | YouTube (25 op de hele site) | goed; gratis-knop stuurt weg |
| 8 | /click-joints/docs/ | 7 in 7 dagen | itch en feedbacklink, elk 1 | goed |
| 9 | /avatar/free-kit/ | 3 in 7 dagen | onbekend | goed |
| 10 | /ebb/ en /rollwright/ | elk 3 | onbekend | geen; vriezer |

Van de 456 bezoeken hebben er 76 een verwijzer. Het MoguLive-artikel linkt op onze site alleen naar de perskit (curl 23 dec). Die pagina is Engels en de winkellinks hadden geen meting.

## 3. Beste bron: YouTube via /yt/
- **/yt/: 3 koopkliks op 17 bezoeken, 18 per 100.** Door het kleine aantal kan het echte cijfer tussen 6 en 41 liggen. Een van de drie viel op 22 dec na 20:05, rond het plaatsen en nakijken van het communitybericht; eigen klik niet uit te sluiten.
- Andere bronnen zijn niet eerlijk te rangschikken: de meter koppelt een klik niet aan een bron. Bron `blender`: 10 bezoeken, 0 kliks op zijn eigen blok.
- Click Cuts: 6 kliks op 43 bezoeken (/click-cuts/ plus de knipper), 14 per 100. De enige twee betaalde Gumroad-verkopen met verwijzer dortus.com waren Click Cuts (13 en 16 dec). Alleen gemeld, geen voorstel.

## 4. Geen werk meer in steken
/tt/ (0 bezoeken in 14 dagen), /ebb/ (3), /rollwright/ (3), /bison-flex/ (2). Over losse gidsen en taalpagina's kan ik dit niet zeggen, want die zijn niet los gemeten.

## Drie aanpassingen (`m42-bezoek-2312.patch`, concept, nog keuren)
Samen 0 tot 2 extra koopkliks per 14 dagen (GOK). Volgorde naar verwachting.
1. **/click-joints/, onder de gratis download.** Er waren 18 kliks op gratis tegen 10 op Pro. Nieuw: "**Does your character have a rig?** Free adds one joint at a time. Pro reads a supported rig and adds the joints in one click. Results vary by model, so check every joint before you print." Knop: "Get Pro Personal · $19".
2. **Voorpagina en /yt/, gratis-knop.** Tekst blijft "Try it free" en "Try the free version first", maar de link gaat naar `/click-joints/#install`, dus langs punt 1. Kost de gratis zoeker een klik extra.
3. **Perskit, boven de film.** "**Came here from an article?** Click Joints Pro is a one-time purchase." Knoppen: "Get Pro Personal · $19", "BOOTHで購入（¥3,000）", "日本語". Kliks naar Gumroad, Superhive en BOOTH worden nu geteld. Mogura is sinds 18 dec stil; dit helpt vooral bij een volgend artikel.

**Plaatsen:** `git apply --ignore-whitespace`. Die vlag is nodig: de patch heeft LF, maar `index.html` op de site heeft CRLF. Zo getest op 5775ac3 en op 7932600 (de stand op GitHub); HTML-tags sluiten, links geven 200. Niet in een browser bekeken.

## Meetgat, vandaag dichten
Amami geeft de cijfers per pad al, maar `scorebord_amami.py` telt ze op en gooit de paden weg. Bewaar ze per dag en geef `/click-bind`, `/ja` en `/ko` een eigen groep. Amami bewaart 7 dagen, dus elke dag wachten kost een dag.
