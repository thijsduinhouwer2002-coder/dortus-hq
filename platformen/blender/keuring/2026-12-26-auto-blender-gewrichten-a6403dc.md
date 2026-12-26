# Keuring blender-gewrichten, 26-12-2026, automatische keurder
Wat ik keurde: commits 782815c..a6403dc (Pro 1.2.31 `benen_vast.py`, concept gratis 0.1.16 `eerste-knie.patch`, LEESMIJ's en toetsen), alleen als tekst gelezen
Akkoord: ja

Dit ja gaat over de tekst en de code in deze wijziging. Het is geen akkoord om Pro 1.2.31 of gratis 0.1.16 uit te brengen. Daarvoor ontbreken nog een ja van Daan (in `ontwerp.md` staat er geen voor 1.2.31), een e2e-run met sha256 van de zip en, voor 0.1.16, een ja van Thijs.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Pro: de code weigert een snede als het deel onder de snede beide onderbenen of voeten bevat maar niet beide dijen. De melding is kort en de stappen staan in een venster. Dat past bij de belofte in de LEESMIJ. | Feit voor de code, vermoeden voor de uitkomst | Midden | Een groene run van `toetsen_benen_vast.py` in 4.2 en 5.x op de Pro-zip. |
| 2 | De cijfers in de LEESMIJ (838 proeven, 118 keer fout naar 0; 11 fout naar 0) kan ik niet nalezen. Ze komen van de bouwer en de keurders. | Vermoeden | Midden | De logs van die runs. |
| 3 | Gratis patch: de cursor gaat naar een knie, een mislukte snede krijgt twee herkansingen (0,4 mm hoger en lager), en het 3D-beeld blijft bewaard tijdens "Working". De logica in de diff klopt met de tekst. | Feit voor de code, vermoeden voor het resultaat | Midden | `toets_echte_muis.py` geeft `[muis] GOED` in 4.2.23 en 5.3.0 op een echte machine. |
| 4 | De 4 gratis toetsen die nog de oude meldingen van 0.1.15 verwachten zijn rood. De LEESMIJ meldt dat zelf. | Feit (uit de LEESMIJ) | Hoog | De toetsen bijwerken bij de uitgave van 0.1.16 en opnieuw draaien. |
| 5 | Gratis: bij wijde broeken blijft "Good fit" door beide pijpen staan (PR 1276). De patch geeft alleen een melding bij een Make watertight-kopie met skelet. | Feit (uit de LEESMIJ) | Hoog | Dit is bekend en bewust gelaten. |
| 6 | De LEESMIJ zegt dat main sinds 16 dec een schil in `gesloten.py` heeft en dat e2e op main rood is (run 51541360130). Commit 090edb453 heet "Main weer gelijk op gesloten.py en glad.py". Welke van de twee nu klopt, zie ik niet. | Vermoeden | Laag | Een nieuwe e2e-run op main na 090edb453. |
| 7 | De LEESMIJ van 25 dec spreekt over "het pakket van 29 december (0.1.15)". Dat is een datum in de toekomst. | Feit | Hoog | De juiste datum in de LEESMIJ zetten. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | In de diff is geen bestaande toets aangepast. Er zijn alleen nieuwe toetsen bijgekomen. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` beschrijft `benen_vast.py` goed. Het mist `schenen_vast`, de korte melding KORT bij herhaling en de vlag `HIP_KNOP`. | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | `benen_vast.py` is 232 regels, dus goed. `rig.py` en `figuur.py` zijn volgens de regelnummers ver boven de 400 en kregen er weer code bij. | Vermoeden (bestanden niet getoond) | Midden | Bestanden onder ±400 regels |
| 4 | De nieuwe toets `toetsen_benen_vast.py` wordt in de diff niet aan `test_betaald.py` of de workflow gehangen. De buurregels in `architectuur.md` zeggen wel "vanuit test_betaald". | Vermoeden | Midden | Toetsen draaien in e2e |
| 5 | Ik zie geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 6 | `waarom-gratis-niet-koopt.md` noemt een kolom "gemeten" en "gok" en verwijst naar "E19" en "meters/stand.md". Dat zijn niet overal de labels GEZIEN, DERDEN en GOK. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 7 | De twee beelden zijn niet meegestuurd en volgens de LEESMIJ schermafbeeldingen. Of ze AI-gemaakt zijn kan ik niet zien. | Vermoeden | Laag | Geen AI-beeld op Steam (hier niet van toepassing, het is Blender) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Pro: de stappen staan in een `popup_menu`. Zo'n venster sluit meestal zodra de muis eruit gaat, dus de koper moet drie stappen onthouden (vermoeden). | Een venster dat blijft staan tot je klikt, of een link naar een korte pagina. | Klein |
| 2 | De oplossing is veel handwerk: in Pose Mode elk dijbeen draaien met R, 10, Enter, en de voeten terug. Een wijde broek had 15 graden nodig en bij een lange jas helpt het mogelijk niet. | Een knop "Open legs for me" die dit met een rig doet. | Groot |
| 3 | Na Figure from rig zijn de armen al gesneden. De uitleg zegt niet dat je eerst moet terugdraaien (Undo). | "Undo first" als stap 0. | Klein |
| 4 | Gratis: `BENEN_VAST` is een melding van ruim 700 tekens in één regel. Pro heeft zelf vastgesteld dat de statusbalk lange regels in het midden afknipt. | Kort maken en de stappen in een venster zetten, zoals in Pro. | Klein |
| 5 | Gratis: de cursor staat na Load sample character al op een knie. Dat is goed voor de eerste klik. Het verplaatst wel stilletjes de cursor van de gebruiker. | De korte infozin "Cursor moved to a knee" blijft zichtbaar in de melding. | Klein |
| 6 | Een nieuwe gebruiker ziet dit steeds op dezelfde knie van hetzelfde voorbeeldfiguur. Dat kan na 30 seconden saai worden. | Na het eerste gewricht de tip zetten op een elleboog of een andere pose. | Klein |

## Deel C: is het goed genoeg?
Ik kan dit niet beoordelen. Ik zie alleen tekst, de twee beelden zijn niet meegestuurd en er is geen blinde test of vergelijking met een concurrent. Daan of Iris moet deze tabel invullen voor uitgave.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te geven | Geen beeld, geen vergelijking met Cleave of Cut Flex. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te geven | Het is een foutmelding en een eerste-klik-verbetering, geen winkelbeeld. |
| Zou Thijs er trots op zijn? | Niet te geven | Het scherm met de melding en het venster is niet gezien. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Voor uitgave: e2e-run met sha256 van de Pro 1.2.31-zip, een ja van Daan in `ontwerp.md`, en bij 0.1.16 een ja van Thijs en de 4 oude toetsen bijgewerkt.
2. Zet `toetsen_benen_vast.py` in `test_betaald.py` en de workflow als dat nog niet zo is (vermoeden).
3. Controleer of main na 090edb453 weer groen is en maak de LEESMIJ daarmee kloppend.
4. Zet "Undo first" in de uitleg bij Figure from rig.
5. Korter en in een venster: de gratis melding `BENEN_VAST`.
6. Vul `architectuur.md` aan met `schenen_vast`, KORT en `HIP_KNOP`.
7. Gebruik de labels GEZIEN, DERDEN en GOK in `waarom-gratis-niet-koopt.md` en verwijs naar de bron.
8. Controleer de datum "29 december" in de LEESMIJ van het gratis concept.

---
Automatische keurder, model `claude-sonnet-5-5`, 58081 tokens in, 13167 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
