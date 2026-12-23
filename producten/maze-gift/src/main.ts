import "@fontsource-variable/bricolage-grotesque/index.css";
import "./ui/style.css";
import { exporters, shape } from "./registry";
import { startApp } from "./ui/app";

void startApp(document.querySelector<HTMLElement>("#app")!, shape, exporters);
