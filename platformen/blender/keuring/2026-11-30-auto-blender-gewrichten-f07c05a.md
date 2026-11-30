# Keuring blender-gewrichten, keuringsbestand #614, 30-11-2026, automatische keurder
Wat ik keurde: commit f07c05a, bestand `producten/blender-gewrichten/keuring/2026-11-30-huid-cursor-614.md`
Akkoord: nee

## Deel A: doet het wat beloofd is?
De wijziging is alleen een keuringsbestand, geen code. Ik toets het aan wat de commit belooft en aan de logica van het oordeel.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commitmelding noemt twee keuringen: #614 en een nakeuring #617 (Hol 2.0 kamers, "nee 7"). In de diff staat alleen het bestand van #614. | Feit (diff) | Hoog | Een bestand voor #617 in deze commit, of een commitmelding die alleen #614 noemt. |
| 2 | Het moet-punt is wiskundig juist. Een as die alleen in het schermvlak gezocht wordt, wijkt 90 min t graden af van het lid als je onder hoek t kijkt. Bij 60 graden is dat 30 graden, bij 20 graden 70 graden. | Vermoeden (rekensom, code niet gezien) | Midden | Een toets met staaf r 6 mm onder 20, 45 en 60 graden. |
| 3 | De oplossing en de toets zijn concreet en uitvoerbaar. Het bestand zegt eerlijk dat er niet is gedraaid en dat de groene run van derden komt. | Feit | Hoog | n.v.t. |
| 4 | Of `cursor_lid.py` echt zo werkt, kan ik niet nagaan. De code zit niet in de wijziging. | Vermoeden | Laag | De bronbestanden in commit 63717a7. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn geen persoonsgegevens, sleutels of wachtwoorden in het bestand. | Feit | Hoog | Geen persoonsgegevens |
| 2 | Het bestand volgt het vaste formulier niet. Het mist de regel "Wat ik keurde:" en de koppen Deel A, B en C met tabellen. "Akkoord" staat niet op de derde regel. | Feit | Hoog | Formulier keuren |
| 3 | Het bestand is kort, ruim onder 400 regels. | Feit | Hoog | Bestandsgrootte |
| 4 | Het meldt dat de e2e-uitslag van derden komt (DERDEN) en dat de rekensom een gok is (GOK). Dat past bij de regel voor herkomst van cijfers. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Het bestand beweert dat `architectuur.md` bij Place hinge nog klopt met "verandert er niets" en moet worden aangepast. Of dat gebeurt, is hier niet te zien. | Vermoeden | Midden | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets wat een speler of koper kan zien of spelen. Het is alleen een intern keuringsbestand, dus geen beeldcijfers nodig (geen klantbeeld, geen blinde test).

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het moet-punt gaat over een gebruiker die schuin kijkt en een scheve snede krijgt, soms met groen. Dat is voor de koper pijnlijk, want de belofte is "zie of het klikt". | De fix uit het moet-punt, plus een melding als de kijkhoek te schuin is. | midden |

## Moet (blokkeert akkoord) / Kan (mag later)

**Moet**
1. De commitmelding noemt een nakeuring #617 met zeven moet-punten, maar die staat niet in deze wijziging. De bouwer kan die punten dan niet vinden. Voeg het bestand toe of pas de melding aan. Het kan zijn dat het elders staat, dus dit is zeker voor de diff en een vermoeden voor de rest van de repo.

**Kan**
1. Zet het bestand in het vaste formulier, met "Akkoord" op de derde regel en tabellen met feit of vermoeden en zekerheid. Nu moet de lezer dat zelf afleiden.
2. Het moet-punt over de as in het schermvlak rust op een rekensom en geen draaiende toets. Zet het in het bestand zelf als vermoeden met hoge zekerheid tot de toets er is.
3. Vraag de bouwer het moet-punt uit #614 op te lossen en daarna alleen dat punt opnieuw te laten keuren, met de schermtest `KIJK OK` mee.

---
Automatische keurder, model `claude-sonnet-5-5`, 19343 tokens in, 3265 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
