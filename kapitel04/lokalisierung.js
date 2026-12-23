/* Widgets für Kapitel 4 (Grundlage: agrar.js): koppel (Koppelnavigation mit Rauschen), fusion (zwei Gaußkurven), partikel (Partikelfilter in der Obstanlage), reihe (Gerade mit Ausreißern) */
(function () {
  const { DE, t, zahl, schirm, regler, werte, bei, zufall, normal } = window.AGR;
  const kar = (root, r) => { root.querySelector('.k1-kar').innerHTML = regler(r).replace(/<label>/g, '<label style="grid-template-columns:1fr 84px;gap:0 8px">').replace(/ (<input)/g, '</span>$1').replace(/(<label[^>]*>)/g, '$1<span style="grid-column:1/3">'); };

  function koppel(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 300px;gap:26px;align-items:center"><canvas width="1560" height="820" role="img" aria-label="${t('Viele berechnete Bahnen streuen um die Sollbahn', 'Many computed tracks scatter around the target track')}"></canvas><div><div class="k1-kar" style="display:grid;gap:10px"></div><div class="erg" style="font-size:20px;margin:14px 0;line-height:1.45"></div><button type="button" class="haupt neu">${t('Neu würfeln', 'Roll again')}</button></div></div><input type="hidden" class="s" value="1">`;
    kar(root, [[t('Fehler im Tempo', 'Speed error'), '%', 0, 20, 1, 5], [t('Fehler in der Drehung', 'Rotation error'), '°/m', 0, 4, .2, 1, 1]]);
    const c = root.querySelector('canvas'), g = c.getContext('2d'), M = 58, X = x => 190 + x * M, Y = y => 640 - y * M;
    bei(root, () => {
      const [ev, ew] = werte(root), z = normal(zufall(+root.querySelector('.s').value * 77 + 5)); g.fillStyle = '#F6F9F4'; g.fillRect(0, 0, 1560, 820);
      const W = [[0, 0], [20, 0], [20, 9], [0, 9], [0, .0]], E = [];
      for (let n = 0; n < 40; n++) { let x = 0, y = 0, w = 0; const fv = 1 + z() * ev / 100; g.beginPath(); g.moveTo(X(0), Y(0));
        for (let k = 0; k < 4; k++) { const l = k % 2 ? 9 : 20; for (let s = 0; s < l * 2; s++) { w += z() * ew * Math.PI / 180 * Math.SQRT1_2; x += Math.cos(w) * .5 * fv * (1 + z() * ev / 100); y += Math.sin(w) * .5 * fv; g.lineTo(X(x), Y(y)); } w += Math.PI / 2; }
        g.strokeStyle = 'rgba(214,39,40,.22)'; g.lineWidth = 2.5; g.stroke(); E.push([x, y]); }
      g.strokeStyle = '#1f9d6b'; g.lineWidth = 6; g.setLineDash([18, 10]); g.beginPath(); W.forEach(([a, b], i) => i ? g.lineTo(X(a), Y(b)) : g.moveTo(X(a), Y(b))); g.stroke(); g.setLineDash([]);
      g.fillStyle = '#D62728'; E.forEach(([a, b]) => { g.beginPath(); g.arc(X(a), Y(b), 7, 0, 7); g.fill(); }); g.fillStyle = '#12734c'; g.beginPath(); g.arc(X(0), Y(0), 13, 0, 7); g.fill(); g.font = 'bold 28px Arial'; g.fillText(t('Start und Ziel', 'Start and finish'), X(0) - 60, Y(0) + 52);
      const d = E.map(([a, b]) => Math.hypot(a, b)).sort((a, b) => a - b), m = d[20];
      root.querySelector('.erg').innerHTML = t(`40 Fahrten, je 58 m.<br>Typischer Fehler am Ziel:<br><b style="font-size:28px">${zahl(m, 1)} m</b>`, `40 runs of 58 m each.<br>Typical error at the finish:<br><b style="font-size:28px">${zahl(m, 1)} m</b>`);
      root.dataset.kiState = t(`Koppelnavigation: Tempofehler ${ev} %, Drehfehler ${ew} °/m, mittlerer Zielfehler ${zahl(m, 1)} m nach 58 m`, `Dead reckoning: speed error ${ev}%, rotation error ${ew} °/m, median final error ${zahl(m, 1)} m after 58 m`);
    });
    root.querySelector('.neu').addEventListener('click', () => { const s = root.querySelector('.s'); s.value = +s.value + 1; root.dispatchEvent(new Event('input')); });
  }

  function fusion(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 300px;gap:26px;align-items:center"><svg viewBox="0 0 800 400"></svg><div><div class="k1-kar" style="display:grid;gap:10px"></div><div class="erg" style="font-size:20px;margin-top:14px;line-height:1.45"></div></div></div>`;
    kar(root, [[t('Unsicherheit Vorhersage', 'Uncertainty prediction'), 'cm', 2, 60, 1, 30], [t('Unsicherheit GNSS', 'Uncertainty GNSS'), 'cm', 2, 60, 1, 15]]);
    const X = x => 60 + x / 200 * 700;
    bei(root, () => {
      const [a, b] = werte(root), m1 = 70, m2 = 120, K = a * a / (a * a + b * b), m = m1 + K * (m2 - m1), s = Math.sqrt(1 - K) * a, mx = 1 / Math.min(a, b, s), H = 300 / mx;
      const kv = (mu, sg) => { let p = ''; for (let x = 0; x <= 200; x += .5) p += (p ? 'L' : 'M') + X(x).toFixed(1) + ' ' + (350 - H / sg * Math.exp(-((x - mu) ** 2) / 2 / sg / sg)).toFixed(1); return p; };
      const li = (mu, sg, c, tx, y) => `<path d="${kv(mu, sg)}L760 350L60 350Z" fill="${c}" opacity=".14"/><path d="${kv(mu, sg)}" fill="none" stroke="${c}" stroke-width="4.5"/><path d="M${X(mu)} 350V${350 - H / sg}" stroke="${c}" stroke-width="2" stroke-dasharray="6 5"/>`;
      root.querySelector('svg').innerHTML = `${li(m1, a, '#E67E22')}${li(m2, b, '#2F6FDF')}${li(m, s, '#1f9d6b')}<path d="M60 350H765" stroke="#777" stroke-width="2"/>${[0, 50, 100, 150, 200].map(x => `<text x="${X(x)}" y="374" text-anchor="middle" font-size="16">${x}</text>`).join('')}<text x="410" y="397" text-anchor="middle" font-size="17">${t('Position entlang der Reihe (cm)', 'position along the row (cm)')}</text>
        <g font-size="19" font-weight="bold"><text x="70" y="26" fill="#C2640F">${t('Vorhersage', 'Prediction')}</text><text x="200" y="26" fill="#2F6FDF">GNSS</text><text x="280" y="26" fill="#12734c">${t('Fusion', 'Fusion')}</text></g>`;
      root.querySelector('.erg').innerHTML = t(`Gewicht der Messung: <b>${zahl(K * 100)} %</b><br>Ergebnis: <b>${zahl(m)} ± ${zahl(s, 1)} cm</b>`, `Weight of the reading: <b>${zahl(K * 100)}%</b><br>Result: <b>${zahl(m)} ± ${zahl(s, 1)} cm</b>`);
      root.dataset.kiState = t(`Vorhersage 70 ± ${a} cm, GNSS 120 ± ${b} cm → Kalman-Gewicht ${zahl(K, 2)}, Fusion ${zahl(m)} ± ${zahl(s, 1)} cm`, `Prediction 70 ± ${a} cm, GNSS 120 ± ${b} cm → Kalman gain ${zahl(K, 2)}, fusion ${zahl(m)} ± ${zahl(s, 1)} cm`);
    });
  }

  /* Partikelfilter: In welcher Gasse steht die Maschine? Ablauf (vorhersagen, gewichten, "low variance"-Resampling) nach PythonRobotics (MIT-Lizenz, Copyright (c) 2016 - now Atsushi Sakai and other contributors,
   * https://github.com/AtsushiSakai/PythonRobotics; Lizenztext: kapitel05/pythonrobotics/LICENSE),
   * Messmodell ohne Baumnummern (nächster Baum der Karte) und Szene sind eigene Ergänzungen. */
  function partikel(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 290px;gap:26px;align-items:center"><canvas width="1560" height="774" role="img" aria-label="${t('Obstanlage von oben mit Partikeln', 'Orchard from above with particles')}"></canvas><div><div class="k1-kar" style="display:grid;gap:10px"></div><div class="erg" style="font-size:20px;margin:12px 0;line-height:1.45;min-height:5.8em"></div><div style="display:flex;gap:10px"><button type="button" class="haupt los">${t('Fahren', 'Drive')}</button><button type="button" class="neu">${t('Neu würfeln', 'Roll again')}</button></div></div></div><input type="hidden" class="s" value="1">`;
    kar(root, [[t('Gefahrener Weg', 'Distance driven'), 'm', 0, 20, .5, 3, 1], [t('Partikel', 'Particles'), '', 50, 1500, 50, 800]]);
    const c = root.querySelector('canvas'), g = c.getContext('2d'), M = 60, X = x => 60 + x * M, Y = y => 702 - y * M, RA = 3.5, BA = 2, NX = 13, NY = 4, LX = (NX - 1) * BA, LY = (NY - 1) * RA;
    const fehlt = new Set(['5|1', '6|2', '9|2', '8|3', '3|0']), da = (i, j) => i >= 0 && i < NX && j >= 0 && j < NY && !fehlt.has(i + '|' + j), W = 5, SIG = .3; let merk = '', lauf = [];
    // Bäume der beiden Reihen links und rechts der Position, bis W Meter entfernt
    const sicht = (x, y) => { const u = Math.floor(y / RA), B = []; for (const j of [u, u + 1]) for (let i = Math.ceil((x - W) / BA); i <= Math.floor((x + W) / BA); i++) if (da(i, j) && Math.hypot(i * BA - x, j * RA - y) < W) B.push([i * BA, j * RA]); return B; };
    function rechne(N, seed) {
      const r = zufall(seed * 101 + 7), z = normal(r), yw = 1.5 * RA; let x = 1.5, P = [...Array(N)].map(() => [r() * LX, r() * LY, z() * .1]); const A = [];
      for (let s = 0; s <= 40; s++) {
        if (s) { x += .5; P = P.map(([a, b, w]) => { const v = .5 * (1 + z() * .08), n = w + z() * .02; return [a + v * Math.cos(n), b + v * Math.sin(n), n]; }); }   // vorhersagen
        if (!s) { A.push({ x, y: yw, P, O: [] }); continue; }   // am Anfang: überall möglich
        const O = sicht(x, yw).map(([a, b]) => [a - x + z() * .08, b - yw + z() * .08]);                                                                                   // messen
        const G = P.map(([a, b, w]) => { if (a < -.5 || a > LX + .5 || b < 0 || b > LY) return 0; const co = Math.cos(w), si = Math.sin(w); let e = 0;                       // gewichten
          const Q = O.map(([m, n]) => [a + m * co - n * si, b + m * si + n * co]); Q.forEach(([m, n]) => { const i = Math.round(m / BA), j = Math.round(n / RA), d = da(i, j) ? Math.min(1, Math.hypot(m - i * BA, n - j * RA)) : 1; e += d * d; });
          sicht(a, b).forEach(([m, n]) => { if (Math.hypot(m - a, n - b) < W - .8 && !Q.some(q => Math.hypot(q[0] - m, q[1] - n) < .9)) e += 1; }); return Math.exp(-e / 2 / SIG / SIG / 4) + 1e-12; });
        let sum = G.reduce((q, v) => q + v, 0); if (!(sum > 0)) { G.fill(1); sum = N; } const q = G.map(v => v / sum), ne = 1 / q.reduce((m, v) => m + v * v, 0);
        if (ne < N / 2) { const K = [], b0 = r() / N; let i = 0, k = q[0]; for (let n = 0; n < N; n++) { while (b0 + n / N > k && i < N - 1) k += q[++i]; K.push([...P[i]]); } P = K; }   // neu ziehen
        A.push({ x, y: yw, P, O });
      } return A;
    }
    const zeichne = () => {
      const [weg, N] = werte(root), key = N + '|' + root.querySelector('.s').value; if (key !== merk) { lauf = rechne(N, +root.querySelector('.s').value); merk = key; }
      const { x, y, P, O } = lauf[Math.round(weg * 2)]; g.fillStyle = '#EAF4E4'; g.fillRect(0, 0, 1560, 774); for (let j = 0; j < 3; j++) { g.fillStyle = j === 1 ? '#D5EBCB' : '#F3F8EF'; g.fillRect(0, Y((j + 1) * RA) + 24, 1560, RA * M - 48); }
      for (let i = 0; i < NX; i++) for (let j = 0; j < NY; j++) { g.beginPath(); g.arc(X(i * BA), Y(j * RA), da(i, j) ? 25 : 12, 0, 7); if (da(i, j)) { g.fillStyle = '#7DBB6A'; g.fill(); g.fillStyle = '#6b4a2b'; g.beginPath(); g.arc(X(i * BA), Y(j * RA), 8, 0, 7); g.fill(); } else { g.setLineDash([5, 5]); g.strokeStyle = '#999'; g.lineWidth = 2; g.stroke(); g.setLineDash([]); } }
      g.strokeStyle = 'rgba(47,111,223,.45)'; g.lineWidth = 2.5; O.forEach(([a, b]) => { g.beginPath(); g.moveTo(X(x), Y(y)); g.lineTo(X(x + a), Y(y + b)); g.stroke(); });
      g.save(); g.translate(X(x), Y(y)); g.fillStyle = '#E67E22'; g.fillRect(-62, -34, 22, 68); g.fillStyle = '#2F6FDF'; g.fillRect(-36, -26, 82, 52); g.restore();
      g.fillStyle = 'rgba(214,39,40,.6)'; P.forEach(([a, b]) => { g.beginPath(); g.arc(X(a), Y(b), 5, 0, 7); g.fill(); });
      const gs = P.filter(p => Math.floor(p[1] / RA) === 1).length / P.length * 100, tr = P.filter(p => Math.hypot(p[0] - x, p[1] - y) < .5).length / P.length * 100;
      root.querySelector('.erg').innerHTML = t(`In der richtigen Gasse:<br><b style="font-size:26px">${zahl(gs)} %</b> der Partikel<br>Näher als 50 cm: <b>${zahl(tr)} %</b>`, `In the correct alley:<br><b style="font-size:26px">${zahl(gs)}%</b> of the particles<br>Closer than 50 cm: <b>${zahl(tr)}%</b>`);
      root.dataset.kiState = t(`Partikelfilter mit ${N} Partikeln nach ${zahl(weg, 1)} m Fahrt: ${zahl(gs)} % in der richtigen Gasse, ${zahl(tr)} % näher als 50 cm`, `Particle filter with ${N} particles after ${zahl(weg, 1)} m: ${zahl(gs)}% in the correct alley, ${zahl(tr)}% closer than 50 cm`);
    };
    bei(root, zeichne);
    const w = root.querySelector('input[type=range]'), feuer = () => root.dispatchEvent(new Event('input')); let uhr = 0; const halt = () => { clearInterval(uhr); uhr = 0; root.querySelector('.los').textContent = t('Fahren', 'Drive'); };
    root.querySelector('.los').addEventListener('click', () => { if (uhr) return halt(); if (+w.value >= 20) w.value = 0; feuer(); root.querySelector('.los').textContent = t('Anhalten', 'Stop'); uhr = setInterval(() => { w.value = +w.value + .5; feuer(); if (+w.value >= 20 || !root.isConnected) halt(); }, 220); });
    root.querySelector('.neu').addEventListener('click', () => { halt(); const s = root.querySelector('.s'); s.value = +s.value + 1; w.value = 0; feuer(); });
  }

  function reihe(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1100 330"></svg><div class="k1-leiste" style="justify-content:center;font-size:20px"></div><div class="k1-fazit" style="text-align:center;font-size:20px"></div>`;
    root.querySelector('.k1-leiste').innerHTML = regler([[t('Störpunkte (Gras, Pfähle, Äste)', 'Outliers (grass, posts, branches)'), '', 0, 14, 1, 6]]) + `<button type="button" class="haupt neu">${t('Neue Reihe', 'New row')}</button><input type="hidden" class="s" value="1">`;
    bei(root, () => {
      const [n] = werte(root), r = zufall(+root.querySelector('.s').value * 91 + 3), z = normal(r), P = [], X = x => 40 + x * 51, Y = y => 165 - y * 62;
      const m = (r() - .5) * .08, b = (r() - .5) * .8; for (let i = 0; i < 11; i++) { const x = .8 + i * 1.85; P.push([x, b + m * x + z() * .07]); }
      for (let i = 0; i < n; i++) P.push([1 + r() * 18, b + (.7 + r() * 1.5)]);
      const lsq = Q => { const k = Q.length, sx = Q.reduce((s, p) => s + p[0], 0) / k, sy = Q.reduce((s, p) => s + p[1], 0) / k, a = Q.reduce((s, p) => s + (p[0] - sx) * (p[1] - sy), 0) / Q.reduce((s, p) => s + (p[0] - sx) ** 2, 0); return [a, sy - a * sx]; };
      const A = lsq(P); let best = []; for (let i = 0; i < 120; i++) { const p = P[Math.floor(r() * P.length)], q = P[Math.floor(r() * P.length)]; if (Math.abs(p[0] - q[0]) < 2) continue; const a = (q[1] - p[1]) / (q[0] - p[0]), c = p[1] - a * p[0], I = P.filter(o => Math.abs(o[1] - a * o[0] - c) < .22); if (I.length > best.length) best = I; }
      const R = lsq(best), li = ([a, c], f, d) => `<path d="M${X(0)} ${Y(c)}L${X(20)} ${Y(c + 20 * a)}" stroke="${f}" stroke-width="5" ${d ? 'stroke-dasharray="14 9"' : ''}/>`, ab = ([a, c]) => Math.max(Math.abs(c - b), Math.abs(c + 20 * a - b - 20 * m)) * 100;
      root.querySelector('svg').innerHTML = `<rect width="1100" height="330" rx="10" fill="#F4F8F1"/>${li(A, '#E67E22', 1)}${li(R, '#1f9d6b')}${P.map(p => `<circle cx="${X(p[0])}" cy="${Y(p[1])}" r="${best.includes(p) ? 10 : 8}" fill="${best.includes(p) ? '#8A6A4A' : '#c94a4a'}" ${best.includes(p) ? '' : 'opacity=".65"'}/>`).join('')}
        <g font-size="18" font-weight="bold"><text x="30" y="312" fill="#C2640F">- - ${t('Gerade durch alle Punkte', 'line through all points')}</text><text x="350" y="312" fill="#12734c">— ${t('Gerade nach RANSAC', 'line from RANSAC')}</text><text x="640" y="312" fill="#8A6A4A">● ${t('als Stamm gewertet', 'counted as trunk')}</text><text x="870" y="312" fill="#c94a4a">● ${t('ausgeschlossen', 'excluded')}</text></g>`;
      root.querySelector('.k1-fazit').innerHTML = t(`Größter Fehler: alle Punkte <b>${zahl(ab(A))} cm</b>, RANSAC <b>${zahl(ab(R))} cm</b>`, `Largest error: all points <b>${zahl(ab(A))} cm</b>, RANSAC <b>${zahl(ab(R))} cm</b>`);
      root.dataset.kiState = t(`Reihenerkennung mit ${n} Störpunkten: `, `Row detection with ${n} outliers: `) + root.querySelector('.k1-fazit').textContent;
    });
    root.querySelector('.neu').addEventListener('click', () => { const s = root.querySelector('.s'); s.value = +s.value + 1; root.dispatchEvent(new Event('input')); });
  }
  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { koppel, fusion, partikel, reihe });
})();
