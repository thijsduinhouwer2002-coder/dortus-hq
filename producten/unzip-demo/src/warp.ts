/**
 * Zo gaat het model open. De rits loopt van boven naar beneden over de voorkant (de lijn x = 0, z > middellijn).
 * Boven de schuiver schuiven de twee helften om de middellijn naar achteren en krult de rand naar buiten.
 * Dezelfde rekenregel staat hieronder ook voor de videokaart: GLSL. Verander je de een, verander dan de ander.
 */
export interface Opening {
  /** Hoogte van de schuiver. */
  slider: number;
  /** Hoe ver de randen openwijken, in radialen. */
  angle: number;
  /** Hoe breed het gat hooguit wordt, gemeten langs het oppervlak. */
  reach: number;
  /** Hoe snel het gat breder wordt achter de schuiver. */
  ramp: number;
  /** Hoe ver de rand naar buiten krult. */
  curl: number;
}

export type Vec3 = [number, number, number];
/** Achter deze hoek beweegt het model niet mee. */
const STILL = 2.5;
const CURL_WIDTH = 0.16;

/** 0 = dicht, 1 = helemaal open. */
export const openness = (y: number, o: Opening): number => (y <= o.slider ? 0 : 1 - Math.exp(-(y - o.slider) / o.ramp));

/** `side` is de kant van de rits (-1 of 1), `axis` de z van de middellijn op deze hoogte. */
export function warp(p: Vec3, side: number, axis: number, o: Opening): Vec3 {
  const open = openness(p[1], o);
  if (open === 0) return [...p];
  const across = p[0] * side, along = p[2] - axis;
  const r = Math.hypot(across, along);
  let phi = Math.atan2(across, along);
  // Een punt net over de lijn (dikte van de stof) hoort nog bij deze kant.
  if (phi < -1.6) phi += 2 * Math.PI;
  const push = open * o.reach / (r + o.reach / o.angle);
  const edge = Math.exp(-Math.max(phi, 0) * r / CURL_WIDTH);
  const turned = phi < STILL ? phi + push * (1 - Math.max(phi, 0) / STILL) : phi;
  const far = r + o.curl * open * edge;
  return [side * Math.sin(turned) * far, p[1] - 0.35 * o.curl * open * open * edge, axis + Math.cos(turned) * far];
}

export const GLSL = /* glsl */ `
uniform float uSlider, uAngle, uReach, uRamp, uCurl;
vec3 unzip(vec3 p, float side, float axis) {
  float open = p.y <= uSlider ? 0.0 : 1.0 - exp(-(p.y - uSlider) / uRamp);
  if (open == 0.0) return p;
  float across = p.x * side, along = p.z - axis;
  float r = length(vec2(across, along));
  // Precies op de lijn geven videokaarten verschillende antwoorden voor atan(0, min). Dus zelf invullen.
  float phi = abs(across) < 1e-5 ? (along < 0.0 ? 3.14159265 : 0.0) : atan(across, along);
  if (phi < -1.6) phi += 6.28318530718;
  float push = open * uReach / (r + uReach / uAngle);
  float edge = exp(-max(phi, 0.0) * r / ${CURL_WIDTH.toFixed(3)});
  float turned = phi < ${STILL.toFixed(3)} ? phi + push * (1.0 - max(phi, 0.0) / ${STILL.toFixed(3)}) : phi;
  float far = r + uCurl * open * edge;
  return vec3(side * sin(turned) * far, p.y - 0.35 * uCurl * open * open * edge, axis + cos(turned) * far);
}
`;
