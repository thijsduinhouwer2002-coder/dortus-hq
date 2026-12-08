# Keuring blender-gewrichten Pro 1.2.18 klaarzetten, 08-12-2026, automatische keurder
Wat ik keurde: commits db95172..9a6ff2f (9a6ff2ff2), alleen tekst, scripts en een uitslagbestand. Er is geen add-on-code en geen beeld gezien.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Commit 960392af, versie 1.2.18 en de hashes ee1b0e7a (gewoon) en d964578c (Blendkit), 58 bestanden, staan gelijk in `blendkit-zip.sh`, `plak-1.2.18.md`, KAART en architectuur. | Feit (uit de tekst) | Hoog | `pro-zip-vast.sh bouw` en `blendkit-zip.sh` die GELIJK geven. |
| 2 | De uitslag voor AvatarSample_E (8 van 9, 9 delen, linkerheup 0 tot 47, rechterheup 0 tot 58, geen open delen of fouten, 640 s) klopt met de zinnen in de plakkaart. | Feit (bestand), maar dat het uit een echte run komt is vermoeden | Hoog | Het log van de run. |
| 3 | De winkelzin "the thin slit at the front of the skirt is gone" botst met KAART (#1163): "Nog zichtbaar: de dunne spleet midden voor in de rok". Beide gaan over dezelfde jurkproef van dezelfde auteur. | Vermoeden | Midden | `proeven/1163-jurk/avatarsample_f_30cm_exploded.jpg` met Read bekijken, of Daans keuring #1175. |
| 4 | VRChat-FBX "9 van 9" staat in de winkeltekst, maar de plakkaart zegt zelf dat het niet gekeurd is. In deze wijziging zit geen uitslag of beeld van die proef. | Vermoeden | Laag | Een proefmap `proeven/1152` of `1153` met uitslag, plus een keuring. |
| 5 | De plakkaart noemt een groene e2e in 4.2, 5.2 en 5.3, maar geeft geen run-id. KAART zegt dat e2e nu met PRO_VERSIE 1.2.18 bouwt, terwijl `blender-gewrichten-e2e.yml` niet in deze wijziging staat. | Vermoeden | Hoog | De run-id en `grep PRO_VERSIE` in de workflow. |
| 6 | "Left hip 0 to 47 instead of 0 to 54": die 54 komt uit een oudere run op E zonder haar. Is het dezelfde opzet, dan klopt de vergelijking. | Vermoeden | Midden | Beide runs naast elkaar op dezelfde invoer. |
| 7 | "Jurk heel, elk been een eigen deel (exploded zelf bekeken)": het beeld is niet meegestuurd. | Vermoeden | Laag | Het beeld met Read bekijken. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen testbestand aangepast in deze wijziging. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `plak-1.2.18.md` is 139 regels. KAART en architectuur bestaan uit zeer lange regels; het totale aantal regels is hier niet te zien. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 3 | In architectuur.md is alleen de versieregel bijgewerkt. Of Make figurine en VRChat-FBX al beschreven staan, is hier niet te zien. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 4 | Geen persoonsgegevens, sleutels of wachtwoorden gezien. De zip komt niet in de repo, alleen de hash. | Feit | Hoog | Geen persoonsgegevens |
| 5 | Cijfers en effecten zijn gelabeld (GEZIEN, GOK). De testzinnen zijn eerlijk begrensd ("test figure, not yet a real VRChat avatar", "above 500 mm not tested"). | Feit | Hoog | GEZIEN/DERDEN/GOK |
| 6 | De plakkaart zegt "geen print tested, geen AI", en er staat geen AI-beeld of -geluid in. | Feit | Hoog | Geen AI-beeld of -geluid op Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Make figurine staat bovenaan en is voor een avatarkoper de duidelijkste nieuwe reden om te updaten. | Niets, goed zo. | klein |
| 2 | Het Gumroad-blok heeft zeven opsommingen, waarvan er drie over 1.2.17 gaan. Na 30 seconden lezen verdrinkt het hoofdpunt. | Eerst drie koppen (Make figurine, VRChat, jurken), de rest onder "Also fixed". | klein |
| 3 | Het eerlijke "not yet on a real VRChat avatar" wekt vertrouwen, maar maakt de VRChat-regel zwak als verkoopargument. | Pas de zin vooraan zetten nadat een echte avatar is geprobeerd. | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Dit is tekst. Er is geen beeld meegestuurd en ik kon niet naast een concurrent leggen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Zelfde reden. De tekst is duidelijk en eerlijk, maar de winkelpagina zelf is niet te zien. |
| Zou Thijs er trots op zijn? | Geen cijfer | Daan keurt het beeld en de pagina. |

Zonder cijfers van minstens 8 is het akkoord nee.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Geef de run-id van een groene e2e in 4.2, 5.2 en 5.3 op deze commit. Laat zien dat `PRO_VERSIE` 1.2.18 in de workflow staat (deel A 5).
2. De VRChat-FBX-regels (9 van 9) hebben nog geen keuring en geen bewijs in deze wijziging. Laat ze uit de winkeltekst tot er een uitslag is en Daan of Iris het gekeurd heeft (deel A 4).
3. Los de tegenstrijdigheid over de spleet in de rok op. Of de KAART wordt bijgewerkt met bewijs dat hij weg is, of de zin "slit is gone" gaat uit de winkeltekst (deel A 3).
4. De klantkant (pagina en beeld) heeft nog geen cijfers. Daan moet die geven, vergeleken met de beste concurrent, voor de tekst geplaatst wordt.

**Kan**
- Werk de oude #1163-alinea in KAART bij zodat die niet meer tegenspreekt.
- Laat de Japanse BOOTH-zinnen door een Japanssprekende nalezen.
- Kort het Gumroad-blok in (deel C 2).
- Leg vast onder welke omstandigheden "0 tot 54" werd gemeten (deel A 6).
- Controleer de lengte van het bestand architectuur.md.

---
Automatische keurder, model `claude-sonnet-5-5`, 36018 tokens in, 9875 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
