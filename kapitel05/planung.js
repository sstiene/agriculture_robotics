/* Widgets für Kapitel 5 (Grundlage: agrar.js): bahnen (Bahnrichtung), wende (Reihenwechsel mit Hybrid A*, Daten: wende-daten.js), purepursuit (Vorausschau), stanley (zwei Regler im Vergleich), entscheiden (Reaktion auf Ereignisse) */
(function () {
  const { DE, t, zahl, DRUCK, schirm, regler, werte, bei, zuordnen } = window.AGR;

  function bahnen(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 330px;gap:26px;align-items:center"><svg viewBox="0 0 760 420"></svg><div><div class="k1-kar" style="display:grid;gap:10px"></div><div class="erg" style="font-size:21px;margin-top:14px;line-height:1.5"></div></div></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Bahnrichtung', 'Direction'), '°', 0, 175, 5, 90], [t('Arbeitsbreite', 'Width'), 'm', 3, 24, 1, 8]]).replace(/<label>/g, '<label style="grid-template-columns:120px 1fr 62px">');
    const F = [[10, 20], [150, 8], [172, 62], [96, 96], [22, 84]], S = 4.1, X = x => 20 + x * S, Y = y => 412 - y * S;
    const plan = (g, b) => { const a = g * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), Q = F.map(([x, y]) => [x * c + y * s, -x * s + y * c]), v = Q.map(q => q[1]), lo = Math.min(...v), hi = Math.max(...v), B = [];
      for (let y = lo + b / 2; y < hi; y += b) { const k = []; Q.forEach((p, i) => { const q = Q[(i + 1) % Q.length]; if ((p[1] - y) * (q[1] - y) < 0) k.push(p[0] + (y - p[1]) / (q[1] - p[1]) * (q[0] - p[0])); }); if (k.length === 2) { k.sort((m, n) => m - n); B.push([[k[0] * c - y * s, k[0] * s + y * c], [k[1] * c - y * s, k[1] * s + y * c]]); } }
      const weg = B.reduce((m, [p, q]) => m + Math.hypot(p[0] - q[0], p[1] - q[1]), 0), n = Math.max(0, B.length - 1); return { B, weg, n, min: weg / 1000 / 6 * 60 + n * .4 }; };
    bei(root, () => {
      const [g, b] = werte(root), p = plan(g, b); let best = 0, m = 1e9; for (let i = 0; i < 180; i += 5) { const q = plan(i, b); if (q.min < m) { m = q.min; best = i; } }
      let z = '', w = ''; p.B.forEach(([a, e], i) => { const [u, v] = i % 2 ? [e, a] : [a, e]; z += `<path d="M${X(u[0])} ${Y(u[1])}L${X(v[0])} ${Y(v[1])}" stroke="#1f9d6b" stroke-width="3"/>`; if (i) { const o = p.B[i - 1][i % 2 ? 1 : 0]; w += `<path d="M${X(o[0])} ${Y(o[1])}L${X(u[0])} ${Y(u[1])}" stroke="#D62728" stroke-width="6" stroke-linecap="round"/>`; } });
      root.querySelector('svg').innerHTML = `<polygon points="${F.map(([x, y]) => X(x) + ',' + Y(y)).join(' ')}" fill="#EAF4E4" stroke="#6b8f55" stroke-width="3"/>${z}${w}`;
      root.querySelector('.erg').innerHTML = `${t('Bahnen', 'Passes')}: <b>${p.B.length}</b><br><span style="color:#D62728">${t('Wendungen', 'Turns')}: <b>${p.n}</b></span><br>${t('Zeit', 'Time')}: <b>${zahl(p.min, 0)} min</b><br><span style="font-size:17px;color:#555">${p.min <= m + .05 ? t('Schneller geht es nicht.', 'It does not get any faster.') : t(`Möglich wären ${zahl(m, 0)} min.`, `${zahl(m, 0)} min would be possible.`)}</span>`;
      root.dataset.kiState = t(`Bahnrichtung ${g}°, Arbeitsbreite ${b} m: ${p.n} Wendungen, ${zahl(p.min, 0)} min; beste Richtung ${best}° mit ${zahl(m, 0)} min`, `Direction ${g}°, width ${b} m: ${p.n} turns, ${zahl(p.min, 0)} min; best direction ${best}° with ${zahl(m, 0)} min`);
    });
  }

  /* Reihenwechsel im Vorgewende. Die Wege sind vorgerechnet: pythonrobotics/wende.py schreibt wende-daten.js. */
  function wende(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 330px;gap:28px;align-items:center"><svg viewBox="0 0 760 420"></svg><div><div style="display:grid;gap:8px"><button type="button" data-n="1">${t('In die nächste Gasse', 'Into the next alley')}</button><button type="button" data-n="2">${t('Eine Gasse überspringen', 'Skip one alley')}</button></div><input type="hidden" class="n" value="1"><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px"><button type="button" data-h="1.3">${t('Heck 1,3 m', 'Rear 1.3 m')}</button><button type="button" data-h="0.6">${t('Heck 0,6 m', 'Rear 0.6 m')}</button></div><input type="hidden" class="h" value="1.3"><div class="k1-kar" style="display:grid;gap:10px;margin-top:12px"></div><div class="erg" style="font-size:20px;margin-top:12px;line-height:1.45;min-height:5.8em"></div></div></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Vorgewende', 'Headland'), 'm', 3, 8, .5, 6, 1], [t('Fahrt', 'Drive'), '%', 0, 100, 1, 70]]).replace(/<label>/g, '<label style="grid-template-columns:108px 1fr 62px">').replace(/<input/g, '<input style="min-width:0;width:100%"');
    root.addEventListener('click', e => { const b = e.target.closest('[data-n],[data-h]'); if (b) { root.querySelector(b.dataset.n ? '.n' : '.h').value = b.dataset.n || b.dataset.h; root.dispatchEvent(new Event('input')); } });
    const S = 41, X = x => 21 + x * S, Y = y => 414 - (y - 7.2) * S, T = [0, 1, 2, 3, 4, 5].map(i => i * 3.5);
    const wagen = (p, o, lb) => `<g transform="translate(${X(p[0])} ${Y(p[1])}) rotate(${-p[2] * 180 / Math.PI})" opacity="${o}"><rect x="${-lb * S}" y="${-.7 * S}" width="${.5 * S}" height="${1.4 * S}" rx="3" fill="#E67E22"/><rect x="${(-lb + .58) * S}" y="${-.5 * S}" width="${(1.9 + lb - .58) * S}" height="${S}" rx="7" fill="#2F6FDF"/><path d="M${1.1 * S} -10L${1.6 * S} 0L${1.1 * S} 10Z" fill="#fff"/></g>`;
    bei(root, () => {
      const [vg, f] = werte(root), n = +root.querySelector('.n').value, lb = +root.querySelector('.h').value, d = window.WENDE_DATEN[lb + '|' + n + '|' + vg]; root.querySelectorAll('[data-h]').forEach(b => { b.className = +b.dataset.h === lb ? 'haupt' : ''; }); root.querySelectorAll('[data-n]').forEach(b => { b.className = +b.dataset.n === n ? 'haupt' : ''; });
      let w = '', q = [5.25, 8.4, Math.PI / 2];
      if (d) { const P = d.p; for (let i = 1, a = 0; i <= P.length; i++) if (i === P.length || P[i][3] !== P[a + 1][3]) { w += `<path d="${P.slice(a, i).map((p, j) => (j ? 'L' : 'M') + X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1)).join('')}" fill="none" stroke="${P[a + 1][3] ? '#1f9d6b' : '#8E44AD'}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>`; a = i - 1; }
        const g = [0]; for (let i = 1; i < P.length; i++) g.push(g[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); const z = f / 100 * g[g.length - 1]; q = P[Math.max(0, g.findIndex(v => v >= z - 1e-6))]; }
      root.querySelector('svg').innerHTML = `<clipPath id="wd"><rect width="760" height="420" rx="10"/></clipPath><g clip-path="url(#wd)"><rect width="760" height="420" fill="#EAF4E4"/><rect y="${Y(9 + vg)}" width="760" height="${(vg - .5) * S}" fill="#F3EBD8"/><rect width="760" height="${Math.max(0, Y(9 + vg))}" fill="#dfe5ea"/><path d="M0 ${Y(9 + vg)}H760" stroke="#7a5a32" stroke-width="7"/>${T.map(x => [7.5, 9].map(y => `<circle cx="${X(x)}" cy="${Y(y)}" r="${.5 * S}" fill="#8CC28A"/><circle cx="${X(x)}" cy="${Y(y)}" r="6" fill="#7a5a32"/>`).join('')).join('')}${w}${wagen(q, .85, lb)}<path d="M738 ${Y(9)}V${Y(9 + vg) + 4}" stroke="#555" stroke-width="2"/><g font-size="17"><text x="730" y="${Y(9 + vg / 2) + 6}" text-anchor="end">${zahl(vg, 1)} m</text><text x="12" y="${Y(9 + vg) + 26}" font-weight="bold" fill="#12734c">— ${t('vorwärts', 'forwards')}</text><text x="12" y="${Y(9 + vg) + 48}" font-weight="bold" fill="#8E44AD">— ${t('rückwärts', 'backwards')}</text></g></g>`;
      const s = d ? d.l / (3 / 3.6) + 4 * d.w : 0;
      root.querySelector('.erg').innerHTML = d ? t(`Weg: <b>${zahl(d.l, 1)} m</b><br>Richtungswechsel: <b style="color:${d.w ? '#8E44AD' : '#12734c'}">${d.w}</b><br>Zeit: etwa <b>${zahl(s)} s</b>`, `Path: <b>${zahl(d.l, 1)} m</b><br>Changes of direction: <b style="color:${d.w ? '#8E44AD' : '#12734c'}">${d.w}</b><br>Time: about <b>${zahl(s)} s</b>`) : t('<b style="color:#D62728">Der Planer findet keinen Weg.</b><br>Zwischen Bäumen und Zaun ist zu wenig Platz.', '<b style="color:#D62728">The planner finds no path.</b><br>There is too little space between trees and fence.');
      root.dataset.kiState = (n === 1 ? t('Reihenwechsel in die nächste Gasse', 'Turn into the next alley') : t('Reihenwechsel mit einer übersprungenen Gasse', 'Turn skipping one alley')) + t(`, Heck ${zahl(lb, 1)} m, Vorgewende ${zahl(vg, 1)} m. `, `, rear ${zahl(lb, 1)} m, headland ${zahl(vg, 1)} m. `) + root.querySelector('.erg').innerText.replace(/\n/g, ', ');
    });
  }

  function purepursuit(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1100 340" style="background:#F4F8F1;border-radius:10px"></svg><div class="k1-leiste" style="justify-content:center;font-size:20px"></div><div class="k1-fazit" style="text-align:center;font-size:20px"></div>`;
    root.querySelector('.k1-leiste').innerHTML = regler([[t('Vorausschau', 'Look-ahead'), 'm', .6, 8, .2, 2.4, 1], [t('Tempo', 'Speed'), 'km/h', 2, 10, 1, 5], [t('Zeigt Stelle', 'Position'), '%', 0, 100, 1, 34]]);
    const P = []; for (let i = 0; i <= 200; i++) P.push([i * .1, 0]); for (let i = 1; i <= 60; i++) P.push([20, i * .1]); for (let i = 1; i <= 200; i++) P.push([20 + i * .1, 6]); // Bahn: gerade, 90° links, gerade nach rechts
    const S = 26, X = x => 25 + x * S, Y = y => 255 - y * S;
    bei(root, () => {
      const [Ld, kmh, st] = werte(root), v = kmh / 3.6, dt = .05, tau = .35, B = []; let x = 0, y = 1.4, w = 0, k = 0, idx = 0, sum = 0, mx = 0, n = 0;
      for (let i = 0; i < 6000 && x < 39.4; i++) {
        let bi = idx, bd = 1e9; for (let j = idx; j < Math.min(P.length, idx + 45); j++) { const d = Math.hypot(P[j][0] - x, P[j][1] - y); if (d < bd) { bd = d; bi = j; } } idx = bi;
        let z = bi; while (z < P.length - 1 && Math.hypot(P[z][0] - x, P[z][1] - y) < Ld) z++;
        const a = Math.atan2(P[z][1] - y, P[z][0] - x) - w, soll = Math.max(-1.1, Math.min(1.1, 2 * Math.sin(a) / Ld)); k += (soll - k) * dt / tau;
        B.push([x, y, w, z]); if (x > 5 || y > 2) { sum += bd; n++; mx = Math.max(mx, bd); } x += v * Math.cos(w) * dt; y += v * Math.sin(w) * dt; w += v * k * dt;
      }
      const q = B[Math.min(B.length - 1, Math.floor(st / 100 * (B.length - 1)))], T = P[q[3]], f = A => A.map((p, i) => (i ? 'L' : 'M') + X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1)).join('');
      root.querySelector('svg').innerHTML = `<path d="${f(P)}" fill="none" stroke="#1f9d6b" stroke-width="5" stroke-dasharray="14 8"/><path d="${f(B)}" fill="none" stroke="#2F6FDF" stroke-width="4.5"/><circle cx="${X(q[0])}" cy="${Y(q[1])}" r="${Ld * S}" fill="none" stroke="#E67E22" stroke-width="2" stroke-dasharray="6 6"/><path d="M${X(q[0])} ${Y(q[1])}L${X(T[0])} ${Y(T[1])}" stroke="#E67E22" stroke-width="3.5"/><circle cx="${X(T[0])}" cy="${Y(T[1])}" r="9" fill="#E67E22"/>
        <g transform="translate(${X(q[0])} ${Y(q[1])}) rotate(${-q[2] * 180 / Math.PI})"><rect x="-28" y="-13" width="9" height="26" fill="#E67E22"/><rect x="-18" y="-10" width="36" height="20" rx="4" fill="#1d4fa8"/><path d="M6 -5L14 0L6 5Z" fill="#fff"/></g><g font-size="18" font-weight="bold"><text x="700" y="225" fill="#12734c">- - ${t('Sollbahn', 'target path')}</text><text x="700" y="252" fill="#2F6FDF">— ${t('gefahrene Bahn', 'driven path')}</text><text x="700" y="279" fill="#C2640F">● ${t('Zielpunkt', 'target point')}</text></g>`;
      root.querySelector('.k1-fazit').innerHTML = t(`Mittlere Abweichung <b>${zahl(sum / n * 100)} cm</b>, größte <b>${zahl(mx * 100)} cm</b>`, `Mean deviation <b>${zahl(sum / n * 100)} cm</b>, largest <b>${zahl(mx * 100)} cm</b>`);
      root.dataset.kiState = `Pure Pursuit: L_d ${zahl(Ld, 1)} m, ${kmh} km/h. ` + root.querySelector('.k1-fazit').textContent;
    });
  }

  /* Pure Pursuit gegen Stanley-Regler auf derselben Bahn. Regelgesetz des Stanley-Reglers nach PythonRobotics (MIT-Lizenz, Copyright (c) 2016 - now Atsushi Sakai and other contributors,
   * https://github.com/AtsushiSakai/PythonRobotics; Lizenztext: kapitel05/pythonrobotics/LICENSE). */
  function stanley(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1100 400"></svg><div class="k1-leiste" style="justify-content:center;font-size:20px"></div><div class="k1-fazit" style="text-align:center;font-size:20px"></div>`;
    root.querySelector('.k1-leiste').innerHTML = regler([[t('Tempo', 'Speed'), 'km/h', 2, 12, 1, 5], [t('Vorausschau', 'Look-ahead'), 'm', .8, 6, .2, 2.4, 1], [t('Verstärkung', 'Gain') + ' k', '', .2, 4, .2, 1, 1], [t('Stelle', 'Position'), '%', 0, 100, 1, 47]]).replace(/<input/g, '<input style="width:92px"');
    const P = [], R = 4, h = .1; for (let x = 0; x < 12; x += h) P.push([x, 0, 0]); for (let a = 0; a < Math.PI / 2; a += h / R) P.push([12 + R * Math.sin(a), R - R * Math.cos(a), a]); for (let a = 0; a < Math.PI / 2; a += h / R) P.push([16 + R - R * Math.cos(a), R + R * Math.sin(a), Math.PI / 2 - a]); for (let x = 20; x < 36; x += h) P.push([x, 8, 0]);
    const L = 1.4, dt = .02, tau = .35, GR = .55, eng = a => Math.atan2(Math.sin(a), Math.cos(a)), nah = (x, y, i0) => { let b = i0, m = 1e9; for (let j = Math.max(0, i0 - 5); j < Math.min(P.length, i0 + 50); j++) { const d = Math.hypot(P[j][0] - x, P[j][1] - y); if (d < m) { m = d; b = j; } } return b; };
    const quer = (x, y, i) => (y - P[i][1]) * Math.cos(P[i][2]) - (x - P[i][0]) * Math.sin(P[i][2]);   // links der Bahn positiv
    const fahre = (art, v, Ld, k) => { let x = 0, y = .8, w = 0, de = 0, i = 0, iv = 0, s = 0, sum = 0, n = 0; const B = [];
      for (let z = 0; z < 9000 && x < 34.5; z++) { i = nah(x, y, i); const e = quer(x, y, i); let soll;
        if (art) { const fx = x + L * Math.cos(w), fy = y + L * Math.sin(w); iv = nah(fx, fy, iv); soll = eng(P[iv][2] - w) + Math.atan2(-k * quer(fx, fy, iv), v); }   // Winkelfehler + Querabweichung an der Vorderachse
        else { let j = i; while (j < P.length - 1 && Math.hypot(P[j][0] - x, P[j][1] - y) < Ld) j++; soll = Math.atan(2 * L * Math.sin(Math.atan2(P[j][1] - y, P[j][0] - x) - w) / Ld); }
        de += (Math.max(-GR, Math.min(GR, soll)) - de) * dt / tau; if (!(z % 5)) B.push([x, y, w, e, i * h]); if (x > 6) { sum += Math.abs(e); n++; }
        x += v * Math.cos(w) * dt; y += v * Math.sin(w) * dt; w += v * Math.tan(de) / L * dt; }
      return { B, m: sum / n * 100, g: Math.max(...B.filter(b => b[0] > 6).map(b => Math.abs(b[3]))) * 100 }; };
    const S = 29.5, X = x => 20 + x * S, Y = y => 262 - y * S, F = ['#2F6FDF', '#D9480F'], N = ['Pure Pursuit', 'Stanley'];
    bei(root, () => {
      const [kmh, Ld, k, st] = werte(root), v = kmh / 3.6, E = [fahre(0, v, Ld, k), fahre(1, v, Ld, k)], ln = (A, f) => A.map((p, i) => (i ? 'L' : 'M') + f(p)).join(''), Ye = e => 345 - Math.max(-.5, Math.min(.5, e)) * 90, Xs = s => 20 + s / (P.length * h) * 1060;
      root.querySelector('svg').innerHTML = `<rect width="1100" height="288" rx="10" fill="#F4F8F1"/><path d="${ln(P.filter((_, i) => i % 3 === 0), p => X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1))}" fill="none" stroke="#1f9d6b" stroke-width="5" stroke-dasharray="14 8"/>${E.map((e, i) => `<path d="${ln(e.B, p => X(p[0]).toFixed(1) + ' ' + Y(p[1]).toFixed(1))}" fill="none" stroke="${F[i]}" stroke-width="3.5"/>`).join('')}${E.map((e, i) => { const q = e.B[Math.floor(st / 100 * (e.B.length - 1))]; return `<g transform="translate(${X(q[0])} ${Y(q[1])}) rotate(${-q[2] * 180 / Math.PI})" opacity=".8"><rect x="-11" y="-13" width="62" height="26" rx="6" fill="${F[i]}"/><path d="M36 -6L46 0L36 6Z" fill="#fff"/><circle r="4.5" fill="#fff"/></g>`; }).join('')}
        <g font-size="18" font-weight="bold"><text x="30" y="34" fill="#12734c">- - ${t('Sollbahn', 'target path')}</text><text x="30" y="60" fill="${F[0]}">— Pure Pursuit</text><text x="30" y="86" fill="${F[1]}">— ${t('Stanley-Regler', 'Stanley controller')}</text></g>
        <rect y="296" width="1100" height="98" rx="8" fill="#fafbfc" stroke="#e3e8ec"/><path d="M20 345H1080" stroke="#1f9d6b" stroke-width="2" stroke-dasharray="9 6"/>${E.map((e, i) => `<path d="${ln(e.B, p => Xs(p[4]).toFixed(1) + ' ' + Ye(p[3]).toFixed(1))}" fill="none" stroke="${F[i]}" stroke-width="3"/>`).join('')}<text x="1072" y="314" text-anchor="end" font-size="15" fill="#555">${t('Abweichung der Hinterachse, Rand: 50 cm', 'deviation of the rear axle, edge: 50 cm')}</text>`;
      root.querySelector('.k1-fazit').innerHTML = E.map((e, i) => `<b style="color:${F[i]}">${N[i]}</b>: ${t('im Mittel', 'mean')} <b>${zahl(e.m)} cm</b>, ${t('größte', 'largest')} <b>${zahl(e.g)} cm</b>`).join(' &nbsp;·&nbsp; ');
      root.dataset.kiState = `${kmh} km/h, L_d ${zahl(Ld, 1)} m, k ${zahl(k, 1)}. ` + root.querySelector('.k1-fazit').textContent;
    });
  }

  const entscheiden = root => zuordnen(root, [[t('Selbst lösen', 'Solve it itself'), '#1f9d6b'], [t('Neu planen', 'Replan'), '#2F6FDF'], [t('Mensch fragen', 'Ask a human'), '#D62728']], [
    [t('Ein Ast ragt 30 cm in die Gasse', 'A branch sticks 30 cm into the alley'), 0, t('Ausweichen und auf die Bahn zurückkehren', 'Avoid it and return to the path')],
    [t('Der Akku ist schneller leer als gedacht', 'The battery drains faster than expected'), 1, t('Ladestopp vorziehen, Reihenfolge ändern', 'Bring the charging stop forward, change the order')],
    [t('Ein umgestürzter Baum sperrt eine Reihe', 'A fallen tree blocks a row'), 1, t('Reihe auslassen, den Rest bearbeiten und melden', 'Skip the row, do the rest and report it')],
    [t('Etwas Unbekanntes liegt im Gras und bewegt sich', 'Something unknown is lying in the grass and moving'), 2, t('Anhalten. Ein Irrtum hätte schwere Folgen', 'Stop. A mistake would have serious consequences')],
    [t('Es beginnt stark zu regnen', 'It starts to rain heavily'), 2, t('Bodenschäden gegen Termin abwägen: eine Betriebsentscheidung', 'Soil damage versus deadline: a farm decision')]],
    (r, n) => t(`<b>${r} von ${n}</b> wie der Vorschlag. Andere Lösungen lassen sich begründen.`, `<b>${r} of ${n}</b> match the suggestion. Other solutions can be justified.`));
  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { bahnen, wende, purepursuit, stanley, entscheiden });
})();
