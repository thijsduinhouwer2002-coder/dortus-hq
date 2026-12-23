import type { Exporter, Generator } from "./model";
import { twistPot } from "./ui/example";

/** Alles wat je op de pagina kunt kiezen. Een nieuw model of gewricht komt hier in de lijst. */
export const generators: Generator[] = [twistPot];

/** De downloadknoppen. Zolang de lijst leeg is, staan er geen knoppen op de pagina. */
export const exporters: Exporter[] = [];
