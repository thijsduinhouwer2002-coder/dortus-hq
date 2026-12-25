# Pro 1.2.31: geen gewricht meer dwars door twee benen (25 dec 2026)
Code: `click_joints/betaald/benen_vast.py`, toets: `e2e/toetsen_benen_vast.py`. Plakkaart en stand: `commercie/plaatsrij/2026-12-25-click-joints-pro-1231.md`.

## Wat een klant merkte (GEZIEN, VRoid-figuren van 200 mm, de verkochte 1.2.30)
Zitten de broekspijpen aan elkaar vast, dan maakte 1.2.30 een knie die door beide benen gaat, en noemde dat "Good fit". De onderbenen zijn dan een blok, zie `zo-ging-het-mis.jpg`. Nu weigert Pro dat en legt in een venster uit hoe je de benen opent.

## Van welke broncode
1.2.31 = de verkochte 1.2.30 (bacb2b21) plus alleen deze controle, commit 7ec70b11. **Niet van main bouwen:** daar staat sinds 16 dec een schil in `gesloten.py`, en daarmee slaat Figure from rig de nek op VRoid over op alle drie de maten (e2e op main rood, run 51541360130, GEZIEN). Los dat op voor de volgende Pro-uitgave.

## Gemeten (GEZIEN)
- Losse knoppen op AvatarSample_A met wijde broek, 5.3.0: bij 0 graden gingen in 1.2.30 6 van 6 sneden door beide benen, nu 0. Bij 15 graden naar buiten plaatst de nieuwe alle 6.
- Eigen toets: 1.2.30 geeft 11 fout, 1.2.31 0, in 5.3.0 en 4.2.23.
- Keurder 1: 838 proeven op nagemaakte figuren, 1.2.30 gaf 118 keer een blok met beide benen, 1.2.31 0 keer. Geen goed gewricht onterecht geweigerd.

## Grenzen
- Er komen geen gewrichten bij. Zonder rig met twee herkende benen verandert er niets.
- Place hinge boven het kruis neemt nog steeds beide benen mee, zoals in 1.2.30.
- Bij een wijde broek was 10 graden niet genoeg en 15 wel. Bij een lange jas kan het zijn dat het niet helpt.
- Niets is geprint.

## Later
- Na Figure from rig hoort in de uitleg eerst "Undo" te staan: de armen zijn dan al gesneden (keurder 2).
- 4.2.23: na Figure from rig mist de romp soms een stuk, zonder melding. Zit ook in 1.2.30 (keurder 2, gemeten aan de maten op figuren met een voetstuk).
- `e2e/toetsen_robot_meer.py` faalt soms op A3 in 5.2.3 (1 van 12 keer in 1.2.30 en 1 van 12 in de kandidaat, GEZIEN).

`meet_vroid.py` meet op `AvatarSample_A.vrm`, `AvatarSample_B.vrm` (`vroid/stable`) en `HairSample_Male.vrm` (`vroid/beta`) uit github.com/madjin/vrm-samples, hernoemd naar `.glb`.
