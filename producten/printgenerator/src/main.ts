import "./ui/style.css";
import { exporters, generators } from "./registry";
import { startApp } from "./ui/app";

startApp(document.querySelector<HTMLElement>("#app")!, generators, exporters);
