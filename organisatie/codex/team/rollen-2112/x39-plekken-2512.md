# X39 · Acht nieuwe plekken voor gids, gewrichtencheck en gratis kit · 25 dec 2026

**Uitslag: de Steam-gids bij VRoid Studio is de beste vondst.** VRoid haalde zijn eigen printknop weg ("Removed the 'Export for 3D printing' feature due to the end of related services", officieel bericht bij v2.2.0, 3 jul 2025) en geen van de 8 gidsen daar gaat over printen. Eerst moet vaststaan dat ons Steam-account niet beperkt is (minder dan $5 uitgegeven: geen openbare gids en geen links).
Alles GEZIEN met curl op 25 dec, 15:14 tot 15:45, tenzij er GOK staat. Niets geplaatst. Alle teksten zijn concept: eerst keuren. Geen enkele plek vraagt een mail.

## Volgorde naar verwacht bezoek per kwartier
| # | Plek | Leeft en bereik | Eigen werk (letterlijk) | AI | Insturen, wat wordt openbaar | Bezoek aan ons (GOK) |
|---|---|---|---|---|---|---|
| 1 | [Steam-gidsen, VRoid Studio](https://steamcommunity.com/app/1486350/guides/) | 570 mensen tegelijk in het programma; 8 gidsen; de nieuwste (26 mei) kreeg 570 bezoekers, oudere 1.058 tot 8.215 | "create your own and share your tips with the community"; ["Don't advertise commercial content"](https://help.steampowered.com/en/faqs/view/6862-8119-C23E-EA7B) | niets gevonden | Steam-account dat [niet beperkt](https://help.steampowered.com/en/faqs/view/71D3-35C2-AD96-AA3A) is; profielnaam | 5 tot 15 per maand, blijft staan. 20 min |
| 2 | [VRChat-forum, Tools](https://ask.vrchat.com/t/6932) | 1.340 actieve leden in 30 dagen; vergelijkbare berichten van december 30 tot 63 keer bekeken, van september en april 102 tot 219 | "Created a useful tool for making worlds, avatars, or whatever? Post about it here!" en "A website you made" | geen regel gevonden, wel een AI-spamfilter dat op 14 dec een add-on-bericht tijdelijk verborg | nieuw account; gebruikersnaam | 3 tot 8, eenmalig. 10 min |
| 3 | [ニコニ立体](https://3d.nicovideo.jp/) (Japan) | nieuw werk van vandaag; 1.581 werken met tag VRoid; op de VRM-pagina 72 tot 1.671 keer bekeken; tag 3Dプリント maar 8 werken, 117 tot 4.964 keer bekeken. Let op: bekijken en downloaden vraagt een niconico-account, en links krijgen nofollow | eigen 3D-werk plus ZIP tot 100 MB mag; [verboden zonder toestemming](https://account.nicovideo.jp/rules/account): "商品の広告、宣伝を目的としたプロフィール内容の公開" | niets gevonden in beide regels | niconico-account; naam | 1 tot 5 in de eerste maand. 15 min |
| 4 | [Creality Cloud](https://www.crealitycloud.com/) | grote gratis modellensite, kerstmodellen en "2026 Awards" op de voorpagina; bezoekcijfer niet gevonden | uploadknop voor iedereen; [verboden](https://www.crealitycloud.com/policy/user-agreement): "unsolicited or unauthorized advertising" | niets in de voorwaarden; alleen een beloningsactie eist bij AI-modellen printfoto's (zoekresultaat): niet aan meedoen | account; makersnaam | 1 tot 5 per maand, wel downloads. 20 min |
| 5 | [itch.io, tags vrm en vroid](https://itch.io/tools/tag-vrm) | 60 en 22 gereedschappen; twee VRM-tools draaien er al in de browser | [regels](https://itch.io/docs/creators/quality-guidelines): "Prefer uploading your files directly to itch.io", geen losse link | "Accurately tag your use of generative AI"; onze pagina's staan al op AI Assisted | ons bestaande account; gewrichtencheck als ZIP (3 scripts, eerst een versie zonder onze meetscripts) | 3 tot 10 per maand, na 30 tot 45 min bouwen |
| 6 | [Qiita, tag VRM](https://qiita.com/tags/vrm) (Japan) | 326 artikelen, nieuwste 24 dec; 78 volgers; recente stukken 0 tot 2 likes | "自社や自作の技術的な解説等を主目的としている記事は、宣伝や販売には当たりません" | mag, "正確性を確かめよう" | account; heel artikel nodig, mag geen kopie van Zenn of de gids zijn | 2 tot 6 per maand. 45 min |
| 7 | [Steam-gidsen, VRChat](https://steamcommunity.com/app/438100/guides/) | 60.936 spelers tegelijk; goede gidsen 3.070 tot 14.706 bezoekers, maar een nieuwe van 18 nov kreeg er 4 | zie 1 | zie 1 | zie 1; eigen tekst over VRChat-avatars | 0 tot 5 per maand. Pas als 1 bezoek geeft |
| 8 | [MERLOT](https://www.merlot.org/merlot/) (hogescholen, VS) | 112.124 lesmaterialen, 1.443 recente bijdragen; 37 over 3D printing | "MERLOT welcomes all to submit learning materials"; reclame alleen op je eigen profiel | niets gevonden | gratis lidmaatschap; naam van de inzender | 0 tot 2 per maand. 15 min |

1 en 7 zijn twee hubs met een account. Qiita stond al als idee in onze map (11 dec), maar er is nog niets geplaatst. Bij 5 is het account niet nieuw, de vindplek wel.

## Tekst 1 · Steam-gids bij VRoid Studio
**Vooraf:** ingelogd kijken op help.steampowered.com, "Limited User Accounts", "view your current limited user spend". Onder $5: eerst een ja van Thijs op €5 tegoed. **Titel:** `3D print your VRoid character: from VRM to STL in Blender` · **Taal:** English. **Beeld:** omslag https://dortus.com/click-joints/media/results/vroid-front.jpg uit onze gids (Blender-beeld, geen printfoto). Elk kopje is een eigen sectie.
> **The 3D printing button is gone. You can still do it yourself**
> VRoid Studio removed "Export for 3D printing" in v2.2.0, because the service behind it ended. Your character can still become a figure: export a VRM, turn it into a solid STL in Blender (free), and print it yourself or send it to a print service. A plain converter is not enough. Skirts and sleeves are often sheets with no thickness, and hair is very thin.
> **1. Export and import**
> Export your character from VRoid Studio as VRM. In Blender 4.2 or newer, delete the start cube. Install the free VRM add-on and use File, Import, VRM. No add-on? Copy the file, rename the copy from .vrm to .glb and use File, Import, glTF 2.0.
> **2. Pose it**
> Pose the skeleton in Pose Mode. Arms close to the body are easier to print than a T-pose. Then set the face with the shape keys, choose Apply All in the small arrow menu next to the list, and apply the Armature modifier on every mesh.
> **3. Merge and scale**
> Select all meshes, press Tab, A, M and choose By Distance. Then set Unit Scale to 0.001 and Length to Millimeters in the Scene tab. Select the meshes and the skeleton, press S and type the height you want in mm divided by the height you have now. Example: 300 / 1.737 = 172.7. Press Ctrl A, Scale.
> **4. Give thin parts thickness**
> Add a Solidify modifier to hair, skirt and sleeves: about 1 mm for a 150 mm figure, about 1.5 mm for 300 mm. Leave Mode on Simple for hair. For a separate skirt try Complex, and go back to Simple if you see spikes.
> **5. Fuse, check, export**
> Select all meshes, Object, Convert, Mesh, then Ctrl J to join. Save. In the Data tab open Remesh, choose Voxel, set 0.5 mm first and only then click Voxel Remesh. The default of 0.1 mm can use up your memory. Look at the hair and fingers, because thin parts can disappear, and delete the loose crumbs. Then use File, Export, STL with Selection Only on, Scale 1 and Scene Unit off. Your slicer should show the height you chose.
> **Good to know**
> The face is mostly texture, so an STL has no eyes or colour: paint them, or use a decal. We checked these steps in Blender, not on a printer, so do a small test print first. Check the terms of any model you did not make yourself.
> The longer version with pictures is on our site: https://dortus.com/avatar/gids/vrm-to-stl/?utm_source=steam-vroid&utm_medium=guide&utm_campaign=vrm-to-stl
> I'm Thijs from Dortus. We make Blender tools for 3D printing, and that page also mentions a paid one. You don't need it for this guide. Stuck on a step? Ask below.

## Tekst 2 · VRChat-forum, categorie Tools
**Titel:** `Free browser page: where could a printed figure of your VRoid avatar bend?` · **Tags:** `avatar`, `vroid`, `blender`. Kort houden, één link, daarna antwoorden. **Beeld:** `organisatie/codex/team/rollen-2112/x19-madewithvrm-800.jpg`.
> I made a small web page for people who built their avatar in VRoid Studio and would like it as a poseable figure on their desk.
> You drop in the .vrm and it marks where joints would likely fit: neck, shoulders, elbows, hips and knees. Where one probably won't fit, it says why. Often it's the outfit. A long coat joins both legs into one piece, a short skirt works much better. The file stays in your browser.
> https://dortus.com/click-joints/joint-check/?utm_source=vrchat-forum&utm_medium=forum&utm_campaign=joint-check
> The limits: it only reads .vrm and .glb, so not a Unity project or an FBX. We compared it with ten VRoid characters and it was right for 79 of 90 joints, so it's an estimate. For other avatars it's a rough guess. The check is free. It predicts what our paid Blender add-on would do, so yes, I'm the maker of both.
> Did your avatar get a result that looks wrong? Tell me which outfit it wears and which joint is off.

## Tekst 3 · ニコニ立体
**Soort:** レンダー画像. **Beeld:** `organisatie/codex/team/rollen-2112/x39-kit-exploded.jpg`, dezelfde als `exploded.jpg` in de kit-ZIP (toont de rok; het paarse beeld op onze pagina toont nog een korte broek). **Download:** de kit-ZIP van dortus.com/avatar/free-kit/ (18 MB). **Voorwaarden (CC0):** naam noemen niet nodig, 商用利用, 改変 en 再配布 toestaan. **Tags:** `VRoid` `VRM` `3Dプリント` `フィギュア` `STL` `CC0` `配布あり`. Geen prijs of Pro in tekst of profiel.
**タイトル:** `【無料配布・CC0】VRoidサンプルアバターの可動フィギュア（3Dプリント用STL）`
> VRoidのサンプルアバター「AvatarSample_D」を、3Dプリント用の可動フィギュアに分割しました。高さ30 cm、10パーツ、関節は9か所です（首、肩、ひじ、股関節、ひざ）。
> ダウンロードファイルには、各パーツのSTLと、すき間を確かめるための小さなテスト関節が入っています。先にテスト関節を印刷して、お使いのプリンターに合うか確認してください。
> 画像はBlenderのレンダーで、印刷した写真ではありません。私たち自身では、まだ印刷していません。スカートは胴体と一体で、股関節のまわりのすそが一部欠けています。
> 元のモデル：VRoid Project「AvatarSample_D」（CC0、初期のVRoid Studioアルファ版）。このデータもCC0です。
> 関節の詳しい説明（制作：Dortus）：https://dortus.com/ja/avatar/free-kit/?utm_source=niconi3d&utm_medium=listing&utm_campaign=free-kit
> 印刷された方は、ぜひコメントで教えてください。

## Tekst 4 · Creality Cloud
**Bestanden:** de 10 STL's uit `parts/` en de map `fit_test/`. **Beeld:** `exploded.jpg`. **Licentie:** CC0; staat die er niet bij, dan stoppen en melden. **Vraagt het formulier naar AI of een printfoto:** eerlijk invullen, geen render als print opgeven. **Titel:** `Poseable VRoid Anime Figure, Free CC0 Kit, 30 cm, 9 Joints` · **Tags:** `anime`, `figurine`, `articulated`, `vroid`, `action figure`.
> A VRoid sample avatar as a poseable figure: 30 cm tall, 10 parts, 9 joints. Hinges at the elbows, knees and hips, ball joints at the neck and shoulders.
> Print the small fit test first. It has joints with clearances from 0.10 to 0.30 mm. The figure uses 0.20 mm, so you know before the big print whether that suits your printer.
> The skirt is part of the torso and small pieces of its hem are missing around the hips. The picture is a Blender render. We did not print this figure ourselves, so if you do, please post a photo.
> Source: AvatarSample_D by VRoid Project, CC0, from an early VRoid Studio alpha. This kit is CC0 too. Joint details from the maker, Dortus: https://dortus.com/avatar/free-kit/?utm_source=crealitycloud&utm_medium=listing&utm_campaign=free-kit

## Eigen knop, 1 minuut
Onze Pro-pagina op itch heeft wel de tag `vroid`, niet `vrm`; de gratis pagina heeft geen van beide. Ruil op beide `articulated` voor `vrm`.

## Afgevallen
- **AI-regel:** Hackaday.io verwijdert AI-tekst (zoekresultaat). OpenGameArt zet werk met AI-hulp, ook in de code, op slot en eist vermelding; jammer, want de bron van onze kit heeft daar 1.263 downloads.
- **Weigert curl, niet gekeken:** VRChat Wiki, pixiv-encyclopedie, ニコニコ大百科, VRoid Fandom, OER Commons, STLFinder, Yeggi. **Regels niet te lezen:** Instructables, Nexprint.
- **Past niet:** Wikimedia Commons (geen zelfpromotie), Show HN (vraagt persoonlijk werk en gesprek), BowlRoll (geen bewijs dat het nog leeft), YouMagine (nu RC-modellen). Bibliotheekgidsen en 3D-printnieuwsbrieven: geen inzendregel gevonden.

Gebruikt: 9 van 10 zoekvragen. Meten op 8 en 25 jan per `utm_source`: `steam-vroid`, `vrchat-forum`, `niconi3d`, `crealitycloud`.
