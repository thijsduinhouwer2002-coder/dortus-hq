import type { Exporter } from "./model";
import { stlExporter } from "./export/stl";
import type { Shape } from "./ui/contract";
import * as fake from "./ui/fake";

export const shape: Shape = fake;
export const exporters: Exporter[] = [stlExporter];
