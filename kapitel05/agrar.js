/* Gemeinsame Grundlage der Widgets dieser Vorlesung (in allen Kapitelordnern identisch, vor den Kapitel-Widgets laden):
 * Stil (.k1, .kern), Hilfsfunktionen in window.AGR und das Widget "film" für eigene Kurzfilme:
 *   ::: {.nn-widget data-widget="film" data-film="videos/NAME.de" data-inhalt="…"}  ![…](videos/NAME.de.jpg)  :::
 * Der Film startet beim Aufrufen der Folie; im PDF und ohne JavaScript bleibt das Standbild. */
(function () {
  const DE = (document.documentElement.lang || 'de').startsWith('de');
  const t = (de, en) => DE ? de : en;
  const zahl = (x, n = 0) => x.toLocaleString(DE ? 'de-DE' : 'en-GB', { minimumFractionDigits: n, maximumFractionDigits: n });
  const DRUCK = /print-pdf/.test(location.search);
  const RUHIG = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const FARBE = { fahren: '#1f9d6b', arbeiten: '#C2640F', beobachten: '#8E44AD', organisieren: '#2F6FDF' };

  const css = document.createElement('style');
  css.textContent = `
  .k1 { font-family: Arial, "Liberation Sans", sans-serif; font-size: 19px; line-height: 1.3; color: #222; text-align: left; max-width: 1160px; margin: 0 auto; }
  .reveal .nn-widget.k1 { font-size: 19px; }
  .k1 button { font: inherit; cursor: pointer; border: 1.5px solid #b9c4ce; background: #fff; color: #222; border-radius: 8px; padding: 5px 12px; }
  .k1 button:hover { border-color: #0090C8; } .k1 button:focus-visible { outline: 3px solid #00B0F0; outline-offset: 1px; }
  .k1 .haupt { background: #0079A8; border-color: #0079A8; color: #fff; font-weight: bold; }
  .k1 b { font-weight: bold; }
  .k1-film { text-align: center; } .k1-film video, .k1-film img { width: 100%; max-width: 900px; height: auto; max-height: 450px; margin: 0 auto; display: block; border-radius: 8px; border: 1px solid #dde3e8; }
  .k1-zeilen { display: grid; grid-template-columns: 1fr 1fr; gap: 7px 26px; }
  .k1-zeile { display: flex; align-items: center; gap: 5px; border-bottom: 1px solid #e6eaee; padding-bottom: 7px; } .k1-zeile > span { flex: 1; }
  .k1-zeile button { width: 36px; padding: 4px 0; text-align: center; font-weight: bold; }
  .k1-leg { display: flex; gap: 22px; margin: 0 0 10px; font-weight: bold; } .k1-leg i { display: inline-block; font-style: normal; width: 26px; text-align: center; border-radius: 6px; color: #fff; margin-right: 7px; }
  .k1-balken { display: flex; height: 34px; border-radius: 8px; overflow: hidden; background: #eef1f4; margin-top: 12px; } .k1-balken div { display: grid; place-items: center; color: #fff; font-weight: bold; transition: width .3s; white-space: nowrap; overflow: hidden; }
  .k1-fazit { min-height: 1.4em; margin-top: 7px; }
  .k1-leiste { display: flex; gap: 22px; align-items: center; flex-wrap: wrap; margin-top: 8px; }
  .k1-leiste label { display: flex; gap: 8px; align-items: center; }
  .k1-spa { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
  .k1-kar { border: 1.5px solid #d5dce2; border-radius: 10px; padding: 10px 16px; } .k1-kar h4 { margin: 0 0 6px; font-size: 19px; font-family: inherit; }
  .k1-kar label { display: grid; grid-template-columns: 150px 1fr 80px; align-items: center; gap: 8px; margin: 3px 0; } .k1-kar output { text-align: right; font-weight: bold; }
  .k1-kar .gross { font-size: 27px; font-weight: bold; margin-top: 4px; }
  .k1-aut { display: grid; grid-template-columns: 480px 1fr; gap: 28px; align-items: start; }
  .k1-aut .chips { display: grid; gap: 6px; } .k1-aut .chips button { text-align: left; } .k1-aut .chips button.an { border-color: #0079A8; background: #EAF8FE; box-shadow: 0 0 0 2px #00B0F0; }
  .k1-aut .chips i { display: inline-grid; place-items: center; font-style: normal; font-weight: bold; width: 24px; height: 24px; border-radius: 50%; background: #27496d; color: #fff; margin-right: 8px; }
  .k1 svg { display: block; width: 100%; height: auto; } .k1 svg text { font-family: Arial, "Liberation Sans", sans-serif; }
  .k1 input[type=range] { accent-color: #0079A8; } .k1 canvas { display: block; width: 100%; height: auto; }
  .kern { font-weight: bold; text-align: center; color: #0B4F6C; background: #EAF8FE; border-radius: 8px; padding: .35em .8em; margin: .5em auto 0; }
  .reveal .kern { font-size: .8em; width: fit-content; max-width: 94%; } .kern p { margin: 0 !important; }
  .reveal .cell-output-display img { max-height: 400px; } .reveal .fig-h200 .cell-output-display img { max-height: 200px; } .reveal .fig-h340 .cell-output-display img { max-height: 340px; }
  .reveal section table { font-size: .74em; }
  @media (max-width: 760px) { .k1-zeilen, .k1-spa, .k1-aut { grid-template-columns: 1fr; } }`;
  document.head.append(css);

  const schirm = root => { root.classList.add('k1'); root.addEventListener('keydown', e => { if (e.key !== 'Escape') e.stopPropagation(); }); };
  // ruft an/aus auf, sobald das Element sichtbar wird (Folie aktiv bzw. im Skript ins Bild gescrollt)
  function sichtbar(el, an, aus) { new IntersectionObserver(es => es.forEach(e => (e.isIntersecting ? an : aus)()), { threshold: .5 }).observe(el); }

  function film(root) {
    schirm(root);
    const bild = root.querySelector('img'), alt = bild ? bild.alt : '', f = root.dataset.film;
    const inhalt = root.dataset.inhalt || alt;
    root.dataset.kiState = `${t('Kurzfilm auf der Folie', 'Short film on the slide')}: ${inhalt}`;
    if (DRUCK || !f) { root.classList.add('k1-film'); return; }          // im PDF bleibt das Standbild
    const v = document.createElement('video');
    Object.assign(v, { src: f + '.mp4', poster: bild ? bild.src : f + '.jpg', muted: true, playsInline: true, controls: true, preload: 'metadata' });
    v.setAttribute('aria-label', inhalt);
    root.replaceChildren(v); root.classList.add('k1-film');
    if (!RUHIG) sichtbar(v, () => { v.currentTime = 0; v.play().catch(() => {}); }, () => v.pause());
  }

  // Schieberegler-Zeile: [name, einheit, min, max, schritt, start, nachkommastellen]
  const regler = R => R.map(([n, e, mi, ma, st, v, k = 0]) => `<label>${n} <input type="range" min="${mi}" max="${ma}" step="${st}" value="${v}" data-e="${e}" data-k="${k}" aria-label="${n}"> <output></output></label>`).join('');
  const werte = root => [...root.querySelectorAll('input[type=range]')].map(i => { const o = i.parentNode.querySelector('output'); if (o) o.textContent = `${zahl(+i.value, +i.dataset.k)} ${i.dataset.e}`; return +i.value; });
  const bei = (root, f) => { root.addEventListener('input', f); root.addEventListener('change', f); f(); };
  // Zufallszahlen mit festem Startwert, damit alle dasselbe Bild sehen
  const zufall = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let x = Math.imul(s ^ s >>> 15, 1 | s); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; };
  const normal = r => () => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r());
  /* Zuordnungsaufgabe: kat = [[Name, Farbe], …], auf = [[Text, richtige Kategorie, Begründung], …], fazit(richtig, n) -> Text */
  function zuordnen(root, kat, auf, fazit) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;gap:8px">${auf.map(([a], i) => `<div class="zo" style="display:grid;grid-template-columns:1fr auto;gap:16px;align-items:center;border-bottom:1px solid #e6eaee;padding-bottom:8px"><div><div style="font-size:20px">${a}</div><div class="gr" style="font-size:16px;color:#555"></div></div><div style="display:flex;gap:6px">${kat.map(([n], j) => `<button type="button" data-j="${j}">${n}</button>`).join('')}</div><input type="hidden" value=""></div>`).join('')}</div>
      <div class="k1-leiste"><button type="button" class="haupt los">${t('Auflösen', 'Show solution')}</button><button type="button" class="neu">${t('Neu', 'Reset')}</button><span class="k1-fazit" style="font-size:19px"></span></div><input type="hidden" class="off" value="">`;
    const Z = [...root.querySelectorAll('.zo')], off = root.querySelector('.off');
    bei(root, function zeigen() {
      let gut = 0;
      Z.forEach((z, i) => { const v = z.querySelector('input').value, r = String(auf[i][1]); if (v === r) gut++;
        z.querySelectorAll('button').forEach(b => { const an = b.dataset.j === v, c = kat[+b.dataset.j][1]; b.style.background = an ? c : '#fff'; b.style.color = an ? '#fff' : '#333'; b.style.borderColor = an ? c : '#c9d1d8'; b.style.boxShadow = off.value && b.dataset.j === r ? '0 0 0 3px #12734c' : 'none'; b.setAttribute('aria-pressed', an); });
        z.querySelector('.gr').textContent = off.value ? auf[i][2] : ''; });
      root.querySelector('.k1-fazit').innerHTML = off.value ? fazit(gut, auf.length) : '';
      root.dataset.kiState = Z.map((z, i) => { const v = z.querySelector('input').value; return `${auf[i][0]} → ${v === '' ? '–' : kat[+v][0]}`; }).join('; ') + (off.value ? t('. Lösung angezeigt.', '. Solution shown.') : '');
    });
    root.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.j) b.closest('.zo').querySelector('input').value = b.dataset.j; else if (b.classList.contains('los')) off.value = '1'; else { off.value = ''; Z.forEach(z => z.querySelector('input').value = ''); } root.dispatchEvent(new Event('input')); });
  }
  window.AGR = { DE, t, zahl, DRUCK, RUHIG, FARBE, schirm, sichtbar, regler, werte, bei, zufall, normal, zuordnen };
  (window.NN_WIDGETS = window.NN_WIDGETS || {}).film = film;
})();
