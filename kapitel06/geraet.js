/* Widgets für Kapitel 6 (Grundlage: agrar.js): sectioncontrol, intelligenz (Zuordnung), spot (Spot-Spraying), last (Lastregelung) */
(function () {
  const { DE, t, zahl, schirm, regler, werte, bei, zufall, normal, zuordnen } = window.AGR;

  function sectioncontrol(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 310px;gap:26px;align-items:center"><canvas width="1500" height="820" role="img" aria-label="${t('Feldspritze fährt in einen Keil, Überlappung rot', 'Sprayer drives into a wedge, overlap in red')}"></canvas><div><div class="k1-kar" style="display:grid;gap:10px"></div><div class="erg" style="font-size:21px;margin-top:14px;line-height:1.5"></div></div></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Teilbreiten', 'Sections'), '', 1, 24, 1, 1], [t('Zeigt Stelle', 'Position'), '%', 0, 100, 1, 70]]).replace(/<label>/g, '<label style="grid-template-columns:110px 1fr 62px">');
    const c = root.querySelector('canvas'), g = c.getContext('2d'), B = 24, LA = 60, S = 22, X = x => 60 + x * S, Y = y => 120 + y * S, rand = x => 1 + x / LA * 22; // Grenze zum bereits gespritzten Vorgewende
    bei(root, () => {
      const [n, p] = werte(root), xm = p / 100 * LA, w = B / n, dx = .5; g.fillStyle = '#EAF4E4'; g.fillRect(0, 0, 1500, 820);
      let doppelt = 0, soll = 0; const an = [];
      for (let i = 0; i < n; i++) { const y0 = i * w; an.push(rand(xm) < y0 + w);
        for (let x = 0; x < LA; x += dx) { const r = rand(x + dx / 2); soll += Math.max(0, y0 + w - Math.max(y0, r)) * dx; if (r < y0 + w) { const o = Math.max(0, Math.min(y0 + w, r) - y0); doppelt += o * dx; if (x < xm) { g.fillStyle = '#9CC7EE'; g.fillRect(X(x), Y(y0), dx * S + 1, w * S); if (o > 0) { g.fillStyle = '#E2574C'; g.fillRect(X(x), Y(y0), dx * S + 1, o * S); } } } } }
      g.fillStyle = 'rgba(156,199,238,.75)'; g.beginPath(); g.moveTo(X(0), 0); g.lineTo(X(LA), 0); g.lineTo(X(LA), Y(rand(LA))); g.lineTo(X(0), Y(rand(0))); g.fill(); 
      for (let i = 0; i < n; i++) for (let x = 0; x < xm; x += dx) { const r = rand(x + dx / 2), y0 = i * w; if (r < y0 + w && r > y0) { g.fillStyle = '#E2574C'; g.fillRect(X(x), Y(y0), dx * S + 1, (r - y0) * S); } }
      g.strokeStyle = '#1d4fa8'; g.lineWidth = 5; g.setLineDash([16, 10]); g.beginPath(); g.moveTo(X(0), Y(rand(0))); g.lineTo(X(LA), Y(rand(LA))); g.stroke(); g.setLineDash([]);
      for (let i = 0; i < n; i++) { g.fillStyle = an[i] ? '#1f9d6b' : '#8a949d'; g.fillRect(X(xm) - 7, Y(i * w) + 2, 16, w * S - 4); }
      g.fillStyle = '#2F6FDF'; g.fillRect(X(xm) + 9, Y(B / 2) - 26, 72, 52); g.fillStyle = '#222'; for (const a of [18, 58]) for (const b of [-34, 24]) g.fillRect(X(xm) + a, Y(B / 2) + b, 22, 12);
      g.font = 'bold 30px Arial'; g.fillStyle = '#1d4fa8'; g.fillText(t('schon behandelt', 'already treated'), 860, 70); g.fillStyle = '#b3362c'; g.fillText(t('rot: doppelt gespritzt', 'red: sprayed twice'), 70, 790);
      root.querySelector('.erg').innerHTML = t(`Doppelt behandelt: <b>${zahl(doppelt)} m²</b><br>Das sind <b>${zahl(100 * doppelt / soll)} %</b> zu viel.`, `Treated twice: <b>${zahl(doppelt)} m²</b><br>That is <b>${zahl(100 * doppelt / soll)}%</b> too much.`);
      root.dataset.kiState = `Section Control: ${n} ${t('Teilbreiten auf 24 m', 'sections on 24 m')}. ` + root.querySelector('.erg').textContent;
    });
  }

  const intelligenz = root => zuordnen(root, [[t('Traktor', 'Tractor'), '#2F6FDF'], [t('Gerät', 'Implement'), '#C2640F'], [t('Beide', 'Both'), '#8E44AD']], [
    [t('Der Bahn folgen', 'Follow the path'), 0, t('Position und Lenkung sitzen im Fahrzeug', 'Position and steering are in the vehicle')], [t('Wissen, wann der Ballen fertig ist', 'Know when the bale is finished'), 1, t('Nur die Presse misst den Ballendurchmesser', 'Only the baler measures the bale diameter')],
    [t('Die passende Geschwindigkeit wählen', 'Choose the right speed'), 2, t('Das Gerät kennt die Last, der Traktor das Gelände', 'The implement knows the load, the tractor the terrain')], [t('Unkraut von Kultur unterscheiden', 'Tell weeds from crops'), 1, t('Kamera und Modell gehören zum Hackgerät', 'Camera and model belong to the hoe')], [t('Bei Gefahr anhalten', 'Stop in danger'), 2, t('Beide müssen stoppen: Räder und Werkzeug', 'Both must stop: wheels and tool')]],
    (r, n) => t(`<b>${r} von ${n}</b> wie der Vorschlag. Die Grenze legt jeder Hersteller anders.`, `<b>${r} of ${n}</b> match the suggestion. Every manufacturer draws the line differently.`));

  function spot(root) {
    schirm(root);
    root.innerHTML = `<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px"><div><b style="font-size:20px">${t('Flächenspritzung', 'Broadcast spraying')}</b><svg viewBox="0 0 520 270"></svg></div><div><b style="font-size:20px">${t('Spot-Spraying', 'Spot spraying')}</b><svg viewBox="0 0 520 270"></svg></div></div><div class="k1-leiste" style="justify-content:center;font-size:20px"></div><div class="k1-fazit" style="text-align:center;font-size:21px"></div>`;
    root.querySelector('.k1-leiste').innerHTML = regler([[t('Unkraut', 'Weeds'), t('je m²', 'per m²'), 0, 30, 1, 3], [t('Spritzfleck', 'Spray patch'), 'cm', 10, 50, 5, 25]]);
    bei(root, () => { // Ausschnitt 5,2 m x 2,7 m; 1 px = 1 cm
      const [d, f] = werte(root), r = zufall(12), W = [...Array(30 * 14)].map(() => [r() * 520, r() * 270]).slice(0, Math.round(d * 14.04)), Z = new Set(); W.forEach(([x, y]) => Z.add(Math.floor(x / f) + '|' + Math.floor(y / f)));
      const a = [...Z].reduce((s, k) => { const [i, j] = k.split('|').map(Number); return s + (Math.min(520, (i + 1) * f) - i * f) * (Math.min(270, (j + 1) * f) - j * f); }, 0) / (520 * 270), K = []; for (let x = 20; x < 520; x += 40) for (const y of [45, 90, 135, 180, 225]) K.push(`<circle cx="${x}" cy="${y}" r="9" fill="#2e8b57"/>`);
      const U = W.map(([x, y]) => `<path d="M${x - 6} ${y - 6}l12 12m0 -12l-12 12" stroke="#B5482A" stroke-width="3.5"/>`).join(''), [l, m] = root.querySelectorAll('svg');
      l.innerHTML = `<rect width="520" height="270" fill="#EDE4D6"/><rect width="520" height="270" fill="#4aa3e0" opacity=".5"/>${K.join('')}${U}`; m.innerHTML = `<rect width="520" height="270" fill="#EDE4D6"/>${[...Z].map(k => { const [i, j] = k.split('|').map(Number); return `<rect x="${i * f}" y="${j * f}" width="${f}" height="${f}" fill="#4aa3e0" opacity=".6"/>`; }).join('')}${K.join('')}${U}`;
      root.querySelector('.k1-fazit').innerHTML = t(`Behandelte Fläche: <b>${zahl(a * 100)} %</b>. Eingespart: <b style="color:#12734c">${zahl(100 - a * 100)} %</b>`, `Area treated: <b>${zahl(a * 100)}%</b>. Saved: <b style="color:#12734c">${zahl(100 - a * 100)}%</b>`);
      root.dataset.kiState = `Spot-Spraying: ${d} ${t('Unkräuter je m²', 'weeds per m²')}, ${t('Fleck', 'patch')} ${f} cm. ` + root.querySelector('.k1-fazit').textContent;
    });
  }

  function last(root) {
    schirm(root);
    root.innerHTML = `<svg viewBox="0 0 1100 370"></svg><div class="k1-leiste" style="justify-content:center;font-size:20px"><label><input type="checkbox" style="width:22px;height:22px"> ${t('Lastregelung einschalten', 'Switch on load control')}</label></div><div class="k1-fazit" style="text-align:center;font-size:20px"></div>`;
    const z = normal(zufall(4)), D = [...Array(300)].map((_, i) => 1 + 1.15 * Math.exp(-(((i - 95) / 26) ** 2)) + 1.7 * Math.exp(-(((i - 215) / 20) ** 2)) + z() * .04), X = i => 90 + i * 3.3;
    bei(root, () => {
      const an = root.querySelector('input').checked; let v = 5; const V = [], I = []; for (let i = 0; i < 300; i++) { if (an) v += (Math.max(1.2, Math.min(5, 5 * 1.75 / D[i])) - v) * .3; V.push(v); I.push(8 + 18 * D[i] * v / 5); }
      const p = (A, y) => A.map((a, i) => (i ? 'L' : 'M') + X(i).toFixed(1) + ' ' + y(a).toFixed(1)).join(''), Y1 = a => 205 - a * 2.9, Y2 = a => 350 - a * 19, ue = I.filter(x => x > 41).length / 300;
      root.querySelector('svg').innerHTML = `<rect x="${X(65)}" y="15" width="${X(125) - X(65)}" height="335" fill="#4E9A4B" opacity=".13"/><rect x="${X(188)}" y="15" width="${X(242) - X(188)}" height="335" fill="#4E9A4B" opacity=".22"/><g font-size="17" fill="#2d6b2b" font-weight="bold" text-anchor="middle"><text x="${X(95)}" y="32">${t('dicht', 'dense')}</text><text x="${X(215)}" y="32">${t('sehr dicht', 'very dense')}</text></g>
        <path d="M90 205H1080M90 350H1080M90 40V205M90 240V350" stroke="#888" stroke-width="2"/><path d="M90 ${Y1(41)}H1080" stroke="#D62728" stroke-width="2.5" stroke-dasharray="9 7"/><text x="96" y="${Y1(41) - 8}" font-size="17" fill="#D62728">${t('Grenze', 'limit')}</text>
        <path d="${p(I, Y1)}" fill="none" stroke="#E67E22" stroke-width="4"/><path d="${p(V, Y2)}" fill="none" stroke="#2F6FDF" stroke-width="4.5"/><g font-size="18" font-weight="bold"><text x="4" y="125" fill="#C2640F">${t('Strom', 'Current')}</text><text x="4" y="300" fill="#2F6FDF">${t('Tempo', 'Speed')}</text></g><text x="60" y="${Y2(5) + 6}" font-size="16">5</text><text x="1080" y="368" font-size="16" text-anchor="end">${t('Weg entlang der Reihe →', 'distance along the row →')}</text>`;
      const m = V.reduce((a, b) => a + 1 / b, 0) / 300 * 5;
      root.querySelector('.k1-fazit').innerHTML = an ? t(`Keine Überlast. Dafür dauert die Reihe <b>${zahl((m - 1) * 100)} %</b> länger.`, `No overload. In return the row takes <b>${zahl((m - 1) * 100)}%</b> longer.`) : t(`Bei konstantem Tempo ist das Mulchwerk auf <b>${zahl(ue * 100)} %</b> des Wegs überlastet.`, `At constant speed the blades are overloaded on <b>${zahl(ue * 100)}%</b> of the distance.`);
      if (an && ue > .005) root.querySelector('.k1-fazit').innerHTML = t(`Überlast nur noch auf <b>${zahl(ue * 100)} %</b> des Wegs. Die Reihe dauert <b>${zahl((m - 1) * 100)} %</b> länger.`, `Overload on only <b>${zahl(ue * 100)}%</b> of the distance. The row takes <b>${zahl((m - 1) * 100)}%</b> longer.`);
      root.dataset.kiState = (an ? t('Lastregelung an. ', 'Load control on. ') : t('Lastregelung aus. ', 'Load control off. ')) + root.querySelector('.k1-fazit').textContent;
    });
  }
  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { sectioncontrol, intelligenz, spot, last });
})();
