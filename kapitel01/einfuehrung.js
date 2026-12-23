/* Interaktive Elemente für Kapitel 1 (Grundlage: agrar.js; Regeln: AGENTS.md, Abschnitt 5). Zustand steht in Formularelementen (Lernsession)
 * und als Text in data-ki-state (KI-Tutor).
 *   fahrer      Fahreraufgaben sortieren
 *   hackroboter Animation Wahrnehmen – Entscheiden – Handeln
 *   groesse     Flächenleistung: viele kleine Roboter oder eine große Maschine
 *   autonomie   Maschinen auf den Achsen Fahren und Arbeiten einordnen
 */
(function () {
  const { t, zahl, DRUCK, RUHIG, FARBE, schirm, sichtbar } = window.AGR;

  function fahrer(root) {
    schirm(root);
    const KAT = [['fahren', t('Fahren', 'Driving'), t('F', 'D')], ['arbeiten', t('Arbeiten', 'Working'), t('A', 'W')], ['beobachten', t('Beobachten', 'Observing'), t('B', 'Ob')], ['organisieren', t('Organisieren', 'Organising'), t('O', 'Or')]];
    const AUF = [
      [t('In der Spur lenken', 'Steer along the track'), 0], [t('Schnitthöhe einstellen', 'Set the cutting height'), 1], [t('Auf Geräusche achten', 'Listen for unusual noises'), 2], [t('Rechtzeitig nachladen', 'Recharge in time'), 3],
      [t('Am Reihenende wenden', 'Turn at the end of the row'), 0], [t('Drehzahl nachregeln', 'Adjust the rotor speed'), 1], [t('Mulchbild prüfen', 'Check the mown strip'), 2], [t('Nächste Fläche auswählen', 'Choose the next field'), 3],
      [t('Einem Ast ausweichen', 'Avoid a branch'), 0], [t('Gerät ausheben und absenken', 'Lift and lower the implement'), 1], [t('Verstopfung bemerken', 'Notice a blockage'), 2], [t('Arbeit dokumentieren', 'Record the work'), 3]];
    root.innerHTML = `<div class="k1-leg">${KAT.map(([k, n, z]) => `<span><i style="background:${FARBE[k]}">${z}</i>${n}</span>`).join('')}</div>
      <div class="k1-zeilen">${AUF.map(([a], i) => `<div class="k1-zeile" data-i="${i}"><span>${a}</span>${KAT.map(([, n, z], j) => `<button type="button" data-j="${j}" aria-label="${a}: ${n}">${z}</button>`).join('')}<input type="hidden" value=""></div>`).join('')}</div>
      <div class="k1-balken"></div><div class="k1-leiste"><button type="button" class="haupt los">${t('Auflösen', 'Show solution')}</button><button type="button" class="neu">${t('Neu', 'Reset')}</button><span class="k1-fazit"></span></div>`;
    const Z = [...root.querySelectorAll('.k1-zeile')], bal = root.querySelector('.k1-balken'), faz = root.querySelector('.k1-fazit');
    function zeigen() {
      const n = [0, 0, 0, 0]; let da = 0;
      Z.forEach(z => { const v = z.querySelector('input').value; if (v !== '') { n[+v]++; da++; }
        z.querySelectorAll('button').forEach(b => { const an = b.dataset.j === v, c = FARBE[KAT[+b.dataset.j][0]]; b.style.background = an ? c : '#fff'; b.style.color = an ? '#fff' : '#555'; b.style.borderColor = an ? c : '#c9d1d8'; b.setAttribute('aria-pressed', an); }); });
      bal.innerHTML = n.map((x, i) => `<div style="width:${x / 12 * 100}%;background:${FARBE[KAT[i][0]]}">${x ? (x > 1 ? KAT[i][1] + ' ' : '') + x : ''}</div>`).join('');
      faz.innerHTML = da < 12 ? t(`${da} von 12 Aufgaben zugeordnet`, `${da} of 12 tasks sorted`) : t(`Nur <b>${n[0]} von 12</b> Aufgaben sind Fahren.`, `Only <b>${n[0]} of 12</b> tasks are driving.`);
      root.dataset.kiState = t('Zuordnung der Fahreraufgaben: ', 'Sorting of the driver’s tasks: ') + (da ? Z.map((z, i) => { const v = z.querySelector('input').value; return v === '' ? '' : `${AUF[i][0]} → ${KAT[+v][1]}`; }).filter(Boolean).join('; ') : t('noch leer', 'still empty'));
    }
    root.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.j) b.parentNode.querySelector('input').value = b.dataset.j;
      else Z.forEach((z, i) => z.querySelector('input').value = b.classList.contains('los') ? AUF[i][1] : '');
      zeigen(); });
    root.addEventListener('change', zeigen); root.addEventListener('input', zeigen);
    zeigen();
  }

  function hackroboter(root) {
    schirm(root);
    const N = 26, AB = 86; // Pflanzen im Umlauf, Abstand in px
    const rnd = i => { const x = Math.sin(i * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
    const P = [...Array(N)].map((_, i) => ({ x: i * AB, kraut: i % 2 === 1 && rnd(i) < .8, da: i % 2 === 0 || rnd(i) < .8, r: rnd(i + 50) }));
    const LANG = N * AB, KAM = 690, HACK = 330;
    const pfl = (p, i) => p.kraut ? `<g data-p="${i}"><path d="M0 0L-13 -20M0 0L13 -20M0 0L-17 -7M0 0L17 -7M0 0V-24" stroke="#B5482A" stroke-width="4" stroke-linecap="round"/></g>`
      : `<g data-p="${i}"><ellipse cx="-13" cy="-15" rx="15" ry="8" fill="#2e8b57" transform="rotate(28 -13 -15)"/><ellipse cx="13" cy="-15" rx="15" ry="8" fill="#2e8b57" transform="rotate(-28 13 -15)"/><path d="M0 0V-18" stroke="#2e8b57" stroke-width="4"/></g>`;
    const B = [[t('Wahrnehmen', 'Sense'), t('Kamera sieht eine Pflanze', 'Camera sees a plant'), '#2F6FDF'], [t('Entscheiden', 'Decide'), t('Kultur oder Unkraut?', 'Crop or weed?'), '#8E44AD'], [t('Handeln', 'Act'), t('Messer hackt oder weicht aus', 'Blade hoes or retracts'), '#C2640F']];
    root.innerHTML = `<svg viewBox="0 0 1000 345" role="img" aria-label="${t('Hackroboter von der Seite: Kamera vorn, Messer hinten', 'Hoeing robot from the side: camera in front, blade behind')}">
      ${B.map(([a, b, c], i) => `<g class="bl" data-c="${c}"><rect x="${(2 - i) * 335 + 5}" y="4" width="290" height="68" rx="10" fill="#fff" stroke="${c}" stroke-width="2.5"/><text x="${(2 - i) * 335 + 150}" y="33" text-anchor="middle" font-size="22" font-weight="bold" fill="${c}">${a}</text><text class="u" x="${(2 - i) * 335 + 150}" y="58" text-anchor="middle" font-size="16.5" fill="#444">${b}</text></g>${i < 2 ? `<path d="M${(2 - i) * 335 - 2} 38h-26m9 -8l-9 8l9 8" stroke="#888" stroke-width="3" fill="none"/>` : ''}`).join('')}
      <rect x="0" y="312" width="1000" height="33" fill="#B79A78"/>
      <polygon points="${KAM},196 ${KAM - 62},312 ${KAM + 62},312" fill="#00B0F0" opacity=".22"/>
      <g class="pf">${P.map((p, i) => p.da ? pfl(p, i) : '').join('')}</g>
      <rect x="250" y="138" width="520" height="38" rx="9" fill="#DCE6F5" stroke="#2F6FDF" stroke-width="2.5"/><text x="510" y="164" text-anchor="middle" font-size="18" fill="#222">${t('Hackroboter', 'Hoeing robot')}</text>
      <path d="M430 176v72M600 176v72" stroke="#444" stroke-width="7"/><circle cx="430" cy="276" r="36" fill="#3a3a3a"/><circle cx="600" cy="276" r="36" fill="#3a3a3a"/><circle cx="430" cy="276" r="13" fill="#ddd"/><circle cx="600" cy="276" r="13" fill="#ddd"/>
      <rect x="${KAM - 19}" y="176" width="38" height="24" fill="#222"/><g class="sch" opacity="0"><circle cx="${KAM}" cy="198" r="15" fill="#8a6a4a"/><circle cx="${KAM - 9}" cy="190" r="8" fill="#6f5338"/></g>
      <g class="mes"><path d="M${HACK} 160V292" stroke="#C2640F" stroke-width="8"/><path d="M${HACK - 30} 316L${HACK} 288L${HACK + 30} 316Z" fill="#C2640F"/></g>
      <path d="M810 157h110m-14 -10l14 10l-14 10" stroke="#444" stroke-width="4" fill="none"/><text x="865" y="137" text-anchor="middle" font-size="16.5">${t('Fahrtrichtung', 'direction of travel')}</text></svg>
      <div class="k1-leiste"><button type="button" class="haupt pl"></button><label>${t('Tempo', 'Speed')} <input type="range" class="v" min="1" max="4" step="1" value="2"></label>
      <label><input type="checkbox" class="dr"> ${t('Kamera verschmutzt', 'Dirty camera')}</label><span class="st"></span></div>`;
    const q = s => root.querySelector(s), G = P.map((p, i) => root.querySelector(`[data-p="${i}"]`)), bl = [...root.querySelectorAll('.bl')];
    let s = 40, lauf = false, letzte = 0, rid = 0, z = { weg: 0, uebersehen: 0, schaden: 0 }, los = false;
    P.forEach(p => { p.st = 0; });
    const an = (i, ja, text) => { const r = bl[i].querySelector('rect'), c = bl[i].dataset.c; r.setAttribute('fill', ja ? c : '#fff'); bl[i].querySelectorAll('text').forEach((x, k) => x.setAttribute('fill', ja ? '#fff' : k ? '#444' : c)); bl[i].querySelector('.u').textContent = ja && text ? text : B[i][1]; };
    function bild() {
      let se = null, en = null, ha = null, tief = true;
      P.forEach((p, i) => {
        if (!p.da) return;
        const x = ((p.x - s) % LANG + LANG) % LANG - 200;
        if (x > 1000 || x > KAM + 200) { p.st = 0; p.seh = undefined; }
        if (p.seh === undefined && x < KAM + 20) p.seh = q('.dr').checked && rnd(i + Math.floor(s / LANG) * 31) < .45 ? !p.kraut : p.kraut;   // verschmutzt: ein Teil wird verwechselt
        if (Math.abs(x - KAM) < 34) se = p; if (x < KAM - 45 && x > KAM - 125) en = p;
        const kultur = p.seh === false;
        if (Math.abs(x - HACK) < 34) { ha = p; if (kultur) tief = false; }
        if (los && p.st === 0 && x < HACK && x > HACK - 40) { p.st = p.seh ? 2 : 1; if (p.seh && p.kraut) z.weg++; else if (p.seh) z.schaden++; else if (p.kraut) z.uebersehen++; }
        G[i].setAttribute('transform', `translate(${x.toFixed(1)} 313)${p.st === 2 ? ' rotate(78)' : ''}`); G[i].setAttribute('opacity', p.st === 2 ? .35 : 1);
      });
      q('.mes').setAttribute('transform', tief ? '' : 'translate(0 -52)'); q('.sch').setAttribute('opacity', q('.dr').checked ? 1 : 0);
      an(0, !!se); an(1, !!en, en && (en.seh ? t('Unkraut', 'Weed') : t('Kultur', 'Crop'))); an(2, !!ha, ha && (ha.seh ? t('Messer hackt', 'Blade hoes') : t('Messer weicht aus', 'Blade retracts')));
      const txt = t(`Unkraut gehackt: <b>${z.weg}</b> · übersehen: <b>${z.uebersehen}</b> · Kultur beschädigt: <b>${z.schaden}</b>`, `Weeds hoed: <b>${z.weg}</b> · missed: <b>${z.uebersehen}</b> · crops damaged: <b>${z.schaden}</b>`);
      if (q('.st').innerHTML !== txt) q('.st').innerHTML = txt;
      root.dataset.kiState = t(`Animation Hackroboter (Kamera vorn, Messer hinten). Kamera ${q('.dr').checked ? 'verschmutzt, Pflanzen werden teils verwechselt' : 'sauber'}. `, `Hoeing robot animation (camera in front, blade behind). Camera ${q('.dr').checked ? 'dirty, plants are partly confused' : 'clean'}. `) + q('.st').textContent;
    }
    function takt(ts) { if (!lauf) return; const d = Math.min(50, ts - (letzte || ts)); letzte = ts; s += d * .055 * +q('.v').value; los = true; bild(); rid = requestAnimationFrame(takt); }
    function setze(ja) { lauf = ja; letzte = 0; cancelAnimationFrame(rid); q('.pl').textContent = ja ? t('Anhalten', 'Pause') : t('Starten', 'Start'); if (ja) rid = requestAnimationFrame(takt); }
    let wollte = !RUHIG && !DRUCK;
    q('.pl').addEventListener('click', () => { wollte = !lauf; setze(wollte); });
    q('.dr').addEventListener('change', () => { z = { weg: 0, uebersehen: 0, schaden: 0 }; bild(); });
    setze(false); bild(); sichtbar(q('svg'), () => { if (wollte) setze(true); }, () => setze(false));
  }

  function groesse(root) {
    schirm(root);
    const M = [[t('Kleiner Roboter', 'Small robot'), 1.25, 3, 1, 20, '#1f9d6b'], [t('Autonomer Geräteträger', 'Autonomous carrier'), 7.8, 3, 8, 12, '#2F6FDF']];
    const R = [[t('Arbeitsbreite', 'Working width'), 'm', 1, 12, .5], [t('Tempo', 'Speed'), 'km/h', .5, 12, .5], [t('Einsatz pro Tag', 'Hours per day'), 'h', 4, 24, 1]];
    root.innerHTML = `<div class="k1-spa">${M.map(([n, g, a, b, c, f], i) => `<div class="k1-kar" style="border-top:6px solid ${f}"><h4 style="color:${f}">${n} · ${zahl(g, g % 1 ? (g === 1.25 ? 2 : 1) : 0)} t</h4>${R.map(([l, , mi, ma, st], k) => `<label>${l}<input type="range" min="${mi}" max="${ma}" step="${st}" value="${[a, b, c][k]}"><output></output></label>`).join('')}<div class="gross" style="color:${f}"></div></div>`).join('')}</div>
      <svg class="bil" viewBox="0 0 1100 92" style="margin-top:10px"></svg><div class="k1-fazit" style="text-align:center;font-size:20px"></div>`;
    const K = [...root.querySelectorAll('.k1-kar')];
    function zeigen() {
      const L = K.map(k => { const v = [...k.querySelectorAll('input')].map(x => +x.value); k.querySelectorAll('output').forEach((o, j) => o.textContent = `${zahl(v[j], v[j] % 1 ? 1 : 0)} ${R[j][1]}`); const ha = v[0] * v[1] / 10 * v[2]; k.querySelector('.gross').textContent = `${zahl(ha, 1)} ${t('ha pro Tag', 'ha per day')}`; return ha; });
      const n = Math.max(1, Math.ceil(L[1] / L[0] - 1e-9)), z = Math.min(n, 30), w = Math.min(46, 1080 / z);
      root.querySelector('.bil').innerHTML = [...Array(z)].map((_, i) => { const x = 550 + (i - (z - 1) / 2) * w, k = w / 46; return `<g transform="translate(${x} 46) scale(${k})"><rect x="-19" y="-18" width="38" height="7" fill="#27496d"/><path d="M-14 -11V2M14 -11V2" stroke="#222" stroke-width="2.5"/><rect x="-16" y="0" width="32" height="9" fill="#1f9d6b"/><circle cx="-13" cy="14" r="6" fill="#333"/><circle cx="13" cy="14" r="6" fill="#333"/></g>`; }).join('');
      root.querySelector('.k1-fazit').innerHTML = t(`Für die Fläche des Geräteträgers braucht es <b>${n} kleine Roboter</b>, zusammen ${zahl(n * 1.25, 1)} t, verteilt auf viele leichte Spuren.`, `Matching the carrier takes <b>${n} small robots</b>, ${zahl(n * 1.25, 1)} t in total, spread over many light tracks.`);
      root.dataset.kiState = t('Flächenleistung (ohne Wende- und Nebenzeiten): ', 'Area capacity (without turning and idle time): ') + `${M[0][0]} ${zahl(L[0], 1)} ha/d, ${M[1][0]} ${zahl(L[1], 1)} ha/d → ${n} ${t('kleine Roboter', 'small robots')}`;
    }
    root.addEventListener('input', zeigen); root.addEventListener('change', zeigen); zeigen();
  }

  function autonomie(root) {
    schirm(root);
    const M = [
      [t('Traktor mit Lenksystem', 'Tractor with auto-steer'), 1, 0, t('Das System lenkt. Alles andere macht der Mensch.', 'The system steers. The human does everything else.')],
      [t('Traktor mit Kamerahacke', 'Tractor with camera hoe'), 0, 2, t('Der Mensch fährt. Das Gerät hält sich selbst an der Reihe.', 'The human drives. The implement keeps to the row by itself.')],
      [t('Lenksystem plus Presse mit TIM', 'Auto-steer plus baler with TIM'), 1, 3, t('Die Presse hält den Traktor an, bindet und wirft den Ballen aus.', 'The baler stops the tractor, wraps and ejects the bale.')],
      [t('Mulcher B aus dem Film', 'Mulcher B from the film'), 4, 1, t('Er fährt selbstständig, merkt aber nicht, dass er schlecht mäht.', 'It drives by itself but does not notice that it mows badly.')],
      [t('Mulcher mit Qualitätskontrolle', 'Mulcher with quality control'), 4, 4, t('Er prüft sein Ergebnis und passt sich an: das Ziel dieser Vorlesung.', 'It checks its result and adapts: the goal of this lecture.')]];
    const G = 62, X = x => 92 + x * G, Y = y => 12 + (5 - y) * G;
    root.innerHTML = `<div class="k1-aut"><svg viewBox="0 0 480 436" role="group" aria-label="${t('Raster: waagerecht Fahren, senkrecht Arbeiten', 'Grid: driving horizontally, working vertically')}">
      ${[...Array(36)].map((_, i) => { const x = i % 6, y = Math.floor(i / 6); return `<rect class="z" data-x="${x}" data-y="${y}" x="${X(x)}" y="${Y(y)}" width="${G - 3}" height="${G - 3}" rx="5" fill="hsl(${200 - 9 * (x + y)} 45% ${96 - 2.6 * (x + y)}%)" style="cursor:pointer"/>`; }).join('')}
      ${[...Array(6)].map((_, i) => `<text x="${X(i) + 29}" y="${Y(0) + G + 17}" text-anchor="middle" font-size="17">${i}</text><text x="80" y="${Y(i) + 36}" text-anchor="end" font-size="17">${i}</text>`).join('')}
      <text x="${X(3)}" y="430" text-anchor="middle" font-size="19" font-weight="bold" fill="#1f9d6b">${t('Autonomie beim Fahren', 'Autonomy in driving')} →</text>
      <text transform="translate(30 ${Y(2)}) rotate(-90)" text-anchor="middle" font-size="19" font-weight="bold" fill="#C2640F">${t('Autonomie beim Arbeiten', 'Autonomy in working')} →</text><g class="mk" pointer-events="none"></g></svg>
      <div><div class="chips">${M.map(([n], i) => `<button type="button" data-m="${i}"><i>${i + 1}</i>${n}</button><input type="hidden" value="">`).join('')}</div>
      <div class="k1-leiste"><button type="button" class="haupt los">${t('Vorschlag zeigen', 'Show suggestion')}</button><button type="button" class="neu">${t('Neu', 'Reset')}</button></div><div class="k1-fazit" style="margin-top:12px;min-height:5em"></div></div></div>`;
    const H = [...root.querySelectorAll('input')], chips = [...root.querySelectorAll('[data-m]')], faz = root.querySelector('.k1-fazit'); let wahl = 0, zeig = false;
    function zeigen() {
      chips.forEach((c, i) => { c.classList.toggle('an', i === wahl); c.setAttribute('aria-pressed', i === wahl); });
      const zell = {}; let mk = '';
      H.forEach((h, i) => { if (!h.value) return; const [x, y] = h.value.split(',').map(Number), k = zell[h.value] = (zell[h.value] || 0) + 1; mk += `<g transform="translate(${X(x) + 18 + ((k - 1) % 2) * 24} ${Y(y) + 18 + Math.floor((k - 1) / 2) * 24})"><circle r="13" fill="#27496d" stroke="#fff" stroke-width="2"/><text y="5.5" text-anchor="middle" font-size="16" font-weight="bold" fill="#fff">${i + 1}</text></g>`; });
      if (zeig) M.forEach(([, x, y], i) => { mk += `<rect x="${X(x) + 1}" y="${Y(y) + 1}" width="${G - 5}" height="${G - 5}" rx="5" fill="none" stroke="#D62728" stroke-width="4"/><text x="${X(x) + G - 9}" y="${Y(y) + G - 11}" text-anchor="end" font-size="17" font-weight="bold" fill="#D62728">${i + 1}</text>`; });
      root.querySelector('.mk').innerHTML = mk;
      faz.innerHTML = zeig ? `<b>${wahl + 1}. ${M[wahl][0]}:</b> ${M[wahl][3]}` : t('Maschine auswählen, dann ein Feld im Raster anklicken.', 'Choose a machine, then click a cell in the grid.');
      root.dataset.kiState = t('Einordnung (Fahren, Arbeiten; je 0–5): ', 'Placement (driving, working; each 0–5): ') + H.map((h, i) => `${M[i][0]}: ${h.value || '–'}`).join('; ') + (zeig ? t('. Vorschlag wird angezeigt.', '. Suggestion is shown.') : '');
    }
    root.addEventListener('click', e => { const c = e.target.closest('[data-m]'), z = e.target.closest('.z');
      if (c) wahl = +c.dataset.m; else if (z) { H[wahl].value = `${z.dataset.x},${z.dataset.y}`; if (!zeig) { const f = H.findIndex(h => !h.value); if (f >= 0) wahl = f; } }
      else if (e.target.closest('.los')) zeig = true; else if (e.target.closest('.neu')) { H.forEach(h => h.value = ''); wahl = 0; zeig = false; } else return;
      zeigen(); });
    root.addEventListener('change', zeigen); zeigen();
  }

  // Vier Klassen der Feldrobotik zuordnen
  const klassen = root => window.AGR.zuordnen(root, [[t('Traktor', 'Tractor'), '#2F6FDF'], [t('Geräteträger', 'Carrier'), '#1f9d6b'], [t('Spezialroboter', 'Special robot'), '#8E44AD'], [t('Anbaugerät', 'Implement'), '#C2640F']], [
    [t('Bausatz, der einen vorhandenen Traktor fahrerlos macht (PTx Trimble OutRun)', 'Kit that makes an existing tractor driverless (PTx Trimble OutRun)'), 0, t('Nachrüstlösung: Traktor und Geräte bleiben, der Fahrer wird ersetzt.', 'Retrofit: tractor and implements stay, the driver is replaced.')],
    [t('Fahrzeug ohne Kabine mit Dreipunkt und Zapfwelle (AgXeed AgBot)', 'Vehicle without a cab, with three-point hitch and PTO (AgXeed AgBot)'), 1, t('Von Anfang an ohne Fahrer gebaut, nutzt aber übliche Geräte.', 'Built without a driver from the start but uses standard implements.')],
    [t('Solarroboter, der sät und dieselben Reihen später hackt (FarmDroid FD20)', 'Solar robot that sows and later hoes the same rows (FarmDroid FD20)'), 2, t('Fahrzeug und Werkzeug sind füreinander gebaut.', 'Vehicle and tool are made for each other.')],
    [t('Gerät mit Kameras und Lasern, vom Traktor gezogen (LaserWeeder)', 'Implement with cameras and lasers, pulled by a tractor (LaserWeeder)'), 3, t('Das Arbeiten ist autonom, das Fahren nicht.', 'Working is autonomous, driving is not.')],
    [t('Fahrerlose Antriebseinheit, der das Gerät Befehle gibt (Krone/Lemken VTE)', 'Driverless drive unit that takes commands from the implement (Krone/Lemken VTE)'), 1, t('Geräteträger, kombiniert mit einem intelligenten Anbaugerät.', 'A carrier combined with an intelligent implement.')],
    [t('Roboter für Gemüsebeete, wechselt seine Werkzeuge selbst (Lero)', 'Robot for vegetable beds that changes its own tools (Lero)'), 2, t('Grenzfall: mehrere Werkzeuge wie ein Träger, aber speziell für diesen Roboter.', 'Borderline: several tools like a carrier, but made for this robot.')]],
    (g, n) => t(`<b>${g} von ${n}</b> wie vorgeschlagen. Grenzfälle dürfen Sie anders begründen.`, `<b>${g} of ${n}</b> as suggested. You may argue borderline cases differently.`));

  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { fahrer, hackroboter, groesse, autonomie, klassen });
})();
