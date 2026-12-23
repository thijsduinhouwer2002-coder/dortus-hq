import "./ui/style.css";
import { kern } from "./kern";
import { startApp } from "./ui/app";

startApp(document.querySelector<HTMLElement>("#app")!, kern);
