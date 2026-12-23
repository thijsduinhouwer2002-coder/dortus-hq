import type { Keuze } from "./skelet";

/** Drie dieren en zes mengvormen. De nummers zijn de bestandsnamen van de plaatjes. */
export const negen: { nummer: number; keuze: Keuze; hoeken: (j: number, n: number) => number }[] = [];
const erbij = (nummer: number, keuze: Keuze, sterkte: number, golven: number, fase = 0) =>
  negen.push({ nummer, keuze, hoeken: (j, n) => sterkte * Math.sin((j / n) * golven * 2 * Math.PI + fase) });

erbij(1, { kop: "c", lengte: 14, ribben: 20, staart: "vin", vinnen: "vleugels" }, 11, 1, 0.6);
erbij(2, { kop: "b", lengte: 12, ribben: 18, staart: "vin", vinnen: "vinnen" }, 9, 1, 0.4);
erbij(3, { kop: "a", lengte: 22, ribben: 12, staart: "ratel", vinnen: "geen" }, 17, 1.5, 0.3);
erbij(4, { kop: "b", lengte: 14, ribben: 21, staart: "pijl", vinnen: "vleugels" }, 11, 1, 0.6);
erbij(5, { kop: "a", lengte: 15, ribben: 21, staart: "pijl", vinnen: "vleugels" }, 12, 1, 0.6);
erbij(6, { kop: "a", lengte: 12, ribben: 18, staart: "vin", vinnen: "vinnen" }, 9, 1, 0.4);
erbij(7, { kop: "c", lengte: 24, ribben: 12, staart: "ratel", vinnen: "geen" }, 17, 1.5, 0.3);
erbij(8, { kop: "c", lengte: 13, ribben: 17, staart: "pijl", vinnen: "vinnen" }, 10, 1, 0.4);
erbij(9, { kop: "b", lengte: 22, ribben: 12, staart: "ratel", vinnen: "geen" }, 17, 1.5, 0.3);
