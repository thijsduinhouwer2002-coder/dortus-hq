# M61 · Kerstkorting weg op zo 27 dec 2026, 07:00 NL · gemaakt wo 23 dec, 09:15 tot 09:52 NL · niets geplaatst, site niet gewijzigd
**Uitslag:** één script zet de hele site terug, in elke taal, ook op pagina's die er nog bij komen. Buiten de site zijn het 9 plekken met de hand. De korting stopt vanzelf om 06:59 (Gumroad XMAS30 GEZIEN; Superhive volgens ons logboek), dus **om 07:00 beginnen, niet eerder**.

## A. De site (ongeveer 5 minuten, in Bash)
Niet `git revert` gebruiken: de regels zijn daarna nog gewijzigd, dat botst.
```bash
R=C:/Users/thijs/Projects/dortus-site; W=C:/Users/thijs/AppData/Local/Temp/kerst-weg; P=C:/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112/m61-kerst-weg-2312.py
git -C $R fetch origin && git -C $R worktree add --detach $W origin/main
python $P $W                 # proefdraai, schrijft niets; lees vooral "ZONDER KENMERK" en FOUT
python $P $W --schrijf       # weigert voor 06:59
git -C $W diff --stat        # alleen kerstpagina's, plus sale-2212.js en ko/click-joints/sale-ko.js weg
python $P $W --controle && git -C $W add -A && git -C $W commit -m "Kerstkorting weg, prijzen terug naar 19 en 49 dollar" && git -C $W push origin HEAD:main
```
De laatste regel pusht alleen bij SCHOON. Staat er FOUT, dan die regel met de hand aanpassen en de laatste regel opnieuw draaien. Pushte iemand anders net: `git -C $W fetch origin && git -C $W rebase origin/main`, dan weer `--schrijf` en de laatste regel. **Na 10 minuten** (bewaartijd van de site):
```bash
python $P $W --live && git -C $R worktree remove $W
```
Tot half januari: `--controle` draaien voor elke push, want oude patches kunnen de kerstregel terugbrengen.

## B. Met de hand, op volgorde (Chrome)
**1. Gumroad Pro**, https://duinhouwer8.gumroad.com/l/click-joints-pro (bewerken)
- "Automatically apply discount code" **uit**. Een verlopen code gaf eerder "Sorry, the discount code ... inactive" (21 dec). De code zelf laten staan.
- Deze alinea helemaal weg, er komt niets voor terug: `30% off Personal and Studio through December 26. Already applied at checkout.`
- Controle: `curl -sL https://duinhouwer8.gumroad.com/l/click-joints-pro | grep -cE "XMAS30|30% off|13\.30|34\.30"` geeft 0.

**2. Superhive**, https://superhivemarket.com/products/click-joints-pro : Personal $19 en Studio $49 zien in een venster zonder inlog. Nog korting? Campagne 2151 op inactief. Zoek op de pagina ook naar "30%" (curl geeft 403, dus niet gekeken).

**3. YouTube-bericht**, https://www.youtube.com/post/UgkxTI9U4UsTQAIBtapmhvUvmYeDBulCt7lL : Edit. Wordt, met dezelfde link eronder:
> It's a 3D render. The joints come from our Blender add-on, Click Joints Pro.

**4. Short 22 dec**, https://studio.youtube.com/video/k4GDnbR9Yxs/edit , **de lastigste: "30% off on Superhive" staat ook in het beeld, vanaf 12,1 s tot het eind.** Dat verdwijnt niet met de tekst. Regel 1 van de beschrijving wordt (tweede zin is nieuw, nog keuren):
> Add a ball joint like this one with Click Joints Pro. The Christmas sale shown at the end of this video ended on December 26, 2026.

Noemt de regel verderop nog Superhive, dan wordt die (tekst uit keuring-m30m25):
> Click Joints Pro on Gumroad: https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=yt-neck-gumroad&utm_medium=short&utm_campaign=vroid-neck

Beter, als Studio > Editor het bij deze Short toelaat (GOK): alles vanaf 12,1 s wegknippen; dan vervalt de tweede zin. Een nieuwe versie plaatsen kan ook (`vroid-neck-pro.mp4` zonder korting ligt klaar), maar kost de weergaven.

**5. Shorts Knie (23 dec), Schaal (24 dec) en Arm (26 dec)**, https://studio.youtube.com > Content > Shorts. In alle drie dezelfde zin, de link erachter blijft (gekeurd):
- Oud: `Click Joints Pro is 30% off on Gumroad through December 26: first link on our channel page. More about it:`
- Nieuw: `Click Joints Pro: first link on our channel page. More about it:`

**6. Lange video's**
- https://studio.youtube.com/video/Yte--ysR1ZI/edit : staat er "30% off" (op 23 dec nog niet, GEZIEN), dan `Click Joints Pro, 30% off on Gumroad through December 26:` vervangen door `Click Joints Pro on Gumroad:`
- De nieuwe lange VRoid-video (M60), als die live is: regel 2 weg, `30% off Personal and Studio through December 26. Already applied at checkout.`

**7. itch, alleen wat dan geplaatst is** (op 23 dec 09:20 stond er geen kerstzin op itch, GEZIEN)
- https://thijs-dortus.itch.io/click-joints : `Christmas sale: Click Joints Pro is 30% off on Gumroad through December 26.` weg (voorstel M62).
- Devlog van 24 dec, https://thijs-dortus.itch.io/click-joints/devlog : titel wordt `Your character as a poseable figure`. De laatste alinea wordt `Your character, from STL parts ready to print.` met de link eronder; de zin die met `Christmas sale:` begint gaat weg.
- **Kan nu al:** devlog 0.1.9 belooft nog 25% met de verlopen code FREE2PRO. De tekst staat in M62, punt 3.

**8. Superhive-bericht van 25 dec**, alleen als het geplaatst is: verwijderen. De titel is "Two days left".

**9. Metricool:** de enige geplande post na 26 dec is de Japanse Short van 27 dec 12:00, zonder korting (GEZIEN 23 dec). Daarna gepland? Zoeken op "30%".

**Klaar als:** `--live` SCHOON zegt en Gumroad 0 geeft. Mails niet nasturen. Vraagt iemand na 27 dec naar de 30%, dan beslist de hoofdchat.

## C. Nu al doen, scheelt werk en boze kopers
- **Short Arm (26 dec 16:00):** in Metricool nu al de nieuwe zin van punt 5 zetten. De korting geldt dan nog maar 15 uur en de Short blijft jaren staan.
- **Devlog van 24 dec:** zonder korting in de titel plaatsen.

## D. Getest (GEZIEN, op een kopie van de site van 23 dec, commit 1535905)
- 34 pagina's schoon in negen talen, 2 scripts weg, 32 seconden. In het verschil staan alleen kerstregels, het script, de knop op /yt/ en de Koreaanse prijsvelden. Regeleindes blijven gelijk; nog een keer draaien verandert niets.
- Verzonnen nieuwe pagina's in het Turks, Japans, Russisch en Engels, met vaste $13.30, doorgestreepte prijs en kerstzin zonder kenmerk: opgeruimd. Een kerstzin midden in gewone tekst raakt hij niet aan; die meldt hij als FOUT, met bestand en regel.
- `--live` las 132 pagina's en vond de korting nu op dezelfde 34. Pushen en de worktree-opdrachten zijn niet uitgevoerd.
- **Blinde vlek:** tekst in plaatjes en films leest het script niet. Op de site heet alleen `click-joints/media/clips/vroid-neck-pro-xmas.mp4` naar kerst; geen pagina gebruikt die.
- Blijft bewust staan: "Regular price $19" en hetzelfde in andere talen, want dat klopt ook daarna.
- Keuze: op /click-bind/ mag `Both add-ons for $27.` weer `Both add-ons for $27 instead of $33.99 separately.` worden. Het script doet dat niet.
