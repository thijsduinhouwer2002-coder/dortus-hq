import type { Exporter } from "../model";
import { stlExporter } from "./stl";
import { threeMfExporter } from "./threemf";

export { modelToStl } from "./stl";
export { modelToThreeMf } from "./threemf";

/** De downloadknoppen, 3MF eerst omdat daar de kleuren in zitten. */
export const fileExporters: Exporter[] = [threeMfExporter, stlExporter];
