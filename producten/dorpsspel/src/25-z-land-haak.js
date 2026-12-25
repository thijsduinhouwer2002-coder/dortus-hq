// Hangt het landschap aan het spel: wat E doet buiten, en de tik terwijl je loopt.
(() => { const R = D.reis, { kansen, stap } = R; R.kansen = k => { kansen(k); D.land.kansen(k); }; R.stap = dt => { D.land.stap(dt); return stap(dt); }; })();
