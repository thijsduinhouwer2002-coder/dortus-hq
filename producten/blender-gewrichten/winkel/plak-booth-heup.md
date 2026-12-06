# Plakkaart BOOTH 股関節-zin (Verspreider, zo 6 dec 2026, #970)

**Waarom (geld):** op BOOTH 9296907 zegt ■ できること dat het 股関節 een ボールジョイント is, en onder テストした結果 staat dat het 股関節 een ヒンジ is. Een Japanse koper ziet twee dingen en twijfelt. Met deze zin kloppen beide stukken. Effect op verkoop: GOK.

**Pas plakken na Daan ja** (issue "Keur: BOOTH 股関節-zin"). Plaatsen doet de hoofdchat.

## Wat het heup-gewricht echt is (bron)
- Code `producten/blender-gewrichten/click_joints/betaald/rig.py`: Figure from rig probeert aan de heup eerst een kogel (STANDAARD, soort BALL). Lukt geen kogel en heeft de rig voeten (`uit_voeten`, regel 1336, VRoid), dan probeert hij `heup_scharnier` (regel 621): een scharnier dat de dij naar voren laat zwaaien, eindstop 60 graden (`HEUP_GRADEN`, regel 549). Lukt ook dat niet, dan een vlakke lijmnaad (`heup_lijm`).
- Engelse Pro-pagina (curl zo 6 dec 04:25 NL, GEZIEN): "each hip gets a hinge that swings the leg forward (0 to 60 degrees, for standing and stepping). A leg cannot move back or to the side." en tegelijk "shoulders, hips and neck become ball joints".
- Dus: heup = kogel als die past, anders (VRoid) een scharnier naar voren. De nieuwe zin zegt precies dat en belooft niet dat het scharnier altijd past ("試します" = probeert).

## 1. ■ できること (de opdracht)
Oud, letterlijk (curl BOOTH 9296907 zo 6 dec 04:25 NL, GEZIEN):
```
・Figure from rig：ボタンひとつでアーマチュアを読み取り、ひじとひざはストッパー付きヒンジ、肩・股関節・首はボールジョイントにします。
```
Nieuw:
```
・Figure from rig：ボタンひとつでアーマチュアを読み取り、ひじとひざはストッパー付きヒンジ、肩と首はボールジョイント、股関節はボールジョイント（入らないときは、脚を前に振るヒンジを試します）にします。
```
Terugvertaling: "Figure from rig: leest met één knop de armature en maakt van ellebogen en knieën scharnieren met eindstop, van schouders en nek kogelgewrichten, en van de heupen kogelgewrichten (past die niet, dan probeert hij een scharnier dat het been naar voren zwaait)."

## 2. Zelfde fout in de openingsalinea (zelfde oplossing, mag mee)
Oud, letterlijk (zelfde curl):
```
肩・股関節・首はボールジョイントになります。
```
Nieuw:
```
肩と首はボールジョイント、股関節はボールジョイント（入らないときは、脚を前に振るヒンジを試します）になります。
```

## Plakken
BOOTH > 商品管理 > 9296907 > 商品説明: alleen deze twee zinnen vervangen, verder niets. Gepubliceerd laten. Daarna `curl -sL https://booth.pm/ja/items/9296907` (de html zet de beschrijving er meer dan eens in, ook in meta en JSON):
- "肩・股関節・首はボールジョイント" 0 keer (nu 7, GEZIEN)
- "脚を前に振るヒンジを試します" minstens 2 keer
- "股関節は、脚を前に振るヒンジです" (testzin) evenveel als nu: 2 (GEZIEN)
