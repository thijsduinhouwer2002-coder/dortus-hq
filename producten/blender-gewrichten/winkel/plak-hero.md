# Plakkaart Click Joints Pro: openingsblok "droom eerst" en loop-GIF bovenaan (werker hero, do 10 dec 2026)

STATUS: GEKEURD (aparte keurder, keuring en nakeuring do 10 dec: tekst akkoord, GIF versie 2 akkoord, deel C 8/8/8; `keuring-hero-2026-12-10.md`). Eerste beeld pas na blinde test GESLAAGD, zie sectie 1.

**Plaatsen doet de hoofdchat.** Deze kaart verandert zelf niets in een winkel.

**Waarom (geld):** masterplan Thijs, stap 1: bovenaan elke winkelpagina van Click Joints Pro staat in 3 seconden de droom (je eigen personage als poseerbare figuur op je bureau), met een korte loop. Thijs vond de huidige opening te technisch. Effect op verkoop: GOK. Meten: verkopen per winkel in de week voor en na plaatsen (`meters/stand.md`).

**Wat er gelezen is (GEZIEN, curl do 10 dec ±07:20 NL):** de opening van alle vier pagina's begint nu met "Turn any rigged character or VRoid avatar into a poseable, printable action figure." plus een alinea over hinges, end stops en bend range (BOOTH: dezelfde twee alinea's in het Japans).

## 1. De loop (zelfde bestand voor elke Engelse winkel)

| Bestand | Maat | Waar |
|---|---|---|
| `producten/blender-gewrichten/winkel/beelden/click-joints-pro-hero-en.gif` | 960x540, 12 bps, 9,4 s, loopt eindeloos, 3,5 MB | Gumroad, Superhive, itch |
| `producten/blender-gewrichten/winkel/beelden/click-joints-pro-hero-ja.gif` | idem, Japanse tekst (voetregel リグ付きモデル), ±3,4 MB | BOOTH |
| `producten/blender-gewrichten/winkel/beelden/click-joints-pro-hero-en.mp4` en `-ja.mp4` | 1280x720, 9,4 s, H.264, geen geluid, ±0,5 MB | waar een winkel wel mp4 maar geen GIF neemt, of voor dortus.com |
| `producten/blender-gewrichten/winkel/beelden/click-joints-pro-hero-en-poster.jpg` en `-ja-poster.jpg` | 1280x720, eerste beeld | als stilstaand reservebeeld |

Dezelfde bestanden staan ook in `dortus-uitgaven/winkelbeelden/`. Maken: `python maak_hero.py <bron.mp4> <uitmap> en|ja 960 12` (script naast de beelden).

**Wat je ziet (GEZIEN, zelf beeld voor beeld bekeken; versie 2 na keuring):** links de kop "Your character as a poseable figure" en vier stappen die om de beurt oplichten (1 Import your character, 2 Click Figure from rig, 3 Joints placed, bends checked, 4 Export STL); rechts de echte Blender-opname:
1. 0 tot 1,5 s: de figuur in gekleurde delen met de groene boog "Right hip 0–60°" (geen stap aan). Dit is ook het eerste beeld en de poster.
2. 1,5 tot 3,1 s: de grijze avatar met rig in Blender, ingezoomd zonder het paneel (stap 1).
3. 3,1 tot 4,6 s: alleen de bovenkant van het paneel, de muis klikt op Figure from rig, gele rand, beeld blijft even staan (stap 2). Geen mm-waarden in beeld.
4. 4,6 tot 6,5 s: de linkerknie buigt met de groene boog "Left knee 0–135°", daarna kort rood voorbij de stop met een label "past limit" (stap 3).
5. 6,5 tot 9,4 s: de losse delen in kleur (armen, romp, benen), de laatste 1,5 s stil (stap 4). Daarna begint de loop weer bij 1.

**Bron van het beeld (GEZIEN):** gesneden uit `marketing/wachtrij/yt-short-pro-avatar-geluid.mp4`, de gekeurde en live Short van regisseur-67: echte schermopname van Blender 5.3.0 met Click Joints Pro 1.2.15, avatar AvatarSample_D (gratis voorbeeldavatar uit een vroege VRoid Studio, CC0). Alleen uitsnede en schaal; de ondertitels van de Short vallen buiten het vak. Geen AI-beeld, geen print in beeld, geen bewering over printen.

**Eerste of tweede beeld:** bedoeld als **eerste beeld** op Gumroad, Superhive en itch. Daarom gaat het eerste beeld (`click-joints-pro-hero-en-poster.jpg`) door de blinde test: set `organisatie/blindtest/sets/click-joints-pro-hero-loop.json`, uitslag komt in `organisatie/blindtest/uitslag/click-joints-pro-hero-loop-<datum>.md`. **Pas eerste beeld bij GESLAAGD.** Niet geslaagd of nog geen uitslag: zet de GIF als **tweede** beeld en laat het huidige hoofdbeeld staan. Op BOOTH altijd **tweede** beeld: het hoofdbeeld daar is vierkant en een 16:9-beeld wordt bijgesneden.

## 2. Per winkel: wat waar komt

Alleen het openingsblok verandert. Alles vanaf "Free, Pro or Studio?" (BOOTH: vanaf "■ 無料版・Pro・Studio のちがい") blijft precies staan.

### Openingsblok Engels (Gumroad, Superhive, itch)
Vervang deze twee alinea's (letterlijk zoals nu live):
```
Turn any rigged character or VRoid avatar into a poseable, printable action figure.
One button reads your rig: hinges with an end stop at the elbows and knees, ball joints at the shoulders and neck, and the bend range of each joint in degrees before you print. A joint that does not fit is skipped, with the reason.
```
door (eerste regel als kop of vet, waar de editor dat kan):
```
Turn any VRoid avatar or 3D character into a poseable, 3D-printed action figure. In 3 clicks.

Your own character, standing on your desk, in any pose you like. Rig in. Joints out. Works with VRoid (.vrm), Blender rigs and models from tools like Meshy or Tripo.

No Blender experience needed: import your character, click Figure from rig, export STL.
```
Wat uit de opening verdwijnt, staat al lager op dezelfde pagina: hinges aan ellebogen en knieën en ball joints aan schouders, heupen en nek ("From rig to a figure that moves."), de reden bij een overgeslagen gewricht (stap 4 van "From VRM to STL"), de bend range in graden (regel Free). Er gaat dus geen informatie verloren.

### Gumroad (https://duinhouwer8.gumroad.com/l/click-joints-pro)
1. Edit product, Description: vervang de twee alinea's door het Engelse openingsblok.
2. Cover: upload `click-joints-pro-hero-en.gif`. Blinde test GESLAAGD: sleep hem naar de eerste plek. Anders tweede plek. (Of Gumroad een GIF-cover laat bewegen: GOK, controleer na plaatsen in een privévenster.)

### Superhive (https://superhivemarket.com/products/click-joints-pro)
1. Edit product, Description: vervang de twee alinea's door het Engelse openingsblok.
2. Gallery: upload `click-joints-pro-hero-en.gif`, eerste plek bij GESLAAGD, anders tweede. Weigert Superhive een GIF of beweegt hij niet (GOK): upload dan `click-joints-pro-hero-en-poster.jpg` op dezelfde plek.

### itch (https://thijs-dortus.itch.io/click-joints-pro)
1. Edit game, Description: zet helemaal bovenaan de GIF als afbeelding (knop "Insert image", `click-joints-pro-hero-en.gif`), daaronder het Engelse openingsblok in plaats van de twee alinea's. Het beeld in de beschrijving is geen hoofdbeeld (de omslag blijft), dus dit mag ook zonder uitslag van de blinde test.
2. Screenshots: upload de GIF ook als eerste screenshot (itch speelt GIF-screenshots af, GOK voor deze pagina).

### BOOTH (https://dortus.booth.pm/items/9296907)
1. 商品説明: vervang de eerste twee alinea's (nu: "リグ付きのキャラクターや VRoid アバターを、ポーズを付けられる3Dプリント用の可動フィギュアにします。" en "ボタンひとつでリグを読み取り、……プリントする前に、各関節がどこまで曲がるかを角度で確認できます。") door:
```
VRoidアバターや3Dキャラクターを、ポーズを付けられる3Dプリントの可動フィギュアに。3クリックで。

自分のキャラクターが、好きなポーズで机の上に。Rig in. Joints out.（リグを読み込めば、関節はおまかせ。）VRoid（.vrm）、Blenderでリグを入れたモデル、MeshyやTripoなどのツールで作ったモデルに対応しています。

Blenderの経験は不要です。キャラクターを読み込んで、Figure from rig をクリックして、STLで書き出すだけ。
```
Nederlandse vertaling voor de keurder:
```
Van een VRoid-avatar of 3D-personage een poseerbare, 3D-geprinte actiefiguur. In 3 klikken.

Je eigen personage, in elke pose die je wilt, op je bureau. Rig in. Joints out. (Lees de rig in, de gewrichten doen wij.) Werkt met VRoid (.vrm), modellen met een rig uit Blender en modellen uit tools als Meshy of Tripo.

Geen Blender-ervaring nodig. Personage importeren, op Figure from rig klikken, als STL exporteren. Meer is het niet.
```
De zin over ストッパー付きのヒンジ en ボールジョイント staat lager al in "■ VRoid・VRChatアバターを可動フィギュアに", en "入らない関節は理由と一緒にスキップ" bij de stappen; er gaat niets verloren.
2. 商品画像: upload `click-joints-pro-hero-ja.gif` als **tweede** beeld (hoofdbeeld blijft). Of BOOTH een GIF laat bewegen: GOK; beweegt hij niet, dan staat er het eerste beeld (kop en geposeerde avatar), dat ook goed leest.

## 3. Eerlijk (voor de keurder)
- "In 3 clicks" en "No Blender experience needed: import your character, click Figure from rig, export STL": door Thijs goedgekeurd (opdracht hoofdchat 10 dec). Let op: voor een .vrm staat lager op de pagina dat je eerst de naam naar .glb verandert en de figuur op ±30 cm schaalt ("a little Blender, not much"). Dat blijft staan, zodat niemand verrast wordt.
- "Works with VRoid (.vrm), Blender rigs and models from tools like Meshy or Tripo": VRoid en Blender-rigs GEZIEN (Short, docs). Modellen zonder rig gaan via de zes body-part-knoppen (staat in de Pro-regel); een Meshy- of Tripo-model met rig gaat via Figure from rig. Zie de regel hieronder voor wat getest is.
- Geen functies genoemd die er niet zijn (geen standaard met pin, wisselgezichten of elastiekkanalen). Geen "print tested", geen bewering dat wij printten. Geen mm, speling of wanddikte in het openingsblok. Geen AI in kop of titel; Meshy en Tripo alleen als soort model van de klant.
- "Meshy": Meshy-modellen draaien mee in onze e2e-proef (`e2e/proef_ai_model.py`). "Tripo": niet getest (GOK); Thijs vroeg de zin letterlijk, Tripo staat als soort model van de klant. Wil de hoofdchat alleen beloven wat getest is: haal "or Tripo" weg.
- Het beeld toont versie 1.2.15; de winkel verkoopt een nieuwere versie. In beeld staat geen versienummer.

## 4. Controle na plaatsen (curl, hoofdchat)
```
for u in https://duinhouwer8.gumroad.com/l/click-joints-pro https://superhivemarket.com/products/click-joints-pro https://thijs-dortus.itch.io/click-joints-pro; do
  p=$(curl -sL -A "Mozilla/5.0" "$u"); echo "$u nieuw=$(echo "$p" | grep -c 'In 3 clicks') oud=$(echo "$p" | grep -c 'Turn any rigged character') gif=$(echo "$p" | grep -ci '\.gif')"; done
curl -sL -A "Mozilla/5.0" https://dortus.booth.pm/items/9296907 | grep -c '3クリックで'      # 1 of meer
curl -sL -A "Mozilla/5.0" https://dortus.booth.pm/items/9296907 | grep -c 'リグ付きのキャラクターや'  # 0
```
Verwacht: nieuw 1 of meer, oud 0, gif 1 of meer (Gumroad kan de cover via een andere host laden; dan zelf kijken in een privévenster of hij beweegt). Daarna `commercie/geplaatst.md` één regel per winkel.
