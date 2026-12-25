# Links van andere sites: nieuwe plekken, 24 dec 2026

**Uitslag: vier plekken die nog niet in ons logboek stonden en waar een eigen gereedschap welkom is. Aanmelden moet een mens doen: twee formulieren hebben een controle tegen robots, één plek vraagt een account en Manifold vraagt het GitHub-account van Thijs.** Bij de eerste twee staat de knop naar het gereedschap zonder nofollow, dus Google mag die link meetellen (GEZIEN in hun broncode). Verwacht bezoek: enkele per week per plek (GOK).

Let op: de browsertools staan volgens `CLAUDE.md` sinds 9 dec in de vriezer (niet promoten). Aanmelden is dus een keuze van Thijs. Mijn advies is ja: het zijn al werkende gratis pagina's, er wordt niets bijgebouwd, en de lijsten nemen vooral zulke tools op.

## 1. Skip the CAD, https://skipthecad.com/submit/
Regel: "Built a generator, or found one we missed? Send it in." Gratis, elke tool wordt met de hand bekeken, geen CAD nodig, Blender telt niet mee. Vinkje "I made this generator" aanzetten. E-mail mag leeg blijven. Over AI-tekst staat niets op de pagina's die ik las.

| Naam | Link | Categorie | Prijs |
|---|---|---|---|
| Maze Puzzle Gift Box (Dortus) | https://dortus.com/tools/maze-puzzle-box/?utm_source=skipthecad | Gifts | Free |
| STL Ball Joint Maker (Dortus) | https://dortus.com/tools/joint/?utm_source=skipthecad | Mechanical Parts | Free |
| Hinge Box Generator (Dortus) | https://dortus.com/tools/hinge-box/?utm_source=skipthecad | Boxes | Free |

Tekst bij "What does it make?":
- **Maze:** Type a name, choose how hard the maze is and download an STL of a gift box that opens by solving the maze. Sized for cash or a gift card. Runs in the browser, no account. Free for personal use and gifts; ask us before selling prints. Do a small test print first, every printer is different.
- **Joint:** Upload an STL and choose where it should bend. You get two STL files with a ball and a socket at the clearance you set. The file stays in your browser. It makes one joint at a time and needs a closed mesh.
- **Hinge box:** Set the inside size, wall and clearance and download the box and the lid as two STL files. Runs in the browser, no account.

## 2. Help3D Tools, https://tools.help3d.it/en/ (knop "Suggest your tool")
Regel: "Send us the link. We will review it before adding it to the catalog." Alleen een link, naam hoeft niet. 984 tools, bijgewerkt 23 dec. Er staat al minstens één betaalde Blender-add-on in, dus Click Joints past. Zij schrijven zelf de tekst.
- https://dortus.com/click-joints/?utm_source=help3d
- https://dortus.com/tools/split/?utm_source=help3d
- https://dortus.com/tools/repair/?utm_source=help3d

## 3. Manifold, lijst "Users" in hun README
Regel: "Please feel free to send a PR to update this list with your own project". Onze tools rekenen met Manifold (GEZIEN in `tools/*/app.js`). Een andere gratis STL-reparatietool kwam er op 14 dec in. Links op GitHub tellen waarschijnlijk niet voor Google (GOK), wel voor makers die er kijken. Schone link zonder utm, net als alle andere in die lijst.
- Openen: https://github.com/elalish/manifold/edit/master/README.md
- In de laatste rij van de tabel, de lege cel na Printaro Tools: `[Dortus STL tools](https://dortus.com/tools/)`
- Titel: `Add Dortus STL tools to the Users list`
- Tekst: `I make these free browser tools (split, repair, ball joints, hinge boxes). They use manifold-3d for the cuts and for the watertight check.`

## 4. 3D Printing Tools, https://3dprintingtools.org/
187 tools, 132 inzenders. Vraagt een account, en de regels staan achter de inlog, dus niet gelezen. Pas doen als 1 en 2 bezoek geven.

## Afgevallen
- **awesome-maker (GitHub):** eigen reclame alleen als je al bekend bent.
- **awesome-3d-printing en awesome-fabrication:** pas na 4 maanden, met pers of 100 sterren, en in eigen woorden geschreven.
- **awesome-blender:** Click Joints staat er al in; de gidsen insturen valt bij hen onder reclame.
- **FMHY:** neemt gratis tools aan, maar het is ook een wegwijzer naar piraterij. Daar wil je je merk niet naast.
- **Drie andere lijsten op GitHub:** al jaren stil, of geen inzending van buiten opgenomen.
- **Khronos glTF:** staat al gepland op 4 jan.

## Getest
De zes gratis tools live in Chromium: voorbeeld laden, maken, downloaden. Alle zes gaven een bestand, geen fouten.

## Meten
Bezoek per `utm_source` (`skipthecad`, `help3d`) en `github-readme` met medium `guides`. Kijken op 7 en 28 jan, samen met de gidsen. Geen enkele opname op 28 jan: geen nieuwe lijsten meer zoeken.

Gekeurd door een aparte keurder op 24 dec, één moet-punt verwerkt.
