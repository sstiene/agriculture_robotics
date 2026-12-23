/* Widgets für Kapitel 3 (Grundlage: agrar.js), alle Werte sind Beispiele oder vereinfachte Modelle:
 * einordnen (innen/außen, aktiv/passiv), stamm (Datenblatt: Treffer auf einem Stamm), mitteln (zufälliger und systematischer Fehler),
 * encoder (Drehgeber mit zwei Spuren), odoschritt (Odometrie Schritt für Schritt), odofehler (Ursachen von Odometriefehlern in der Anlage),
 * hang (Beschleunigungssensor: Hang oder Gas?), satelliten (Ortung aus Abständen, Uhrfehler), lidarscan (Rätsel: Punkte statt Bäume),
 * stereo (Tiefe aus zwei Bildern), einbau (Verdrehung und Verzögerung), paket (Sensorpaket mit Budget und Ausfall),
 * sensorwahl (Sensoren unter Feldbedingungen), ndvi (Spektralkurve und NDVI) */
(function () {
  const { DE, t, zahl, schirm, regler, werte, bei, zufall, normal, zuordnen } = window.AGR;

  function sensorwahl(root) {
    schirm(root);
    const B = [t('Nacht', 'Night'), t('Gegenlicht', 'Backlight'), t('Staub', 'Dust'), t('Hohes Gras', 'Tall grass'), t('Baumkronen', 'Tree canopy')];
    // Abzug je Bedingung (0 = unbeeinflusst, 3 = weitgehend blind), didaktische Einschätzung
    const S = [['RTK-GNSS', [0, 0, 0, 0, 3], t('Position', 'position')], ['LiDAR', [0, 0, 2, 2, 0], t('Geometrie', 'geometry')], [t('Kamera', 'Camera'), [3, 2, 2, 1, 1], t('Farbe, Bedeutung', 'colour, meaning')], [t('Wärmebild', 'Thermal camera'), [0, 1, 1, 1, 0], t('Menschen, Tiere', 'people, animals')], ['Radar', [0, 0, 0, 1, 0], t('grob, aber robust', 'coarse but robust')], [t('Ultraschall', 'Ultrasound'), [0, 0, 1, 2, 0], t('Nahbereich', 'close range')]];
    root.innerHTML = `<div class="k1-leiste" style="margin:4px 0 14px;font-size:21px">${B.map((b, i) => `<label><input type="checkbox" style="width:22px;height:22px" data-b="${i}"> ${b}</label>`).join('')}</div>
      <div style="display:grid;gap:9px">${S.map(([n, , u]) => `<div class="z" style="display:grid;grid-template-columns:200px 190px 1fr 190px;gap:14px;align-items:center;font-size:20px"><b>${n}</b><span style="font-size:16px;color:#666">${u}</span><div style="height:30px;background:#eef1f4;border-radius:7px;overflow:hidden"><div class="b" style="height:100%;transition:width .3s,background .3s"></div></div><span class="w"></span></div>`).join('')}</div><div class="k1-fazit" style="font-size:20px;margin-top:14px"></div>`;
    const W = [t('sieht gut', 'sees well'), t('eingeschränkt', 'limited'), t('stark gestört', 'badly disturbed'), t('weitgehend blind', 'mostly blind')], F = ['#1f9d6b', '#8fbf3f', '#E67E22', '#D62728'];
    bei(root, () => {
      const a = [...root.querySelectorAll('[data-b]')].map(x => x.checked), gut = [];
      root.querySelectorAll('.z').forEach((z, i) => { const v = Math.min(3, S[i][1].reduce((s, x, k) => s + (a[k] ? x : 0), 0)); z.querySelector('.b').style.cssText += `;width:${[100, 66, 33, 8][v]}%;background:${F[v]}`; z.querySelector('.w').textContent = W[v]; if (v < 2) gut.push(S[i][0]); });
      root.querySelector('.k1-fazit').innerHTML = `${t('Noch brauchbar', 'Still usable')}: <b>${gut.join(', ') || t('keiner', 'none')}</b>`;
      root.dataset.kiState = `${t('Bedingungen', 'Conditions')}: ${B.filter((_, i) => a[i]).join(', ') || t('gute Sicht', 'good visibility')}. ${t('Brauchbare Sensoren', 'Usable sensors')}: ${gut.join(', ')}`;
    });
  }

  function ndvi(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 300px;gap:26px;align-items:center"><svg viewBox="0 0 800 400"></svg><div style="text-align:center"><svg class="bl" viewBox="0 0 200 150" style="max-width:210px;margin:0 auto"></svg><div class="n" style="font-size:44px;font-weight:bold;margin-top:6px"></div><div class="u" style="font-size:18px;color:#555"></div></div></div>
      <div class="k1-leiste" style="justify-content:center;font-size:20px"><label>${t('gestresst', 'stressed')} <input type="range" min="0" max="100" value="85" style="width:420px" aria-label="${t('Vitalität', 'vitality')}"> ${t('vital', 'healthy')}</label></div>`;
    const X = l => 60 + (l - 400) / 550 * 720, Y = r => 350 - r * 520, sg = x => 1 / (1 + Math.exp(-x));
    bei(root, () => {
      const v = +root.querySelector('input').value / 100;
      const R = l => .04 + .08 * (1 - v) + (.07 + .02 * (1 - v)) * Math.exp(-(((l - 550) / 38) ** 2)) + .09 * (1 - v) * sg((l - 590) / 15) * (1 - sg((l - 690) / 12)) + (.20 + .30 * v) * sg((l - 718) / 11);
      const rot = R(660), nir = R(850), n = (nir - rot) / (nir + rot); let p = ''; for (let l = 400; l <= 950; l += 5) p += (p ? 'L' : 'M') + X(l).toFixed(1) + ' ' + Y(R(l)).toFixed(1);
      const bd = (a, b, c, tx) => `<rect x="${X(a)}" y="30" width="${X(b) - X(a)}" height="320" fill="${c}" opacity=".17"/><text x="${X((a + b) / 2)}" y="22" text-anchor="middle" font-size="19" font-weight="bold" fill="${c}">${tx}</text>`;
      root.querySelector('svg').innerHTML = `${bd(640, 680, '#D62728', t('Rot', 'Red'))}${bd(820, 880, '#7a3e9d', 'NIR')}<path d="M60 30V350H780" fill="none" stroke="#777" stroke-width="2"/>${[400, 500, 600, 700, 800, 900].map(l => `<text x="${X(l)}" y="372" text-anchor="middle" font-size="16">${l}</text>`).join('')}<text x="420" y="396" text-anchor="middle" font-size="17">${t('Wellenlänge (nm)', 'wavelength (nm)')}</text>${[0, .2, .4, .6].map(r => `<text x="52" y="${Y(r) + 5}" text-anchor="end" font-size="16">${zahl(r * 100)}</text>`).join('')}<text transform="translate(16 190) rotate(-90)" text-anchor="middle" font-size="17">${t('Reflexion (%)', 'reflectance (%)')}</text><path d="${p}" fill="none" stroke="#1f9d6b" stroke-width="5"/><circle cx="${X(660)}" cy="${Y(rot)}" r="8" fill="#D62728"/><circle cx="${X(850)}" cy="${Y(nir)}" r="8" fill="#7a3e9d"/>`;
      root.querySelector('.bl').innerHTML = `<path d="M100 145C98 110 100 80 100 60" stroke="#6b8f3a" stroke-width="6" fill="none"/><path d="M100 100C40 105 15 70 12 25C60 25 98 55 100 100Z" fill="hsl(${55 + 75 * v} 55% ${50 - 14 * v}%)"/><path d="M100 80C158 88 185 55 190 12C142 10 104 38 100 80Z" fill="hsl(${50 + 78 * v} 55% ${52 - 14 * v}%)"/>`;
      root.querySelector('.n').textContent = 'NDVI ' + zahl(n, 2); root.querySelector('.u').textContent = `(${zahl(nir * 100)} − ${zahl(rot * 100)}) / (${zahl(nir * 100)} + ${zahl(rot * 100)})`;
      root.dataset.kiState = `${t('Vitalität', 'Vitality')} ${zahl(v * 100)} %, ${t('Rot', 'red')} ${zahl(rot * 100)} %, NIR ${zahl(nir * 100)} %, NDVI ${zahl(n, 2)}`;
    });
  }

  /* ---------- Hilfen für die neuen Widgets ---------- */
  const rad = g => g * Math.PI / 180, F = { gold: '#B8860B', lila: '#8E44AD', blau: '#2F6FDF', teal: '#0E7C8B', orange: '#C2640F', gruen: '#12734c', rot: '#D62728', braun: '#8A6A4A' };
  const tx = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.g || 18}" fill="${o.f || '#222'}" text-anchor="${o.a || 'start'}" ${o.b ? 'font-weight="bold"' : ''}>${s}</text>`;
  const li = (a, b, c, d, f = '#777', w = 2, s = '') => `<line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="${f}" stroke-width="${w}" ${s ? `stroke-dasharray="${s}"` : ''} stroke-linecap="round"/>`;
  const kr = (x, y, r, f, m = '') => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${m}/>`;
  const karte = (R, br = 380, l = 150) => `<div class="k1-kar">${regler(R).replace(/<label>/g, `<label style="grid-template-columns:${l}px 1fr 84px">`).replace(/<input/g, '<input style="min-width:0;width:100%"')}</div>`;
  // zweispaltig: links Zeichnung, rechts Regler und Ergebnis
  const aufbau = (root, vb, R, mehr = '', br = 380, l = 150) => { root.innerHTML = `<div style="display:grid;grid-template-columns:1fr ${br}px;gap:22px;align-items:center"><svg viewBox="0 0 ${vb}" role="img"></svg><div>${karte(R, br, l)}${mehr}<div class="erg" style="font-size:20px;line-height:1.42;margin-top:12px"></div></div></div>`; };
  const roboter = (x, y, w, s = 1, a = 1) => `<g transform="translate(${x} ${y}) rotate(${-w}) scale(${s})" opacity="${a}"><rect x="-24" y="-24" width="20" height="8" fill="#222"/><rect x="6" y="-24" width="20" height="8" fill="#222"/><rect x="-24" y="16" width="20" height="8" fill="#222"/><rect x="6" y="16" width="20" height="8" fill="#222"/><rect x="-30" y="-17" width="60" height="34" rx="6" fill="#2F6FDF"/><path d="M12 -8L26 0L12 8Z" fill="#fff"/></g>`;
  const knopf = (root, sel, f) => root.addEventListener('click', e => { const b = e.target.closest(sel); if (b && root.contains(b)) { f(b); root.dispatchEvent(new Event('input')); } });

  function einordnen(root) {
    zuordnen(root, [[t('innen', 'internal'), F.gold], [t('außen, passiv', 'external, passive'), F.blau], [t('außen, aktiv', 'external, active'), F.rot]], [
      [t('Drehgeber am Rad', 'Encoder on the wheel'), 0, t('Misst die eigene Radumdrehung.', 'Measures the robot’s own wheel rotation.')],
      [t('Kamera', 'Camera'), 1, t('Sammelt nur Licht, das schon da ist. Nachts sieht sie nichts.', 'Only collects light that is already there. At night it sees nothing.')],
      ['LiDAR', 2, t('Sendet eigene Laserpulse aus, funktioniert deshalb auch nachts.', 'Sends out its own laser pulses, so it also works at night.')],
      [t('Motorstrom am Mulchwerk', 'Motor current of the mower deck'), 0, t('Misst den eigenen Antrieb, verrät aber indirekt etwas über das Gras.', 'Measures its own drive, but indirectly reveals something about the grass.')],
      [t('GNSS-Empfänger', 'GNSS receiver'), 1, t('Hört nur zu. Gesendet wird im Satelliten.', 'It only listens. The satellites do the sending.')],
      [t('Ultraschallsensor', 'Ultrasonic sensor'), 2, t('Ruft und wartet auf das Echo, wie eine Fledermaus.', 'Calls and waits for the echo, like a bat.')],
      [t('IMU', 'IMU'), 0, t('Spürt die eigene Drehung und Beschleunigung, ganz ohne Blick nach außen.', 'Feels its own rotation and acceleration without looking outside.')]
    ], (g, n) => `<b>${g} ${t('von', 'of')} ${n}</b> ${t('richtig', 'correct')}`);
  }

  function stamm(root) {
    schirm(root);
    aufbau(root, '740 400', [[t('Abstand', 'Distance'), 'm', 2, 30, 1, 10], [t('Winkelauflösung', 'Angular resolution'), '°', .1, 1, .1, .5, 1], [t('Stamm', 'Trunk'), 'cm', 5, 30, 1, 10], [t('Umläufe', 'Rotations'), '1/s', 5, 20, 5, 10], [t('Tempo', 'Speed'), 'km/h', 1, 10, 1, 4]]);
    bei(root, () => {
      const [d, w, D, f, v] = werte(root), sp = d * Math.tan(rad(w)) * 100, halb = Math.asin(D / 200 / d) * 180 / Math.PI, n = Math.max(0, 2 * Math.floor(halb / w - 1e-9 + .5)), weg = v / 3.6 / f * 100;
      const X = 90 + d / 30 * 330, k = 190 / 30 * Math.min(1, 30 / Math.max(D * 1.6, 18)), cx = 600, cy = 200, r = D / 2 * k; let s = '';
      for (let i = -14; i <= 14; i++) { const a = (i + .5) * w * 3.2; s += li(84, 200, 84 + 380 * Math.cos(rad(a)), 200 + 380 * Math.sin(rad(a)) * .9, '#D62728', 1, '2 5'); }
      s += roboter(50, 200, 0, 1.15) + kr(84, 200, 9, '#222') + kr(X, 200, 6 + D * .5, F.braun) + tx(X, 175 - D * .5, `${zahl(d)} m`, { a: 'middle', b: 1 });
      s += `<rect x="470" y="48" width="262" height="304" rx="14" fill="#fff" stroke="#b9c4ce" stroke-width="2"/>` + tx(601, 38, t('Stamm vergrößert', 'trunk, enlarged'), { a: 'middle', g: 16, f: '#666' }) + kr(cx, cy, r, F.braun, 'opacity=".35"') + `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${F.braun}" stroke-width="3"/>`;
      let z = 0; for (let i = -40; i <= 40; i++) { const q = (i + .25) * sp * k; if (Math.abs(q) > 148) continue; if (Math.abs(q) < r) { z++; const e = cx - Math.sqrt(r * r - q * q); s += li(474, cy + q, e, cy + q, '#D62728', 2) + kr(e, cy + q, 7, '#D62728'); } else s += li(474, cy + q, 728, cy + q, '#D62728', 1.2, '3 5'); }
      root.querySelector('svg').innerHTML = s;
      const ur = z >= 3 ? [t('gut erkennbar', 'easy to recognise'), F.gruen] : z ? [t('nur ein Hinweis, kann auch ein Halm sein', 'just a hint, could be a blade of grass'), F.orange] : [t('kann übersehen werden', 'may be missed'), F.rot];
      root.querySelector('.erg').innerHTML = `${t('Abstand der Strahlen', 'Beam spacing')}: <b>${zahl(sp, 1)} cm</b><br>${t('Treffer auf dem Stamm', 'Hits on the trunk')}: <b>${z}</b><br><b style="color:${ur[1]}">${ur[0]}</b><br><span style="font-size:17px;color:#555">${t('Zwischen zwei Umläufen fährt der Mulcher', 'Between two rotations the mulcher drives')} ${zahl(weg)} cm.</span>`;
      root.dataset.kiState = `${t('Abstand', 'Distance')} ${zahl(d)} m, ${t('Auflösung', 'resolution')} ${zahl(w, 1)}°, ${t('Stamm', 'trunk')} ${D} cm: ${z} ${t('Treffer', 'hits')}, ${t('Strahlabstand', 'beam spacing')} ${zahl(sp, 1)} cm, ${ur[0]}`;
    });
  }

  function mitteln(root) {
    schirm(root);
    aufbau(root, '740 400', [[t('Streuung', 'Scatter'), 'cm', 1, 10, 1, 5], [t('Versatz', 'Offset'), 'cm', -10, 10, 1, 6], [t('Messungen', 'Readings'), '', 1, 200, 1, 1]], `<label style="display:flex;gap:10px;align-items:center;font-size:19px;margin-top:10px"><input type="checkbox" style="width:22px;height:22px" class="kal"> ${t('kalibriert (Versatz abgezogen)', 'calibrated (offset removed)')}</label>`);
    const g = normal(zufall(7)), Z = [...Array(200)].map(g);
    bei(root, () => {
      const [s, b0, n] = werte(root), kal = root.querySelector('.kal').checked, b = kal ? 0 : b0, W = Z.slice(0, n).map(z => 200 + b + s * z), m = W.reduce((a, c) => a + c, 0) / n, X = c => 370 + (c - 200) * 11, st = {}; let q = '';
      q += li(20, 330, 720, 330, '#888', 2); for (let c = 170; c <= 230; c += 10) q += li(X(c), 330, X(c), 338, '#888') + tx(X(c), 360, zahl(c), { a: 'middle', g: 16 }); q += tx(370, 390, t('gemessener Abstand (cm)', 'measured distance (cm)'), { a: 'middle', g: 17 });
      const h = Math.min(13, 230 / Math.max(1, n / 12)); W.forEach(c => { const k = Math.round(c); st[k] = (st[k] || 0) + 1; q += kr(X(k), 330 - h * (st[k] - .5), Math.min(5.5, h * .46 + 1), '#7aa7e8'); });
      q += li(X(200), 40, X(200), 330, F.gruen, 4) + tx(X(200) - 10, 34, t('wahr: 200', 'true: 200'), { f: F.gruen, b: 1, a: 'end' }) + li(X(m), 60, X(m), 330, F.rot, 4, '8 7') + tx(X(m) + 10, 62, `${t('Mittel', 'mean')}: ${zahl(m, 1)}`, { f: F.rot, b: 1 });
      root.querySelector('svg').innerHTML = q;
      root.querySelector('.erg').innerHTML = `${t('Typische Streuung des Mittelwerts', 'Typical scatter of the mean')}:<br>${zahl(s)} / √${n} = <b>${zahl(s / Math.sqrt(n), 1)} cm</b><br>${t('Versatz im Mittelwert', 'Offset in the mean')}: <b style="color:${b ? F.rot : F.gruen}">${zahl(b)} cm</b>`;
      root.dataset.kiState = `${n} ${n === 1 ? t('Messung', 'reading') : t('Messungen', 'readings')}, ${t('Streuung', 'scatter')} ${s} cm, ${t('Versatz', 'offset')} ${b} cm${kal ? t(' (kalibriert)', ' (calibrated)') : ''}, ${t('Mittelwert', 'mean')} ${zahl(m, 1)} cm, ${t('wahr', 'true')} 200 cm`;
    });
  }

  function encoder(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:400px 1fr;gap:26px;align-items:center"><svg class="sch" viewBox="0 0 400 380" role="img"></svg><div><svg class="sig" viewBox="0 0 720 230" role="img"></svg>
      <div class="k1-spa" style="margin-top:6px"><div class="k1-kar" style="border-color:${F.rot}"><h4 style="color:${F.rot}">${t('Nur Spur A gezählt', 'Counting track A only')}</h4><div class="gross a1"></div></div><div class="k1-kar" style="border-color:${F.gruen}"><h4 style="color:${F.gruen}">${t('Spur A und B ausgewertet', 'Evaluating tracks A and B')}</h4><div class="gross ab"></div></div></div></div></div>
      <div class="k1-leiste" style="justify-content:center;font-size:20px"><button type="button" class="r">◀ ${t('rückwärts', 'backwards')}</button><label>${t('Rad drehen', 'Turn the wheel')} <input type="range" min="0" max="96" value="24" step="1" style="width:460px" aria-label="${t('Raddrehung', 'wheel rotation')}"></label><button type="button" class="v">${t('vorwärts', 'forwards')} ▶</button><button type="button" class="n">${t('Zähler auf 0', 'Reset counters')}</button></div>`;
    const N = 12, inp = root.querySelector('input'), A = q => ((q % 4) + 4) % 4 < 2, B = q => [1, 2].includes(((q % 4) + 4) % 4); let q = 0, spur = [0], nurA = 0, ab = 0;
    const lauf = ziel => { while (q !== ziel) { const v = Math.sign(ziel - q), alt = A(q); q += v; if (!alt && A(q)) nurA++; ab += v; spur.push(q); } if (spur.length > 49) spur = spur.slice(-49); };
    knopf(root, '.r', () => { inp.value = Math.max(0, +inp.value - 4); }); knopf(root, '.v', () => { inp.value = Math.min(96, +inp.value + 4); }); knopf(root, '.n', () => { nurA = 0; ab = 0; spur = [q]; });
    bei(root, () => {
      lauf(+inp.value); const w = q * 360 / (4 * N), P = (r, a) => `${200 + r * Math.cos(rad(a))} ${195 + r * Math.sin(rad(a))}`; let s = kr(200, 195, 172, '#333') + kr(200, 195, 146, '#e9edf0');
      for (let i = 0; i < N; i++) { const a = i * 30 + w; s += `<path d="M${P(136, a + 15)}A136 136 0 0 1 ${P(136, a + 30)}L${P(84, a + 30)}A84 84 0 0 0 ${P(84, a + 15)}Z" fill="#444"/>`; }
      s += `<path d="M${P(172, w - 90)}L${P(146, w - 90)}" stroke="#F2C14E" stroke-width="9"/>` + kr(200, 195, 15, '#333');
      for (const [a, an, n, f] of [[-78.75, A(q), 'A', F.blau], [-41.25, B(q), 'B', F.orange]]) { const [x, y] = P(110, a).split(' ').map(Number); s += kr(x, y, 17, an ? '#FFE27A' : '#777', `stroke="${f}" stroke-width="5"`) + tx(x, y + 6, n, { a: 'middle', b: 1, f: an ? '#222' : '#fff' }); }
      root.querySelector('.sch').innerHTML = s + tx(200, 236, t('gelb: Licht', 'yellow: light'), { a: 'middle', g: 16, f: '#555' }) + tx(200, 256, t('kommt durch', 'gets through'), { a: 'middle', g: 16, f: '#555' });
      let g = ''; const X = i => 70 + i * 13.3; [['A', A, 30, F.blau], ['B', B, 125, F.orange]].forEach(([n, f, y, c]) => { let p = ''; spur.forEach((v, i) => { const h = f(v) ? y : y + 55; p += (p ? `L${X(i)} ${h}` : `M${X(i)} ${h}`) + `L${X(i + 1)} ${h}`; }); g += tx(18, y + 36, n, { g: 26, b: 1, f: c }) + `<path d="${p}" fill="none" stroke="${c}" stroke-width="4.5"/>`; });
      const vor = spur.length > 1 ? spur.at(-1) - spur.at(-2) : 0; g += tx(70, 218, t('Zeit →', 'time →'), { g: 16, f: '#666' }) + tx(700, 218, vor > 0 ? t('vorwärts: A kommt vor B', 'forwards: A comes before B') : vor < 0 ? t('rückwärts: B kommt vor A', 'backwards: B comes before A') : '', { a: 'end', b: 1, g: 19 }); root.querySelector('.sig').innerHTML = g;
      root.querySelector('.a1').textContent = `${nurA} ${t('Impulse', 'pulses')}`; root.querySelector('.ab').textContent = `${ab > 0 ? '+' : ab < 0 ? '−' : ''}${zahl(Math.abs(ab) / 4, 2)} ${t('Impulse', 'pulses')}`;
      root.dataset.kiState = `${t('Drehgeber: nur Spur A', 'Encoder: track A only')} ${nurA} ${t('Impulse', 'pulses')}, ${t('mit A und B', 'with A and B')} ${zahl(ab / 4, 2)}; ${vor > 0 ? t('zuletzt vorwärts', 'last forwards') : vor < 0 ? t('zuletzt rückwärts', 'last backwards') : ''}`;
    });
  }

  function odoschritt(root) {
    schirm(root);
    aufbau(root, '700 420', [[t('Weg links', 'Left wheel'), 'm', -1, 2, .1, 1, 1], [t('Weg rechts', 'Right wheel'), 'm', -1, 2, .1, 1.4, 1]], `<div class="k1-leiste" style="gap:8px"><button type="button" class="haupt fahr">${t('Schritt fahren', 'Drive step')}</button><button type="button" class="weg">${t('Zurück', 'Undo')}</button><button type="button" class="neu">${t('Neu', 'Reset')}</button></div><input type="hidden" class="z" value="">`, 440, 110);
    const Z = root.querySelector('.z'), b = 1, liste = () => Z.value ? Z.value.split(';').map(s => s.split(',').map(Number)) : [];
    const geh = ([x, y, w], [l, r]) => { const d = (l + r) / 2, dw = (r - l) / b, m = w + dw / 2; return [x + d * Math.cos(m), y + d * Math.sin(m), w + dw]; };
    knopf(root, '.fahr', () => { const [l, r] = werte(root), L = liste(); if (L.length < 12) Z.value = [...L, [l, r]].map(a => a.join(',')).join(';'); }); knopf(root, '.weg', () => { Z.value = Z.value.split(';').slice(0, -1).join(';'); }); knopf(root, '.neu', () => { Z.value = ''; });
    bei(root, () => {
      const [l, r] = werte(root), P = [[0, 0, 0]]; liste().forEach(s => P.push(geh(P.at(-1), s))); const p = P.at(-1), n = geh(p, [l, r]), X = x => 90 + x * 92, Y = y => 330 - y * 92, G = w => { const g = ((w * 180 / Math.PI + 180) % 360 + 360) % 360 - 180; return Math.abs(g) < .5 ? 0 : g; };
      let s = '<rect width="700" height="420" fill="#F4F8F1"/>'; for (let i = 0; i <= 6; i++) s += li(X(i), 0, X(i), 420, '#dbe6d5') + tx(X(i) + 4, 414, i, { g: 15, f: '#777' }); for (let i = 0; i <= 3; i++) s += li(0, Y(i), 700, Y(i), '#dbe6d5') + tx(6, Y(i) - 5, i, { g: 15, f: '#777' });
      s += kr(X(4), Y(2), 30, '#8CC28A') + kr(X(4), Y(2), 7, F.braun) + tx(X(4) + 36, Y(2) - 14, t('Ziel (4 | 2)', 'target (4 | 2)'), { b: 1, f: F.gruen });
      s += `<path d="${P.map((q, i) => (i ? 'L' : 'M') + X(q[0]) + ' ' + Y(q[1])).join('')}" fill="none" stroke="#1f9d6b" stroke-width="5"/>` + P.slice(0, -1).map(q => roboter(X(q[0]), Y(q[1]), G(q[2]), .75, .3)).join('') + li(X(p[0]), Y(p[1]), X(n[0]), Y(n[1]), F.gold, 3, '7 7') + roboter(X(n[0]), Y(n[1]), G(n[2]), .95, .35) + roboter(X(p[0]), Y(p[1]), G(p[2]), .95);
      root.querySelector('svg').innerHTML = s;
      const d = (l + r) / 2, dw = r - l, ab = Math.hypot(p[0] - 4, p[1] - 2), k = P.length - 1, m = G(p[2] + dw / 2);
      root.querySelector('.erg').innerHTML = `<div style="font-size:18px;line-height:1.5">${t('Nächster Schritt', 'Next step')}:<br>${t('Strecke', 'Distance')} = (${zahl(l, 1)} + ${zahl(r, 1)}) / 2 = <b>${zahl(d, 2)} m</b><br>${t('Drehung', 'Rotation')} = (${zahl(r, 1)} − ${zahl(l, 1)}) / 1 m = <b>${zahl(dw, 1)} rad = ${zahl(dw * 180 / Math.PI)}°</b><br>x: ${zahl(p[0], 2)} + ${zahl(d, 2)} · cos(${zahl(m)}°) = <b>${zahl(n[0], 2)} m</b><br>y: ${zahl(p[1], 2)} + ${zahl(d, 2)} · sin(${zahl(m)}°) = <b>${zahl(n[1], 2)} m</b></div><div class="k1-kar" style="margin-top:8px;border-color:${F.gruen}">${t('Hier steht er nach', 'Where it is after')} ${k} ${t('Schritten', 'steps')}:<br><b>x = ${zahl(p[0], 2)} m · y = ${zahl(p[1], 2)} m · ${zahl(G(p[2]))}°</b>${ab < .3 ? `<br><b style="color:${F.gruen}">${t('Ziel erreicht!', 'Target reached!')}</b>` : ''}</div>`;
      root.dataset.kiState = t(`Odometrie mit Spurbreite 1 m, nach ${k} Schritten: `, `Odometry with 1 m track width, after ${k} steps: `) + `x=${zahl(p[0], 2)}, y=${zahl(p[1], 2)}, ${zahl(G(p[2]))}°. ${t('Nächster Schritt links/rechts', 'Next step left/right')}: ${zahl(l, 1)}/${zahl(r, 1)} m`;
    });
  }

  function odofehler(root) {
    schirm(root);
    aufbau(root, '740 420', [[t('Radumfang', 'Circumference'), '%', -3, 3, .5, 0, 1], [t('Rechts zu links', 'Right vs. left'), '%', -.5, .5, .1, .1, 1], [t('Spurbreite', 'Track width'), '%', -10, 10, 1, 0], [t('Schlupf Wende', 'Slip in turns'), '%', 0, 20, 1, 0]], '', 390, 138);
    const LEN = 50, R = 1.75, ds = .25, S = []; for (let k = 0; k < 4; k++) { for (let i = 0; i < LEN / ds; i++) S.push([0, k]); if (k < 3) { const n = Math.round(Math.PI * R / ds); for (let i = 0; i < n; i++) S.push([(k % 2 ? -1 : 1) * Math.PI / n, k]); } }
    const bahn = f => { let x = 0, y = 0, w = 0; const P = [[0, 0]]; S.forEach(([dw, k]) => { const [d, q] = f(dw, k); x += d * Math.cos(w + q / 2); y += d * Math.sin(w + q / 2); w += q; P.push([x, y]); }); return P; }, W = bahn(dw => [ds, dw]), zuf = [.7, 1.25, .9];
    bei(root, () => {
      const [u, e, b, sl] = werte(root).map(v => v / 100), P = bahn((dw, k) => { const l = (ds - dw / 2) * (1 + u), r = (ds + dw / 2) * (1 + u) * (1 + e); return [(l + r) / 2, (r - l) / (1 + b) * (dw ? 1 + sl * (zuf[k] || 1) : 1)]; });
      const X = x => 95 + x * 10.6, Y = y => 222 - y * 10.6, pf = (Q, c, w, s = '') => `<path d="${Q.map((q, i) => (i ? 'L' : 'M') + X(q[0]).toFixed(1) + ' ' + Y(q[1]).toFixed(1)).join('')}" fill="none" stroke="${c}" stroke-width="${w}" ${s ? `stroke-dasharray="${s}"` : ''}/>`; let g = '<rect width="740" height="420" fill="#F4F8F1"/>';
      for (let r = -1; r < 4; r++) for (let i = 1; i < 25; i += 1.5) g += kr(X(i * 2), Y(1.75 + r * 3.5), 6, '#8CC28A');
      g += pf(W, '#1f9d6b', 5) + pf(P, F.rot, 3.5, '9 7') + kr(...[X(W.at(-1)[0]), Y(W.at(-1)[1])], 9, '#1f9d6b') + kr(X(P.at(-1)[0]), Y(P.at(-1)[1]), 9, F.rot) + roboter(X(0), Y(0), 0, .7);
      g += kr(110, 26, 7, '#1f9d6b') + tx(124, 32, t('wirklich gefahren', 'actually driven'), { g: 17 }) + kr(330, 26, 7, F.rot) + tx(344, 32, t('laut Odometrie', 'according to odometry'), { g: 17 }); root.querySelector('svg').innerHTML = g;
      const i = Math.round(LEN / ds), f1 = Math.hypot(P[i][0] - W[i][0], P[i][1] - W[i][1]), quer = Math.abs(P[i][1] - W[i][1]), f2 = Math.hypot(P.at(-1)[0] - W.at(-1)[0], P.at(-1)[1] - W.at(-1)[1]);
      root.querySelector('.erg').innerHTML = `${t('Nach der 1. Reihe (50 m)', 'After row 1 (50 m)')}: <b>${zahl(f1, 1)} m</b> ${t('daneben, davon quer', 'off, sideways')} <b>${zahl(quer, 1)} m</b><br>${t('Nach 4 Reihen', 'After 4 rows')}: <b style="color:${f2 > 1 ? F.rot : F.gruen}">${zahl(f2, 1)} m</b> ${t('daneben', 'off')}<br><span style="font-size:16px;color:#555">${quer > .5 ? t('Mehr als 0,5 m quer: Der Stamm ist näher.', 'More than 0.5 m sideways: the trunk is closer than that.') : t('Quer passt es nach der ersten Reihe noch.', 'Sideways it still fits after the first row.')}</span>`;
      root.dataset.kiState = t('Odometriefehler', 'Odometry errors') + `: ${t('Radumfang', 'circumference')} ${zahl(u * 100, 1)} %, ${t('rechts zu links', 'right vs. left')} ${zahl(e * 100, 1)} %, ${t('Spurbreite', 'track width')} ${zahl(b * 100)} %, ${t('Schlupf', 'slip')} ${zahl(sl * 100)} % → ${t('nach 1 Reihe', 'after 1 row')} ${zahl(f1, 1)} m, ${t('nach 4 Reihen', 'after 4 rows')} ${zahl(f2, 1)} m`;
    });
  }

  function hang(root) {
    schirm(root);
    aufbau(root, '740 400', [[t('Hang', 'Slope'), '°', -15, 15, 1, 5], [t('Gas / Bremse', 'Throttle / brake'), 'm/s²', -2.5, 2.5, .1, 0, 1]], '', 390, 138);
    bei(root, () => {
      const [h, a] = werte(root), g0 = 9.81, f = a + g0 * Math.sin(rad(h)), sch = Math.asin(Math.max(-1, Math.min(1, f / g0))) * 180 / Math.PI, d = Math.max(-62, Math.min(62, -f * 14));
      let s = '<rect width="740" height="400" fill="#F5F9FC"/>' + `<g transform="rotate(${-h} 215 300)"><rect x="-400" y="300" width="1500" height="500" fill="#CDE6C8"/><g transform="translate(215 0)"><rect x="-150" y="205" width="58" height="72" fill="#E67E22"/><rect x="-92" y="190" width="190" height="72" rx="8" fill="#2F6FDF"/>${[-52, 62].map(x => kr(x, 266, 34, '#333') + kr(x, 266, 13, '#ddd')).join('')}<rect x="-14" y="206" width="38" height="30" fill="#8E44AD" stroke="#fff" stroke-width="2"/>${Math.abs(a) > .05 ? `<path d="M${a > 0 ? 112 : -166} 225h${a * 34}" stroke="#C2640F" stroke-width="8"/><path d="M${(a > 0 ? 112 : -166) + a * 34 + Math.sign(a) * 18} 225l${-Math.sign(a) * 22} -13v26z" fill="#C2640F"/>` : ''}</g></g>`;
      s += `<rect x="450" y="60" width="270" height="170" rx="14" fill="#fff" stroke="#8E44AD" stroke-width="3"/>` + tx(585, 48, t('In der IMU (vergrößert)', 'inside the IMU (enlarged)'), { a: 'middle', g: 17, f: F.lila, b: 1 });
      const mx = 585 + d, fe = (x0, x1, y) => { let p = `M${x0} ${y}`; for (let i = 1; i <= 12; i++) p += `L${x0 + (x1 - x0) * i / 13} ${y + (i % 2 ? -13 : 13)}`; return `<path d="${p}L${x1} ${y}" fill="none" stroke="#666" stroke-width="3"/>`; };
      s += li(585, 72, 585, 218, '#bbb', 2, '5 6') + fe(456, mx - 34, 145) + fe(714, mx + 34, 145) + `<rect x="${mx - 34}" y="106" width="68" height="78" rx="6" fill="#8E44AD"/>` + tx(mx, 151, t('Masse', 'mass'), { a: 'middle', f: '#fff', b: 1, g: 17 });
      s += tx(585, 262, `${t('gemessen', 'measured')}: ${f > 0 ? '+' : ''}${zahl(f, 1)} m/s²`, { a: 'middle', b: 1, g: 21, f: F.lila }); root.querySelector('svg').innerHTML = s;
      const falsch = Math.abs(sch - h) > 1;
      root.querySelector('.erg').innerHTML = `${t('Die IMU schätzt daraus einen Hang von', 'From this the IMU estimates a slope of')} <b style="font-size:26px;color:${falsch ? F.rot : F.gruen}">${zahl(Math.abs(sch) < .5 ? 0 : sch)}°</b><br>${t('Wirklich', 'Really')}: <b>${zahl(h)}°</b><br>${falsch ? `<b style="color:${F.rot}">${t('Getäuscht: Gas und Bremse sehen aus wie ein Hang.', 'Fooled: throttle and brake look like a slope.')}</b>` : `<b style="color:${F.gruen}">${t('Das passt.', 'That fits.')}</b>`}`;
      root.dataset.kiState = `${t('Hang', 'Slope')} ${h}°, ${t('Beschleunigung', 'acceleration')} ${zahl(a, 1)} m/s² → ${t('Sensor misst', 'sensor reads')} ${zahl(f, 1)} m/s², ${t('geschätzter Hang', 'estimated slope')} ${zahl(sch)}°`;
    });
  }

  function satelliten(root) {
    schirm(root);
    aufbau(root, '740 430', [[t('Sender', 'Transmitters'), '', 1, 3, 1, 2], [t('Uhrfehler', 'Clock error'), 'ns', -100, 100, 10, 0]], `<label style="display:flex;gap:10px;align-items:center;font-size:19px;margin-top:10px"><input type="checkbox" style="width:22px;height:22px" class="uhr"> ${t('Uhrfehler mit ausrechnen', 'solve for the clock error too')}</label>`, 390, 120);
    const S = [[110, 210], [640, 165], [235, 385]], E = [370, 285], k = 1.9;   // k = Pixel je Meter
    bei(root, () => {
      const [n, ns] = werte(root), uhr = root.querySelector('.uhr').checked && n === 3, dr = uhr ? 0 : ns * .29979, C = [F.blau, F.lila, F.teal]; let s = '<rect width="740" height="430" fill="#F4F8F1"/>';
      S.slice(0, n).forEach(([x, y], i) => { const d = Math.hypot(x - E[0], y - E[1]), r = Math.max(4, d + dr * k); s += `<circle cx="${x}" cy="${y}" r="${r}" fill="${C[i]}" fill-opacity=".06" stroke="${C[i]}" stroke-width="4"/><path d="M${x} ${y + 16}V${y - 14}M${x - 10} ${y + 16}L${x} ${y - 14}L${x + 10} ${y + 16}" stroke="#222" stroke-width="4" fill="none"/>` + kr(x, y - 17, 6, C[i]) + tx(x + 16, y + 6, `${zahl(d / k + dr)} m`, { g: 17, b: 1, f: C[i] }); });
      if (n === 2 && !ns) { const [a, b] = S, dx = b[0] - a[0], dy = b[1] - a[1], q = ((E[0] - a[0]) * dx + (E[1] - a[1]) * dy) / (dx * dx + dy * dy), fx = 2 * (a[0] + q * dx) - E[0], fy = 2 * (a[1] + q * dy) - E[1]; s += kr(fx, fy, 11, 'none', 'stroke="#D62728" stroke-width="4"') + tx(fx + 18, fy + 6, '?', { b: 1, g: 24, f: F.rot }); }
      s += roboter(E[0], E[1], 0, .7) + kr(E[0], E[1], 26, 'none', 'stroke="#222" stroke-width="2" stroke-dasharray="4 5"'); root.querySelector('svg').innerHTML = s;
      const o = n === 1 ? t('Der Mulcher steht <b>irgendwo auf dem Kreis</b>.', 'The mulcher is <b>somewhere on the circle</b>.') : n === 2 ? (ns ? t('Zwei Schnittpunkte, aber <b>beide liegen daneben</b>. Das fällt niemandem auf.', 'Two intersections, but <b>both are off</b>. Nobody notices.') : t('Es bleiben <b>zwei Orte</b>.', '<b>Two places</b> remain.')) : ns && !uhr ? `<b style="color:${F.rot}">${t('Die Kreise treffen sich nicht mehr in einem Punkt.', 'The circles no longer meet in one point.')}</b>` : `<b style="color:${F.gruen}">${t('Genau ein Ort.', 'Exactly one place.')}</b>${uhr ? ` ${t('Gefundener Uhrfehler', 'Clock error found')}: <b>${ns} ns</b>.` : ''}`;
      root.querySelector('.erg').innerHTML = `${o}<br><span style="font-size:17px;color:#555">${ns} ns · 0,3 m/ns = ${zahl(ns * .3)} m ${t('Fehler in jedem Abstand', 'error in every distance')}</span>`.replace('0,3 m/ns', DE ? '0,3 m/ns' : '0.3 m/ns');
      root.dataset.kiState = `${n} ${t('Sender', 'transmitters')}, ${t('Uhrfehler', 'clock error')} ${ns} ns. ` + root.querySelector('.erg').innerText.replace(/\n/g, ' ');
    });
  }

  function lidarscan(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1160 390" role="img"></svg><div class="k1-leiste" style="justify-content:center;font-size:19px;gap:26px">${regler([[t('Fahrt', 'Drive'), 'm', 0, 12, .5, 0, 1], [t('Einbauhöhe', 'Height'), 'cm', 20, 100, 10, 80], [t('Auflösung', 'Resolution'), '°', .5, 4, .5, 1, 1]]).replace(/<output>/g, '<output style="min-width:62px;font-weight:bold">')}<label><input type="checkbox" style="width:22px;height:22px" class="welt"> <b>${t('Umgebung zeigen', 'Show surroundings')}</b></label></div><div class="k1-fazit" style="text-align:center;font-size:19px"></div>`;
    const O = []; for (let i = 0; i < 10; i++) for (const y of [-1.75, 1.75]) if (!(i === 4 && y > 0)) O.push([1.5 + i * 2.6, y, .13, 's']); O.push([15.2, .25, .28, 'm'], [9.0, -.75, .16, 'k'], [21.3, 1.0, .1, 'p']);
    // m = Mensch, k = Holzkiste (30 cm hoch), p = Pfahl
    const H = { s: 300, m: 175, k: 30, p: 120 };
    bei(root, () => {
      const [x0, h, w] = werte(root), welt = root.querySelector('.welt').checked, X = x => 60 + x * 41, Y = y => 195 - y * 62, z = zufall(3); let s = `<rect width="1160" height="390" fill="${welt ? '#F1F7EE' : '#11202c'}"/>`, n = 0, gras = 0; const px = x0 + .6;
      if (welt) O.forEach(([x, y, r, a]) => { if (a === 's') s += kr(X(x), Y(y), 38, '#8CC28A', 'opacity=".45"'); s += a === 'k' ? `<rect x="${X(x) - 11}" y="${Y(y) - 13}" width="22" height="26" fill="#C2640F"/>` : `<ellipse cx="${X(x)}" cy="${Y(y)}" rx="${r * 41}" ry="${r * 62}" fill="${{ s: F.braun, m: F.lila, p: '#555' }[a]}"/>`; if (a !== 's') s += tx(X(x), Y(y) + (a === 'k' ? 34 : -26), { m: t('Mensch', 'person'), k: t('Kiste', 'crate'), p: t('Pfahl', 'post') }[a], { a: 'middle', g: 16, b: 1 }); });
      const dichte = h < 40 ? .55 : h < 60 ? .12 : 0;
      for (let a = 0; a < 360; a += w) {
        const c = Math.cos(rad(a)), q = Math.sin(rad(a)); let d = 25, art = '';
        for (const [x, y, r, k] of O) { if (H[k] < h) continue; const dx = x - px, dy = y, b = dx * c + dy * q, e = b * b - (dx * dx + dy * dy - r * r); if (b > 0 && e > 0 && b - Math.sqrt(e) < d) { d = b - Math.sqrt(e); art = k; } }
        const zg = z(), zz = z(); if (zg < dichte) { const gd = .5 + 2.8 * zz; if (gd < d) { d = gd; art = 'g'; } }
        if (!art) continue; n++; if (art === 'g') gras++; const gx = X(px + d * c), gy = Y(d * q); if (gx > 4 && gx < 1156 && gy > 4 && gy < 386) s += kr(gx, gy, 4.2, welt ? F.rot : '#ffd34d');
      }
      s += roboter(X(px) - 12, Y(0), 0, .8) + kr(X(px), Y(0), 7, '#fff', 'stroke="#222" stroke-width="3"'); root.querySelector('svg').innerHTML = s;
      const kiste = h > 30; root.querySelector('.k1-fazit').innerHTML = welt ? (kiste ? t('Der Strahl geht <b>über die Kiste hinweg</b>. Im Bild fehlt sie ganz.', 'The beam passes <b>over the crate</b>. It is missing from the scan.') : t(`Die Kiste ist jetzt zu sehen, aber <b>${gras} von ${n} Punkten sind Gras</b>.`, `The crate is visible now, but <b>${gras} of ${n} points are grass</b>.`)) : `${n} ${t('Punkte. Was sehen Sie?', 'points. What do you see?')}`;
      root.dataset.kiState = `LiDAR ${t('von oben', 'from above')}: ${t('Einbauhöhe', 'height')} ${h} cm, ${t('Auflösung', 'resolution')} ${zahl(w, 1)}°, ${n} ${t('Punkte, davon Gras', 'points, of which grass')} ${gras}. ${t('Umgebung', 'Surroundings')}: ${welt ? t('eingeblendet: Baumreihen mit einer Lücke, ein Mensch, eine Kiste, ein Pfahl', 'shown: tree rows with one gap, a person, a crate, a post') : t('noch verborgen', 'still hidden')}`;
    });
  }

  function stereo(root) {
    schirm(root);
    aufbau(root, '740 420', [[t('Abstand', 'Distance'), 'm', 1, 20, .5, 4, 1], [t('Augenabstand', 'Baseline'), 'cm', 5, 50, 5, 10]], '', 390, 130);
    const f = 700;
    bei(root, () => {
      const [d, bc] = werte(root), b = bc / 100, q = f * b / d, e = d * d / (f * b) * .5, X = 40 + d * 32, by = 6 + bc * 1.1; let s = '<rect width="740" height="190" fill="#F4F8F1"/>';
      s += `<path d="M60 ${95 - by}L${X} 95L60 ${95 + by}Z" fill="#8E44AD" opacity=".14"/>` + li(60, 95 - by, X, 95, F.lila, 2.5) + li(60, 95 + by, X, 95, F.lila, 2.5) + [-1, 1].map(k => `<rect x="34" y="${95 + k * by - 12}" width="28" height="24" fill="#222"/>`).join('') + `<rect x="${X - e * 32}" y="70" width="${Math.max(3, e * 64)}" height="50" fill="#D62728" opacity=".25"/>` + kr(X, 95, 11, F.braun) + tx(X, 60, `${zahl(d, 1)} m`, { a: 'middle', b: 1 }) + tx(730, 182, t('rot: Unsicherheit der Tiefe', 'red: uncertainty of depth'), { a: 'end', g: 16, f: F.rot });
      const br = Math.max(4, 75 / d), sk = 1.0; [[20, q / 2, t('linkes Bild', 'left image')], [385, -q / 2, t('rechtes Bild', 'right image')]].forEach(([x, v, n]) => { const c = x + 167 + Math.max(-160, Math.min(160, v * sk)); s += `<rect x="${x}" y="208" width="335" height="170" fill="#CFE5F5" stroke="#222" stroke-width="2"/><rect x="${x}" y="318" width="335" height="60" fill="#8CC28A"/><rect x="${Math.max(x, c - br)}" y="216" width="${2 * br}" height="140" fill="${F.braun}"/>` + li(x + 167, 208, x + 167, 378, '#fff', 2, '5 5') + tx(x + 167, 402, n, { a: 'middle', g: 16, f: '#555' }); });
      root.querySelector('svg').innerHTML = s; const p = e / d * 100;
      root.querySelector('.erg').innerHTML = `${t('Versatz', 'Shift')} = 700 px · ${zahl(b, 2)} m / ${zahl(d, 1)} m = <b>${zahl(q, 1)} px</b><br>${t('Ein halber Pixel Fehler verschiebt die Tiefe um', 'Half a pixel of error shifts the depth by')}<br><b style="font-size:27px;color:${e < .2 ? F.gruen : e < 1 ? F.orange : F.rot}">± ${e < 1 ? zahl(e * 100) + ' cm' : zahl(e, 1) + ' m'}</b> (${zahl(p)} %)`;
      root.dataset.kiState = `Stereo: ${t('Abstand', 'distance')} ${zahl(d, 1)} m, ${t('Basis', 'baseline')} ${bc} cm → ${t('Versatz', 'disparity')} ${zahl(q, 1)} px, ${t('Tiefenfehler', 'depth error')} ± ${zahl(e, 2)} m`;
    });
  }

  function einbau(root) {
    schirm(root);
    aufbau(root, '740 390', [[t('Verdreht um', 'Twisted by'), '°', -5, 5, .5, 2, 1], [t('Baum in', 'Tree at'), 'm', 2, 12, 1, 8], [t('Verzögerung', 'Delay'), 'ms', 0, 500, 50, 100], [t('Tempo', 'Speed'), 'km/h', 0, 8, 1, 4]], '', 390, 122);
    bei(root, () => {
      const [w, d, ms, v] = werte(root), k = 48, x0 = 90, y0 = 195, vor = v / 3.6 * ms / 1000, X = x0 + d * k, sx = d * Math.cos(rad(w)) + vor, sy = d * Math.sin(rad(w)), q = Math.abs(sy) * 100; let s = '<rect width="740" height="390" fill="#F4F8F1"/>';
      s += li(x0, y0, 730, y0, '#b9c9b2', 2, '8 8') + roboter(x0 - 34, y0, 0, 1.2) + li(x0, y0, X, y0, '#1f9d6b', 3) + kr(X, y0, 26, '#8CC28A') + kr(X, y0, 9, F.braun) + tx(X, y0 + 50, t('wirklich', 'real'), { a: 'middle', b: 1, f: F.gruen });
      const Zx = x0 + sx * k, Zy = y0 - sy * k; s += li(x0, y0, Zx, Zy, F.rot, 3, '9 7') + kr(Zx, Zy, 22, 'none', 'stroke="#D62728" stroke-width="5"') + tx(Math.min(Zx, 640), Zy - 34, t('gemeldet', 'reported'), { a: 'middle', b: 1, f: F.rot }) + `<g transform="rotate(${-w} ${x0} ${y0})"><rect x="${x0 - 9}" y="${y0 - 13}" width="22" height="26" fill="#222" stroke="#fff" stroke-width="2"/></g>`; root.querySelector('svg').innerHTML = s;
      root.querySelector('.erg').innerHTML = `${t('Quer daneben (Verdrehung)', 'Sideways error (twist)')}:<br>${zahl(d)} m · sin(${zahl(w, 1)}°) = <b style="color:${q > 25 ? F.rot : F.gruen}">${zahl(q)} cm</b><br>${t('Längs daneben (Verzögerung)', 'Lengthwise error (delay)')}:<br>${zahl(v / 3.6, 1)} m/s · ${zahl(ms / 1000, 2)} s = <b style="color:${vor > .25 ? F.rot : F.gruen}">${zahl(vor * 100)} cm</b>`;
      root.dataset.kiState = `${t('Verdrehung', 'Twist')} ${zahl(w, 1)}°, ${t('Baum in', 'tree at')} ${d} m, ${t('Verzögerung', 'delay')} ${ms} ms, ${v} km/h → ${t('quer', 'sideways')} ${zahl(q)} cm, ${t('längs', 'lengthwise')} ${zahl(vor * 100)} cm`;
    });
  }

  function paket(root) {
    schirm(root);
    const T = [t('Strecke und Drehung', 'Distance and rotation'), t('Ort, freie Sicht', 'Place, open sky'), t('Ort in der Gasse', 'Place in the row'), t('Hindernis am Tag', 'Obstacle by day'), t('Hindernis bei Nacht', 'Obstacle at night'), t('Mulchen überwachen', 'Monitoring mulching')];
    // [Name, Beispielpreis, Beitrag je Aufgabe (0 bis 2), eingebaut ohne Aufpreis]
    const K = [[t('Drehgeber', 'Encoders'), 0, [1, 0, 0, 0, 0, 0], 1], [t('Motorstrom', 'Motor current'), 0, [0, 0, 0, 0, 0, 1], 1], ['IMU', 400, [1, 0, 0, 0, 0, 0]], ['RTK-GNSS', 900, [0, 2, 0, 0, 0, 0]], ['LiDAR', 1000, [0, 0, 2, 1, 1, 0]], [t('Kamera vorn', 'Front camera'), 350, [0, 0, 0, 1, 0, 0]], [t('Kamera hinten', 'Rear camera'), 350, [0, 0, 0, 0, 0, 1]], [t('Wärmebild', 'Thermal camera'), 1500, [0, 0, 0, 1, 1, 0]], ['Radar', 500, [0, 0, 0, 1, 1, 0]], [t('Ultraschall', 'Ultrasound'), 100, [0, 0, 0, 0, 0, 0]]];
    const knd = [F.rot, '#E6A700', '#1f9d6b'], wort = [t('fehlt', 'missing'), t('nur ein Sensor', 'one sensor only'), t('gut abgedeckt', 'well covered')];
    root.innerHTML = `<div style="display:grid;grid-template-columns:560px 1fr;gap:34px;align-items:start"><div><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px 18px;font-size:20px">${K.map(([n, p, , f], i) => `<label class="s" style="display:grid;grid-template-columns:26px 1fr auto;gap:10px;align-items:center;border:1.5px solid #d5dce2;border-radius:9px;padding:7px 12px"><input type="checkbox" style="width:21px;height:21px" data-i="${i}" ${f || i === 2 || i === 3 ? 'checked' : ''} ${f ? 'disabled' : ''}><span>${n}</span><b>${f ? t('dabei', 'included') : zahl(p) + ' €'}</b></label>`).join('')}</div>
      <div style="margin-top:14px;font-size:19px">${t('Budget', 'Budget')} 3.000 €</div><div style="position:relative;height:34px;background:#eef1f4;border-radius:8px;overflow:hidden;margin-top:4px"><div class="bu" style="height:100%;transition:width .3s"></div><b class="bz" style="position:absolute;left:12px;top:5px;font-size:20px"></b></div></div>
      <div><div class="au" style="display:grid;gap:7px;font-size:19px"></div><label style="display:flex;gap:12px;align-items:center;font-size:19px;margin-top:14px"><b>${t('Es fällt aus', 'What fails')}:</b> <select style="font:inherit;padding:4px 8px"><option value="-1">${t('nichts', 'nothing')}</option>${K.map(([n], i) => `<option value="${i}">${n}</option>`).join('')}</select></label></div></div>`;
    if (!DE) root.innerHTML = root.innerHTML.replace('3.000 €', '€3,000').replace(/>([\d,]+) €</g, '>€$1<');
    bei(root, () => {
      const an = [...root.querySelectorAll('[data-i]')].map(x => x.checked), aus = +root.querySelector('select').value, P = K.reduce((s, k, i) => s + (an[i] ? k[1] : 0), 0), eu = x => DE ? zahl(x) + ' €' : '€' + zahl(x);
      root.querySelectorAll('.s').forEach((e, i) => { e.style.background = i === aus && an[i] ? '#fbe3e3' : an[i] ? '#EEF7F1' : '#fff'; e.style.textDecoration = i === aus && an[i] ? 'line-through' : 'none'; });
      const V = T.map((_, j) => Math.min(2, K.reduce((s, k, i) => s + (an[i] && i !== aus ? k[2][j] : 0), 0)));
      root.querySelector('.bu').style.cssText += `;width:${Math.min(100, P / 45)}%;background:${P > 3000 ? '#f0a3a3' : '#a9dcc3'}`; root.querySelector('.bz').textContent = `${eu(P)}${P > 3000 ? t(' – zu teuer', ' – too expensive') : ''}`;
      root.querySelector('.au').innerHTML = T.map((n, j) => `<div style="display:grid;grid-template-columns:1fr 190px;gap:12px;align-items:center;border-bottom:1px solid #e6eaee;padding-bottom:6px"><span>${n}</span><b style="background:${knd[V[j]]};color:${V[j] === 1 ? '#222' : '#fff'};border-radius:8px;padding:5px 10px;text-align:center">${wort[V[j]]}</b></div>`).join('');
      root.dataset.kiState = `${t('Gewählt', 'Selected')}: ${K.filter((_, i) => an[i]).map(k => k[0]).join(', ')}; ${eu(P)} ${t('von', 'of')} ${eu(3000)}; ${t('Ausfall', 'failure')}: ${aus < 0 ? t('keiner', 'none') : K[aus][0]}. ${T.map((n, j) => `${n}: ${wort[V[j]]}`).join('; ')}`;
    });
  }
  // Schmale Spalte (Lernskript, Handy): Zeichnung und Regler untereinander. Auf verborgenen Folien ist die Breite 0, dort gilt die breite Fassung.
  const stil = document.createElement('style');
  stil.textContent = '.reveal .slides section.unterkapitel .uk-inhalt:has(li:nth-child(9)) { columns: 2; column-gap: 2.5em; } .k3.schmal > div { grid-template-columns: minmax(0, 1fr) !important; } .k3 .sch { max-width: 400px; margin: 0 auto; } .k3.eng .k1-spa, .k3.eng > div > div > div { grid-template-columns: minmax(0, 1fr) !important; } .k3.eng .zo { grid-template-columns: minmax(0, 1fr) !important; } .k3.eng .k1-kar label { grid-template-columns: 110px minmax(0, 1fr) 74px !important; } .k3.eng .k1-leiste label { flex-wrap: wrap; } .k3.eng input[type=range] { max-width: 250px; }';
  document.head.append(stil);
  const breite = f => root => { f(root); root.classList.add('k3'); const m = () => { const b = root.offsetWidth; root.classList.toggle('schmal', b > 0 && b < 1000); root.classList.toggle('eng', b > 0 && b < 600); }; m(); window.addEventListener('resize', m); };
  const NEU = { einordnen, stamm, mitteln, encoder, odoschritt, odofehler, hang, satelliten, lidarscan, stereo, einbau, paket };
  Object.keys(NEU).forEach(k => { NEU[k] = breite(NEU[k]); });
  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { sensorwahl, ndvi }, NEU);
})();
