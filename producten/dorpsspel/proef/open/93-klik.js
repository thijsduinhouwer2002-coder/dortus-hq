// Op de uitleg onderin ("E  open the hatch") mag je ook klikken: dat doet hetzelfde als de toets die ernaast staat. Test: test/ronde20.js
(() => {
  const tip = document.getElementById('tip'), druk = (soort, key) => dispatchEvent(new KeyboardEvent(soort, { key, bubbles: true }));
  tip.style.cursor = 'pointer'; tip.style.pointerEvents = 'auto';
  tip.addEventListener('pointerdown', e => {
    if (e.defaultPrevented || D.S.fase !== 'spel') return; let q = e.target.closest('kbd,span'); while (q && q.tagName !== 'KBD') q = q.previousElementSibling; q ||= tip.querySelector('kbd'); const k = q?.textContent.trim().toLowerCase();
    if (!/^[a-z]$/.test(k || '')) return; e.preventDefault(); e.stopPropagation(); druk('keydown', k); setTimeout(() => druk('keyup', k), 80);
  });
})();
