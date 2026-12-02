# Keuring Blendkit plakkaart en vierkant hoofdbeeld, 02-12-2026, automatische keurder
Wat ik keurde: commit 8bd5f2599 (cf02e7b..8bd5f25): `winkel/plak-blendkit.md`, `winkel/blendkit/vierkant.py` en de twee jpg's (alleen als tekst gezien, beelden niet)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Blok 1 tot 9 noemen alleen gratis functies (Place joint, bereik in graden, passingring, Auto, speling, uit elkaar, Maak gesloten, STL/3MF). Dat past bij het changelog van 0.1.0 tot 0.1.2 en bij het ontwerp. Pro staat apart in blok 10 en 11. | Feit | Hoog | Niets nodig. |
| 2 | Blok 9 stuurt gratis gebruikers naar de "Fit test strip" op dortus.com. Volgens architectuur.md hangt de betaalde build de proefstrip in het paneel, en het ontwerp noemt het testkaartje betaald. Blendkit eist dat alles in de beschrijving waargemaakt wordt. | Vermoeden | Midden | Open `dortus.com/click-joints/#fit-test`: is de strip daar gratis te downloaden, dan klopt het. Anders weg uit blok 9. |
| 3 | De kaart zegt gratis zip 0.1.4, maar het changelog toont 0.1.2 als nieuwste plus een "Next"-blok. Zip, sha256 en 0.1.4 zijn in deze wijziging niet te controleren. | Vermoeden | Midden | Changelog of uitgavemap met 0.1.4, en de sha256 van `click_joints-0.1.4.zip`. |
| 4 | De blinde test voor het hoofdbeeld ontbreekt. De set `click-joints-blendkit-vierkant` staat niet in de gewijzigde bestanden en er is nergens een uitslag. De commitregel noemt "blinde test", maar in de wijziging zit hij niet. | Feit | Hoog | Het setbestand in de repo en een uitslag GESLAAGD. |
| 5 | De tekst belooft "a printable ball joint that fits". In de stukken is geen echte print als bewijs te zien (de handmatige proef uit het ontwerp). Het staat er niet als "print tested". | Vermoeden | Laag | Een logregel of foto van een echte print, of de zin zonder "that fits". |
| 6 | Labels als "Bend" en "Shift + right click" in de uitleg kan ik niet toetsen: het stuk van architectuur.md over het paneel is afgekapt. | Vermoeden | Laag | Een scherm uit Blender of `paneel.py`. |
| 7 | De Gumroad-link in blok 11 (voorgekozen optie Personal) verwijst naar een ander bestand voor de bevestiging. Of de optiecode klopt, is hier niet te zien. De kaart laat het zelf nakijken. | Vermoeden | Midden | De `curl`-controle uit punt 3 van de lijst op de kaart. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen tests gewijzigd of aangepast. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `vierkant.py` en `plak-blendkit.md` zijn elk 103 regels. | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | Er is geen add-oncode gewijzigd, dus `architectuur.md` hoefde niet bij. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | Er staan geen sleutels of wachtwoorden in. Wel een bedrijfscontactadres en een Gumroad-optiecode in `plak-blendkit.md`. Dat is publiek bedoeld, dus geen probleem. | Feit | Hoog | Geen persoonsgegevens |
| 5 | Bronnen hebben labels (DERDEN, GEZIEN). Alleen "tot een paar dagen" validatie en "88 bladwijzers" staan zonder eigen label. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | Het beeld is afgeleid van een echte Place joint-render (preview 1, #636). In de tekst staat geen AI en geen "print tested". Of preview 1 echt zo gemaakt is, blijkt alleen uit #636. | Vermoeden | Midden | Geen AI-beeld of -geluid |
| 7 | De blinde test is verplicht voor het hoofdbeeld, en er is geen uitslag. | Feit | Hoog | Blinde test voor eerste beeld |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Het hoofdbeeld toont "Good fit" en "Clearance 0.20 mm" maar niet het bereik in graden. Dat is volgens het ontwerp juist het eigen gezicht. | Een pil als "Bends ±25°" erbij, zoals op de latere previews. | Klein |
| 2 | Op 256x256 is "in one click" ongeveer 22 px hoog. De pillen en het merk zijn waarschijnlijk te klein om te lezen. Dat is een vermoeden uit de maten in het script. | Kijk de 256-versie na met Read en maak de kop of pillen groter. | Klein |
| 3 | "Ball joints in one click" is algemeen en past ook bij de concurrentie. | Een kop die de beloofde zekerheid noemt, zoals "See if it clicks before you print". | Klein |
| 4 | Blok 3 gebruikt dezelfde preview 1 als waar het hoofdbeeld van gemaakt is. Op de pagina zie je dus twee keer hetzelfde beeld. | Een ander beeld in blok 3 of het blok weglaten. | Klein |
| 5 | De pagina opent met een YouTube-blok en dan pas de beschrijving. Een bezoeker die geen video wil, leest eerst niets. | Kan zo blijven, maar de beschrijving kan boven de video. | Klein |

## Deel C: is het goed genoeg?
Ik zie de beelden niet en heb ze niet naast een concurrent gelegd, dus ik geef geen cijfers. Zonder blinde test GESLAAGD is het akkoord sowieso nee.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Niet te zien uit tekst. Naast 3D Print Prep Wizard, BedSplit Lite en Printwright leggen met Read. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Idem. |
| Zou Thijs er trots op zijn? | Geen cijfer | Idem. Daan keurt het uiterlijk. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Blinde test van het hoofdbeeld: zet de set `click-joints-blendkit-vierkant` in de repo, draai hem en wacht op GESLAAGD (Deel A 4 en Deel B 7). Zonder uitslag blijft het akkoord nee.

**Kan**
1. Controleer of de Fit test strip op dortus.com gratis is. Anders haal hem uit blok 9, want Blendkit eist dat alles waargemaakt wordt (A 2).
2. Controleer dat 0.1.4 bestaat en dat de sha256 klopt (A 3), en de Gumroad-optiecode (A 7).
3. Zet het bereik in graden op het hoofdbeeld, maak de 256-versie leesbaar en geef de kop meer eigen karakter (Deel C 1 tot 3).
4. Daan moet het uiterlijk nog goedkeuren en een agent moet de plak nakijken voor het live gaat. De kaart zegt dat zelf ook.
5. `vierkant.py` leest lettertypen uit vaste paden buiten de repo (`/mnt/skills`, `/usr/share/fonts`). Leg ze vast of voeg ze toe voor een herbouw.

---
Automatische keurder, model `claude-sonnet-5-5`, 24747 tokens in, 7186 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
