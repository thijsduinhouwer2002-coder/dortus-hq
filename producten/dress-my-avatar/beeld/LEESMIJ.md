# Voor en na

Gemaakt met de echte pagina op 23 dec, versie `d08ee3583` van het passen. Ik heb 19 combinaties bekeken en er zes gekozen. "Door de stof" is het slechtste cijfer van de acht meethoudingen, de grens is 1 procent. De outfits hadden hun eigen lijf erbij, dus dit zegt niets over losse kleding.

| Plaatje | Door de stof | Oordeel | Wat er mis is |
|---|---|---|---|
| 1. HairSample_Female, kleding van Sendagaya_Shibu | 0,29% (zitten) | goed staand | Zittend schuift de rok omhoog en kreukt hij in blokken. |
| 2. HairSample_Male, kleding van Sakurada_Fumiriya | 0,77% (hurken) | mooiste | Op deze plaatjes zie ik geen fout. |
| 3. Seed-san, kleding van Sakurada_Fumiriya | 0,61% (hurken) | goed | De wreef komt boven de schoenen bloot. |
| 4. Sendagaya_Shibu, kleding van HairSample_Male | 0,83% (hurken) | goed | De trui staat bol bij de buik. Zittend is de zoom hoekig en komt de broek erdoor. |
| 5. HairSample_Male, kleding van Seed-san | **1,35% (hurken), afgekeurd** | matig | De fout zit in hurken en staat dus niet op het plaatje. Wel te zien: de avatar verliest zijn schoenen, want de oude gaan uit en deze outfit heeft er geen. |
| 6. HairSample_Male, kleding van HairSample_Female | 0,09% (staan) | **lelijkste** | De zoom hangt in punten. Zittend staat de rok als een bord omhoog. Bij de taille gaat een kier open tussen lijfje en rok, die er bij het origineel niet is. |

**Het belangrijkste:** nummer 6 heeft van deze zes het beste cijfer en ziet er het slechtst uit. Het cijfer telt alleen huid die door de stof steekt, niet of het mooi zit.

Het slechtste cijfer van alle 30 combinaties van deze zes figuren is Sendagaya_Shibu met de kleding van Victoria_Rubin: 1,50 procent bij hurken. Die staat er niet bij, omdat staand, zittend en met armen omhoog daar dezelfde rokfout laten zien als nummer 6.

`put-it-on.gif` is combinatie 2 op de echte pagina. Het wachten op het rekenen is ingekort: dat duurde in het echt 2,1 seconden, zoals de pagina zelf laat zien.

## Opnieuw maken
`node modellen/haal.mjs && node beeld/maak.mjs`. Alleen een deel: `node beeld/maak.mjs 6 gif`. Een andere combinatie, naar `/tmp`: `node beeld/maak.mjs Seed-san+Victoria_Rubin`. De keuze staat in `combinaties.json`. Nodig: playwright met Chromium, en ffmpeg voor de GIF. De cijfers in de tabel worden niet vanzelf bijgewerkt.

## Licenties
Seed-san model by VirtualCast, Inc. (VRM Public License 1.0). De andere figuren zijn CC0 volgens het bestand zelf. Links staan in `modellen/modellen.json`. Laat de naamsvermelding op plaatje 3 en 5 staan.

## Huid weglaten

`huid-hurken.jpg` is een echt geval, `huid-handschoen.jpg` is nagemaakt en dat staat er ook op. Uitleg in `src/hide/LEESMIJ.md`. Deze twee komen niet uit `maak.mjs`.
