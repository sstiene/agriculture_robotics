/* Widgets für Kapitel 2 (Grundlage: agrar.js): kinematik (vier Fahrwerke), vorgewende (Wenden je Fahrwerk), betrieb (Klasse je Betrieb), traeger (Energieträger), energie (Einsatzdauer), blickfeld (Einbau der Frontkamera), kostennutzen (Kosten und Nutzen je Jahr), amortisation (aufsummierte Kosten über die Jahre) */
(function () {
  const { DE, t, zahl, DRUCK, RUHIG, schirm, sichtbar, regler, werte, bei } = window.AGR;

  /* Vier Fahrwerke, Spurbreite b und Radstand L je 0,6 m. Bezugspunkt: Fahrzeugmitte, bei Ackermann die Mitte der Hinterachse.
     Differential, Raupe: v = (r + l) / 2, ω = (r - l) / b · Ackermann: ω = v tan δ / L · Allrad (gegensinnig): ω = 2 v tan δ / L
     Querrutschen = |ω| mal Abstand des Rades (Kettenendes) vor oder hinter dem Bezugspunkt; gelenkte Räder rollen sauber ab. */
  function kinematik(root) {
    schirm(root);
    const N = [t('Differentialantrieb', 'Differential drive'), 'Ackermann', t('Allradlenkung', 'All-wheel steering'), t('Raupe', 'Tracks')], ENG = [t('0 m, auf der Stelle', '0 m, on the spot'), '', '', t('0 m, auf der Stelle', '0 m, on the spot')];
    const M = 170, b = .6, L = .6, KETTE = .84, MAX = 35, tan = d => Math.tan(d * Math.PI / 180);
    [1, 2].forEach(i => { ENG[i] = zahl(L / tan(MAX) / i, 2) + ' m'; });
    root.innerHTML = `<div class="k1-leiste" style="margin:0 0 10px;gap:10px">${N.map((n, i) => `<button type="button" data-f="${i}">${n}</button>`).join('')}</div><input type="hidden" class="f" value="0">
      <div style="display:grid;grid-template-columns:1fr 340px;gap:24px;align-items:center"><canvas width="1520" height="800" role="img" aria-label="${t('Roboter von oben mit gefahrener Bahn', 'Robot from above with its track')}"></canvas>
      <div><div class="k1-kar" style="display:grid;gap:8px"></div><div class="erg" style="font-size:20px;margin:12px 0;line-height:1.45"></div><button type="button" class="haupt neu">${t('Neu starten', 'Restart')}</button></div></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Links', 'Left'), 'm/s', -1, 1, .1, .8, 1], [t('Rechts', 'Right'), 'm/s', -1, 1, .1, .5, 1], [t('Tempo', 'Speed'), 'm/s', -1, 1, .1, .6, 1], [t('Lenkwinkel', 'Steering'), '°', -MAX, MAX, 5, -20]]).replace(/<label>/g, '<label style="grid-template-columns:112px 1fr 72px">').replace(/<input/g, '<input style="min-width:0;width:100%"');
    const c = root.querySelector('canvas'), g = c.getContext('2d'), fw = root.querySelector('.f'), LB = [...root.querySelectorAll('.k1-kar label')]; let x, y, w, spur, letzte = 0, rid = 0, an = false, alt = '0';
    const start = () => { x = 0; y = 0; w = Math.PI / 2; spur = [[0, 0]]; };
    const lage = () => { const [l, r, v, d] = werte(root), f = +fw.value; return f === 1 ? { f, l, r, d, v, o: v * tan(d) / L } : f === 2 ? { f, l, r, d, v, o: 2 * v * tan(d) / L } : { f, l, r, d, v: (l + r) / 2, o: (r - l) / b }; };
    function schritt(dt) { const { v, o } = lage(); w += o * dt / 2; x += v * Math.cos(w) * dt; y += v * Math.sin(w) * dt; w += o * dt / 2; spur.push([x, y]); if (spur.length > 1500) spur.shift(); if (Math.abs(x) > 4.3 || Math.abs(y) > 2.2) start(); }
    function bild() {
      const { f, l, r, d, v, o } = lage(), lenkt = f === 1 || f === 2, X = a => 760 + a * M, Y = a => 400 - a * M, vorn = f === 1 ? [0, L] : [-L / 2, L / 2], mitte = f === 1 ? L / 2 : 0;
      root.querySelectorAll('[data-f]').forEach(e => { e.className = +e.dataset.f === f ? 'haupt' : ''; }); LB.forEach((e, i) => { e.style.display = (i > 1) === lenkt ? '' : 'none'; });
      g.fillStyle = '#F4F8F1'; g.fillRect(0, 0, 1520, 800); g.strokeStyle = '#dfe8d9'; g.lineWidth = 2;
      for (let i = -5; i <= 5; i++) { g.beginPath(); g.moveTo(X(i), 0); g.lineTo(X(i), 800); g.moveTo(0, Y(i)); g.lineTo(1520, Y(i)); g.stroke(); }
      g.strokeStyle = '#1f9d6b'; g.lineWidth = 7; g.beginPath(); spur.forEach(([a, e], i) => i ? g.lineTo(X(a), Y(e)) : g.moveTo(X(a), Y(e))); g.stroke();
      // Der Momentanpol liegt bei Lenkung auch im Stand fest (nur durch den Winkel), sonst folgt er aus v und ω
      const Rv = lenkt ? (d ? L / tan(d) / f : Infinity) : Math.abs(o) < .02 ? Infinity : v / o, pol = Math.abs(Rv) < 5;
      g.save(); g.translate(X(x), Y(y)); g.rotate(-w);   // Fahrzeugkoordinaten: vorwärts = +x, links = -y
      const P = [0, -Rv * M], rad = vorn.flatMap(a => [-.3, .3].map(e => [a, e]));
      if (pol) { g.setLineDash([10, 10]); g.strokeStyle = '#D62728'; g.lineWidth = 3; for (const [a, e] of lenkt ? rad : [[0, 0]]) { g.beginPath(); g.moveTo(a * M, -e * M); g.lineTo(...P); g.stroke(); } g.setLineDash([]); }
      g.fillStyle = '#2F6FDF'; g.fillRect(mitte * M - 72, -38, 144, 76);
      g.fillStyle = '#222';
      if (f === 3) for (const e of [-1, 1]) { g.beginPath(); g.roundRect(-KETTE / 2 * M, e * 51 - 13, KETTE * M, 26, 12); g.fill(); }
      else for (const [a, e] of rad) { g.save(); g.translate(a * M, -e * M); if (lenkt && pol) g.rotate(-Math.atan(a / (Rv - e))); g.fillRect(-25, -9, 50, 18); g.restore(); }
      g.fillStyle = '#fff'; g.beginPath(); g.moveTo(mitte * M + 28, -16); g.lineTo(mitte * M + 54, 0); g.lineTo(mitte * M + 28, 16); g.fill();
      const pfeil = (x0, y0, x1, y1, f, b) => { const q = Math.atan2(y1 - y0, x1 - x0), n = Math.hypot(x1 - x0, y1 - y0); if (n < 6) return; g.strokeStyle = g.fillStyle = f; g.lineWidth = b; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1 - 14 * Math.cos(q), y1 - 14 * Math.sin(q)); g.stroke(); g.beginPath(); g.moveTo(x1, y1); g.lineTo(x1 - 22 * Math.cos(q - .5), y1 - 22 * Math.sin(q - .5)); g.lineTo(x1 - 22 * Math.cos(q + .5), y1 - 22 * Math.sin(q + .5)); g.fill(); };
      const hebel = f === 3 ? KETTE / 2 : L / 2, quer = lenkt ? 0 : Math.abs(o) * hebel;
      if (!lenkt) { pfeil(0, -76, l * 100, -76, '#E67E22', 8); pfeil(0, 76, r * 100, 76, '#E67E22', 8); for (const a of [-hebel, hebel]) { const s = -Math.sign(o * a), k = Math.min(110, 24 + quer * 90); if (quer > .02) pfeil(a * M, s * 30, a * M, s * (72 + k), '#D62728', 8); } }
      if (pol) { g.fillStyle = '#D62728'; g.strokeStyle = '#fff'; g.lineWidth = 3; g.beginPath(); g.arc(...P, 13, 0, 7); g.fill(); g.stroke(); }
      g.restore();
      const R = pol || Math.abs(Rv) < 100 ? zahl(Math.abs(Rv), 2) + ' m' : '∞';
      const boden = lenkt ? `<b style="color:#12734c">${t('Räder rollen sauber ab', 'Wheels roll cleanly')}</b>` : quer < .02 ? `<b style="color:#12734c">${t('kein Querrutschen', 'no sideways slip')}</b>` : `<b style="color:#D62728">${t('rutscht quer mit', 'slips sideways at')} ${zahl(quer, 2)} m/s</b>`;
      root.querySelector('.erg').innerHTML = `<b>v</b> = ${zahl(v, 2)} m/s · <b>ω</b> = ${zahl(o, 2)} rad/s<br><b>R</b> = ${R}<br>${t('kleinster Radius', 'smallest radius')}: <b>${ENG[f]}</b><br>${boden}`;
      root.dataset.kiState = `${N[f]}, ` + (lenkt ? t(`Radstand 0,6 m: Tempo ${zahl(v, 1)} m/s, Lenkwinkel ${d}°`, `wheelbase 0.6 m: speed ${zahl(v, 1)} m/s, steering angle ${d}°`) : t(`Spurbreite 0,6 m: links ${zahl(l, 1)} m/s, rechts ${zahl(r, 1)} m/s`, `track width 0.6 m: left ${zahl(l, 1)} m/s, right ${zahl(r, 1)} m/s`)) + ` → ` + root.querySelector('.erg').innerText.replace(/\n/g, ', ');
    }
    function takt(ts) { if (!an) return; const d = Math.min(.05, (ts - (letzte || ts)) / 1000); letzte = ts; schritt(d * 1.5); bild(); rid = requestAnimationFrame(takt); }
    const vorlauf = () => { start(); for (let i = 0; i < 60; i++) schritt(.03); bild(); };
    vorlauf();
    const neu = () => { if (fw.value !== alt) { alt = fw.value; vorlauf(); } else { spur = [[x, y]]; bild(); } };
    root.addEventListener('input', neu); root.addEventListener('change', () => { if (fw.value !== alt) neu(); else bild(); });
    root.addEventListener('click', e => { const q = e.target.closest('[data-f]'); if (q) { fw.value = q.dataset.f; root.dispatchEvent(new Event('input')); } });
    root.querySelector('.neu').addEventListener('click', () => { start(); bild(); });
    sichtbar(c, () => { if (!DRUCK && !RUHIG) { an = true; letzte = 0; rid = requestAnimationFrame(takt); } }, () => { an = false; cancelAnimationFrame(rid); });
  }

  /* Wenden in die nächste Gasse mit vier gleich großen Fahrzeugen: 2,2 m lang, 1,5 m breit, Radstand 1,5 m, Lenkwinkel bis 35°.
     Bezugspunkt wie bei kinematik. Gewendet wird, sobald die Hinterachse am Reihenende ist. Für jede Wende wird der Umriss
     entlang der Bahn mitgeführt; sein höchster Punkt ist das nötige Vorgewende. */
  const FZ = { l: 2.2, b: 1.5, ra: 1.5, hinten: .35 }, RA = FZ.ra / Math.tan(35 * Math.PI / 180);
  function wende(art, R, d, ack) {
    const q = Math.PI / 180, unten = -1.6, y0 = art === 'stelle' ? Math.hypot(FZ.l, FZ.b) / 2 : ack ? 0 : FZ.ra / 2; let x = 0, y = unten, w = 90 * q; const P = [], teil = [], um = [];
    const ecken = () => { const [h, v] = ack ? [-FZ.hinten, FZ.l - FZ.hinten] : [-FZ.l / 2, FZ.l / 2]; return [[h, -FZ.b / 2], [v, -FZ.b / 2], [v, FZ.b / 2], [h, FZ.b / 2]].map(([a, e]) => [x + a * Math.cos(w) - e * Math.sin(w), y + a * Math.sin(w) + e * Math.cos(w)]); };
    const punkt = () => { P.push([x, y]); um.push(ecken()); };
    const zug = (f, z) => { const i = P.length; punkt(); f(); teil.push([z, P.slice(i)]); };
    const gerade = m => { for (let i = 0; i < 24; i++) { x += m / 24 * Math.cos(w); y += m / 24 * Math.sin(w); punkt(); } };
    const bogen = (g, r) => { const n = Math.max(4, Math.round(Math.abs(g) / 3)), da = g * q / n; for (let i = 0; i < n; i++) { const sg = 2 * r * Math.sin(Math.abs(da) / 2); x += sg * Math.cos(w + da / 2); y += sg * Math.sin(w + da / 2); w += da; punkt(); } };
    const drehen = g => { for (let i = 0; i < 30; i++) { w += g * q / 30; punkt(); } };
    zug(() => gerade(y0 - unten), 'v');
    if (art === 'stelle') { zug(() => { drehen(-90); gerade(d); drehen(-90); }, 'v'); }
    else if (art === 'bogen') zug(() => { bogen(-90, R); gerade(d - 2 * R); bogen(-90, R); }, 'v');
    else if (art === 'schleife') { const a = Math.acos((d / 2 + R) / (2 * R)) / q; zug(() => { bogen(a, R); bogen(-(180 + 2 * a), R); bogen(a, R); }, 'v'); }
    else { zug(() => bogen(-90, R), 'v'); zug(() => gerade(-(2 * R - d)), 'r'); zug(() => bogen(-90, R), 'v'); }
    zug(() => gerade(y - unten), 'v');
    return { teil, um, tief: Math.max(...um.flat().map(e => e[1])) };
  }
  function vorgewende(root) {
    schirm(root);
    const N = [[t('Differentialantrieb', 'Differential drive'), 0], ['Ackermann', RA], [t('Allradlenkung', 'All-wheel steering'), RA / 2], [t('Raupe', 'Tracks'), 0]], W = { stelle: t('auf der Stelle', 'on the spot'), bogen: t('Bogen', 'arc'), schleife: t('Schleife', 'loop'), kehre: t('Kehrwende', 'three-point turn') };
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 1fr auto;gap:26px;align-items:center;margin-bottom:8px" class="o"></div><div class="p" style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px"></div><div class="k1-fazit" style="text-align:center;font-size:18px;margin-top:6px"></div>`;
    root.querySelector('.o').innerHTML = regler([[t('Vorgewende', 'Headland'), 'm', 2, 7, .1, 6, 1], [t('Reihenabstand', 'Row spacing'), 'm', 2.5, 5, .1, 3.5, 1]]).replace(/<label>/g, '<label style="display:grid;grid-template-columns:130px 1fr 60px;gap:10px;align-items:center;font-size:19px">').replace(/<input/g, '<input style="min-width:0;width:100%"') + `<button type="button" class="sch" style="font-size:18px"></button><input type="hidden" class="s" value="0">`;
    const S = root.querySelector('.s'); root.querySelector('.sch').addEventListener('click', () => { S.value = S.value === '1' ? '0' : '1'; root.dispatchEvent(new Event('input')); });
    bei(root, () => {
      const [H, d] = werte(root), scho = S.value === '1', sch = root.querySelector('.sch'); sch.textContent = (scho ? '☑ ' : '☐ ') + t('Gras schonen: Bögen ab 2 m', 'protect grass: arcs from 2 m'); sch.className = 'sch' + (scho ? ' haupt' : '');
      const E = N.map(([n, r0], i) => {
        const starr = i === 0 || i === 3, R = starr && scho ? 2 : r0, arten = R === 0 ? ['stelle'] : 2 * R <= d ? ['bogen'] : ['schleife', 'kehre'], K = arten.map(a => ({ a, ...wende(a, R, d, i === 1) }));
        const g = K.find(k => k.tief <= H + .001), k = g || K.reduce((m, z) => z.tief < m.tief ? z : m); return { n, i, k, ok: !!g, starr, radiert: starr && !scho };
      });
      const s = 24, X = v => 128 + (v - d / 2) * s, Y = v => 196 - v * s, form = u => u.map(([a, b], i) => (i ? 'L' : 'M') + X(a).toFixed(1) + ' ' + Y(b).toFixed(1)).join('') + 'Z', bahn = p => p.map(([a, b], i) => (i ? 'L' : 'M') + X(a).toFixed(1) + ' ' + Y(b).toFixed(1)).join('');
      root.querySelector('.p').innerHTML = E.map(({ n, k, ok, radiert, starr }) => {
        const c = ok ? '#1f9d6b' : '#D62728', um = k.um, spur = um.filter((_, i) => i % 5 === 0).map(u => `<path d="${form(u)}" fill="#2F6FDF" opacity=".07"/>`).join('');
        const baum = [-1.5, -.5, .5, 1.5, 2.5].map(m => [0, -1.1].map(b => `<circle cx="${X(m * d)}" cy="${Y(b - .15)}" r="9" fill="#7FBF7A"/><circle cx="${X(m * d)}" cy="${Y(b - .15)}" r="3" fill="#7A5A3A"/>`).join('')).join('');
        const a = k.a === 'kehre' ? t('1-mal rückwärts', 'reverses once') : k.a === 'stelle' ? t('dreht zweimal', 'pivots twice') : t('nur vorwärts', 'forwards only');
        return `<div style="border:2.5px solid ${c};border-radius:10px;overflow:hidden;text-align:center;font-size:17px;line-height:1.3"><div style="font-weight:bold;font-size:19px;padding:4px 0 2px">${n}</div><svg viewBox="0 0 256 242" style="display:block;width:100%"><rect width="256" height="242" fill="#EAF4E4"/><rect y="${Y(H)}" width="256" height="${H * s}" fill="#F8E3CD"/><path d="M0 ${Y(H)}H256" stroke="#7A5A3A" stroke-width="5"/>${baum}${spur}<path d="${form(um[0])}" fill="#2F6FDF" opacity=".85"/>${k.teil.map(([z, p]) => `<path d="${bahn(p)}" fill="none" stroke="${z === 'r' ? '#E67E22' : '#17428f'}" stroke-width="4"${z === 'r' ? ' stroke-dasharray="7 5"' : ''}/>`).join('')}<path d="M${X(d) - 8} ${Y(-1.1)}l8 13l8 -13z" fill="#17428f"/></svg>
          <div style="padding:5px 6px 7px"><b>${W[k.a]}</b>, ${a}<br><b style="color:${ok ? '#12734c' : '#D62728'}">${ok ? '✓' : '✗'} ${t('braucht', 'needs')} ${zahl(Math.ceil(k.tief * 10 - .001) / 10, 1)} m</b><br><span style="color:${radiert ? '#D62728' : '#12734c'}">${radiert ? t('radiert die Grasnarbe', 'scrubs the grass') : starr ? t('radiert nur wenig', 'scrubs only a little') : t('Räder rollen ab', 'wheels roll')}</span></div></div>`;
      }).join('');
      const gut = E.filter(e => e.ok), rein = gut.filter(e => !e.radiert);
      root.querySelector('.k1-fazit').innerHTML = `${t('Es passen', 'Fitting')}: <b>${gut.length ? gut.map(e => e.n).join(', ') : t('keines', 'none')}</b> · ${t('davon ohne starkes Radieren', 'of these without heavy scrubbing')}: <b>${rein.length ? rein.map(e => e.n).join(', ') : t('keines', 'none')}</b>`;
      root.dataset.kiState = `${t('Vorgewende', 'Headland')} ${zahl(H, 1)} m, ${t('Reihenabstand', 'row spacing')} ${zahl(d, 1)} m, ${t('Gras schonen', 'protect grass')}: ${scho ? t('ja', 'yes') : t('nein', 'no')}. ` + E.map(e => `${e.n}: ${W[e.k.a]}, ${zahl(e.k.tief, 1)} m, ${e.ok ? t('passt', 'fits') : t('passt nicht', 'does not fit')}`).join('; ');
    });
  }

  /* Energiemodell (Beispielwerte, keine Messung):
   *   Messer drehen  = 1,5 kW je Meter Breite (auch ohne Gras)      Schneiden = Bewuchs [kWh/ha] × Flächenleistung [ha/h]
   *   Fahren         = Wert bei 4 km/h, wächst proportional zum Tempo */
  const LEER = 1.5, leistung = (e, f, b, v) => { const fl = b * v / 10, d = LEER * b, c = e * fl, r = f * v / 4; return { fl, d, c, r, P: d + c + r }; };
  function energie(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:430px 1fr;gap:34px;align-items:center"><div class="k1-kar" style="display:grid;gap:8px"></div><div><svg viewBox="0 0 640 330"></svg></div></div><div class="k1-fazit" style="font-size:21px;text-align:center"></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Akku nutzbar', 'Usable battery'), 'kWh', 2, 40, 1, 10], [t('Arbeitsbreite', 'Working width'), 'm', .8, 3, .1, 1.5, 1], [t('Tempo', 'Speed'), 'km/h', 1, 8, .5, 4, 1], [t('Bewuchs', 'Vegetation'), 'kWh/ha', 1, 8, .5, 3, 1], [t('Fahren bei 4 km/h', 'Driving at 4 km/h'), 'kW', .2, 3, .1, 1, 1]]).replace(/<label>/g, '<label style="grid-template-columns:168px 1fr 100px">').replace(/<input/g, '<input style="min-width:0;width:100%"');
    const q0 = leistung(3, 1, 1.5, 4), h0 = 10 / q0.P, ha0 = h0 * q0.fl;
    bei(root, () => {
      const [A, b, v, e, f] = werte(root), { fl, d, c, r, P } = leistung(e, f, b, v), h = A / P, ha = h * fl, H = 225 / Math.max(10, P); let y = 280;
      const teil = (w, farbe, n) => { y -= w * H; return `<rect x="20" y="${y}" width="80" height="${w * H}" fill="${farbe}"/>${w * H > 15 ? `<text x="108" y="${y + w * H / 2 + 6}" font-size="16.5" fill="#333">${n} ${zahl(w, 1)}</text>` : ''}`; };
      const balken = (yy, w, mx, ref, farbe, tx, n) => `<text x="265" y="${yy}" font-size="22" fill="#555">${n}</text><rect x="265" y="${yy + 14}" width="350" height="42" rx="6" fill="#eef1f4"/><rect x="265" y="${yy + 14}" width="${Math.min(1, w / mx) * 350}" height="42" rx="6" fill="${farbe}"/><path d="M${265 + ref / mx * 350} ${yy + 8}v54" stroke="#222" stroke-width="2.5" stroke-dasharray="6 4"/><text x="${w / mx > .3 ? 278 : 265 + Math.max(w, ref) / mx * 350 + 12}" y="${yy + 43}" font-size="22" font-weight="bold" fill="${w / mx > .3 ? '#fff' : '#222'}">${tx}</text>`;
      root.querySelector('svg').innerHTML = `${teil(d, '#E67E22', t('Messer drehen', 'spin blades'))}${teil(c, '#F2B36B', t('Schneiden', 'cut'))}${teil(r, '#1f9d6b', t('Fahren', 'drive'))}<path d="M8 280H235" stroke="#888" stroke-width="2"/><text x="20" y="312" font-size="20" font-weight="bold">${t('Leistung', 'Power')}: ${zahl(P, 1)} kW</text>
        ${balken(70, h, 8, h0, '#2F6FDF', zahl(h, 1) + ' h', t('Einsatzdauer', 'Running time'))}${balken(190, ha, 5, ha0, '#12734c', zahl(ha, 2) + ' ha', t('Fläche je Akkuladung', 'Area per charge'))}<text x="265" y="312" font-size="16" fill="#777">${t('gestrichelt: Startwerte · Skala 8 h und 5 ha', 'dashed: initial values · scale 8 h and 5 ha')}</text>`;
      const l = Math.max(0, Math.ceil(8 / h - 1e-9) - 1), ld = l ? t(`<b>${l}-mal</b> nachladen`, `recharge <b>${l} time${l === 1 ? '' : 's'}</b>`) : t('<b>nicht</b> nachladen', '<b>not</b> recharge');
      root.querySelector('.k1-fazit').innerHTML = t(`Verbrauch: <b>${zahl(P / fl, 1)} kWh/ha</b>. Für 8 Stunden Arbeit muss die Maschine ${ld}. Anteil des Mulchwerks: <b>${zahl(100 * (d + c) / P)} %</b>.`, `Consumption: <b>${zahl(P / fl, 1)} kWh/ha</b>. For 8 hours of work the machine must ${ld}. Share of the blades: <b>${zahl(100 * (d + c) / P)}%</b>.`);
      root.dataset.kiState = `${t('Akku', 'Battery')} ${A} kWh, ${zahl(b, 1)} m, ${zahl(v, 1)} km/h, ${t('Bewuchs', 'vegetation')} ${zahl(e, 1)} kWh/ha, ${t('Mulchwerk', 'blades')} ${zahl(d + c, 1)} kW, ${t('Fahren', 'traction')} ${zahl(r, 1)} kW → ${zahl(h, 1)} h, ${zahl(ha, 2)} ha, ${zahl(P / fl, 1)} kWh/ha`;
    });
  }
  /* Welche Klasse lohnt sich? Jahreskosten je ha über der Betriebsgröße. Nur Kosten, die sich zwischen den Varianten unterscheiden.
     Maschine: Kaufpreis * (1/8 + 2 % Zins + 5 % Wartung) wie in Kapitel 11, ohne Restwert. Beispielpreise in Tsd. €. */
  const PREIS = { traktor: 80, satz: 45, traeger: 150, spezial: 40 }, satzFuer = jahre => 1 / jahre + .02 + .05;   // Abschreibung über die Nutzungsdauer, Zinsen, Wartung
  function betrieb(root) {
    schirm(root);
    const N = [[t('Fahrer', 'Driver'), '#5b6874'], [t('Autonomer Traktor', 'Autonomous tractor'), '#2F6FDF'], [t('Geräteträger', 'Carrier'), '#1f9d6b'], [t('Spezialroboter', 'Specialised robot'), '#8E44AD']];
    const S = [t('Traktor vorhanden, nachrüstbar', 'Tractor exists, can be retrofitted'), t('Traktor vorhanden, nicht nachrüstbar', 'Tractor exists, cannot be retrofitted'), t('Neuer Traktor ist ohnehin fällig', 'New tractor is due anyway')];
    root.innerHTML = `<div style="display:grid;grid-template-columns:400px 1fr;gap:26px;align-items:center"><div><div class="k1-kar" style="display:grid;gap:0;padding:4px 12px"></div><div style="display:grid;gap:4px;margin-top:6px">${S.map((n, i) => `<button type="button" data-s="${i}" style="font-size:16px;padding:3px 8px">${n}</button>`).join('')}</div><input type="hidden" class="s" value="0"></div><div style="position:relative"><svg viewBox="0 0 700 352" style="touch-action:manipulation"></svg><div class="pop" role="status" style="display:none;position:absolute;width:350px;box-sizing:border-box;background:#fff;border:2.5px solid #888;border-radius:10px;box-shadow:0 4px 16px rgba(0,0,0,.25);padding:7px 13px 8px;font-size:16px;line-height:1.3;pointer-events:none;z-index:5"></div></div></div><div class="k1-fazit" style="text-align:center;font-size:18px;line-height:1.3;margin-top:6px"></div><div style="text-align:center"><span style="display:inline-block;margin-top:4px;background:#FFF4D6;border:1.5px solid #E6A700;border-radius:8px;padding:1px 14px;font-size:16px;color:#5c4300"><b>⚠ ${t('Achtung', 'Note')}:</b> ${t('gerechnet mit angenommenen Beispielwerten, keine Kaufempfehlung', 'calculated with assumed example values, not a purchase recommendation')}</span></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Betriebsgröße', 'Farm size'), 'ha', 5, 120, 1, 30], [t('Pflegearbeit', 'Care work'), 'h/ha', 10, 40, 1, 20], [t('Lohn', 'Wage'), '€/h', 15, 40, 1, 25], [t('Aufsicht', 'Supervision'), '%', 0, 100, 5, 20], [t('Anteil Spezialroboter', 'Share, special. robot'), '%', 5, 100, 5, 25], [t('Neuer Traktor', 'New tractor'), t('T€', 'k€'), 40, 150, 5, PREIS.traktor], [t('Nachrüstsatz', 'Retrofit kit'), t('T€', 'k€'), 10, 100, 5, PREIS.satz], [t('Geräteträger', 'Carrier'), t('T€', 'k€'), 50, 250, 5, PREIS.traeger], [t('Spezialroboter', 'Specialised robot'), t('T€', 'k€'), 5, 150, 1, PREIS.spezial], [t('Nutzungsdauer', 'Service life'), t('Jahre', 'years'), 3, 20, 1, 8]]).replace(/<label>/g, '<label style="grid-template-columns:166px 1fr 68px;font-size:16.5px;line-height:1.12;margin:1.5px 0">').replace(/<input/g, '<input style="min-width:0;width:100%"');
    root.addEventListener('click', e => { const b = e.target.closest('[data-s]'); if (b) { root.querySelector('.s').value = b.dataset.s; root.dispatchEvent(new Event('input')); } });
    // Pop-up: Woraus setzen sich die Kosten der Kurve unter der Maus zusammen? (Maus, Tippen oder Tab auf einen Namen)
    const svg = root.querySelector('svg'), pop = root.querySelector('.pop'); let zeig = null;
    const weg = () => { pop.style.display = 'none'; const m = svg.querySelector('.mark'); if (m) m.innerHTML = ''; };
    const maus = e => {
      if (!zeig) return; const k = svg.getBoundingClientRect(), x = (e.clientX - k.left) / k.width * 700, y = (e.clientY - k.top) / k.height * 352, i = zeig.treffer(x, y);
      if (i) zeig.an(...i); else weg();
    };
    svg.addEventListener('pointermove', maus); svg.addEventListener('pointerdown', maus); svg.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') weg(); });
    svg.addEventListener('focusin', e => { const g = e.target.closest('[data-n]'); if (g && zeig) zeig.an(+g.dataset.n); }); svg.addEventListener('focusout', weg);
    bei(root, () => {
      const [G, h, w, a, m, pT, pS, pG, pR, J] = werte(root), SATZ = satzFuer(J), P = { traktor: pT, satz: pS, traeger: pG, spezial: pR }, MULCH = m / 100, s = +root.querySelector('.s').value, neu = s === 2 ? P.traktor : 0, q = a / 100;
      const fest = [neu, s === 1 ? Infinity : P.satz + neu, P.traeger, P.spezial + neu].map(p => p * 1000 * SATZ), je = [h * w, h * w * q, h * w * q, h * w * (1 - MULCH + MULCH * q)];
      const da = i => fest[i] < Infinity; // nicht nachrüstbar: Variante entfällt
      const K = (i, g) => fest[i] / g + je[i], best = [0, 1, 2, 3].reduce((m, i) => K(i, G) < K(m, G) ? i : m, 0), ab = i => { const d = je[0] - je[i]; return d > 0 ? Math.max(0, (fest[i] - fest[0]) / d) : Infinity; };
      root.querySelectorAll('[data-s]').forEach(b => { b.className = +b.dataset.s === s ? 'haupt' : ''; });
      const M = Math.max(600, Math.ceil(je[0] * 1.7 / 200) * 200), X = g => 62 + g / 120 * 620, Y = v => 283 - Math.min(v, M) / M * 257, st = M > 1200 ? 400 : 200;
      const linie = i => { let d = ''; for (let g = 1; g <= 120; g++) { const v = K(i, g); if (v <= M) d += (d ? 'L' : 'M') + X(g).toFixed(1) + ' ' + Y(v).toFixed(1); } return `<path d="${d}" fill="none" stroke="${N[i][1]}" stroke-width="${i === best ? 6 : 3}"${i ? '' : ' stroke-dasharray="10 6"'}/>`; };
      // Unter jedem Namen steht, was der Betrieb dafür kauft: nur so ist sichtbar, warum sich eine Kurve ändert
      const LX = [40, 165, 350, 500], T = neu ? `${t('Traktor', 'tractor')} ${P.traktor}` : '', E = t(' T€', ' k€'), KAUF = [T ? T + E : t('kein Kauf', 'no purchase'), s === 1 ? t('nicht nachrüstbar', 'cannot be retrofitted') : `${T && T + ' + '}${T ? t('Satz', 'kit') : t('Nachrüstsatz', 'retrofit kit')} ${P.satz}${E}`, `${t('Maschine', 'machine')} ${P.traeger}${E}`, `${T && T + ' + '}${t('Roboter', 'robot')} ${P.spezial}${E}`];
      let gitter = ''; for (let v = 0; v <= M; v += st) gitter += `<path d="M62 ${Y(v)}H682" stroke="#e3e8ec"/><text x="55" y="${Y(v) + 5}" text-anchor="end" font-size="15">${v}</text>`;
      weg();
      svg.innerHTML = `${gitter}${[0, 20, 40, 60, 80, 100, 120].map(g => `<text x="${X(g)}" y="302" text-anchor="middle" font-size="15">${g}</text>`).join('')}<text x="66" y="17" font-size="15" fill="#555">${t('Kosten je Hektar und Jahr in €', 'Cost per hectare and year in €')}</text><text x="682" y="17" text-anchor="end" font-size="15" fill="#555">${t('waagerecht: Betriebsgröße in ha', 'horizontal: farm size in ha')}</text>
        <path d="M${X(G)} 26V283" stroke="#222" stroke-width="2" stroke-dasharray="4 5"/>${[0, 1, 2, 3].map(linie).join('')}${[0, 1, 2, 3].map(i => K(i, G) <= M ? `<circle cx="${X(G)}" cy="${Y(K(i, G))}" r="${i === best ? 8 : 5}" fill="${N[i][1]}" stroke="#fff" stroke-width="2"/>` : '').join('')}
        ${DRUCK ? '' : `<text x="682" y="38" text-anchor="end" font-size="15" font-weight="bold" fill="#0079A8">${t('Maus auf eine Kurve: Kosten im Detail', 'Point at a curve: costs in detail')}</text>`}<g class="mark" pointer-events="none"></g>
        ${N.map(([n, c], i) => `<g data-n="${i}"${da(i) ? ' tabindex="0" style="cursor:help"' : ' opacity=".5"'}><rect x="${LX[i]}" y="314" width="15" height="15" rx="3" fill="${c}"/><text x="${LX[i] + 20}" y="327" font-size="15.5" font-weight="${i === best ? 'bold' : 'normal'}">${n}</text><text x="${LX[i]}" y="346" font-size="14" fill="#555">${KAUF[i]}</text></g>`).join('')}`;
      const z = i => { const g = ab(i); return `${N[i][0]} ${g > 500 ? t('nie', 'never') : g < 1 ? t('immer', 'always') : t('ab ', 'from ') + zahl(Math.ceil(g)) + ' ha'}`; };
      const eur = v => DE ? zahl(v) + ' €' : '€' + zahl(v), std = v => zahl(v, (String(+v.toFixed(2)).split('.')[1] || '').length) + ' h';
      zeig = {
        treffer: (x, y) => {   // Name in der Legende: gewählte Betriebsgröße; sonst nächste Kurve an der Mausposition
          if (y > 306) { const i = LX.filter(l => x >= l).length - 1; return i >= 0 && da(i) ? [i, G] : null; }
          const g = Math.round((x - 62) / 620 * 120); if (g < 1 || g > 120) return null;
          const n = [0, 1, 2, 3].filter(i => da(i) && K(i, g) <= M).map(i => [Math.abs(Y(K(i, g)) - y), i]).sort((p, r) => p[0] - r[0])[0]; return n && n[0] < 24 ? [n[1], g] : null;
        },
        an: (i, g = G) => {
          const c = N[i][1], kauf = (p, n, f = c) => [n, `${eur(p * 1000)} · ${zahl(SATZ, 3)} / ${g} ha`, p * 1000 * SATZ / g, f], frei = i === 0 ? 0 : i === 3 ? MULCH : 1;
          const Z = [neu && i !== 2 ? kauf(neu, t('Neuer Traktor', 'New tractor'), '#8593a0') : 0, i ? kauf([0, P.satz, P.traeger, P.spezial][i], [0, t('Nachrüstsatz', 'Retrofit kit'), t('Maschine', 'Machine'), t('Roboter', 'Robot')][i]) : 0,
            frei < 1 ? [t('Selbst fahren', 'Driving yourself'), `${std(h * (1 - frei))} · ${eur(w)}`, h * w * (1 - frei), '#F0A03C'] : 0, frei ? [t('Aufsicht', 'Supervision'), `${std(h * frei * q)} · ${eur(w)}`, h * w * frei * q, '#F6CF9A'] : 0].filter(Boolean);
          const sum = K(i, g), ohne = sum - P.spezial * 1000 * SATZ / g;
          pop.innerHTML = `<div style="display:flex;justify-content:space-between;font-weight:bold;font-size:18px;color:${c}"><span>${N[i][0]}, ${g} ha</span><span>${eur(sum)}/ha</span></div><div style="display:flex;height:16px;border-radius:4px;overflow:hidden;margin:4px 0 5px">${Z.map((z, k) => `<div style="width:${z[2] / sum * 100}%;background:${z[3]};${k ? 'border-left:2px solid #fff' : ''}"></div>`).join('')}</div>${Z.map(z => `<div style="display:grid;grid-template-columns:14px 1fr auto;gap:8px;align-items:center;margin-top:2px"><i style="width:14px;height:14px;border-radius:3px;background:${z[3]}"></i><span><b>${z[0]}</b><br><span style="color:#555;font-size:15px">${z[1]}</span></span><b>${eur(z[2])}</b></div>`).join('')}${i === 3 ? `<div style="border-top:1px solid #dde3e8;margin-top:5px;padding-top:4px;color:#5f2c78">${t(`Selbst geschenkt blieben <b>${eur(ohne)}/ha</b>.`, `Even for free, <b>${eur(ohne)}/ha</b> would remain.`)}</div>` : ''}`;
          const x = X(g), y = Y(sum); Object.assign(pop.style, { display: 'block', borderColor: c, left: x < 350 ? (x + 18) / 7 + '%' : 'auto', right: x < 350 ? 'auto' : (718 - x) / 7 + '%', top: '0' });
          const H = svg.clientHeight || 352; pop.style.top = Math.max(0, Math.min(H - pop.offsetHeight, y / 352 * H - pop.offsetHeight / 2)) + 'px';
          svg.querySelector('.mark').innerHTML = sum <= M ? `<path d="M${x} ${y}V283" stroke="${c}" stroke-width="2" stroke-dasharray="3 4"/><circle cx="${x}" cy="${y}" r="9" fill="${c}" stroke="#fff" stroke-width="3"/>` : '';
        }
      };
      // Höchstpreis: Bis zu welchem Kaufpreis ist der Spezialroboter günstiger als die beste andere Lösung?
      const rest = [0, 1, 2].filter(da).reduce((x, i) => K(i, G) < K(x, G) ? i : x, 0), max = Math.round(((K(rest, G) - je[3]) * G / SATZ - neu * 1000) / 100) * 100;
      const ziel = max > 0 ? t(`Der Spezialroboter ist bei ${G} ha die beste Lösung, wenn er weniger als rund <span style="font-size:1.2em">${zahl(max)} €</span> kostet.`, `At ${G} ha the specialised robot is the best solution if it costs less than about <span style="font-size:1.2em">€${zahl(max)}</span>.`) : t(`Bei ${G} ha hilft dem Spezialroboter nicht einmal ein Preis von 0 €: Es bleiben ${zahl(neu * 1000 * SATZ / G + je[3])} €/ha ${neu ? 'für Arbeit und Traktor' : 'Arbeit'}.<br>${N[rest][0]}: insgesamt nur ${zahl(K(rest, G))} €/ha.`, `At ${G} ha even a price of €0 does not help the specialised robot: €${zahl(neu * 1000 * SATZ / G + je[3])}/ha ${neu ? 'for labour and tractor' : 'of labour'} remain.<br>${N[rest][0]}: only €${zahl(K(rest, G))}/ha in total.`);
      root.querySelector('.k1-fazit').innerHTML = `<div style="display:inline-block;background:#F4ECF8;border:2px solid #8E44AD;border-radius:8px;padding:3px 16px;margin-bottom:4px;font-weight:bold;color:#5f2c78">${ziel}</div><br>${t(`Bei ${G} ha am günstigsten`, `Cheapest at ${G} ha`)}: <b style="color:${N[best][1]}">${N[best][0]}</b> (${zahl(K(best, G))} €/ha)<br>${t('Günstiger als mit Fahrer', 'Cheaper than with a driver')}: ${[1, 2, 3].filter(da).map(z).join(' · ')}${s === 1 ? t(' · Nachrüsten nicht möglich', ' · retrofit not possible') : ''}`;
      root.dataset.kiState = `${S[s]}; ${t('Nutzungsdauer', 'service life')} ${J}; ${G} ha, ${h} h/ha, ${w} €/h, ${t('Aufsicht', 'supervision')} ${a} %, ${t('Anteil des Spezialroboters an der Pflegearbeit', 'share of the specialised robot in care work')} ${m} %. ` + N.map(([n], i) => da(i) ? `${n} ${zahl(K(i, G))} €/ha (${KAUF[i]})` : `${n} ${t('nicht möglich', 'not possible')}`).join(', ') + '. ' + root.querySelector('.k1-fazit').textContent;
    });
  }

  /* Energieträger: Speicher für Leistung mal Zeit. Diesel 0,3 l/kWh und 0,84 kg/l, Akku 0,15 kWh/kg, Solar 1 kWh je m² und Tag (Richtwerte). */
  function traeger(root) {
    schirm(root);
    const F = [[t('Kleiner Mulcher', 'Small mulcher'), 5, 8], [t('Pflege im Obstbau', 'Orchard care'), 25, 8], [t('Grubbern', 'Cultivating'), 80, 10]];
    const K = [[t('Diesel', 'Diesel'), '#5b6874', t('Innotrac Caesar', 'Innotrac Caesar'), t('bewährt, schnell getankt', 'proven, quick to refuel'), t('Kraftfluss verrät keine Last', 'drive does not reveal the load')], [t('Dieselelektrisch', 'Diesel-electric'), '#C2640F', 'AgXeed AgBot', t('lange Einsätze, genau regelbar', 'long shifts, precise control'), t('Abgas, zwei Systeme an Bord', 'exhaust, two systems on board')], [t('Batterie', 'Battery'), '#2F6FDF', t('unser Mulcher', 'our mulcher'), t('leise, vor Ort abgasfrei', 'quiet, no local exhaust'), t('schwer, muss laden', 'heavy, has to charge')], [t('Solar', 'Solar'), '#8E44AD', 'FarmDroid FD20', t('lädt während der Arbeit', 'charges while working'), t('nur sehr kleine Leistung', 'only very low power')]];
    root.innerHTML = `<div class="k1-leiste" style="margin:0 0 8px">${F.map(([n], i) => `<button type="button" data-f="${i}">${n}</button>`).join('')}</div><div class="r" style="display:grid;grid-template-columns:1fr 1fr;gap:26px"></div><div class="c" style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:10px"></div><div class="k1-fazit" style="text-align:center;font-size:20px"></div>`;
    root.querySelector('.r').innerHTML = regler([[t('Mittlere Leistung', 'Average power'), 'kW', 1, 120, 1, 5], [t('Arbeitszeit am Stück', 'Hours without a break'), 'h', 1, 20, 1, 8]]).replace(/<label>/g, '<label style="display:grid;grid-template-columns:200px 1fr 70px;gap:10px;align-items:center;font-size:20px">').replace(/<input/g, '<input style="min-width:0;width:100%"');
    root.addEventListener('click', e => { const b = e.target.closest('[data-f]'); if (b) { const R = root.querySelectorAll('input[type=range]'); R[0].value = F[b.dataset.f][1]; R[1].value = F[b.dataset.f][2]; root.dispatchEvent(new Event('input')); } });
    bei(root, () => {
      const [P, h] = werte(root), E = P * h, l = E * .3, kg = l * .84, ak = E / .15, m2 = E, ru = v => zahl(v >= 1000 ? Math.round(v / 100) * 100 : v >= 100 ? Math.round(v / 10) * 10 : Math.round(v));
      const gut = ['#1f9d6b', t('machbar', 'feasible')], mit = ['#B87900', t('nur mit Laden oder Wechseln', 'only with charging or swapping')], weg = ['#D62728', t('nicht machbar', 'not feasible')];
      const W = [gut, gut, ak <= 300 ? gut : ak <= 1000 ? mit : [weg[0], t('zu schwer', 'too heavy')], m2 <= 10 ? gut : [weg[0], t('zu wenig Fläche', 'not enough area')]], Z = [`${ru(kg)} kg`, `${ru(kg)} kg`, `${ru(ak)} kg`, `${ru(m2)} m²`], U = [t(`${ru(l)} l im Tank`, `${ru(l)} l in the tank`), t(`${ru(l)} l im Tank`, `${ru(l)} l in the tank`), t('Akku', 'battery'), t('Solarfläche', 'solar panels')];
      root.querySelectorAll('[data-f]').forEach(b => { const [, p, z] = F[b.dataset.f]; b.className = p === P && z === h ? 'haupt' : ''; });
      root.querySelector('.c').innerHTML = K.map(([n, c, b, plus, minus], i) => `<div style="border:2.5px solid ${c};border-radius:10px;overflow:hidden;text-align:center;font-size:17px;line-height:1.3"><div style="background:${c};color:#fff;font-weight:bold;font-size:20px;padding:5px">${n}</div><div style="padding:6px 8px 10px"><div style="color:#666">${t('z. B.', 'e.g.')} ${b}</div><div style="font-size:32px;font-weight:bold;margin-top:4px">${Z[i]}</div><div style="color:#666">${U[i]}</div><div style="color:${W[i][0]};font-weight:bold;min-height:2.6em;display:flex;align-items:center;justify-content:center">${W[i][1]}</div><div style="text-align:left;border-top:1px solid #dde3e8;padding-top:6px"><div style="min-height:2.6em">+ ${plus}</div><div style="min-height:2.6em">− ${minus}</div></div></div></div>`).join('');
      root.querySelector('.k1-fazit').innerHTML = t(`Gebraucht werden <b>${zahl(E)} kWh</b>. Der Akku wiegt dafür rund <b>${zahl(ak / kg)}-mal</b> so viel wie der Diesel.`, `<b>${zahl(E)} kWh</b> are needed. The battery for this weighs about <b>${zahl(ak / kg)} times</b> as much as the diesel.`);
      root.dataset.kiState = `${P} kW, ${h} h. ` + K.map(([n], i) => `${n}: ${Z[i]} (${W[i][1]})`).join('; ');
    });
  }

  /* Blickfeld der Frontkamera auf ebenem Boden. Öffnungswinkel 40° in der Höhe, sichere Erkennung bis 8 m (Annahmen).
     Nötige Sicht = 1,2 × Anhalteweg mit 0,5 s Reaktion und 2 m/s² wie in Kapitel 10; toter Winkel höchstens 1 m (Beispiel). */
  function blickfeld(root) {
    schirm(root);
    const HALB = 20, MAX = 8, TOT = 1, tan = g => Math.tan(g * Math.PI / 180);
    root.innerHTML = `<svg viewBox="0 0 1100 318"></svg><div class="r" style="display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:4px"></div><div class="c" style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:10px"></div>`;
    root.querySelector('.r').innerHTML = regler([[t('Höhe', 'Height'), 'm', .4, 2, .1, 1.2, 1], [t('Neigung', 'Tilt'), '°', 0, 60, 1, 10], [t('Tempo', 'Speed'), 'km/h', 1, 12, 1, 8]]).replace(/<label>/g, '<label style="display:grid;grid-template-columns:80px 1fr 80px;gap:10px;align-items:center;font-size:20px">').replace(/<input/g, '<input style="min-width:0;width:100%"');
    bei(root, () => {
      const [h, a, v] = werte(root), m = v / 3.6, noetig = 1.2 * (m * .5 + m * m / 4), nah = h / tan(a + HALB), geo = a > HALB ? h / tan(a - HALB) : Infinity, fern = Math.min(geo, MAX), okN = nah <= TOT, okF = fern >= noetig;
      const S = 108, x0 = 190, y0 = 236, X = d => x0 + d * S, ky = y0 - h * S, G = '#1f9d6b', R = '#D62728';
      const kegel = `M${x0} ${ky}L${X(nah)} ${y0}L${X(fern)} ${y0}` + (geo > MAX ? `L${X(MAX)} ${Math.max(0, y0 - (h - MAX * tan(a - HALB)) * S)}` : '') + 'Z';
      root.querySelector('svg').innerHTML = `<rect width="1100" height="${y0}" rx="10" fill="#F3F8FC"/><rect y="${y0}" width="1100" height="8" fill="#8a6d4a"/><path d="${kegel}" fill="#2F6FDF" opacity=".2"/>
        <rect x="14" y="${y0 - 62}" width="42" height="40" rx="4" fill="#E67E22"/><rect x="60" y="${y0 - 78}" width="126" height="46" rx="9" fill="#2F6FDF"/><circle cx="88" cy="${y0 - 20}" r="20" fill="#333"/><circle cx="158" cy="${y0 - 20}" r="20" fill="#333"/><path d="M${x0 - 8} ${y0 - 60}V${ky}" stroke="#222" stroke-width="5"/><rect x="-15" y="-9" width="28" height="18" rx="3" fill="#222" transform="translate(${x0} ${ky}) rotate(${a})"/>
        <path d="M${x0} ${y0 + 4}H${X(nah)}" stroke="${R}" stroke-width="10"/><path d="M${X(nah)} ${y0 + 4}H${X(fern)}" stroke="${G}" stroke-width="10"/><path d="M${X(noetig)} ${y0 - 95}V${y0 + 34}" stroke="#222" stroke-width="3" stroke-dasharray="7 5"/>
        <text x="${X(noetig) + 8}" y="${y0 + 32}" font-size="18" font-weight="bold">${t('so weit muss sie sehen', 'has to see this far')}: ${zahl(noetig, 1)} m</text>
        <g font-size="16" fill="#555">${[0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => `<path d="M${X(i)} ${y0 + 48}v7" stroke="#888" stroke-width="2"/><text x="${X(i)}" y="${y0 + 74}" text-anchor="middle">${i}${i === 8 ? ' m' : ''}</text>`).join('')}<path d="M${x0} ${y0 + 48}H${X(8)}" stroke="#888" stroke-width="2"/></g>`;
      const karte = (ok, titel, wert, regel) => `<div style="border:2.5px solid ${ok ? G : R};border-radius:10px;padding:7px 16px;font-size:19px"><b style="color:${ok ? '#12734c' : R}">${ok ? '✓' : '✗'} ${titel}: ${wert}</b><br><span style="color:#555">${regel}</span></div>`;
      const weit = (geo > MAX ? t('bis ', 'up to ') : '') + zahl(fern, 1) + ' m';
      root.querySelector('.c').innerHTML = karte(okN, t('Toter Winkel', 'Blind spot'), zahl(nah, 1) + ' m', t('höchstens 1 m, den Rest deckt die Schaltleiste ab', 'at most 1 m, the bumper switch covers the rest')) + karte(okF, t('Sicht am Boden', 'View on the ground'), weit, t(`mindestens ${zahl(noetig, 1)} m, um rechtzeitig anzuhalten`, `at least ${zahl(noetig, 1)} m to stop in time`));
      root.dataset.kiState = `${t('Kamera', 'Camera')} ${zahl(h, 1)} m, ${t('Neigung', 'tilt')} ${a}°, ${v} km/h. ` + [...root.querySelectorAll('.c > div')].map(d => d.textContent).join('; ');
    });
  }

  /* Kosten und Nutzen je Jahr gegenüber dem Fahrer mit vorhandenem Traktor. Gleiches Modell und gleiche Startwerte wie in betrieb():
     20 h/ha Pflegearbeit, 25 €/h, 20 % Aufsicht. Der Nutzen hängt nicht von der Zahl der Roboter ab, weil die Arbeit nur einmal anfällt.
     Flotte: 11 Mähroboter zu 12,5 T€ (1 ha je 10 Tage, ein Durchgang alle 4 Wochen, 30 ha). */
  function kostennutzen(root) {
    schirm(root);
    const F = [[t('Unser Mulcher', 'Our mulcher'), 40, 1, 30, 25], [t('Zwei Mulcher', 'Two mulchers'), 40, 2, 30, 25], [t('Flotte aus 11 kleinen Mährobotern', 'Fleet of 11 small mowing robots'), 12.5, 11, 30, 25]], g = v => DE ? zahl(v) + ' €' : '€' + zahl(v);
    root.innerHTML = `<div class="k1-leiste" style="margin:0 0 8px">${F.map(([n], i) => `<button type="button" data-f="${i}">${n}</button>`).join('')}</div><div style="display:grid;grid-template-columns:400px 1fr;gap:28px;align-items:center"><div class="k1-kar" style="display:grid;gap:8px"></div><svg viewBox="0 0 700 236"></svg></div><div class="k1-fazit" style="text-align:center;font-size:20px;line-height:1.35"></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Preis je Roboter', 'Price per robot'), t('T€', 'k€'), 5, 80, .5, 40, 1], [t('Zahl der Roboter', 'Number of robots'), '', 1, 12, 1, 1], [t('Betriebsgröße', 'Farm size'), 'ha', 5, 120, 1, 30], [t('Anteil der Pflegearbeit', 'Share of care work'), '%', 5, 100, 5, 25], [t('Nutzungsdauer', 'Service life'), t('Jahre', 'years'), 3, 20, 1, 8]]).replace(/<label>/g, '<label style="grid-template-columns:165px 1fr 76px;font-size:18px">').replace(/<input/g, '<input style="min-width:0;width:100%"');
    root.addEventListener('click', e => { const b = e.target.closest('[data-f]'); if (b) { root.querySelectorAll('input[type=range]').forEach((r, i) => { if (i < 4) r.value = F[b.dataset.f][i + 1]; }); root.dispatchEvent(new Event('input')); } });
    bei(root, () => {
      const [p, n, G, a, J] = werte(root), SATZ = satzFuer(J), K = p * 1000 * n * SATZ, N = G * 20 * 25 * a / 100 * .8, M = Math.max(K, N, 10000), W = v => v / M * 520, ok = N >= K - 1, max = N / SATZ / n, c = ok ? '#12734c' : '#D62728';
      root.querySelectorAll('[data-f]').forEach(b => { const f = F[b.dataset.f]; b.className = f[1] === p && f[2] === n && f[3] === G && f[4] === a ? 'haupt' : ''; });
      const bal = (y, v, farbe, name) => `<text x="0" y="${y}" font-size="19" fill="#444">${name}</text><rect x="0" y="${y + 10}" width="${Math.max(3, W(v))}" height="46" rx="6" fill="${farbe}"/><text x="${W(v) + 12}" y="${y + 41}" font-size="24" font-weight="bold" fill="${farbe}">${g(Math.round(v / 100) * 100)}</text>`;
      root.querySelector('svg').innerHTML = bal(20, K, '#D62728', t('Kosten im Jahr (Abschreibung, Zinsen, Wartung)', 'Cost per year (depreciation, interest, maintenance)')) + bal(108, N, '#1f9d6b', t('Nutzen im Jahr (eingesparte Arbeit)', 'Benefit per year (work saved)')) + `<text x="0" y="212" font-size="19" fill="#444">${t('Anschaffung', 'Purchase')}: <tspan font-weight="bold">${g(p * 1000 * n)}</tspan>${n > 1 ? ` (${n} × ${g(p * 1000)})` : ''}</text>`;
      const d = Math.round(Math.abs(N - K) / 100) * 100;
      root.querySelector('.k1-fazit').innerHTML = `<b style="color:${c}">${Math.abs(N - K) < 50 ? t('Geht gerade auf: Kosten und Nutzen sind gleich.', 'Just breaks even: cost and benefit are equal.') : ok ? t(`Rechnet sich: ${g(d)} Gewinn im Jahr.`, `Pays off: ${g(d)} gain per year.`) : t(`Rechnet sich nicht: ${g(d)} Verlust im Jahr.`, `Does not pay off: ${g(d)} loss per year.`)}</b> ${n > 1 ? t('Jeder Roboter dürfte höchstens', 'Each robot could cost at most') : t('Er dürfte höchstens', 'It could cost at most')} <b>${g(Math.round(max / 100) * 100)}</b>${t(' kosten.', '.')}`;
      root.dataset.kiState = `${t('Nutzungsdauer', 'service life')} ${J}; ${n} × ${zahl(p, 1)} ${t('T€', 'k€')}, ${G} ha, ${t('Anteil', 'share')} ${a} %: ${t('Kosten', 'cost')} ${g(K)}, ${t('Nutzen', 'benefit')} ${g(N)}. ` + root.querySelector('.k1-fazit').textContent;
    });
  }

  /* Aufsummierte Kosten des Betriebs über die Jahre, gleiches Modell wie betrieb(): Kaufpreis am Anfang, danach je Jahr 7 % (Zinsen 2 %, Wartung 5 %) und Arbeit.
     Amortisation = Schnittpunkt mit dem Betrieb mit Fahrer. Ohne Lohnanstieg passt sie genau zur Rechnung mit Nutzungsdauer. */
  function amortisation(root) {
    schirm(root);
    const N = [[t('Fahrer', 'Driver'), '#5b6874'], [t('Autonomer Traktor', 'Autonomous tractor'), '#2F6FDF'], [t('Geräteträger', 'Carrier'), '#1f9d6b'], [t('Spezialroboter', 'Specialised robot'), '#8E44AD']], eur = v => DE ? zahl(v) + ' €' : '€' + zahl(v), LANG = 250;
    root.innerHTML = `<div style="display:grid;grid-template-columns:390px 1fr;gap:26px;align-items:center"><div class="k1-kar" style="display:grid;gap:9px"></div><svg viewBox="0 0 700 296"></svg></div><div class="c" style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:8px"></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Nutzungsdauer', 'Service life'), t('Jahre', 'years'), 3, 20, 1, 8], [t('Preis Spezialroboter', 'Price, special. robot'), t('T€', 'k€'), 5, 80, 1, PREIS.spezial], [t('Sein Arbeitsanteil', 'Its share of work'), '%', 5, 100, 5, 25], [t('Betriebsgröße', 'Farm size'), 'ha', 5, 120, 1, 30], [t('Lohnanstieg im Jahr', 'Wage growth per year'), '%', 0, 6, .5, 0, 1]]).replace(/<label>/g, '<label style="grid-template-columns:166px 1fr 78px;font-size:17px">').replace(/<input/g, '<input style="min-width:0;width:100%"');
    bei(root, () => {
      const [J, pR, m, G, w] = werte(root), L = G * 20 * 25, a = m / 100, P = [0, PREIS.satz, PREIS.traeger, pR].map(p => p * 1000), hand = [1, .2, .2, 1 - a + a * .2];
      const S = [0, 1, 2, 3].map(i => { const r = [P[i]]; for (let j = 0; j < LANG; j++) r.push(r[j] + P[i] * .07 + L * hand[i] * (1 + w / 100) ** j); return r; });
      const zeit = i => { for (let j = 1; j <= LANG; j++) { const d0 = S[i][j - 1] - S[0][j - 1], d1 = S[i][j] - S[0][j]; if (d1 <= 1e-6) return j - 1 + d0 / (d0 - d1); } return Infinity; };
      const X = j => 62 + j / 20 * 620, max = Math.max(S[0][20], P[2] * 1.15), st = [10, 20, 50, 100, 200, 500, 1000].find(q => max / 1000 / q <= 6) || 2000, M = Math.ceil(max / 1000 / st) * st, Y = v => 250 - Math.min(v / 1000 / M, 1.02) * 226;
      let git = ''; for (let v = 0; v <= M; v += st) git += `<path d="M62 ${Y(v * 1000)}H682" stroke="#e3e8ec"/><text x="55" y="${Y(v * 1000) + 5}" text-anchor="end" font-size="15">${zahl(v)}</text>`;
      const lin = i => `<path d="${S[i].slice(0, 21).filter(v => v / 1000 <= M * 1.02).map((v, j) => (j ? 'L' : 'M') + X(j).toFixed(1) + ' ' + Y(v).toFixed(1)).join('')}" fill="none" stroke="${N[i][1]}" stroke-width="${i ? 4 : 3.5}"${i ? '' : ' stroke-dasharray="10 6"'}/>`, T = [0, 1, 2, 3].map(i => i ? zeit(i) : 0);
      const punkt = i => { if (T[i] > 20) return ''; const j = Math.floor(T[i]), y = Y(S[0][j] + (S[0][j + 1] - S[0][j]) * (T[i] - j)); return `<path d="M${X(T[i])} ${y}V250" stroke="${N[i][1]}" stroke-width="2" stroke-dasharray="3 4"/><circle cx="${X(T[i])}" cy="${y}" r="9" fill="${N[i][1]}" stroke="#fff" stroke-width="3"/>`; };
      root.querySelector('svg').innerHTML = `<rect x="62" y="24" width="${X(J) - 62}" height="226" fill="#FFF4D6" opacity=".75"/>${git}${[0, 5, 10, 15, 20].map(j => `<text x="${X(j)}" y="270" text-anchor="middle" font-size="15">${j}</text>`).join('')}<text x="372" y="290" text-anchor="middle" font-size="16">${t('Jahre nach dem Kauf', 'years after purchase')}</text><text x="66" y="16" font-size="15" fill="#555">${t('Ausgaben zusammen in T€', 'total expenses in k€')}</text>
        <path d="M${X(J)} 24V250" stroke="#B87900" stroke-width="2.5"/><text x="${X(J) + (J > 14 ? -7 : 7)}" y="242" text-anchor="${J > 14 ? 'end' : 'start'}" font-size="15" font-weight="bold" fill="#8a5b00">${t(`Maschine hält ${J} Jahre`, `machine lasts ${J} years`)}</text>${[0, 1, 2, 3].map(lin).join('')}${[1, 2, 3].map(punkt).join('')}<text x="678" y="${Y(S[0][20]) + 34}" text-anchor="end" font-size="15" font-weight="bold" fill="${N[0][1]}">${N[0][0]}</text>`;
      const jahr = x => x === Infinity ? t('nie', 'never') : x > 40 ? t(`erst nach rund ${zahl(x)} Jahren`, `only after about ${zahl(x)} years`) : t(`nach ${zahl(x, 1)} Jahren`, `after ${zahl(x, 1)} years`);
      root.querySelector('.c').innerHTML = [1, 2, 3].map(i => { const ok = T[i] <= J + 1e-6; return `<div style="border:2.5px solid ${N[i][1]};border-radius:10px;padding:6px 12px;font-size:16px;line-height:1.3"><b style="font-size:18px;color:${N[i][1]}">${N[i][0]}</b><br><b style="font-size:20px">${t('Bezahlt', 'Paid for')} ${jahr(T[i])}</b><br><span style="color:#444">${t('spart', 'saves')} ${eur(L * (1 - hand[i]))}, ${t('kostet', 'costs')} ${eur(P[i] * .07)} ${t('im Jahr', 'per year')}${w ? t(' (1. Jahr)', ' (1st year)') : ''}</span><br><b style="color:${ok ? '#12734c' : '#D62728'}">${ok ? t('✓ rechnet sich', '✓ pays off') : t(`✗ hält nur ${J} Jahre`, `✗ lasts only ${J} years`)}</b></div>`; }).join('');
      root.dataset.kiState = `${t('Nutzungsdauer', 'service life')} ${J}, ${G} ha, ${t('Spezialroboter', 'specialised robot')} ${pR} ${t('T€', 'k€')}, ${t('Anteil', 'share')} ${m} %, ${t('Lohnanstieg', 'wage growth')} ${zahl(w, 1)} %. ` + [1, 2, 3].map(i => `${N[i][0]}: ${t('bezahlt', 'paid for')} ${jahr(T[i])}`).join('; ');
    });
  }

  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { kinematik, vorgewende, energie, betrieb, traeger, blickfeld, kostennutzen, amortisation });
})();
