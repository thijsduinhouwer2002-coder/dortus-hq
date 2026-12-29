# Keuring blender-gewrichten Pro 1.2.33, 29-12-2026, automatische keurder
Wat ik keurde: commits bfd77af..428a712 (recht_bot.py, rig.py, twee toetsen, architectuur.md en de drie keuringsbestanden)
Akkoord: ja

Ik zie alleen tekst en kon niets draaien. Alle uitslagen hieronder komen uit de keuringsbestanden in de wijziging. Het zijn dus feiten van die keurder en geen eigen waarneming.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Doel: een VRoid-avatar met Bone Dir "Blender" (elk bot omhoog) geeft 9 gewrichten in plaats van 4. De slotkeuring noemt dat gehaald, ook via de VRM Add-on. | Feit uit het keuringslog, door mij niet gezien | midden | Zelf draaien van `toetsen_reis_vroid.py` met AvatarSample_D op de nieuwste zip. |
| 2 | De twee moet-punten uit de eerste keuring zijn opgelost volgens de nakeuring en slotkeuring: de knie die opzij buigt bij een grens aan één kant, en de schouders die wegvielen bij korte botten. | Feit uit het keuringslog | midden | CI-uitslag van `toetsen_rig_omhoog.py` op 1a463914b in 4.2.23, 5.2.3 en 5.3.0. |
| 3 | De laatste codewijziging (1a463914b, maat per ronde) is in de diff te zien: `d_gewoon` wordt per ronde teruggezet. Dat is precies de reparatie die de slotkeuring voor F1 voorstelde. De keurder heeft deze versie niet opnieuw gedraaid. | Vermoeden | midden | Rij 4 uit de slotkeuring opnieuw draaien op deze commit. |
| 4 | Geen verschil met 1.2.32 in 34 testfiguren waar het rechtzetten niet nodig was (goede rig, T-pose, armen omlaag). | Feit uit het keuringslog | midden | Dezelfde proeven op een echte Mixamo- of Rigify-rig, die niet gedraaid zijn. |
| 5 | De rig van de koper verandert niet: `recht_bot` werkt alleen op een kijk op de rig, en `benen_vast.klaar` krijgt `echte_arm`. | Feit (diff gelezen), plus de keuring met 5 decimalen | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn toetsen toegevoegd (`grens_een_kant`, rondes STANDAARD en LANG) en geen toets is versoepeld. N1 is in de toets zelf hersteld (alleen botten met een `_LowerArm`-kind). | Feit | hoog | Tests niet aanpassen om te slagen: in orde |
| 2 | `rig.py` is ruim 1600 regels en groeit nog. Dat was al zo en de wijziging maakt het iets erger. | Feit | hoog | Bestanden onder ±400 regels: kan, geen nieuwe schending |
| 3 | `architectuur.md` beschrijft `recht_bot.py`, de grensregel en de extra schouderplekken. De laatste maat-per-ronde-wijziging staat er niet apart in. | Feit | midden | architectuur.md bijgewerkt: grotendeels |
| 4 | In de diff staat geen persoonsgegeven, sleutel of wachtwoord. De keuringsbestanden noemen alleen paden onder /tmp. | Feit | hoog | Geen persoonsgegevens |
| 5 | De cijfers in architectuur.md en de keuringen zijn gemerkt als GEZIEN of komen uit logs. De claim over een AvatarSample_D-bereik is "uit logs van de bouwer". | Feit | midden | GEZIEN/DERDEN/GOK: in orde |
| 6 | In 4.2 slaagt `grens_een_kant` ook als er geen knie geplaatst is, en de toets kijkt niet naar het bereik. De oorspronkelijke fout gaf 52 in plaats van 120 graden. | Feit | hoog | De toets moet de wijziging dekken: kan |
| 7 | De CI-stap `toetsen_mens` met `CJ_RIG_FBX=1` raakt `recht_bot.py` volgens de eerste keuring niet. Ik zie niet of dat later is aangepast. | Vermoeden | laag | De toets moet de wijziging dekken: kan |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze tekst. Wat de koper merkt is: een avatar die eerst 4 gewrichten gaf, geeft er nu 9. De slotkeuring noemt de rokzoom van AvatarSample_D met happen boven de dijen. Dat is niet vergeleken met een eerdere uitkomst. | Een beeld van het resultaat na deze wijziging naast het oude resultaat laten bekijken door Daan of Iris. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Deze wijziging bevat geen hoofdbeeld, omslag, winkeltekst of site, dus geen blinde test en geen cijfers. De keuring zegt zelf dat winkelbeeld en vergelijking met concurrenten buiten deze opdracht vielen. Bij het uitbrengen moet dat apart gekeurd worden.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Draai voor het uitbrengen de CI en rij 4 van de slotkeuring opnieuw op 1a463914b. De laatste codewijziging staat nog niet in een keuring en het verdient een nieuwe keuring op die versie.
- Laat `grens_een_kant` ook het bereik controleren (120 graden). Laat hem in 4.2 falen als er geen knie staat.
- Geef de CI-stap met de FBX-rig een teenbot, of laat hem letten op de regel "straightened", zodat `recht_bot` echt gedekt is.
- Laat `draaien()` dezelfde kindkeuze gebruiken als `naar_kind` (K3 uit de eerste keuring). Nu worden bij veel mouw- of rokbotjes ook goede botten rechtgezet. De gewrichten bleven wel gelijk.
- Splits `rig.py` en voeg het maat-per-ronde-punt toe aan architectuur.md.
- Lees het versienummer 1.2.33 (manifest, zip) na vóór het uitbrengen. Dat bestand zit niet in deze wijziging. Dit is een vermoeden.

---
Automatische keurder, model `claude-sonnet-5-5`, 42048 tokens in, 5494 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
