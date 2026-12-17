# Hoe Dortus betere productbeelden en korte films kan maken

Interne werkproef voor Click Joints Pro en Click Bind. Geen publicatie. Onderzocht aan de hand van productpagina’s, oorspronkelijke animaties, cursusoverzichten en handleidingen. De YouTube-speler gaf hier geen toegang. De videolinks zijn afkomstig van de makers en hun handleidingen. Geen beweringen over ongeziene lessen of de software waarmee Cleave zijn reclame maakte.

## Begin bij de beweging

[Origineel van Cleave](https://public-files.gumroad.com/lk193olwxb34qrg6d8luemd28g9e) via [Gumroad](https://v4ss3ur.gumroad.com/l/cleave) · [onze eerste proef](trio.mp4) · [nieuwe tempoproef](tempo.gif)

![Tempotest met dezelfde modellen](tempo.gif)

GEZIEN bij het uitlezen en naast elkaar bekijken van de bronbestanden. Bij Cleave is de eerste grijze duiker op beeld 0 en 1 te zien, kleur op beeld 2, de onderdelen staan rond beeld 7 al duidelijk uit elkaar en op beeld 13 verschijnt een ander model. De volgende overgang valt rond beeld 26. Dat verklaart het ritme van de eerste groepen. De maker wisselt van vorm én kleur én onderwerp. Het is geen bewijs van een betere verkoop of een specifieke Blender-instelling. [Superhive](https://superhivemarket.com/products/cleave) beschrijft Exploded View en Reassemble als productfuncties. Daaruit volgt niet hoe de promotiefilm is gemaakt.

| GEZIEN | Cleave, eerste groep | Dortus, oude film | Dortus, nieuwe proef |
|---|---|---|---|
| Eerste wissel | 0,65 s | 3,20 s | 0,80 s |
| Volgende actie | direct andere groep | langzaam terug | direct andere groep |
| Beweging | snel open, even kijken | draaien, krimpen, vertraagd open per kolom, dicht | tegelijk open, rustiger draaien, geen terugweg |
| Bron | GIF 1088 × 360, 20 fps | MP4 1440 × 480, 20 fps | MP4 1440 × 480, 20 fps, GIF 840 × 280 |
| Gehele lus | 6,40 s | 6,40 s | 1,60 s |

GEZIEN in onze code. De oude beweging gebruikte per groep 64 beelden met bijna een seconde voor het openen. De nieuwe gebruikt 16 beelden. De kleur springt op beeld 2 aan. Vanaf daar loopt de afstand in 7 stappen volgens een kubische curve die snel start en rustig eindigt. De camera blijft staan. De figuren draaien minder. Dezelfde modellen, kleuren en omgeving. Dit vergelijkt een combinatie van bewegingskeuzes, geen zuivere test van één variabele. Het is een korte proef, nog geen campagne.

GOK. Het eerste winstpunt is dat het oog even kan landen op de losse delen en dan een nieuwe beloning krijgt. Het zwakke punt blijft herkenbaarheid. In onze tweede groep staan opnieuw twee vergelijkbare mensfiguren en een helm. Ook verkleinen wij bij het openen de hele figuur. Daardoor lijken de losse delen minder ver te springen. Volgende test met vaste schaal, meer ruimte vooraf en een gebogen arm die een tweede houding aanneemt. Eén eigen beweging die een gewoon gesneden beeldje niet uitlegt.

## Waar AI per stap echt iets toevoegt

| Stap | Les of voorbeeld | Toepassing bij Dortus |
|---|---|---|
| Reclame bedenken | [Runway Academy, AI for Advertising](https://academy.runwayml.com/course/ai-advertising) | DERDEN. In het cursusoverzicht zijn vooral modules 1, 2, 4, 5 en 6 nuttig. Verzamel eigen referenties, kies een concept, teken de volgorde uit, test met goedkope proefbeelden en kies pas dan de eindbeelden. Gebruik bestaande renders als storyboard. |
| Regie | [OpenAI, Sora prompting guide](https://cookbook.openai.com/examples/sora/sora2_prompting_guide), [Veo, voorbeelden van camerabewegingen](https://cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide), [Runway, motion prompting](https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide) | DERDEN. Beschrijf per shot de beelduitsnede, actie, tijdstappen, licht en camerabeweging apart. Laat de AI dat vertalen naar een lijst Blender-keyframes. Gebruik de gidsen als regieles. De huidige afspraak sluit gegenereerd beeld uit. |
| Blender bedienen | [MCP for Blender](https://github.com/ahujasid/blender-mcp), [YouTube installatie](https://www.youtube.com/watch?v=neoK_WMq92g), [YouTube licht en omgeving](https://www.youtube.com/watch?v=I29rn92gkC4) | DERDEN. Een agent kan een werkscène opvragen, code draaien en een viewport bekijken. Optioneel. Onze huidige scripts kunnen dit zonder extra koppeling. Geen open netwerkpoort of onbeoordeelde code op een productiebestand. Geen klantmodellen delen. |
| Veel camerahoeken proberen | [BlenderProc, camera sampling](https://github.com/DLR-RM/BlenderProc/tree/main/examples/basics/camera_sampling), [keyframes](https://github.com/DLR-RM/BlenderProc/blob/main/docs/tutorials/key_frames.md), [renderlagen](https://github.com/DLR-RM/BlenderProc/blob/main/docs/tutorials/renderer.md) | DERDEN. Laat een script een reeks hoeken aflopen. Gebruik een apart masker per onderdeel om afsnijding, overlap en onzichtbare gewrichten te vinden. Beoordeel de beste hoeken met het oog. Geen extra framework nodig om het principe in bpy te gebruiken. |
| Productfotografie | [Adobe, product photography](https://www.adobe.com/creativecloud/photography/discover/product-photography.html), [Poly Haven, licentie](https://polyhaven.com/license) | DERDEN. Test een zachte grote lichtbron, een invulvlak en een lichte rand langs de donkere zijde. Houd de achtergrond weg van het onderwerp. Probeer een echte CC0-lichtomgeving. Gebruik geen decorstuk achter de handen dat voor een los onderdeel kan doorgaan. |
| Bewegingscurves | [IBM Carbon, easing](https://carbondesignsystem.com/elements/motion/overview/) | DERDEN. De voorbeelden gaan over interfaces. GOK voor onze film. Laat onderdelen met vaart vertrekken en zacht tot stilstand komen. Test een scherpe stop naast langzame symmetrische versnelling. Vermijd stuiteren dat mechanische vering suggereert. |
| Montage | [DaVinci Resolve training met oefenprojecten](https://www.blackmagicdesign.com/products/davinciresolve/training), [Adobe text-based editing](https://helpx.adobe.com/premiere-pro/using/text-based-editing.html) | DERDEN. Volg Introduction to Editing, Introduction to Fusion, Color Management en Fairlight. Maak de montage eerst zonder geluid begrijpelijk. Gebruik daarna spraaktekst om pauzes en herhalingen te vinden. Controleer elk automatisch weggeknipt stil moment. Juist daar kan het bewijs staan. |
| Ondertitels | [Whisper](https://github.com/openai/whisper), [faster-whisper](https://github.com/SYSTRAN/faster-whisper#word-level-timestamps), [Remotion captions](https://www.remotion.dev/docs/captions/create-tiktok-style-captions) | DERDEN. Lokale transcriptie met woordtijden. Groepeer op betekenis en pauzes. Controleer Blender-termen, merknamen, eenheden en negaties handmatig. Geen tekst over het aangetoonde gewricht. |
| Herbruikbare montage | [Remotion voor codeagents](https://www.remotion.dev/docs/ai/), [skills](https://www.remotion.dev/docs/ai/skills), [licentie](https://www.remotion.dev/license), [FFmpeg-filters](https://ffmpeg.org/ffmpeg-filters.html) | DERDEN. Wissel via een vast sjabloon openingsbeeld, ondertitel en slot. Remotion kent voorwaarden voor bedrijven. Wij kunnen de proef met het bestaande FFmpeg uitvoeren. Geen nieuw abonnement of betaalde API. |
| Controle | [Gemini video understanding](https://ai.google.dev/gemini-api/docs/video-understanding), [SAM 2](https://github.com/facebookresearch/sam2) | DERDEN. De beschreven standaardbemonstering van 1 fps kan een volledig shot van 0,65 seconde missen. Gebruik een contactblad van alle openingsframes plus afspelen op normale snelheid. Voor een bestaande schermopname kan segmentatie helpen een onderdeel te volgen. In eigen renders zijn Blender-maskers nauwkeuriger te herleiden. |
| Inspiratie | [TikTok Top Ads](https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en), [YouTube-interview](https://www.youtube.com/watch?v=_tWy-_otnUc), [samenvatting YouTube](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/) | DERDEN. Zoek op 3D printing, action figure, Blender en character rigging. Noteer van elk voorbeeld alleen de eerste vraag, zichtbaar bewijs, wisselmoment en slot. Geen advertentiebeelden hergebruiken. Top Ads is een selectie van advertenties, geen bewijs van organische verkopen. |

## Drie verschillende eindproducten

### Een Short voor Click Joints Pro

GOK, storyboard van 8 seconden. Eerst toetsen met de eigen robot. Poseer echte delen rond hun echte as. Bij een botsing de pose laten vervallen. Geen geluid van een fysieke klik.

| GOK, tijd | Beeld | Tekst in beeld |
|---|---|---|
| 0,00 tot 0,80 | De arm buigt in een herkenbare close-up, aansluitend stilzetten | Can your figure do this? |
| 0,80 tot 1,60 | Zelfde stand, onderarm schuift los en de verbinding verschijnt | Elbow joint |
| 1,60 tot 4,40 | Echte Blender-opname van dezelfde robot en het resultaat van Pro. Geef een tijdsprong aan als de verwerking is ingekort. | Click Joints Pro · Blender |
| 4,40 tot 6,40 | Dezelfde arm in beide posities, zelfde vergroting | 3D render |
| 6,40 tot 8,00 | Terug naar de beginpose. Eén volgende stap, pas na controle dat het proefbestand bereikbaar is. | Try the sample joint |

GOK, alternatief openingsbeeld. Begin met het losse gewricht en stel de vraag “Where does this go?” De rest blijft gelijk. Geen openingslogo. DERDEN [YouTube](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/) bespreekt een eerste seconde als makersadvies. [TikTok voor advertenties](https://ads.tiktok.com/help/article/creative-best-practices) adviseert verticaal 9:16, ruimte voor bediening en een duidelijke propositie binnen 3 seconden. Het zijn verschillende contexten, geen garantie op bereik.

### Een TikTok voor Click Bind

GOK. Laat de echte fouttekst zien, direct gevolgd door de mislukte pose. Houd camera en model vast. Toon de uitgevoerde stap in Blender en daarna dezelfde beweging. Toon ook de oksel en de mouw. Als de mouw doorsteekt hoort dat in de beoordeling. Kies alleen een aantoonbaar geslaagde proef voor het hoofdbeeld. Geen algemene belofte over elk model. Een bruikbare eerste regel is “This sleeve stayed behind.” Alleen gebruiken als dat letterlijk te zien is.

### Een winkelgalerij

GOK. Begin met één sterke figuur die ook klein herkenbaar blijft. Een tweede beeld toont een groot gewricht in twee standen. De snelle animatie laat daarna variatie zien. Vervolgens de echte Blender-bediening, de uitgevoerde onderdelen, een passend en een ongeschikt model en tot slot wat de koper ontvangt. De film met drie kolommen hoort in de brede galerij. Op mobiel krijgt elk personage een eigen volledig shot.

DERDEN [Gumroad](https://gumroad.com/help/article/60-adding-a-cover-image) adviseert 1280 × 720 voor de omslag, minimaal 600 × 600 voor het vierkant en accepteert GIF. GEZIEN onze GIF is een brede tussenproef. Bewaar de beeldverhouding. Een hogere uitvoerresolutie lost een kleine of vereenvoudigde bron niet op.

## Opdrachten die een agent echt kan uitvoeren

**Regisseur**
Bekijk de aangeleverde stille beelden zonder productnaam. Schrijf letterlijk op wat je ziet bewegen en welke vraag dat oproept. Geef een shotlijst met tijd, onderwerp, camerastand, handeling, eindhouding en het bestand dat de claim bewijst. Schrap elk shot zonder bewijs.

**Blender-maker**
Werk op een kopie. Zet de camera vast. Bewaar de geometrie van de bron. Maak per model een vooraanzicht, een driekwartaanzicht en een close-up van de verbinding met dezelfde belichting. Lever per opname een beeld met alleen de silhouetten plus een gewone render. Noteer welke gewrichten achter andere delen verdwijnen. Alleen de winnaar op eindkwaliteit renderen.

**Monteur**
Neem dezelfde opening, hetzelfde geluid en dezelfde camera. Wijzig alleen de tijd tot de eerste wissel. Bewaar de tijdcodes van de originele opname. Exporteer de twee versies, een contactblad van alle beginframes en een preview op telefoongrootte. Houd het renderlabel leesbaar.

**Keurder**
Bekijk de film eerst eenmaal zonder geluid en zonder uitleg. Noteer wat het product doet, welk onderdeel het bewijst en het eerste moment van verwarring. Controleer daarna frame voor frame tegen de bron. Geef concrete tijdcodes bij zwevende delen, botsingen, onleesbare tekst, of een suggestie van fysiek geteste werking. Laat de maker zijn eigen variant niet kiezen.

## Beslissen

GOK. Eerst de beste enkele pose kiezen. Dan beweging testen met dezelfde camera en hetzelfde model. Dan pas de groep uitbreiden. Controleer de gelijke varianten blind met omgewisselde volgorde. Een AI-voorkeur is interne feedback. Na aparte goedkeuring en gecontroleerde publicatie tellen echt gedrag en betaalde orders.

DERDEN [YouTube Shorts metrics](https://support.google.com/youtube/answer/12220281?hl=en) onderscheidt Stayed to watch, Engaged views en gemiddelde kijktijd. Engaged views sluit loops uit. [YouTube retentie](https://support.google.com/youtube/answer/9314415?hl=en) helpt afhakers lokaliseren waar gegevens beschikbaar zijn. Vergelijk per platform en gelijke meetperiode. GOK na 7 dagen eerst doorkijken en dan productkliks per herleidbaar bezoek en betaalde orders na refunds beoordelen. Als er onvoldoende herleidbare bezoeken zijn blijft het verkoopeffect onbekend. Een goede opening met weinig productkliks is reden om het productbewijs en de route te onderzoeken.

GEZIEN reproduceerbare tempoproef. Gebruik de caches en achtergrond uit [de studio](README.md). Bouw fast.cpp zoals spin.cpp maar met uitvoernaam fast. Draai bash rapid 720 480 16 20 rapid. De proef is bedoeld voor interne vergelijking en niet vrijgegeven voor plaatsing.
