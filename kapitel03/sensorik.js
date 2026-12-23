/* Widgets für Kapitel 3 (Grundlage: agrar.js): sensorwahl (Sensoren unter Feldbedingungen), ndvi (Spektralkurve und NDVI) */
(function () {
  const { DE, t, zahl, schirm, regler, werte, bei } = window.AGR;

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
  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { sensorwahl, ndvi });
})();
