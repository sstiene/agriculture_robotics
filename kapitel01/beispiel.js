/* Beispiel-Widget des Vorlagen-Kapitels – zeigt, wie ein eigenes Widget aufgebaut ist und sich anmeldet.
 * Einbinden im Markdown:  ::: {.nn-widget data-widget="beispiel" data-start="40"}
 *                         :::
 * Regeln (siehe AGENTS.md, Abschnitt 5): reines JavaScript ohne externe Bibliotheken, zweisprachig über
 * document.documentElement.lang, Zustand in Formularelementen (wird in der Lernsession gespeichert),
 * Zustand als Text in data-ki-state (geht an den KI-Tutor), Tastatureingaben von reveal.js abschirmen.
 */
(function () {
  const DE = (document.documentElement.lang || 'de').startsWith('de');
  const T = DE ? { label: 'Wert', hint: 'Schieberegler bewegen – der KI-Tutor sieht den aktuellen Wert.', low: 'niedrig', mid: 'mittel', high: 'hoch' }
               : { label: 'Value', hint: 'Move the slider – the AI tutor sees the current value.', low: 'low', mid: 'medium', high: 'high' };

  function beispiel(root) {
    const start = Math.max(0, Math.min(100, +(root.dataset.start || 40)));
    root.innerHTML =
      `<div style="max-width:560px;margin:0 auto;font-family:Arial,'Liberation Sans',sans-serif;text-align:left">
         <label style="display:flex;gap:12px;align-items:center;font-size:15px">${T.label}
           <input type="range" min="0" max="100" value="${start}" style="flex:1">
           <b class="bw-zahl" style="min-width:3.5em;text-align:right"></b></label>
         <div style="height:22px;background:#eef2f6;border-radius:11px;overflow:hidden;margin:10px 0 6px">
           <div class="bw-balken" style="height:100%;background:linear-gradient(90deg,#00B0F0,#6A4FC8);transition:width .2s"></div></div>
         <div style="font-size:13px;color:#5b6874">${T.hint}</div>
       </div>`;
    const inp = root.querySelector('input'), zahl = root.querySelector('.bw-zahl'), balken = root.querySelector('.bw-balken');
    function zeigen() {
      const v = +inp.value, stufe = v < 34 ? T.low : v < 67 ? T.mid : T.high;
      zahl.textContent = v; balken.style.width = v + '%';
      root.dataset.kiState = `${T.label}: ${v} (${stufe})`;
    }
    inp.addEventListener('input', zeigen);
    inp.addEventListener('keydown', e => e.stopPropagation());   // Pfeiltasten nicht an reveal.js weitergeben
    zeigen();
  }

  (window.NN_WIDGETS = window.NN_WIDGETS || {}).beispiel = beispiel;   // bei widgets.js anmelden
})();
