/* Widgets für Kapitel 8 (Grundlage: agrar.js): mulchbild (Toleranz und Kennzahl), regelkreis (Verstärkung und Verzögerung), pareto (Zielkonflikt) */
(function () {
  const { DE, t, zahl, schirm, regler, werte, bei, zufall, normal } = window.AGR;

  function mulchbild(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1100 330"></svg><div class="k1-leiste" style="justify-content:center;font-size:20px"></div><div class="k1-fazit" style="text-align:center;font-size:21px"></div>`;
    root.querySelector('.k1-leiste').innerHTML = regler([[t('Sollhöhe', 'Target height'), 'cm', 3, 12, .5, 6, 1], [t('Toleranz ±', 'Tolerance ±'), 'cm', .5, 5, .5, 1.5, 1]]).replace(/<input/g, '<input style="width:240px"');
    const z = normal(zufall(17)), H = [...Array(210)].map((_, i) => 6.3 + .9 * Math.sin(i / 19) + z() * .42 + 9 * Math.exp(-(((i - 78) / 5.5) ** 4)) + 5.5 * Math.exp(-(((i - 160) / 3.5) ** 4))), X = i => 60 + i * 4.9, Y = h => 280 - h * 15;
    bei(root, () => {
      const [s, o] = werte(root), gut = H.filter(h => Math.abs(h - s) <= o).length / H.length, hoch = H.filter(h => h > s + o).length / H.length;
      root.querySelector('svg').innerHTML = `<rect x="60" y="${Y(s + o)}" width="1029" height="${2 * o * 15}" fill="#1f9d6b" opacity=".18"/><path d="M60 ${Y(s)}H1089" stroke="#1f9d6b" stroke-width="3" stroke-dasharray="10 7"/><rect x="60" y="280" width="1029" height="16" fill="#B79A78"/>${H.map((h, i) => `<path d="M${X(i)} 280V${Y(h).toFixed(1)}" stroke="${Math.abs(h - s) <= o ? '#4E9A4B' : h > s ? '#D62728' : '#E67E22'}" stroke-width="3.4"/>`).join('')}<g font-size="16" fill="#555">${[0, 5, 10, 15].map(h => `<text x="50" y="${Y(h) + 5}" text-anchor="end">${h}</text>`).join('')}<text x="1089" y="320" text-anchor="end">${t('21 m Reihe, gemessen von der Kamera hinter dem Gerät', '21 m of row, measured by the camera behind the implement')}</text><text x="8" y="32">cm</text></g>`;
      root.querySelector('.k1-fazit').innerHTML = t(`In Ordnung: <b style="color:#12734c">${zahl(gut * 100)} %</b> · zu hoch: <b style="color:#D62728">${zahl(hoch * 100)} %</b> · zu tief: <b style="color:#B35C0C">${zahl((1 - gut - hoch) * 100)} %</b>`, `Within tolerance: <b style="color:#12734c">${zahl(gut * 100)}%</b> · too high: <b style="color:#D62728">${zahl(hoch * 100)}%</b> · too low: <b style="color:#B35C0C">${zahl((1 - gut - hoch) * 100)}%</b>`);
      root.dataset.kiState = t(`Sollhöhe ${zahl(s, 1)} cm ± ${zahl(o, 1)} cm. `, `Target ${zahl(s, 1)} cm ± ${zahl(o, 1)} cm. `) + root.querySelector('.k1-fazit').textContent;
    });
  }

  function regelkreis(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1100 340"></svg><div class="k1-leiste" style="justify-content:center;font-size:20px"></div><div class="k1-fazit" style="text-align:center;font-size:20px"></div>`;
    root.querySelector('.k1-leiste').innerHTML = regler([[t('Verstärkung', 'Gain'), '', 0, 4, .1, .8, 1], [t('Verzögerung der Messung', 'Measurement delay'), 's', 0, 3, .1, .4, 1]]).replace(/<input/g, '<input style="width:230px"');
    const X = s => 80 + s * 25, Y1 = a => 200 - (a - 20) * 4.1, Y2 = v => 325 - v * 14;
    bei(root, () => {
      const [k, d] = werte(root), dt = .05, n = 800, I = [], V = []; let v = 5, i = 40;
      for (let j = 0; j < n; j++) { const s = j * dt, w = s < 8 ? 1 : s < 26 ? 1.45 : .85; i += (40 * w * v / 5 - i) * dt / .5; I.push(i); const m = I[Math.max(0, j - Math.round(d / dt))]; v = Math.max(1, Math.min(8, v + k * (40 - m) / 40 * 2.2 * dt * 2)); V.push(v); }
      const p = (A, y) => A.map((a, j) => (j ? 'L' : 'M') + X(j * dt).toFixed(1) + ' ' + y(Math.min(a, 66)).toFixed(1)).join(''), sp = I.slice(360, 520), schw = Math.max(...sp) - Math.min(...sp), ein = I.slice(160, 520).findIndex((_, j) => I.slice(160 + j, 520).every(x => Math.abs(x - 40) < 2));
      const u = k < .05 ? t('Ohne Regelung bleibt die Last zu hoch.', 'Without control the load stays too high.') : schw > 6 ? t('<b style="color:#D62728">Der Regler schaukelt sich auf.</b> Er reagiert zu stark auf veraltete Werte.', '<b style="color:#D62728">The controller oscillates.</b> It reacts too strongly to outdated values.') : ein < 0 || ein * dt > 9 ? t('<b style="color:#B35C0C">Zu träge.</b> Die Überlast dauert lange an.', '<b style="color:#B35C0C">Too sluggish.</b> The overload lasts a long time.') : t(`<b style="color:#12734c">Gut eingestellt.</b> Nach ${zahl(ein * dt, 1)} s ist die Last wieder normal.`, `<b style="color:#12734c">Well tuned.</b> The load is back to normal after ${zahl(ein * dt, 1)} s.`);
      root.querySelector('svg').innerHTML = `<rect x="${X(8)}" y="8" width="${X(26) - X(8)}" height="320" fill="#4E9A4B" opacity=".14"/><text x="${X(17)}" y="28" text-anchor="middle" font-size="18" font-weight="bold" fill="#2d6b2b">${t('dichtes Gras', 'dense grass')}</text><path d="M80 ${Y1(40)}H1080" stroke="#D62728" stroke-width="2.5" stroke-dasharray="9 7"/><text x="1080" y="${Y1(40) - 8}" text-anchor="end" font-size="17" fill="#D62728">${t('Ziel 40 A', 'target 40 A')}</text><path d="M80 205H1080M80 325H1080" stroke="#aaa" stroke-width="1.5"/><path d="${p(I, Y1)}" fill="none" stroke="#E67E22" stroke-width="4.5"/><path d="${p(V, Y2)}" fill="none" stroke="#2F6FDF" stroke-width="4"/><g font-size="18" font-weight="bold"><text x="4" y="110" fill="#C2640F">${t('Strom', 'Current')}</text><text x="4" y="280" fill="#2F6FDF">${t('Tempo', 'Speed')}</text></g>`;
      root.querySelector('.k1-fazit').innerHTML = u; root.dataset.kiState = t(`Regelkreis: Verstärkung ${zahl(k, 1)}, Verzögerung ${zahl(d, 1)} s. `, `Control loop: gain ${zahl(k, 1)}, delay ${zahl(d, 1)} s. `) + root.querySelector('.k1-fazit').textContent;
    });
  }

  function pareto(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 340px;gap:26px;align-items:center"><svg viewBox="0 0 760 420"></svg><div><div class="k1-kar" style="display:grid;gap:10px"></div><div class="erg" style="font-size:20px;margin-top:14px;line-height:1.5"></div></div></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Tempo', 'Speed'), 'km/h', 1, 9, .5, 7, 1], [t('Drehzahl', 'Rotor speed'), '%', 50, 100, 5, 65]]).replace(/<label>/g, '<label style="grid-template-columns:90px 1fr 82px">');
    const f = (v, n) => { const l = v / 5 * (100 / n) ** 1.4; return [v * .15, 100 / (1 + Math.exp((l - 1.75) * 3.1)) * (1 - .0004 * (100 - n)), 1 + .3 * v + 2.4 * (n / 100) ** 2.2 + .28 * v * (n / 100)]; }, A = []; for (let v = 1; v <= 9; v += .5) for (let n = 50; n <= 100; n += 5) A.push([v, n, ...f(v, n)]);
    const F = A.filter(a => !A.some(b => b[2] >= a[2] && b[3] >= a[3] && (b[2] > a[2] || b[3] > a[3]))).sort((a, b) => a[2] - b[2]), X = h => 70 + h / 1.45 * 670, Y = q => 365 - q * 3.35;
    bei(root, () => {
      const [v, n] = werte(root), [ha, q, kw] = f(v, n), vorn = F.some(a => a[0] === v && a[1] === n);
      root.querySelector('svg').innerHTML = `${[0, 25, 50, 75, 100].map(y => `<path d="M70 ${Y(y)}H740" stroke="#e3e8ec"/><text x="62" y="${Y(y) + 5}" text-anchor="end" font-size="16">${y}</text>`).join('')}${[0, .5, 1].map(x => `<text x="${X(x)}" y="388" text-anchor="middle" font-size="16">${zahl(x, 1)}</text>`).join('')}<path d="M70 20V365H740" fill="none" stroke="#777" stroke-width="2"/><text x="405" y="413" text-anchor="middle" font-size="18">${t('Flächenleistung (ha/h)', 'area capacity (ha/h)')}</text><text transform="translate(18 190) rotate(-90)" text-anchor="middle" font-size="18">${t('Mulchqualität (%)', 'mulching quality (%)')}</text>
        ${A.map(a => `<circle cx="${X(a[2])}" cy="${Y(a[3])}" r="4.5" fill="#9fb3c8" opacity=".75"/>`).join('')}<path d="${F.map((a, i) => (i ? 'L' : 'M') + X(a[2]) + ' ' + Y(a[3])).join('')}" fill="none" stroke="#1f9d6b" stroke-width="5"/><text x="${X(1.02)}" y="${Y(97)}" font-size="18" font-weight="bold" fill="#12734c">${t('Pareto-Front', 'Pareto front')}</text><circle cx="${X(ha)}" cy="${Y(q)}" r="13" fill="${vorn ? '#1f9d6b' : '#D62728'}" stroke="#fff" stroke-width="4"/>`;
      root.querySelector('.erg').innerHTML = `${t('Fläche', 'Area')}: <b>${zahl(ha, 2)} ha/h</b><br>${t('Qualität', 'Quality')}: <b>${zahl(q)} %</b><br>${t('Energie', 'Energy')}: <b>${zahl(kw / ha, 1)} kWh/ha</b><br><span style="color:${vorn ? '#12734c' : '#D62728'}">${vorn ? t('Auf der Front: Mehr von einem kostet das andere.', 'On the front: more of one costs the other.') : t('Hier geht noch beides besser.', 'Both can still be improved here.')}</span>`;
      root.dataset.kiState = `${zahl(v, 1)} km/h, ${n} % → ${zahl(ha, 2)} ha/h, ${t('Qualität', 'quality')} ${zahl(q)} %, ${zahl(kw / ha, 1)} kWh/ha; ${vorn ? t('auf der Pareto-Front', 'on the Pareto front') : t('nicht auf der Pareto-Front', 'not on the Pareto front')}`;
    });
  }
  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { mulchbild, regelkreis, pareto });
})();
