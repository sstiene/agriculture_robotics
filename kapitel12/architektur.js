/* Widgets für Kapitel 12 (Grundlage: agrar.js): genauigkeit (Toleranz und Fehlerbudget), faehigkeiten (Zuordnung),
 * fehlersuche (Schnittstellenfehler mit ros2-Befehlen finden), skizze (eigener Use-Case, Texte werden mit der Lernsession gespeichert).
 * Alle Zahlen sind Beispielwerte. */
(function () {
  const { t, zahl, schirm, regler, werte, bei, zuordnen } = window.AGR;
  const melde = root => root.dispatchEvent(new Event('input'));

  // Toleranz je Seite = (Gasse - Arbeitsbreite) / 2 - Versatz; Fehler = Ortung + Regelung (vorsichtig addiert); zwei Fahrten je Gasse
  function genauigkeit(root) {
    schirm(root);
    const O = [[t('GNSS ohne Korrektur', 'GNSS, no correction'), 200], [t('RTK, freier Himmel', 'RTK, open sky'), 2], [t('RTK unter Baumkronen', 'RTK under trees'), 50], [t('LiDAR und Karte', 'Lidar and map'), 10]];
    root.innerHTML = `<div style="display:grid;grid-template-columns:470px 1fr;gap:30px;align-items:start"><div class="k1-kar"></div><div><svg viewBox="0 0 620 300"></svg></div></div><div class="k1-fazit" style="text-align:center;font-size:21px"></div>`;
    root.querySelector('.k1-kar').innerHTML = regler([[t('Freie Gasse', 'Free alley'), 'm', 2, 3.5, .1, 2.5, 1], [t('Arbeitsbreite', 'Working width'), 'm', 1, 2, .1, 1.5, 1], [t('Versatz je Fahrt', 'Offset per pass'), 'cm', 0, 50, 5, 10], [t('Regelfehler', 'Control error'), 'cm', 2, 20, 1, 6]])
      + `<div style="margin-top:8px"><b>${t('Ortung (Fehler, Beispielwerte)', 'Positioning (error, example values)')}</b><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:6px">${O.map(([n, f], i) => `<button type="button" data-o="${i}" style="padding:5px 6px;font-size:17px">${n}<br>${f} cm</button>`).join('')}</div></div><input type="hidden" class="o" value="2">`;
    root.addEventListener('click', e => { const b = e.target.closest('[data-o]'); if (b) { root.querySelector('.o').value = b.dataset.o; melde(root); } });
    bei(root, () => {
      const [G, W, v, r] = werte(root), i = +root.querySelector('.o').value, tol = Math.round((G - W) * 50 - v), f = O[i][1] + r, ab = Math.min(100, (W * 100 + 2 * v) / G), ok = tol >= f;
      root.querySelectorAll('[data-o]').forEach(b => { b.className = +b.dataset.o === i ? 'haupt' : ''; });
      const s = 115, m = 310, L = m - G / 2 * s, R = m + G / 2 * s, x = m + v / 100 * s, w = W * s, u = Math.min(f / 100 * s, 260);
      const baum = X => [55, 150, 245].map(y => `<circle cx="${X}" cy="${y}" r="30" fill="#8CC28A" opacity=".55"/><circle cx="${X}" cy="${y}" r="8" fill="#8A6A4A"/>`).join('');
      root.querySelector('svg').innerHTML = `<rect x="${L}" y="5" width="${R - L}" height="262" fill="#EAF4E4"/><rect x="${m - v / 100 * s - w / 2}" y="5" width="${w + 2 * v / 100 * s}" height="262" fill="#b9d9a8"/>${baum(L - 52)}${baum(R + 52)}<path d="M${L} 5V267M${R} 5V267" stroke="#444" stroke-width="2.5" stroke-dasharray="8 6"/>
        <rect x="${x - w / 2 - u}" y="95" width="${w + 2 * u}" height="96" rx="8" fill="${ok ? '#1f9d6b' : '#D62728'}" opacity=".28"/><rect x="${x - w / 2}" y="105" width="${w}" height="26" fill="#E67E22"/><rect x="${x - 36}" y="122" width="72" height="62" rx="9" fill="#2F6FDF"/>
        <text x="${m}" y="292" text-anchor="middle" font-size="17">${t('blau: Mulcher, farbiger Rand: möglicher Fehler, gestrichelt: Grenze', 'blue: mower, coloured margin: possible error, dashed: limit')}</text>`;
      root.querySelector('.k1-fazit').innerHTML = `${t('Erlaubt', 'Allowed')}: <b>${zahl(tol)} cm</b> · ${t('möglicher Fehler', 'possible error')}: <b>${zahl(f)} cm</b> · ${t('gemulcht', 'mown')}: <b>${zahl(ab)} %</b> · <b style="color:${ok ? '#12734c' : '#D62728'}">${ok ? t('reicht', 'good enough') : t('reicht nicht', 'not good enough')}</b>`;
      root.dataset.kiState = `${t('Ortung', 'Positioning')}: ${O[i][0]}; ${t('Gasse', 'alley')} ${zahl(G, 1)} m, ${t('Arbeitsbreite', 'width')} ${zahl(W, 1)} m, ${t('Versatz', 'offset')} ${v} cm. ` + root.querySelector('.k1-fazit').textContent;
    });
  }

  const faehigkeiten = root => zuordnen(root, [[t('nötig', 'needed'), '#1f9d6b'], [t('später', 'later'), '#C2640F'], [t('nicht nötig', 'not needed'), '#5b6874']], [
    [t('Die eigene Position in der Anlage kennen', 'Know its own position in the orchard'), 0, t('Ohne Position keine Gasse 3 und keine Spur.', 'Without a position there is no alley 3 and no track.')],
    [t('Vor Hindernissen anhalten', 'Stop in front of obstacles'), 0, t('Gehört zu den Grenzen: Niemand darf gefährdet werden.', 'Part of the limits: nobody may be endangered.')],
    [t('Während der Fahrt eine neue Karte bauen', 'Build a new map while driving'), 2, t('Die Karte der Stämme gibt es schon. Bäume wandern nicht.', 'The map of the trunks already exists. Trees do not move.')],
    [t('Um Hindernisse herumfahren', 'Drive around obstacles'), 1, t('In 2,5 m Breite ist kaum Platz. Anhalten und melden reicht zuerst.', 'There is hardly any room in 2.5 m. Stopping and reporting is enough at first.')],
    [t('Vom Gassenende in die nächste Gasse wenden', 'Turn from one alley into the next'), 0, t('Der Auftrag umfasst sechs Gassen.', 'The job covers six alleys.')],
    [t('Baumsorten unterscheiden', 'Distinguish tree varieties'), 2, t('Klingt spannend, ändert am Mulchen aber nichts.', 'Sounds exciting but changes nothing about mowing.')]
  ], (g, n) => t(`<b>${g} von ${n}</b> wie vorgeschlagen. Entscheidend ist Ihre Begründung.`, `<b>${g} of ${n}</b> as suggested. Your reasoning is what counts.`));

  function fehlersuche(root) {
    schirm(root);
    const U = [t('Topic-Name passt nicht', 'Topic name does not match'), t('Koordinatensystem fehlt', 'Frame is missing'), t('Daten kommen zu selten', 'Data arrive too rarely'), t('Zustellung passt nicht', 'Delivery does not match')];
    const leer = t('Die Kostenkarte bleibt leer, obwohl der LiDAR sendet.', 'The costmap stays empty although the lidar is publishing.');
    const F = [[leer, 0], [leer, 3], [t('Der Roboter pendelt in der Gasse hin und her.', 'The robot weaves from side to side in the alley.'), 2], [leer, 1]];
    const B = ['ros2 topic info /scan -v', 'ros2 run tf2_ros tf2_echo base_link laser', 'ros2 topic hz /odometry/filtered'];
    const A = [u => u === 0 ? 'Publisher count: 0\nSubscription count: 1\n  Node name: local_costmap' : `Publisher count: 1\n  Node name: lidar_driver    Reliability: BEST_EFFORT\nSubscription count: 1\n  Node name: local_costmap   Reliability: ${u === 3 ? 'RELIABLE' : 'BEST_EFFORT'}`,
      u => u === 1 ? 'Invalid frame ID "laser" passed to canTransform:\nframe does not exist' : 'Translation: [0.300, 0.000, 0.450]\nRotation: in RPY (degree) [0.0, 0.0, 0.0]', u => u === 2 ? 'average rate: 2.1' : 'average rate: 30.0'];
    const W = [t('Niemand sendet auf /scan. Der Treiber benutzt einen anderen Namen, zum Beispiel /lidar/scan. Lösung: umbenennen (Remapping).', 'Nobody publishes on /scan. The driver uses another name, e.g. /lidar/scan. Fix: remapping.'),
      t('Die Daten kommen an, aber niemand weiß, wo der Sensor sitzt. Lösung: Einbaulage als feste Transformation eintragen.', 'The data arrive, but nobody knows where the sensor is mounted. Fix: enter the mounting position as a static transform.'),
      t('Der Regler bekommt nur zweimal pro Sekunde eine Position. Lösung: Rate des Filters und Rechenlast prüfen.', 'The controller gets a position only twice a second. Fix: check the filter rate and the computing load.'),
      t('Name und Typ stimmen, aber der Empfänger verlangt „reliable“ und der Sender bietet nur „best effort“. Lösung: Empfänger anpassen.', 'Name and type match, but the subscriber demands “reliable” and the publisher only offers “best effort”. Fix: adapt the subscriber.')];
    root.innerHTML = `<div class="k1-leiste" style="margin:0 0 8px">${F.map((_, i) => `<button type="button" data-f="${i}">${t('Fall', 'Case')} ${i + 1}</button>`).join('')}<b class="sy" style="font-size:20px"></b></div>
      <div style="display:grid;gap:7px">${B.map((b, i) => `<div style="display:grid;grid-template-columns:450px 1fr;gap:12px;align-items:stretch"><button type="button" data-b="${i}" style="font-family:Consolas,'Liberation Mono',monospace;font-size:16px;text-align:left;padding:5px 9px">${b}</button><pre style="margin:0;background:#1d2b38;color:#e8eef3;border-radius:8px;padding:6px 12px;font:15px/1.3 Consolas,'Liberation Mono',monospace;height:${i ? 40 : 80}px;box-shadow:none;width:auto;white-space:pre;overflow:hidden"></pre></div>`).join('')}</div>
      <div class="k1-leiste" style="gap:10px"><b>${t('Ursache', 'Cause')}:</b>${U.map((u, i) => `<button type="button" data-u="${i}">${u}</button>`).join('')}</div><div class="k1-fazit" style="min-height:2.7em;font-size:19px"></div><input type="hidden" class="f" value="0"><input type="hidden" class="b" value=""><input type="hidden" class="u" value="">`;
    const q = c => root.querySelector('input.' + c);
    root.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.f) { q('f').value = b.dataset.f; q('b').value = ''; q('u').value = ''; } else if (b.dataset.b) { if (!q('b').value.includes(b.dataset.b)) q('b').value += b.dataset.b; } else q('u').value = b.dataset.u;
      melde(root);
    });
    bei(root, () => {
      const f = +q('f').value, [sy, r] = F[f], u = q('u').value, ok = u !== '' && +u === r;
      root.querySelector('.sy').textContent = sy;
      root.querySelectorAll('[data-f]').forEach(b => { b.className = +b.dataset.f === f ? 'haupt' : ''; });
      root.querySelectorAll('pre').forEach((p, i) => { p.textContent = q('b').value.includes(i) ? A[i](r) : ''; });
      root.querySelectorAll('[data-u]').forEach(b => { const an = b.dataset.u === u; b.style.background = an ? (ok ? '#1f9d6b' : '#D62728') : '#fff'; b.style.color = an ? '#fff' : '#222'; });
      root.querySelector('.k1-fazit').innerHTML = u === '' ? '' : ok ? `<b style="color:#12734c">${t('Richtig.', 'Correct.')}</b> ${W[r]}` : `<b style="color:#D62728">${t('Noch nicht.', 'Not yet.')}</b> ${t('Welche Ausgabe weicht vom Erwarteten ab?', 'Which output differs from what you expect?')}`;
      root.dataset.kiState = `${t('Fall', 'Case')} ${f + 1}: ${sy} ${t('Geprüft', 'Checked')}: ${[...q('b').value].map(i => B[i]).join(', ') || '–'}. ${t('Vermutung', 'Guess')}: ${u === '' ? '–' : U[u] + (ok ? t(' (richtig)', ' (correct)') : t(' (falsch)', ' (wrong)'))}.`;
    });
  }

  function skizze(root) {
    schirm(root);
    const K = [[t('Auftrag und Ergebnis', 'Job and result'), t('Was ist nachher anders?', 'What is different afterwards?')], [t('Ort und Randbedingungen', 'Place and conditions'), t('Wo, wie breit, bei welchem Wetter?', 'Where, how wide, in what weather?')], [t('Anforderung in Zahlen', 'Requirement in numbers'), t('z. B. höchstens 20 cm neben der Spur', 'e.g. at most 20 cm off track')],
      [t('Fertige Bausteine', 'Ready-made building blocks'), t('Fähigkeit → Paket', 'capability → package')], [t('Das schreiben wir selbst', 'What we write ourselves'), t('Ablauf, Arbeitsgerät', 'procedure, implement')], [t('Abbruch und erster Test', 'Abort and first test'), t('Wann hält er? Was testen Sie zuerst?', 'When does it stop? What do you test first?')]];
    root.innerHTML = `<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px">${K.map(([h, p], i) => `<label style="display:block"><b>${i + 1} ${h}</b><textarea aria-label="${h}" placeholder="${p}" style="display:block;width:100%;height:128px;box-sizing:border-box;margin-top:4px;border:1.5px solid #b9c4ce;border-radius:8px;padding:8px 10px;font:18px/1.35 Arial,'Liberation Sans',sans-serif;resize:none"></textarea></label>`).join('')}</div>
      <div class="k1-leiste"><button type="button" class="haupt">${t('Als Text kopieren', 'Copy as text')}</button><span class="k1-fazit"></span></div>`;
    const T = [...root.querySelectorAll('textarea')], text = () => K.map(([h], i) => `${i + 1} ${h}: ${T[i].value.trim() || '–'}`).join('\n');
    root.querySelector('button').addEventListener('click', async e => { const b = e.target, a = b.textContent; try { await navigator.clipboard.writeText(text()); b.textContent = t('Kopiert', 'Copied'); } catch (_) { b.textContent = t('Kopieren nicht möglich', 'Cannot copy'); } setTimeout(() => { b.textContent = a; }, 1500); });
    bei(root, () => {
      const n = T.filter(x => x.value.trim()).length;
      root.querySelector('.k1-fazit').textContent = t(`${n} von 6 Feldern ausgefüllt. Speichern Sie die Lernsession (💾), sonst gehen die Texte verloren.`, `${n} of 6 fields filled in. Save the learning session (💾), otherwise the texts are lost.`);
      root.dataset.kiState = t('Eigene Use-Case-Skizze der Gruppe. ', 'The group’s own use case sketch. ') + text();
    });
  }

  Object.assign(window.NN_WIDGETS = window.NN_WIDGETS || {}, { genauigkeit, faehigkeiten, fehlersuche, skizze });
})();
