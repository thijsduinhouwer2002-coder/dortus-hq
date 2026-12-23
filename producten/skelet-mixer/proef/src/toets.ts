import { checkModel } from "./check";
import { Lijf, naarDeel } from "./kern";
import { bedstand, maakSkelet, type Skelet } from "./skelet";
import { negen } from "./negen";

/**
 * De vaste grenzen uit producten/printprogramma/toets-kubus-skelet.md, deel (b). Niet aanpassen.
 * Alles hier is rekenwerk op het model. Het zegt niets over een echte print.
 */
const DRAAI = 20;
const STAP = 2;
/** Laagdikte, en hoe ver een laag buiten de vorige mag steken (45 graden). */
const LAAG = 0.2;
/** Smaller dan dit is een oneffenheid van het net, geen overhang. */
const RUIS = 0.1;

/** Voert iets uit en ruimt daarna alle tussenvormen op, anders loopt het geheugen vol. */
function schoon<T>(werk: (houd: <V extends { delete(): void }>(v: V) => V) => T): T {
  const gemaakt: { delete(): void }[] = [];
  try {
    return werk((v) => { gemaakt.push(v); return v; });
  } finally {
    for (const v of gemaakt) v.delete();
  }
}

type Doos = ReturnType<Lijf["boundingBox"]>;
const dichtbij = (a: Doos, b: Doos, d: number) =>
  [0, 1, 2].every((i) => a.min[i]! - d < b.max[i]! && b.min[i]! - d < a.max[i]!);

/** Draait gewricht j en meet de kleinste ruimte tussen alles ervoor en alles erachter. */
function draaien(s: Skelet) {
  let kleinst = Infinity, waar = "", geraakt = 0, standen = 0;
  const paren = new Set<string>();
  const dozen = s.stukken.map((d) => d.lijf.boundingBox());
  for (let j = 0; j < s.assen.length; j++) {
    const [ax] = s.assen[j]!;
    for (let hoek = -DRAAI; hoek <= DRAAI; hoek += STAP) {
      standen++;
      let raak = false;
      for (let b = j + 1; b < s.stukken.length; b++) schoon((houd) => {
        const los = houd(houd(houd(s.stukken[b]!.lijf.translate([-ax, 0, 0])).rotate([0, 0, hoek])).translate([ax, 0, 0]));
        const doos = los.boundingBox();
        for (let a = 0; a <= j; a++) {
          if (!dichtbij(dozen[a]!, doos, 1)) continue;
          const vast = s.stukken[a]!.lijf;
          const ruimte = houd(vast.intersect(los)).isEmpty() ? vast.minGap(los, 1) : 0;
          if (ruimte <= 0) { raak = true; paren.add(`${s.stukken[a]!.naam} en ${s.stukken[b]!.naam}`); }
          if (ruimte < kleinst) {
            kleinst = ruimte;
            waar = `${s.stukken[a]!.naam} en ${s.stukken[b]!.naam}, gewricht ${j + 1} op ${hoek} graden`;
          }
        }
      });
      if (raak) geraakt++;
    }
  }
  return { kleinst, waar, geraakt, standen, paren };
}

/** Kijkt laag voor laag of er iets in de lucht begint of te ver uitsteekt. */
function steun(s: Skelet) {
  const plekken: { vlak: number; waar: string }[] = [];
  let fout = 0;
  for (const { naam, lijf, as } of s.stukken) {
    const top = lijf.boundingBox().max[2];
    let onder = lijf.slice(0.001);
    if (onder.isEmpty()) { fout++; plekken.push({ vlak: 999, waar: `${naam} staat niet op het bed` }); }
    for (let z = LAAG; z < top; z += LAAG) {
      const nu = lijf.slice(z);
      schoon((houd) => {
        const los = houd(houd(nu.subtract(houd(onder.offset(LAAG, "Round")))).offset(-RUIS / 2, "Round"));
        if (los.area() > 0) fout++;
        for (const stuk of los.decompose().map(houd)) {
          const b = stuk.bounds();
          const x = (b.min[0]! + b.max[0]!) / 2 - as[0], y = (b.min[1]! + b.max[1]!) / 2;
          plekken.push({ vlak: stuk.area(), waar: `${naam} z ${z.toFixed(1)} x ${x.toFixed(1)} y ${y.toFixed(1)}` });
        }
      });
      onder.delete();
      onder = nu;
    }
    onder.delete();
  }
  plekken.sort((a, b) => b.vlak - a.vlak);
  return { fout, plekken };
}

/** Trekt aan elk gewricht in 26 richtingen en drie standen: hoe ver kan het voor het vastloopt? */
function uittrekken(s: Skelet) {
  const VER = 8, STAPJE = 0.1;
  let verst = 0, los = 0;
  for (let j = 0; j < s.assen.length; j++) schoon((houd) => {
    const [ax] = s.assen[j]!;
    const voor = s.stukken[j]!.lijf, na = houd(s.stukken[j + 1]!.lijf.translate([-ax, 0, 0]));
    // Alleen het gewricht zelf telt, niet een rib die toevallig in de weg zit.
    const kom = houd(houd(voor.translate([-ax, 0, 0])).intersect(houd(houd(Lijf.cylinder(40, 10, 10, 48)).translate([0, 0, -10]))));
    const knop = houd(na.intersect(houd(houd(Lijf.cylinder(40, 5, 5, 48)).translate([0, 0, -10]))));
    for (const hoek of [-DRAAI, 0, DRAAI]) {
      const gedraaid = houd(knop.rotate([0, 0, hoek]));
      for (let k = 0; k < 27; k++) {
        const r = [(k % 3) - 1, (Math.floor(k / 3) % 3) - 1, Math.floor(k / 9) - 1];
        const len = Math.hypot(...r);
        if (!len) continue;
        let d = STAPJE;
        const vrij = () => schoon((h) =>
          h(kom.intersect(h(gedraaid.translate(r.map((v) => (v / len) * d) as [number, number, number])))).isEmpty());
        while (d <= VER && vrij()) d += STAPJE;
        if (d > VER) los++;
        else verst = Math.max(verst, d);
      }
    }
  });
  return { verst, los };
}

const alleen = process.argv.slice(2).map(Number);
let allesGoed = true;
for (const { nummer, keuze } of negen) {
  if (alleen.length && !alleen.includes(nummer)) continue;
  const s = maakSkelet(keuze);
  const delen = s.stukken.map((d) => naarDeel(d.naam, d.lijf));
  const net = checkModel({ parts: delen });
  const uitEen = s.stukken.filter((d) => d.lijf.decompose().length !== 1).map((d) => d.naam);
  const dozen = s.stukken.map((d) => d.lijf.boundingBox());
  const maat = [0, 1, 2].map((i) => Math.max(...dozen.map((d) => d.max[i]!)) - Math.min(...dozen.map((d) => d.min[i]!)));
  // Ook in de bocht waarin hij op een bed van 256 mm past, moet alles los van elkaar liggen.
  const bed = bedstand(s);
  const opBed = bed && checkModel({ parts: bed.lijven.map((l, i) => naarDeel(delen[i]!.name, l)) }, {});
  const d = draaien(s), st = steun(s), t = uittrekken(s);
  const fouten = net.issues.filter((i) => i.severity === "error");
  const bedGoed = !!opBed && opBed.issues.every((i) => i.problem !== "clearance" && i.problem !== "touching" && i.problem !== "enclosed");
  const goed = net.ok && bedGoed && !uitEen.length && d.geraakt === 0 && st.fout === 0 && t.los === 0;
  allesGoed &&= goed;
  console.log([
    `== ${nummer} ${JSON.stringify(keuze)} ${goed ? "GOED" : "NIET GOED"}`,
    `maat ${maat.map((v) => v.toFixed(0)).join(" x ")} mm, ${delen.length} delen`,
    `dicht: ${net.ok ? "ja" : "nee"}, kleinste ruimte stil ${net.clearance?.toFixed(3)} mm ${fouten.slice(0, 3).map((i) => i.message).join(" ")} ${uitEen.length ? "uit losse stukken: " + uitEen.join(", ") : ""}`,
    `op een bed van 256 mm: ${bed ? `ja, bocht van ${bed.hoek} graden per gewricht, kleinste ruimte ${opBed!.clearance?.toFixed(3)} mm` : "nee"}`,
    `draaien: ${d.geraakt} van ${d.standen} standen raken ${[...d.paren].join("; ")}, kleinste ruimte ${d.kleinst.toFixed(3)} mm (${d.waar})`,
    `steun: ${st.fout} lagen steken te ver uit, ${st.plekken.slice(0, 6).map((p) => `${p.vlak.toFixed(2)} mm2 ${p.waar}`).join("; ")}`,
    `uittrekken: ${t.los} van ${s.assen.length * 78} pogingen kwam los, meeste speling ${t.verst.toFixed(1)} mm`,
  ].join("\n"));
}
process.exitCode = allesGoed ? 0 : 1;
