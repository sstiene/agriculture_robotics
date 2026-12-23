/* Widgets für Kapitel 11 (Grundlage: agrar.js): kosten (Kosten je Hektar), flotte (Maschinen im Zeitfenster) */
(function () {
  const { DE, t, zahl, schirm, regler, werte, bei } = window.AGR;
  const spalte = h => h.replace(/<label>/g, '<label style="grid-template-columns:1fr 104px;gap:0 8px">').replace(/ (<input)/g, '</span>$1').replace(/(<label[^>]*>)/g, '$1<span style="grid-column:1/3">');

  function kosten(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:380px 1fr;gap:28px;align-items:center"><div class="k1-kar" style="display:grid;gap:8px"></div><svg viewBox="0 0 690 345"></svg></div><div class="k1-fazit" style="text-align:center;font-size:20px"></div>`;
    root.querySelector('.k1-kar').innerHTML = spalte(regler([[t('Kaufpreis', 'Purchase price'), t('Tsd. €', 'k€'), 20, 300, 5, 90], [t('Fläche im Jahr', 'Area per year'), 'ha', 20, 600, 10, 150], [t('Aufsicht, Anteil der Zeit', 'Supervision, share of time'), '%', 0, 100, 5, 20], [t('Lohnunternehmer verlangt', 'Contractor charges'), '€/ha', 30, 150, 5, 75]]));
    // Annahmen: 8 Jahre, 4 % Zins auf halben Wert, 5 % Wartung, 6 €/ha Energie, 0,5 ha/h, 25 €/h
    const F = p => p * 1000 * (1 / 8 + .02 + .05), V = s => 6 + s / 100 * 25 / .5;
    bei(root, () => {
      const [p, a, s, lu] = werte(root), k = F(p) / a + V(s), X = v => 62 + v / 600 * 608, Y = v => 285 - Math.min(v, 200) * 1.25, g = lu > V(s) ? F(p) / (lu - V(s)) : Infinity;
      let d = ''; for (let i = 20; i <= 600; i += 4) { const y = F(p) / i + V(s); if (y <= 200) d += (d ? 'L' : 'M') + X(i).toFixed(1) + ' ' + Y(y).toFixed(1); }
      root.querySelector('svg').innerHTML = `${g < 600 ? `<rect x="${X(g)}" y="35" width="${X(600) - X(g)}" height="250" fill="#1f9d6b" opacity=".12"/><text x="${g < 400 ? X(600) - 8 : X(g) - 8}" y="55" text-anchor="end" font-size="17" font-weight="bold" fill="#12734c">${t('Roboter günstiger', 'robot cheaper')}</text>` : ''}${[0, 50, 100, 150, 200].map(v => `<path d="M62 ${Y(v)}H670" stroke="#e3e8ec"/><text x="54" y="${Y(v) + 5}" text-anchor="end" font-size="16">${v}</text>`).join('')}${[0, 100, 200, 300, 400, 500, 600].map(v => `<text x="${X(v)}" y="307" text-anchor="middle" font-size="16">${v}</text>`).join('')}<path d="M62 ${Y(lu)}H670" stroke="#8E44AD" stroke-width="3.5" stroke-dasharray="10 7"/><text x="668" y="${Y(lu) + 21}" text-anchor="end" font-size="16" font-weight="bold" fill="#8E44AD">${t('Lohnunternehmer', 'contractor')}</text><path d="${d}" fill="none" stroke="#2F6FDF" stroke-width="4.5"/><path d="M62 35V285H670" fill="none" stroke="#777" stroke-width="2"/><circle cx="${X(a)}" cy="${Y(k)}" r="12" fill="${k <= lu ? '#1f9d6b' : '#D62728'}" stroke="#fff" stroke-width="3"/><text x="366" y="336" text-anchor="middle" font-size="18">${t('bearbeitete Fläche im Jahr (ha)', 'area worked per year (ha)')}</text><text x="6" y="20" font-size="17">${t('Kosten je Hektar (€)', 'cost per hectare (€)')}</text>`;
      root.querySelector('.k1-fazit').innerHTML = t(`Roboter: <b>${zahl(k)} €/ha</b>, davon Maschine ${zahl(F(p) / a)}, Energie 6, Aufsicht ${zahl(V(s) - 6)}. `, `Robot: <b>${zahl(k)} €/ha</b>, of which machine ${zahl(F(p) / a)}, energy 6, supervision ${zahl(V(s) - 6)}. `) + (g === Infinity ? t('<b style="color:#D62728">So wird er nie günstiger.</b>', '<b style="color:#D62728">Like this it never becomes cheaper.</b>') : t(`Günstiger ab <b>${zahl(g)} ha</b> im Jahr.`, `Cheaper from <b>${zahl(g)} ha</b> per year.`));
      root.dataset.kiState = t(`Kaufpreis ${p} Tsd. €, ${a} ha/Jahr, Aufsicht ${s} %, Lohnunternehmer ${lu} €/ha. `, `Price ${p} k€, ${a} ha/year, supervision ${s}%, contractor ${lu} €/ha. `) + root.querySelector('.k1-fazit').textContent;
    });
  }

  function flotte(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:380px 1fr;gap:28px;align-items:center"><div class="k1-kar" style="display:grid;gap:8px"></div><svg viewBox="0 0 690 330"></svg></div><div class="k1-fazit" style="text-align:center;font-size:21px"></div>`;
    root.querySelector('.k1-kar').innerHTML = spalte(regler([[t('Fläche', 'Area'), 'ha', 5, 200, 5, 100], [t('Zeitfenster', 'Time window'), t('Tage', 'days'), 1, 14, 1, 5], [t('Einsatz je Tag', 'Operation per day'), 'h', 6, 22, 1, 10], [t('Leistung je Maschine', 'Output per machine'), 'ha/h', .2, 3, .1, .5, 1]]));
    bei(root, () => {
      const [a, d, h, q] = werte(root), roh = a / (d * h * q), n = Math.ceil(roh - 1e-9), z = Math.min(n, 40), sp = n <= 10 ? 5 : n <= 24 ? 8 : 10, b = 660 / sp, m = Math.min(b / 110, 1.05), zh = 62 * m + 8;
      root.querySelector('svg').innerHTML = `<rect width="690" height="330" rx="10" fill="#EAF4E4"/>${[...Array(z)].map((_, i) => `<g transform="translate(${15 + (i % sp) * b + (b - 100 * m) / 2} ${26 + Math.floor(i / sp) * zh}) scale(${m})"><rect x="0" y="6" width="16" height="42" fill="#E67E22"/><rect x="20" y="10" width="72" height="34" rx="7" fill="#2F6FDF"/><path d="M62 18L76 27L62 36Z" fill="#fff"/><g fill="#222"><rect x="26" y="3" width="18" height="7"/><rect x="64" y="3" width="18" height="7"/><rect x="26" y="44" width="18" height="7"/><rect x="64" y="44" width="18" height="7"/></g></g>`).join('')}<rect x="0" y="286" width="690" height="44" rx="10" fill="#fff" opacity=".85"/><text x="345" y="315" text-anchor="middle" font-size="19">${zahl(a)} ha : (${zahl(d)} ${t('Tage', 'days')} · ${zahl(h)} h · ${zahl(q, 1)} ha/h) = <tspan font-weight="bold">${zahl(roh, 1)}</tspan></text>`;
      root.querySelector('.k1-fazit').innerHTML = t(`Nötig: <b>${n} ${n === 1 ? 'Maschine' : 'Maschinen'}</b>${n > 40 ? ' (40 gezeichnet)' : ''}. Auslastung im Zeitfenster: <b>${zahl(roh / n * 100)} %</b>.`, `Required: <b>${n} ${n === 1 ? 'machine' : 'machines'}</b>${n > 40 ? ' (40 drawn)' : ''}. Utilisation in the window: <b>${zahl(roh / n * 100)}%</b>.`);
      root.dataset.kiState = `${a} ha, ${d} ${t('Tage', 'days')}, ${h} h, ${zahl(q, 1)} ha/h. ` + root.querySelector('.k1-fazit').textContent;
    });
  }
  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { kosten, flotte });
})();
