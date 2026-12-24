// Proefknop op het titelscherm: sla dag 1 en 2 over. Zet alles klaar zoals het is als je die gewoon gespeeld hebt.
(() => {
  const M = D.motor, { S, w, wie } = M;
  D.verder = () => {
    D.film.start(() => {}); D.film.klaar(); if (S.fase !== 'spel') D.begin();
    for (let n = 0; D.praatNu() && n < 90; n++) { D.praatNu().n = 999; D.doeE(); D.stap(1 / 30); }
    w.kapot.slice(0, 3).forEach(k => { k.gemaakt = true; k.ding.weg = false; Object.assign(k.ding, { c: k.heel, x: k.hx, y: k.hy }); if (k.lamp) k.lamp.uit = false; });
    S.lamp = 2; S.slijm = 5; S.schoon = true; S.gezakt = 1; S.kraam = ['plakplank', 'plakplank']; S.dekenweg = 1; S.dag = 3; S.ballon = []; S.fx = [];
    S.los = S.los.filter(d => d.id !== 'lantaarn'); S.los.filter(d => d.id === 'kip').forEach((d, i) => Object.assign(d, { x: w.hok[0] + w.hok[2] / 2 - 14 + i * 8, y: w.hok[1] + w.hok[3] / 2 - 6 + i % 2 * 12, dak: 0, bij: null, soort: null }));
    ['brief', 'weet', 'deken', 'spijkers', 'tien', 'avond'].forEach(k => { S.boek[k] = 1; }); Object.assign(wie.truus, { hart: 2 }); Object.assign(wie.kaat, { hart: 2 }); Object.assign(wie.mina, { hart: 2 }); Object.assign(wie.sjaan, { hart: 1 });
    M.wakker([['truus', 560, 440], ['bol', 528, 446], ['sjaan', 598, 446]], 560, 500); M.naar('rust7'); S.tijd = 520;
  };
  const k = document.getElementById('verderknop'); if (k) k.onclick = () => { M.klank.start(); k.blur(); document.getElementById('begin').hidden = true; D.verder(); };
})();
