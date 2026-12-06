# Plakkaart Japanse 1.2.16-zin (Verspreider, zo 6 dec 2026, #968)

**Waarom (geld):** de Engelse avatarpagina noemt sinds zo 6 dec 1.2.16 ("each leg is always its own part"). Japanse kopers (BOOTH, /ja/avatar/) lezen nog alleen 1.2.15. Met deze zin zien zij ook dat de benen bij VRoid-avatars altijd los komen. Effect op verkoop: GOK.

**Pas plakken na Daan ja** (issue "Keur: JA 1.2.16-zin"). Plaatsen doet de hoofdchat.

## De zin (overal gelijk)
```
Version 1.2.16 からは、VRoidアバターの脚は必ず1本ずつ別のパーツになります（VRoidアバター4体を高さ300 mm・Blender 5.2でテストし、1体は関節が6つから8つに増えました）。
```
Terugvertaling: "Vanaf versie 1.2.16 is elk been van een VRoid-avatar altijd een eigen deel (getest op vier VRoid-avatars op 300 mm hoogte in Blender 5.2; bij één avatar gingen de gewrichten van 6 naar 8)."

Zelfde feiten als de Engelse zin op `dortus/avatar/index.html` regel 117: "Since version 1.2.16 each leg is always its own part: tested on four VRoid avatars at 300 mm in Blender 5.2, and one went from 6 to 8 joints." Bron: `plak-1.2.16.md`, tabel "Waar elke zin vandaan komt" (#953: D 9, E 8, F 8 was 6, Shino 7; alle benen een eigen deel, GEZIEN). Geen print, geen klik, geen AI, alleen wat getest is.

## 1. dortus repo, `ja/avatar/index.html` regel 112
Nu (GEZIEN, origin/main zo 6 dec 03:30 NL):
```
        <p class="honest">Version 1.2.15 で、VRoidのサンプルアバター1体を高さ300 mmにしてテストしました。9つの関節がすべて入り、両方の股関節は0〜60度曲がりました。</p>
```
Wordt:
```
        <p class="honest">Version 1.2.15 で、VRoidのサンプルアバター1体を高さ300 mmにしてテストしました。9つの関節がすべて入り、両方の股関節は0〜60度曲がりました。Version 1.2.16 からは、VRoidアバターの脚は必ず1本ずつ別のパーツになります（VRoidアバター4体を高さ300 mm・Blender 5.2でテストし、1体は関節が6つから8つに増えました）。</p>
```
Regel 102 (`Version 1.2.15 以降をお使いください`) blijft: 1.2.16 valt onder 以降.

## 2. dortus repo, `ja/avatar/gids/vroid-figure-3d-print/index.html` regel 130
Na de zin `Version 1.2.15 からは股関節にもヒンジが入り、0〜60度曲がります。` en vóór `スカートはメッシュを...` invoegen:
```
Version 1.2.16 からは、VRoidアバターの脚は必ず1本ずつ別のパーツになります（VRoidアバター4体を高さ300 mm・Blender 5.2でテストし、1体は関節が6つから8つに増えました）。
```

## 3. BOOTH Pro, https://dortus.booth.pm/items/9296907
Onder `テストした結果（正直に）`, direct na `...両方の股関節は0〜60度曲がりました。` en vóór `股関節は、脚を前に振るヒンジです...` invoegen (zelfde zin als boven). Verder niets veranderen; `Version 1.2.16。GPL-3.0-or-later。` staat er al (GEZIEN curl zo 6 dec 03:25 NL). Gepubliceerd laten.

## 4. Controle (curl, telt voorkomens)
```
curl -sL -A "Mozilla/5.0" https://dortus.booth.pm/items/9296907 | grep -o "脚は必ず1本ずつ" | wc -l   # minstens 1
grep -c "脚は必ず1本ずつ" ja/avatar/index.html ja/avatar/gids/vroid-figure-3d-print/index.html   # elk 1
```
Daarna een regel in `commercie/geplaatst.md`.
