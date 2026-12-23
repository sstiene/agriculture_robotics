/* Widgets für Kapitel 7 (Grundlage: agrar.js): suchspiel (Unkraut finden), schwelle (Entscheidungsschwelle), latenz (Vorlauf Kamera-Werkzeug) */
(function () {
  const { DE, t, zahl, schirm, regler, werte, bei, zufall, normal } = window.AGR;

  function suchspiel(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1100 370" style="border-radius:10px"></svg><div class="k1-leiste" style="font-size:20px"><button type="button" class="haupt los">${t('Auswerten', 'Check')}</button><button type="button" class="neu">${t('Neues Bild', 'New image')}</button><span class="k1-fazit"></span></div><input type="hidden" class="w" value=""><input type="hidden" class="s" value="1"><input type="hidden" class="off" value="">`;
    const $ = c => root.querySelector(c), svg = $('svg'); let P = [], start = 0;
    const blatt = (n, l, b, z) => [...Array(n)].map((_, i) => `<path transform="rotate(${360 / n * i})" d="${z ? `M0 0C${l * .3} ${-b} ${l * .45} ${-b * .5} ${l * .6} ${-b * .95}C${l * .75} ${-b * .5} ${l * .9} ${-b * .5} ${l} 0C${l * .9} ${b * .5} ${l * .75} ${b * .5} ${l * .6} ${b * .95}C${l * .45} ${b * .5} ${l * .3} ${b} 0 0Z` : `M0 0C${l * .3} ${-b} ${l * .8} ${-b} ${l} 0C${l * .8} ${b} ${l * .3} ${b} 0 0Z`}"/>`).join('');
    function zeigen() {
      const r = zufall(+$('.s').value * 37 + 9), G = new Set($('.w').value.split(',').filter(Boolean).map(Number)), off = $('.off').value; P = [];
      for (let y = 0; y < 3; y++) for (let x = 0; x < 9; x++) { const k = r() < .36; P.push({ x: 65 + x * 121 + (r() - .5) * 46, y: 68 + y * 118 + (r() - .5) * 34, k, w: r() * 360, g: .8 + r() * .45, h: 105 + r() * 26, l: 27 + r() * 11 }); }
      svg.innerHTML = `<rect width="1100" height="370" fill="#B99F7F"/>${[...Array(150)].map(() => `<circle cx="${(r() * 1100).toFixed(0)}" cy="${(r() * 370).toFixed(0)}" r="${(1 + r() * 4).toFixed(1)}" fill="#8d7558" opacity=".5"/>`).join('')}` + P.map((p, i) => { const an = G.has(i), rg = off ? (an && p.k ? '#1f9d6b' : an ? '#D62728' : p.k ? '#F0B400' : '') : an ? '#fff' : '';
        return `<g data-i="${i}" transform="translate(${p.x} ${p.y})" style="cursor:pointer"><circle r="50" fill="#fff" fill-opacity="${an ? .25 : 0}" stroke="${rg || 'none'}" stroke-width="5"/><g transform="rotate(${p.w}) scale(${p.g})" fill="hsl(${p.h} 42% ${p.l}%)" stroke="hsl(${p.h} 45% ${p.l - 9}%)" stroke-width="1">${p.k ? blatt(5, 36, 9.5, true) : blatt(5, 37, 10, false)}</g></g>`; }).join('');
      if (off) { const n = P.filter(p => p.k).length, tp = [...G].filter(i => P[i].k).length, fp = G.size - tp;
        $('.k1-fazit').innerHTML = t(`Unkraut gefunden: <b style="color:#12734c">${tp} von ${n}</b> · Kultur verwechselt: <b style="color:#D62728">${fp}</b>${start ? ` · ${zahl(+off, 0)} s` : ''}. Unkraut hat gebuchtete Blätter.`, `Weeds found: <b style="color:#12734c">${tp} of ${n}</b> · crops confused: <b style="color:#D62728">${fp}</b>${start ? ` · ${zahl(+off, 0)} s` : ''}. Weeds have lobed leaves.`); }
      else $('.k1-fazit').textContent = t('Klicken Sie das Unkraut an.', 'Click on the weeds.');
      root.dataset.kiState = t('Suchspiel: Unkraut mit gebuchteten Blättern zwischen Kulturpflanzen mit glatten Blättern finden. ', 'Search game: find weeds with lobed leaves among crop plants with smooth leaves. ') + $('.k1-fazit').textContent;
    }
    svg.addEventListener('click', e => { const g = e.target.closest('[data-i]'); if (!g || $('.off').value) return; if (!start) start = Date.now(); const G = new Set($('.w').value.split(',').filter(Boolean)); G.has(g.dataset.i) ? G.delete(g.dataset.i) : G.add(g.dataset.i); $('.w').value = [...G].join(','); zeigen(); });
    $('.los').addEventListener('click', () => { $('.off').value = String(start ? Math.max(1, Math.round((Date.now() - start) / 1000)) : 1); zeigen(); });
    $('.neu').addEventListener('click', () => { $('.s').value = +$('.s').value + 1; $('.w').value = $('.off').value = ''; start = 0; zeigen(); });
    root.addEventListener('change', zeigen); zeigen();
  }

  function schwelle(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1100 285"></svg><div class="k1-leiste" style="justify-content:center;font-size:20px"></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:10px;text-align:center;font-size:20px"><div class="a k1-kar"></div><div class="b k1-kar"></div></div>`;
    root.querySelector('.k1-leiste').innerHTML = regler([[t('Hacken ab Unkraut-Wahrscheinlichkeit', 'Hoe from weed probability'), '%', 5, 95, 1, 50]]).replace('<input', '<input style="width:380px"');
    const r = zufall(21), z = normal(r), k = x => Math.max(.01, Math.min(.99, x)), K = [...Array(200)].map(() => k(.27 + z() * .14)), U = [...Array(200)].map(() => k(.70 + z() * .16)), X = x => 40 + x * 1020;
    const punkte = (A, y, f, an) => { const h = {}; return A.map(v => { const b = Math.round(v * 60); h[b] = (h[b] || 0) + 1; return `<circle cx="${X(b / 60)}" cy="${y - (h[b] - 1) * 8.2}" r="4.2" fill="${f}" opacity="${an(v) ? 1 : .3}"/>`; }).join(''); };
    bei(root, () => {
      const s = werte(root)[0] / 100, sch = K.filter(v => v >= s).length, ue = U.filter(v => v < s).length;
      root.querySelector('svg').innerHTML = `<rect x="${X(s)}" y="8" width="${X(1) - X(s)}" height="255" fill="#C2640F" opacity=".1"/><path d="M${X(s)} 5V265" stroke="#C2640F" stroke-width="4"/><text x="${s > .82 ? X(s) - 10 : X(s) + 10}" y="27" text-anchor="${s > .82 ? 'end' : 'start'}" font-size="19" font-weight="bold" fill="#C2640F">${t('Messer hackt →', 'blade hoes →')}</text>${punkte(K, 122, '#1f9d6b', v => v >= s)}${punkte(U, 254, '#B5482A', v => v >= s)}<path d="M40 130H1060M40 262H1060" stroke="#999" stroke-width="1.5"/><g font-size="19" font-weight="bold"><text x="1060" y="122" text-anchor="end" fill="#12734c">${t('200 Kulturpflanzen', '200 crop plants')}</text><text x="44" y="254" fill="#B5482A">${t('200 Unkräuter', '200 weeds')}</text></g><g font-size="16" fill="#555"><text x="40" y="282">${t('sicher Kultur', 'surely crop')}</text><text x="1060" y="282" text-anchor="end">${t('sicher Unkraut', 'surely weed')}</text></g>`;
      root.querySelector('.a').innerHTML = `${t('Kulturpflanzen beschädigt', 'Crop plants damaged')}<br><b style="font-size:32px;color:#D62728">${zahl(sch / 2, 1)} %</b>`; root.querySelector('.b').innerHTML = `${t('Unkraut übersehen', 'Weeds missed')}<br><b style="font-size:32px;color:#B5482A">${zahl(ue / 2, 1)} %</b>`;
      root.dataset.kiState = t(`Schwelle ${zahl(s * 100)} %: ${zahl(sch / 2, 1)} % Kultur beschädigt, ${zahl(ue / 2, 1)} % Unkraut übersehen`, `Threshold ${zahl(s * 100)}%: ${zahl(sch / 2, 1)}% crop damaged, ${zahl(ue / 2, 1)}% weeds missed`);
    });
  }

  function latenz(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1100 330"></svg><div class="k1-leiste" style="justify-content:center;font-size:20px"></div><div class="k1-fazit" style="text-align:center;font-size:21px"></div>`;
    root.querySelector('.k1-leiste').innerHTML = regler([[t('Tempo', 'Speed'), 'km/h', 1, 15, 1, 5], [t('Bild und Erkennung', 'Image and detection'), 'ms', 20, 400, 10, 80], [t('Aktor', 'Actuator'), 'ms', 10, 200, 10, 60], [t('Kamera bis Werkzeug', 'Camera to tool'), 'cm', 10, 150, 5, 60]]).replace(/<input/g, '<input style="width:112px"');
    bei(root, () => {
      const [v, a, b, d] = werte(root), T = a + b, w = v / 3.6 * T / 10, ok = w <= d, S = 4.2, kx = 900, wx = kx - d * S, px = kx - w * S;
      root.querySelector('svg').innerHTML = `<rect y="238" width="1100" height="22" fill="#B79A78"/><rect x="${wx - 45}" y="72" width="${kx - wx + 90}" height="42" rx="9" fill="#DCE6F5" stroke="#2F6FDF" stroke-width="3"/><path d="M935 93h105m-14 -10l14 10l-14 10" stroke="#444" stroke-width="4" fill="none"/>
        <rect x="${kx - 17}" y="114" width="34" height="24" fill="#222"/><polygon points="${kx},136 ${kx - 40},238 ${kx + 40},238" fill="#00B0F0" opacity=".25"/><text x="${kx}" y="58" text-anchor="middle" font-size="18" font-weight="bold">${t('Kamera', 'Camera')}</text>
        <path d="M${wx} 114V225" stroke="#C2640F" stroke-width="8"/><path d="M${wx - 24} 240L${wx} 214L${wx + 24} 240Z" fill="#C2640F"/><text x="${wx}" y="58" text-anchor="middle" font-size="18" font-weight="bold" fill="#C2640F">${t('Werkzeug', 'Tool')}</text>
        <g transform="translate(${kx} 238)" opacity=".3"><path d="M0 0L-13 -22M0 0L13 -22M0 0V-28" stroke="#B5482A" stroke-width="5"/></g><g transform="translate(${px} 238)"><path d="M0 0L-13 -22M0 0L13 -22M0 0V-28" stroke="${ok ? '#1f9d6b' : '#D62728'}" stroke-width="5"/></g>
        <path d="M${kx} 282H${Math.max(4, px)}" stroke="${ok ? '#1f9d6b' : '#D62728'}" stroke-width="5"/><path d="M${kx} 272V292M${Math.max(4, px)} 272V292" stroke="${ok ? '#1f9d6b' : '#D62728'}" stroke-width="4"/><text x="${(kx + Math.max(4, px)) / 2}" y="316" text-anchor="middle" font-size="21" font-weight="bold" fill="${ok ? '#12734c' : '#D62728'}">${zahl(w)} cm ${t(`in ${T} ms`, `in ${T} ms`)}</text>`;
      root.querySelector('.k1-fazit').innerHTML = ok ? t(`<b style="color:#12734c">Trifft.</b> Es bleiben ${zahl(d - w)} cm Reserve, das Werkzeug wartet ${zahl((d - w) / (v / 3.6) * 10)} ms.`, `<b style="color:#12734c">Hit.</b> ${zahl(d - w)} cm in reserve; the tool waits ${zahl((d - w) / (v / 3.6) * 10)} ms.`) : t(`<b style="color:#D62728">Zu spät.</b> Die Pflanze ist schon ${zahl(w - d)} cm hinter dem Werkzeug.`, `<b style="color:#D62728">Too late.</b> The plant is already ${zahl(w - d)} cm behind the tool.`);
      root.dataset.kiState = `${v} km/h, ${T} ms ${t('Latenz', 'latency')} → ${zahl(w)} cm; ${t('Abstand', 'distance')} ${d} cm. ` + root.querySelector('.k1-fazit').textContent;
    });
  }
  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { suchspiel, schwelle, latenz });
})();
