STATUS: GEKEURD (keurder-agent a6ff020, `commercie/plaatsrij/keuring-2026-12-11-pro-demo-winkels.md`, akkoord ja zonder moet-punten; kan 1, 2, 4, 5 verwerkt, kan 3 niet: onderwerp blijft overal "Pro demo" zoals de hoofdchat vroeg). Klaar om te plaatsen door de hoofdchat.

# Pro demo op Superhive en BOOTH (hoofdchat 11 dec)

**Waarom (geld):** de twee winkels die de hoofdchat noemt (Superhive: 2 verkopen, GEZIEN in `organisatie/meten/verkopen-superhive.csv`; BOOTH: Pro 9296907 live). Wie twijfelt of Pro op zijn personage werkt, krijgt beelden op zijn eigen model. Zelfde aanbod als dortus.com/click-joints#pro-demo (gekeurd) en de itch-devlog 1850651.
**Meting:** mails met onderwerp "Pro demo" (hoofdchat telt, zoek ook op "デモ" voor wie een eigen Japans onderwerp typt; vraag in het antwoord waar ze het zagen, want het onderwerp is overal gelijk). Geen link nodig, dus geen utm; mocht er in Superhive toch een link bij: `utm_source=superhive-pro-demo`.

## 1. Superhive, Click Joints Pro, beschrijving
Huidige tekst gelezen met curl (11 dec, HTTP 200). Plek: direct na de regel "Want to see the result first? Free print kit of a VRoid sample figure (CC0, 10 parts, 9 joints): ..." (zelfde gedachte: eerst zien, dan kopen). Nieuwe alinea:
```
Not sure it works on your character? Email your rigged model (FBX, GLB, .blend or VRM) to thijs@dortus.com with the subject "Pro demo". We run Pro on it in Blender and send you pictures back: the joints Pro placed, and the ones you would place by hand. Not every model gets every joint automatically; we show you that too. We only use your model for your demo. Free.
```
Let op: Superhive verbergt mailadressen op de pagina ("[email protected]" in de html, ook bij Support). In de browser is het adres gewoon zichtbaar (Cloudflare-adresbeveiliging, GOK); bij plaatsen even nakijken.

## 2. BOOTH, Pro 9296907, beschrijving (nu 5988 van 6000 tekens, GEZIEN met curl op `9296907.json`)
**Eerst weg (2 regels uit ■ 更新履歴, samen 359 tekens):**
- de regel die begint met "Version 1.2.19：View direction で Place hinge を使うと、普通の人型フィギュアの膝で..."
- de regel die begint met "Version 1.2.18：新機能「Make figurine」..." (Make figurine staat al onder ■ 実際の3Dプリンター向けの設計 en ■ できること)
De regel Version 1.2.21 blijft.

**Dan erin**, als eigen blok direct vóór "■ 実際の3Dプリンター向けの設計" (na "テストした結果（正直に）"), met een lege regel erna:
```
■ 無料デモ：お手持ちのキャラクターで Pro を試します
Pro がお手持ちのキャラクターに使えるか気になる方は、リグ付きのモデル（FBX、GLB、.blend、VRM）を件名「Pro demo」で thijs@dortus.com にお送りください。こちらで Blender で Pro を使い、パーツに分けて関節を入れたフィギュアの画像（レンダー）をお送りします。すべての関節が自動で入るとは限りません。入らなかった関節も、そのままお見せします。モデルはこのデモにだけ使います。返信は英語になります。
```
Lengte: blok 253 tekens; beschrijving daarna 5884 tekens (python len, zelfde telling die 5988 gaf), dus 116 over. Na opslaan met curl op `9296907.json` nakijken: lengte 5884 en het blok staat erin.

Toon: beleefd です/ます, zelfde stijl als de rest van de pagina. "返信は英語になります" sluit aan bij "（英語で対応します）" verderop; geen belofte van Japans.
Terugvertaling: "Free demo: we try Pro on your character. If you wonder whether Pro works on your character, send your rigged model (FBX, GLB, .blend, VRM) with subject 'Pro demo' to thijs@dortus.com. We use Pro in Blender and send you pictures (renders) of the figure cut into parts with joints. Not every joint is always placed automatically. Joints that did not go in, we also show as they are. We only use the model for this demo. The reply will be in English."

## Bronnen
- Zinnen: gekeurd blok dortus.com/click-joints#pro-demo (`keuring-2026-12-11-pro-demo.md`), devlog `keuring-2026-12-11-itch-devlog-pro-demo.md`.
- Werkwijze en wissen van het model: `commercie/plaatsrij/2026-12-11-pro-demo.md`.
- Geen korting, geen v1.3, niet "geprint" of "klikt".
