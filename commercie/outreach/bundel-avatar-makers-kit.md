# Bundel spoor B (#933): makers van eigen avatars, gratis printkit of opbrengst delen

Verspreider, za 5 dec 2026 ±15:25 tot 16:00 NL. Niets verstuurd. Keuring: Daan (issue "Keur: bundel spoor B, avatar-makers kit"). Versturen: de hoofdchat, vanaf thijs@dortus.com, binnen de grens van 20 per dag (CLAUDE.md harde regel 4).

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

**Eerlijk over de omvang: 6 van de gevraagde 8** (5 gekeurd in #937, S6 in deel C nog te keuren). Gezocht met curl in de Gumroad-zoek-API (19 zoektermen, gesorteerd op meeste reviews; ±175 avatarverkopers met 40 of meer reviews), hun profielen, carrd-pagina's en eigen sites. Wie al eerder gemaild of in een eerdere bundel afgevallen is, telt niet mee (grep in `commercie/`, `organisatie/archief/`, `berichten/`). De grote soortmakers (Novabeast, Nardoragon, Winterpaw, Hyenid, Taidum en meer) hebben alleen Discord of Twitter, of een adres dat alleen voor support is. VTubers: geen gevonden met een eigen model én een openbaar adres dat met curl te zien is (YouTube-kanaalpagina's niet doorzocht deze run). Liever 5 echte dan 8 dunne.

**Adressen staan hier niet** (openbare repo). Per maker staat de pagina en de zin vlak voor het adres.

## Twee delen, één nieuwe vraag aan Daan
- **Deel A (2 mails):** algemeen of zakelijk adres. Gewone keuring.
- **Deel B (3 mails):** het adres staat onder een zin over **commercieel gebruik of licenties**. In #883 viel zo'n adres af omdat een *verkoopmail* daarheen misbruik voelt (Irix, Shiapra; Kapka en Rezillo Ryker in de lijst "alleen support of licentievragen"). Bij spoor B is de mail geen verkoop van de add-on maar precies een licentievraag: mogen wij met hun toestemming een printkit van hun avatar maken die zij verkopen. Rexouium verkoopt zelfs al een aparte "commercial license" met als voorbeeld "3D prints" (GEZIEN). Daan beslist: past deze vraag nu wel bij dat adres? Bij nee: deel B niet versturen, geen tweede poging.

## Opbouw (anders dan de gewone avatarmails)
Het aanbod komt uit #933 en de aanvulling van de hoofdchat (5 dec 14:58): wij maken de kit gratis met Click Joints Pro (of zij krijgen een gratis Pro-licentie), zij beslissen of ze hem verkopen, en zo ja: alles zelf houden, of opbrengst delen via Gumroad Collaborators ("we split every sale, you pick the share", geen percentage). Gumroad: "our Collaborators feature allows you to jointly manage the product and automatically pay them a portion of every sale" (DERDEN, https://gumroad.com/help/article/341-collaborations, curl 5 dec). Alle vijf verkopen al op Gumroad.

Wat we over de techniek zeggen, alleen uit de live Pro-pagina (https://duinhouwer8.gumroad.com/l/click-joints-pro, curl za 5 dec ±15:30 NL, versie 1.2.15, GEZIEN): "Press one button and your rigged character becomes a printable, poseable figure"; "a hinge at every elbow and knee that stops where your rig stops"; "Tested on one VRoid sample avatar at 300 mm". Wij hebben nog nooit een furry-rig, digitigrade benen, staart of grote oren geprobeerd; dat staat zo in elke mail. Geen "it clicks", geen "we printed", geen aantal gewrichten voor hun avatar. Werkwijze kit en bestand: zoals proef A (`commercie/kansen/avatar-kit-dienst.md`): "We use your file only to make your kit and delete it afterwards", we printen en versturen niets.

Links met eigen meetlabel: `utm_source=mail&utm_medium=avatar&utm_campaign=<maker>` naar https://dortus.com/avatar/ (curl 200, za 5 dec, GEZIEN).

## Controle vlak voor versturen (hoofdchat)
1. curl de Pro-pagina: staat "Press one button and your rigged character becomes a printable, poseable figure" er nog? Zo niet: niet versturen, melden.
2. Het adres staat nog op de genoemde plek; naam niet in Verzonden en niet in `commercie/geplaatst.md`.
3. Antwoord "yes, make the kit": de hoofdchat zet een issue voor Bram (kit maken uit hun bestand) en spreekt het deel van de opbrengst met Thijs af. Antwoord "license": code "Outreach Pro" uit Gumroad als [CODE], regel in `antwoorden.md`.

---

## Deel A

### Mail S1: MiloFox (KitFox)
- **Waar:** https://milofox.gumroad.com/l/KitFox ("KitFox | VRChat Avatar", 237 reviews, GEZIEN via de Gumroad-zoek-API), ook KitCat, KitDerg en KitDeer op https://www.milofox.co/ (eigen domein van zijn Gumroad-winkel, GEZIEN). Productzin: "101+ Customisation blend shapes, multiple tail, ear and fluff options" (GEZIEN).
- **Waarom:** een eigen lijn ("Kit"-avatars) met een vaste groep kopers; een printkit is merch voor die groep.
- **Zwak punt:** digitigrade of toon-anatomie, staart en pluis niet getest; dunne pluis valt waarschijnlijk weg (GOK).
- **Adres op** https://milofox.carrd.co , zin "If you need to contact me for business email me".
- **Ontdubbeld:** MiloFox alleen in een zoekuitslag van Vindbaar (`organisatie/lat/vindbaar/uitslag-2026-11-28.json`), nooit gemaild.
- **Onderwerp:** `A poseable print kit of KitFox, made for free`

```
Hi MiloFox,

I saw KitFox on your Gumroad (https://milofox.gumroad.com/l/KitFox), and the whole Kit family next to it on milofox.co. People clearly love that line, so here is an idea for one more thing they could buy from you: a KitFox they print at home and pose on their desk.

I make Click Joints Pro, a Blender add-on that turns a rigged character into a printable, poseable figure, with a hinge at every elbow and knee that stops where your rig stops. You can see what that looks like here: https://dortus.com/avatar/?utm_source=mail&utm_medium=avatar&utm_campaign=milofox

My offer: we make a print kit of KitFox for free. You send us the file, we cut it into parts with joints and add a small Fit test strip, and we use your file only for the kit. You decide if it's good enough and if you want to sell it. If you do, you can keep every sale, or we split every sale through Gumroad's collaborator feature and you pick the share. If you'd rather make it yourself in Blender, I'll send you a free license instead.

To be honest: so far we have only tried it on one VRoid sample avatar. We have never tried a rig with digitigrade legs, a tail and big ears, so I can't promise how many joints KitFox would get, and thin fluff may be lost. That is the first thing we would find out, at no cost to you. We don't print anything ourselves; your buyers would. Print the Fit test strip first: every printer is different.

Interested? Just reply and tell me which way you'd like.

Thijs
Dortus, dortus.com
```

### Mail S2: Shade the Bat (The Awtter)
- **Waar:** https://shadethebat.gumroad.com/l/awtter ("The Awtter VRChat", 1258 reviews, GEZIEN via de Gumroad-zoek-API). Productpagina: "I live out of my creations, it's my full time job !", "Included VRM version for Vtubers", en in de voorwaarden onder "YOU CANNOT": "Sell subproducts of the model (3D prints, badges, etc...)" (GEZIEN).
- **Waarom:** de grootste eigen soort die we vonden, en zijn eigen voorwaarden houden 3D-prints bij hem: een officiële printkit kan alleen van hem komen.
- **Zwak punt:** in de derde run van #865 viel Shade the Bat af omdat het adres op Gumroad alleen voor refunds was. Nu staat er een **algemene** contactpagina op zijn eigen site (hieronder). Otter-anatomie, staart en kleine figuur ("cute and smol") niet getest.
- **Adres op** https://awtterspace.com/contact , zin "Feel free to join our Discord or contact me via mail at".
- **Ontdubbeld:** Shade the Bat alleen in de lijst afgevallen (adres), nooit gemaild.
- **Onderwerp:** `An official Awtter print kit, made for free`

```
Hi Shade,

I saw in the Awtter terms (https://shadethebat.gumroad.com/l/awtter) that 3D prints of the model are yours to sell, nobody else's. That made me think you might like an official one: an Awtter your community prints at home and poses on a desk.

I make Click Joints Pro, a Blender add-on that turns a rigged character into a printable, poseable figure, with a hinge at every elbow and knee that stops where your rig stops. You can see what that looks like here: https://dortus.com/avatar/?utm_source=mail&utm_medium=avatar&utm_campaign=shadethebat

My offer: we make a print kit of the Awtter for free. You send us the file, we cut it into parts with joints and add a small Fit test strip, and we use your file only for the kit. You decide if it's good enough and if you want to sell it. If you do, you can keep every sale, or we split every sale through Gumroad's collaborator feature and you pick the share. If you'd rather make it yourself in Blender, I'll send you a free license instead.

To be honest: so far we have only tried it on one VRoid sample avatar. We have never tried an otter with a tail and short legs, so I can't promise how many joints the Awtter would get. That is the first thing we would find out, at no cost to you. We don't print anything ourselves; your community would. Print the Fit test strip first: every printer is different.

Interested? Just reply and tell me which way you'd like.

Thijs
Dortus, dortus.com
```

---

## Deel B (alleen als Daan de licentieroute goedkeurt)

### Mail S3: Rezillo Ryker (Rexouium)
- **Waar:** https://rezilloryker.gumroad.com/l/MYutV ("Rexouium Avatar", 2089 reviews, GEZIEN in de productpagina). "Rexouium is a made up species", het pakket bevat "blender files" (GEZIEN). Voorwaarden: aparte "Commercial license", "Examples are 3D prints or pictures of the model used on T-shirts", "Simply for physical merch", "Please, ask me if you have any questions about this" (GEZIEN).
- **Waarom:** de meest verkochte eigen soort in de zoekuitslag, levert Blender-bestanden, en denkt al aan 3D-prints als merch.
- **Zwak punt:** adres staat bij koop- en refundvragen (#883-regel, zie deel B). Digitigrade benen ("strong legs for speed and jumping"), staart niet getest.
- **Adres op** https://rezilloryker.gumroad.com/l/MYutV , zin "You can contact me on any details at".
- **Onderwerp:** `A Rexouium print kit, made for free`

```
Hi Rezillo,

I read on the Rexouium page (https://rezilloryker.gumroad.com/l/MYutV) that 3D prints and physical merch need your commercial license. So this is a license question, with an offer attached: would you like an official Rexouium print kit that fans print at home and pose on a desk?

I make Click Joints Pro, a Blender add-on that turns a rigged character into a printable, poseable figure, with a hinge at every elbow and knee that stops where your rig stops. You can see what that looks like here: https://dortus.com/avatar/?utm_source=mail&utm_medium=avatar&utm_campaign=rezilloryker

My offer: we make the kit for free from your Blender file, add a small Fit test strip, and use your file only for the kit. You decide if it's good enough and if you want to sell it. If you do, you can keep every sale, or we split every sale through Gumroad's collaborator feature and you pick the share. If you'd rather make it yourself, I'll send you a free license for the add-on instead.

To be honest: so far we have only tried it on one VRoid sample avatar. We have never tried digitigrade legs or a tail like the Rexouium's, so I can't promise how many joints it would get. That is the first thing we would find out, at no cost to you. We don't print anything ourselves; your fans would. Print the Fit test strip first: every printer is different.

Interested? Just reply and tell me which way you'd like.

Thijs
Dortus, dortus.com
```

### Mail S4: Kapka (Yena)
- **Waar:** https://kapka.gumroad.com/l/yena ("Yena Avatars", 101 reviews, GEZIEN via de Gumroad-zoek-API): "A pack of anthro Hyena avatar bases for VRChat", "custom IK for digitigrade legs", "Blender files with configured material layers" (GEZIEN). Eigen soort met een eigen markt van makers die kleding voor Yena verkopen (bijvoorbeeld "T-Shirt for Kapka's Yena", GEZIEN in de zoekuitslag).
- **Waarom:** eigen soort, Blender-bestanden, en een licentiezin die precies over commercieel gebruik gaat.
- **Zwak punt:** licentie-adres (deel B); digitigrade benen niet getest.
- **Adres op** https://kapka.gumroad.com/l/yena , zin "No product nor any included files may be used for corporate, commercial or for-profit advertisement purposes without my explicit permission. Inquire at".
- **Onderwerp:** `Asking permission: a Yena print kit, made for free`

```
Hi Kapka,

Your Yena page (https://kapka.gumroad.com/l/yena) says commercial use needs your explicit permission, so I'm asking first, with an offer: would you like an official Yena print kit, a hyena your buyers print at home and pose on a desk?

I make Click Joints Pro, a Blender add-on that turns a rigged character into a printable, poseable figure, with a hinge at every elbow and knee that stops where your rig stops. You can see what that looks like here: https://dortus.com/avatar/?utm_source=mail&utm_medium=avatar&utm_campaign=kapka

My offer: we make the kit for free from your Blender file, add a small Fit test strip, and use your file only for the kit. Nothing gets sold without your yes. If you want to sell it, you can keep every sale, or we split every sale through Gumroad's collaborator feature and you pick the share. If you'd rather make it yourself, I'll send you a free license for the add-on instead.

To be honest: so far we have only tried it on one VRoid sample avatar. We have never tried digitigrade legs like the Yena's, so I can't promise how many joints it would get. That is the first thing we would find out, at no cost to you. We don't print anything ourselves; your buyers would. Print the Fit test strip first: every printer is different.

Interested? Just reply and tell me which way you'd like.

Thijs
Dortus, dortus.com
```

### Mail S5: Shiapra (The Shia Bunnia)
- **Waar:** https://shiapra.gumroad.com/l/bun ("The Shia Bunnia", 82 reviews, GEZIEN via de Gumroad-zoek-API): "After a very long time working on this model, trying to make a bunny that I felt fit me", "5 positions for the ears" (GEZIEN). Andere makers verkopen kleding voor de Bunnia (Dumbosity, Tango Bunny, GEZIEN in de zoekuitslag).
- **Waarom:** eigen ontwerp met een eigen markt eromheen; licentiezin gaat over commercieel gebruik.
- **Zwak punt:** 82 reviews, net onder de ±100 uit #933. Licentie-adres (deel B, was B5 in #883). Lange oren niet getest.
- **Adres op** https://shiapra.gumroad.com/l/bun , zin "For commercial usage please contact".
- **Onderwerp:** `Asking permission: a Shia Bunnia print kit, made for free`

```
Hi Shiapra,

I read that the Shia Bunnia (https://shiapra.gumroad.com/l/bun) is personal use only and that commercial use goes through you, so I'm asking first. You wrote that you worked a long time on a bunny that fit you; would you like that bunny as a figure too, a kit your buyers print at home and pose on a desk?

I make Click Joints Pro, a Blender add-on that turns a rigged character into a printable, poseable figure, with a hinge at every elbow and knee that stops where your rig stops. You can see what that looks like here: https://dortus.com/avatar/?utm_source=mail&utm_medium=avatar&utm_campaign=shiapra

My offer: we make the kit for free from your file, add a small Fit test strip, and use your file only for the kit. Nothing gets sold without your yes. If you want to sell it, you can keep every sale, or we split every sale through Gumroad's collaborator feature and you pick the share. If you'd rather make it yourself in Blender, I'll send you a free license for the add-on instead.

To be honest: so far we have only tried it on one VRoid sample avatar. We have never tried long ears like the Bunnia's, so I can't promise how many joints it would get or how the ears would print. That is the first thing we would find out, at no cost to you. We don't print anything ourselves; your buyers would. Print the Fit test strip first: every printer is different.

Interested? Just reply and tell me which way you'd like.

Thijs
Dortus, dortus.com
```

---

## Deel C: aanvulling za 5 dec ±16:25 tot 16:45 (nog te keuren, alleen S6)
Deel A en B zijn gekeurd (Daan ja, #937). Deze run zocht de laatste 3 van 8: 30 extra zoektermen in de Gumroad-zoek-API (soorten, VTuber, VRM, chibi), 103 verkopers met 60+ reviews, ontdubbeld; elke productpagina automatisch nagelopen op een adres of eigen domein, daarna de eigen sites. Ook de grootste Japanse makers op BOOTH (STUDIO JINGO, ポンデロニウム研究所, もち山金魚, IKUSIA, Chocolate rice, ぷらすわん, sep-neko-ya; 30.000 tot 54.000 wishlists, GEZIEN in de BOOTH-JSON): geen mailadres, alleen BOOTH-berichten, X-DM of een Google-formulier (もち山金魚 support: "BOOTH または X のDMよりお問い合わせください", ポンデロニウム研究所: formulier, "個人・法人 を問わず制作のご依頼は承っておりません", GEZIEN). Resultaat: **1 nieuwe, totaal 6 van 8.** Liever 6 echte dan 8 dunne.

S6 gebruikt een adres onder een zin over commercieel gebruik, dezelfde route die Daan in #937 voor deel B goedkeurde. Daans kan 1 uit #937 is meegenomen: het aanbod is hier gekleurd naar zijn drie eigen soorten.

### Mail S6: ItsGuusy (Winterbold, Mawlamute, Callisto Bear)
- **Waar:** https://itsguusy.gumroad.com/l/the-winterbold-fluffy-furred-kobold-avatar-base-for-vrchat-by-itsguusy ("The Winterbold - Fluffy / Furred Kobold Avatar Base", 195 reviews, gemiddeld 4,9, GEZIEN via de Gumroad-zoek-API). Eigen site https://itsguusy.com met drie eigen avatars: The Winterbold, The Mawlamute ("A Fluffy/Furry TailMaw Canine Avatar Base"), The Callisto Bear ("Callisto Bears are big fluff balls who greet the world with open arms!") (GEZIEN). Zijn voorwaarden, artikel 5.3: gebruik van "The Asset or Avatar's species in any revenue-generating media or product" buiten video, streaming en social media "necessitates prior agreement with the Creator" (GEZIEN, https://itsguusy.com/user-license-agreement-terms-of-use-for-itsguusy-avatars-and-assets/).
- **Waarom:** drie eigen soorten met een eigen site, en zijn voorwaarden houden producten van zijn soort bij hem: een printkit kan alleen met zijn ja.
- **Zwak punt:** licentie-adres (route deel B, Daan ja in #937). Kobold met staart, tailmaw en dikke vacht niet getest; pluis valt waarschijnlijk weg (GOK).
- **Adres op** https://itsguusy.com/user-license-agreement-terms-of-use-for-itsguusy-avatars-and-assets/ , artikel 5.3, zin "For inquiries regarding commercial usage, please contact the Creator at".
- **Ontdubbeld:** ItsGuusy komt nergens voor in `commercie/`, `berichten/` of `organisatie/archief/` (grep, GEZIEN).
- **Onderwerp:** `Asking permission: a Callisto Bear or Winterbold print kit, made for free`

```
Hi Guusy,

Your license (section 5.3 on itsguusy.com) says any product made with your avatars or species needs your agreement first, so I'm asking before anything else, with an offer: would you like an official print kit of one of your species, a figure your buyers print at home and pose on a desk?

I make Click Joints Pro, a Blender add-on that turns a rigged character into a printable, poseable figure, with a hinge at every elbow and knee that stops where your rig stops. You can see what that looks like here: https://dortus.com/avatar/?utm_source=mail&utm_medium=avatar&utm_campaign=itsguusy

My offer: you pick the one to try first, the Winterbold (https://itsguusy.gumroad.com/l/the-winterbold-fluffy-furred-kobold-avatar-base-for-vrchat-by-itsguusy), the Mawlamute or the Callisto Bear. We make the kit for free from your file, add a small Fit test strip, and use your file only for the kit. Nothing gets sold without your yes. If it turns out well, the other two could follow the same way. If you want to sell them, you can keep every sale, or we split every sale through Gumroad's collaborator feature and you pick the share. If you'd rather make them yourself in Blender, I'll send you a free license for the add-on instead.

To be honest: so far we have only tried it on one VRoid sample avatar. We have never tried a kobold tail, a tailmaw or a big fluffy bear, so I can't promise how many joints each would get, and thin fur tufts may be lost. That is the first thing we would find out, at no cost to you. We don't print anything ourselves; your buyers would. Print the Fit test strip first: every printer is different.

Interested? Just reply and tell me which species you'd like to start with.

Thijs
Dortus, dortus.com
```

Pro-pagina voor deze mail nagekeken met curl (za 5 dec ±16:40 NL, versie 1.2.15): "Press one button and your rigged character becomes a printable, poseable figure", "stops where your rig stops", "Tested on one VRoid sample avatar at 300 mm", Fit test strip (alle GEZIEN); dortus.com/avatar/ geeft 200 (GEZIEN).

### Afgevallen in deel C (niet opnieuw proberen)
- Andermans personage of soort: akittu (Stylized Experiment, "based off the game Casualties Unknown", GEZIEN), Gallium3D (Sergal, soort van een ander), Void Angel Designs (Avali), Lux Aeterna en HighCD (Synth), Tosca (Rexouium Evolved, op Rezillo's soort), Kurai Kaiju (op Novabeast), Eternal Memories (Zephyr op een base van een ander).
- Alleen Discord, Twitter of tickets: Julie (Ari), Dovero (Wolfman), Kumo PolyWorks (Cotton), Hobbert (Mewlin), Crispy Seaweed, UnlikelyFloof, Callista (Kirin), Darbi (Fox Moth), Shiuk (Chuki), Larens (Kain, Yana), Kittyz (EDEN-05), Kyanite (Rin), skip4D, jzody, toastador, agitype01, blake (Inu), Siren/Kiri ("use the tickets system", GEZIEN).
- Site niet te lezen met curl (Cloudflare of geparkeerd): Javenchi (Javali), Wolfs Den 3D, ReFleX (Silent), Ritual (ritualvr.store is een geparkeerd domein).
- Japanse makers op BOOTH: zie boven, geen mailadres.

---

## Afgevallen deze run (niet opnieuw proberen)
- Andermans personage of base: Haggets Hexpie (fan-soort, stond al in de lijst), Team. Sector [C] Eve (gezicht, lijf en haar van andere makers in de credits), The Lair (Spider-Man), Estefanoida Shrud (in opdracht van een ander gemaakt).
- Adres alleen voor refunds of piraterij: ironicsoap (stond al in de lijst), Darky (Tiamat, adres om illegale kopieën te melden), Everglade (refunds, 44 reviews).
- Eerder al afgevallen en niet opnieuw geprobeerd: Irix (Taidum, wil Discord).
- Geen openbaar adres met curl (Discord, Twitter, VGen of Cloudflare): Kittomatic (Novabeast), Nardo (Nardoragon, site zonder adres), Julia Winterpaw, alber (Hyenid), Kiri, FoxiPaws, Nukude, Nawty (site zonder adres), ZaWoo, Wispweaver, Krample, Tokyozilla, flexuh, Kitahra, Tox.ily.
- 18+ of te klein: Goteer, nonarycubed, QueenMaebee (filmmaker, weinig avatars).
- Durrvish: 195 reviews komen van een prop (pistool), geen eigen avatar met genoeg verkoop.
