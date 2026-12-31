# Keuring blender-gewrichten gratis 0.1.16, 31-12-2026, automatische keurder
Wat ik keurde: commits ce92395..cb19d81 (11606812d, 7274ea21a): CHANGELOG, architectuur.md, `e2e/toets_hulp_gratis.py`, `uitgave/bouw_0116.py`, `uitgave/wissel_0116.py` en `keuring/gratis-0.1.16/keuring.md`. De twee zips kreeg ik niet te zien.
Akkoord: ja

Het is een uitgavepakket dat klaarstaat en niet live is. Ik zie alleen tekst, dus de inhoud van de zips en de Blender-proeven heb ik niet zelf kunnen nagaan.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De CHANGELOG-zinnen over Make watertight en zware modellen zijn gecorrigeerd en beloven niet meer dan de keuring mat (open beker, schuin deel onder uitgerekte ouder, "far less memory"). | feit | hoog | De zinnen staan in de diff naast de metingen in `keuring.md` (A5, A6, A8). |
| 2 | De sha's in `wissel_0116.py` (0624c689..., dad7fe09...) komen overeen met die in de keuring. Die noemt de zips zelf, dus ik zie dat de zips niet veranderd zijn na de keuring. | feit | midden | `sha256sum` op de twee zips. |
| 3 | De hulp "First steps" werkt volgens de keuring op 5.3.0, met drie STL's en 0 FOUT. De test klikt met echte events. | vermoeden | midden | Een groene run van `toets_hulp_gratis.py`. In de diff zit geen log. |
| 4 | De keuring meldt 9 weigeringen tegen 2 in 0.1.15 op 4.2.23, waarvan 4 op plekken die in 0.1.15 goed waren. Dat is bewust en bekend (K2 in de keuring), want 6 keer een valse Good fit verdween. | feit | midden | De overlapmeting per plek uit de keuring. |
| 5 | De CHANGELOG heeft 5 regels voor 0.1.16, binnen de grens van 5 regels en 1024 tekens. De datum staat nog op "not released yet", en `wissel_0116.py repo` stopt daarom netjes. | feit | hoog | Diff van CHANGELOG.md en het script. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen bestaande test aangepast. De nieuwe test is een extra bestand, en de keuring noemt de timinggrens van 5 s als de reden voor 3 FOUT in een drukke run. | feit | hoog | Tests niet aangepast om te slagen |
| 2 | Alle gewijzigde bestanden zijn kleiner dan ±400 regels (de test ruim 160 regels, `keuring.md` 97). | feit | hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` heeft een nieuwe regel over `bouw_0116.py`, `toets_hulp_gratis.py`, `wissel_0116.py` en de aparte map `concept-0116-gratis/`. | feit | hoog | architectuur.md bijgewerkt |
| 4 | In de diff staan geen persoonsgegevens, sleutels of wachtwoorden. Wel staat er een GitHub-accountnaam in een URL in `wissel_0116.py`, en dat is een openbare repo. | feit | hoog | Geen persoonsgegevens |
| 5 | De direct-zip (met Pro-knoppen) en de Extensions-zip blijven gescheiden, en het script zet de direct-zip alleen op dortus.com. De winkelzip zelf heb ik niet gezien. | vermoeden | midden | Geen Pro-promotie op extensions.blender.org (voorwaarden 6.1 en 6.3) |
| 6 | De keuring is geschreven door "een aparte keurder". Beide commits staan op naam van Claude. | vermoeden | laag | De keurder is niet de bouwer. Het zou bevestigen als de keuring in een aparte sessie of door een andere agent is gedaan. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Op 4.2.23 weigert de add-on soms een goede plek ("ball would be stuck"). Een koper kan dan denken dat het kapot is. | Zeg in de melding welk ander punt je kunt proberen, bijvoorbeeld 1 mm hoger of lager. | klein |
| 2 | De hulptest klikt op pixelposities (3,65 / 3,5 / 3,85 keer de UI-eenheid). Dat is gevoelig voor een andere schermschaal, dus de hulp zelf kan stroef voelen op andere schermen. | Controleer de hulp met 2 verschillende UI-schalen. | midden |
| 3 | `kijk` in `wissel_0116.py` slaagt al als "0.1.16" ergens op de Extensions-pagina staat. Dan kun je een oude pagina voor goed aanzien. | Controleer het versienummer op het juiste veld. | klein |

Voor dit werk geef ik geen cijfers voor "is het goed genoeg" (beeld, spel en site zie ik niet), dus er is geen blinde test of vergelijking met een concurrent gedaan. Dat blokkeert niets, want de uitgave is nog niet live. Bij live zetten blijft een keuring op beeld en spel door Daan of Iris nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. De keuring noemt 5,3 tot 5,7 s tegen de grens van 5 s als de tijdstest druk draait. Maak die test minder gevoelig, of meet pas na een proefrun, zodat een groen vinkje niet van de drukte afhangt.
2. Verscherp `kijk` (zie Deel C punt 3).
3. Hernoem `concept-0116-gratis/click_joints-0.1.16.zip`, want twee zips met dezelfde naam maar andere inhoud geven verwarring.
4. Haal "verkochte 1.2.30" en "Figure from rig" uit de Nederlandse commentaren van de gratis zip.
5. Laat de keuring door een andere sessie of agent doen, zodat duidelijk is dat de bouwer niet zichzelf keurt.
6. Voor live zetten: controleer eerst de sha van de zip op dortus.com en volg de volgorde uit `wissel_0116.py`, met het perskit pas na de winkels.

---
Automatische keurder, model `claude-sonnet-5-5`, 34766 tokens in, 5380 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
