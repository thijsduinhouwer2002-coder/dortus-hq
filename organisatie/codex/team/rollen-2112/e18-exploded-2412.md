# E18: tweede gewricht naast de plek door Exploded view (24 dec, 02:25)

**Uitslag: het vermoeden klopt in de code, maar is nog niet in Blender gemeten.** Onze uitleg /free/ en de hulp in 0.1.15 leiden mensen er goed omheen (stap 6). Advies: 0.1.15 op 29 dec ongewijzigd uitbrengen, de zin op de site aanvullen, en de patch meenemen in 0.1.16. Eerst de proef draaien.

## 1. De code (GEZIEN)
- `gewricht.py` is byte voor byte gelijk in 0.1.14, in 0.1.15-b en op main. PR 1269 wijzigt het bestand wel, maar niet dit stuk. De fout zit dus in alle vier.
- Place joint rekent het model terug naar de echte plek (`uit_elkaar.echte_matrix`), maar leest cursor en kijkrichting zoals ze in beeld staan (`as_en_punt`).
- **Volgorde die misgaat:** knie 1, Place joint (Exploded view staat standaard aan, deel B schuift 1,5 keer de kogel langs de as) > B aanklikken, bij een knie is dat het hele bovenlijf > cursor op knie 2 zoals je hem ziet > Place joint.
- **Gaat goed:** Exploded view uit voordat je de cursor zet, of verder snijden aan deel A (dat schuift niet).
- **Tweede weg, nieuw:** staat Bend niet op 0, dan is B in beeld gedraaid en gaat het ook mis met Exploded view uit.
- Berekend voor de voorbeeldfiguur (GOK tot de proef): kogel 7,5 tot 9 mm, dus 11 tot 13,5 mm te hoog. Die plek ligt precies op de huid van het bovenbeen: waarschijnlijk komt er zonder waarschuwing een gewricht in het bovenbeen. Bij een elleboog ligt de plek boven de arm: waarschijnlijk een weigering.
- **Pro (alleen gemeld):** zelfde fout bij Place joint, de knoppen per lichaamsdeel en Place hinge (`scharnier.assen` leest de cursor ook rauw). Figure from rig niet: die geeft de echte plek van het bot door.

## 2. De proef (staat klaar, niet gedraaid; de droge proef is goed)
`python C:/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112/e18-exploded-proef.py`
Acht gevallen, in 4.2 en 5.3, met de zip zoals hij is en met de patch. Per geval: mm naast de plek, hoogte van de kogel, dicht, heel. Code 0 = de fout is er nu en is weg met de patch. Neemt het Blender-slot en stopt als er al een Blender draait. Duur niet gemeten; grens 15 minuten per start, vier starts.

## 3. Herstelling: `e18-exploded.patch` (niet toegepast; toets: dezelfde proef, NU fout, HERSTELD goed)
- Alleen `gewricht.py`. Klik je op de knop, dan rekent Place joint cursor en kijkrichting terug met dezelfde verschuiving als het deel. Dekt ook Bend. Past op 0.1.15-b, main en PR 1269 (GEZIEN, git apply --check).
- Scripts en Figure from rig roepen de knop aan zonder klik en houden hun gedrag. Dat is nodig: altijd terugrekenen zou Figure from rig en `e2e/toetsen_uit_elkaar.py` breken, want die geven de echte plek.
- Lost niet op: cursor zetten met Exploded view aan en het daarna pas uitzetten. Je ziet de cursor dan wel naast het been staan.
- **Nu meenemen of niet:** dan moet `bouw_zip.py` een derde bestand toelaten, klopt "The joints, the fit and the export are the same as in 0.1.14" niet meer, en moeten schermproef en keuring opnieuw. De echte klik is zonder scherm niet te toetsen. Winst op 29 dec is klein: hulp en paneel zeggen al "Turn off Exploded view". **Dus 0.1.16.** Anders alleen als de proef ook met Exploded view uit een fout toont.
- Voor de volgende Pro vanaf main: `kogel_huid.py` erft de herstelling, Place hinge en de knoppen per lichaamsdeel niet. Apart toetsen.

## 4. De uitleg
| Pagina (live gelezen 24 dec) | Oordeel |
|---|---|
| /click-joints/free/, /docs/, /vroid/ | goed: Exploded view uit voor het volgende gewricht. Bend ontbreekt |
| Japans: /ja/click-joints/docs/ | goed, noemt ook Bend |
| Japans: d57-japans.patch (/free/) | goed: stap 6. Bend ontbreekt |
| Japans: /ja/click-joints/vroid/ | **leidt nu langs de fout** ("herhaal per gewricht"); d57-gidsen.patch lost dat op, d57-japans.patch alleen niet |
| /ko/avatar/, /zh-hans/avatar/, /zh-hant/avatar/ | **leiden langs de fout**: "een voor een", zonder Exploded view |

Vervangzin onder "Stuck?" op /free/ (concept, eerst keuren):
> **Made a cut in the wrong place?** Press **Ctrl + Z** immediately. Turn off *Exploded view* and set *Bend* to 0, then set the 3D cursor again. Do not undo a refused cut.

Japans (concept, eerst keuren):
> **ちがう場所で切れてしまった：**すぐに **Ctrl + Z** で元に戻します。**Exploded view** をオフ、**Bend** を0にしてから、3Dカーソルを置き直します。メッセージが出て何も切られなかったときは、元に戻す必要はありません。

Koreaans en Chinees: zet achter "een voor een" de zin "Before the next joint, turn off Exploded view and click the part you want to cut", vertaald en gekeurd.
