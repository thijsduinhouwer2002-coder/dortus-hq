import { defineConfig } from "vitest/config";

// Eigen bestandsnaam, zodat de gewone tests van het programma deze trage browsertests niet meenemen.
export default defineConfig({
  test: { root: import.meta.dirname, include: ["*.gebruiker.ts"], testTimeout: 90_000, hookTimeout: 60_000, sequence: { concurrent: true }, maxConcurrency: 3 },
});
