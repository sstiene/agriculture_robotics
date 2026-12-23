# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 3. Grundlage: agrarfig.py. Alle Messdaten sind simuliert. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer, _baum


@_show
def gnss(L='de', figsize=(11.5, 4.5)):
    """Links: Prinzip RTK. Rechts: Streuung (simuliert) mit eigener Skala."""
    D = L == 'de'
    fig = plt.figure(figsize=figsize); ax = fig.add_axes([0, 0, .52, 1]); ax.set(xlim=(0, 12), ylim=(0, 9)); ax.axis('off')
    for x, y in ((2.2, 8.1), (6, 8.5), (9.8, 8.1)):
        ax.add_patch(Rectangle((x - .3, y - .22), .6, .44, fc='#444')); [ax.add_patch(Rectangle((x + d, y - .13), .6, .26, fc=BLUE)) for d in (-1., .4)]
        for t in ((2.6, 3.0), (9.4, 2.7)): ax.plot([x, t[0]], [y - .3, t[1]], color='#9fb3c8', lw=1.2, ls=':')
    ax.add_patch(Rectangle((0, .7), 12, .25, fc='#B79A78'))
    ax.plot([2.6, 2.6], [.95, 2.7], color=INK, lw=4); ax.add_patch(Ellipse((2.6, 2.85), 1.2, .4, fc=INK)); ax.text(2.6, .3, 'Basisstation' if D else 'Base station', ha='center', va='center', fontsize=14.5, weight='bold')
    ax.add_patch(FancyBboxPatch((8.2, 1.35), 2.4, .9, boxstyle='round,pad=0,rounding_size=.15', fc='#DCE6F5', ec=BLUE, lw=2)); [ax.add_patch(Circle((x, 1.2), .3, fc='#333')) for x in (8.7, 10.1)]; ax.plot([9.4, 9.4], [2.2, 2.6], color=INK, lw=3); ax.add_patch(Ellipse((9.4, 2.7), .8, .28, fc=INK)); ax.text(9.4, .3, 'Mulcher' , ha='center', va='center', fontsize=14.5, weight='bold')
    pfeil(ax, (3.7, 2.3), (8.0, 2.0), GREEN, 4); ax.text(5.85, 2.75, 'Korrekturdaten' if D else 'correction data', ha='center', fontsize=15, color='#12734c', weight='bold')
    rng = np.random.default_rng(4); a = fig.add_axes([.58, .13, .40, .72]); p = rng.normal(0, .42, (150, 2)); q = rng.normal(0, .015, (150, 2))
    a.axhspan(-.5, .5, color='#EAF4E4'); a.scatter(p[:, 0], p[:, 1], s=20, color=ORANGE, alpha=.7); a.scatter(q[:, 0], q[:, 1], s=20, color=GREEN)
    a.set_xlim(-1.4, 1.4); a.set_ylim(-1.4, 1.4); a.set_aspect('equal'); a.set_xlabel('Abweichung (m)' if D else 'deviation (m)', fontsize=14); a.tick_params(labelsize=12)
    a.set_yticks([-1, 0, 1]); a.set_xticks([-1, 0, 1])
    a.text(1.55, 1.0, 'Ohne Trägerphase' if D else 'Code only', color='#B35C0C', fontsize=14.5, weight='bold'); a.text(1.55, .72, '0,3 bis 0,8 m' if D else '0.3 to 0.8 m', color='#B35C0C', fontsize=14)
    a.text(1.55, .1, 'RTK', color='#12734c', fontsize=14.5, weight='bold'); a.text(1.55, -.18, '1 bis 2 cm' if D else '1 to 2 cm', color='#12734c', fontsize=14); a.text(1.55, -.9, 'grün: 1 m\nbreite Spur' if D else 'green: track\n1 m wide', color='#666', fontsize=12.5)


@_show
def odometrie(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'
    fig, (a, b) = plt.subplots(1, 2, figsize=figsize, gridspec_kw={'width_ratios': [1.55, 1]}); fig.subplots_adjust(left=.06, right=.985, top=.93, bottom=.15, wspace=.2)
    W = [(0, 0), (40, 0), (40, 4), (0, 4), (0, 8), (40, 8), (40, 12), (0, 12)]; P = []
    for p, q in zip(W[:-1], W[1:]): n = int(np.hypot(q[0] - p[0], q[1] - p[1]) * 4); P += [(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n) for i in range(n)]
    P = np.array(P); d = np.diff(P, axis=0); s = np.hypot(*d.T); w = np.arctan2(d[:, 1], d[:, 0]) + np.cumsum(s) * .0016; o = np.vstack([[0, 0], np.cumsum(np.c_[np.cos(w), np.sin(w)] * (s * 1.03)[:, None], axis=0)])
    a.plot(*P.T, color=GREEN, lw=4, label='wirklich gefahren' if D else 'actually driven'); a.plot(*o.T, color=RED, lw=3, ls='--', label='laut Odometrie' if D else 'according to odometry')
    a.plot(*P[-1], 'o', color=GREEN, ms=11); a.plot(*o[-1], 'o', color=RED, ms=11); a.annotate('', o[-1], P[-1], arrowprops=dict(arrowstyle='<->', lw=2)); f = np.hypot(*(P - o).T)
    a.set_aspect('equal'); a.set_ylim(-4, 25); a.legend(frameon=False, fontsize=14, loc='upper left', ncol=2); a.set_xlabel('x (m)', fontsize=14); a.set_ylabel('y (m)', fontsize=14)
    b.plot(np.r_[0, np.cumsum(s)], f, color=RED, lw=3.5); b.fill_between(np.r_[0, np.cumsum(s)], 0, f, color=RED, alpha=.12); b.set_xlabel('gefahrener Weg (m)' if D else 'distance driven (m)', fontsize=14); b.set_ylabel('Fehler (m)' if D else 'error (m)', fontsize=14); b.set_xlim(0, s.sum()); b.set_ylim(0); [x.tick_params(labelsize=12) for x in (a, b)]


@_show
def prinzipien(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'
    fig, ax = _leer(figsize, 23, 8.8)
    N = [('LiDAR', 'Laufzeit eines Laserpulses' if D else 'travel time of a laser pulse', BLUE), ('Stereokamera' if D else 'Stereo camera', 'Versatz zwischen zwei Bildern' if D else 'shift between two images', PURPLE), ('Radar', 'Laufzeit von Funkwellen,\ndazu die Geschwindigkeit' if D else 'travel time of radio waves,\nplus speed', GREEN), ('Ultraschall' if D else 'Ultrasound', 'Laufzeit von Schall,\nnur wenige Meter' if D else 'travel time of sound,\nonly a few metres', ORANGE)]
    for k, (t, u, c) in enumerate(N):
        x = .5 + 5.7 * k; ax.add_patch(FancyBboxPatch((x, .3), 5.2, 8.2, boxstyle='round,pad=0,rounding_size=.2', fc='#F8FAFC', ec='#dfe5ea', lw=1.5))
        ax.text(x + 2.6, 7.75, t, ha='center', va='center', fontsize=17, weight='bold', color=c); ax.text(x + 2.6, 1.3, u, ha='center', va='center', fontsize=12.6, color='#333')
        ax.add_patch(Rectangle((x + 4.2, 2.4), .3, 3.7, fc='#8A6A4A')); y = 4.3
        if k == 0: ax.add_patch(Rectangle((x + .4, y - .3), .6, .6, fc=INK)); pfeil(ax, (x + 1.1, y + .15), (x + 4.15, y + .15), RED, 3); pfeil(ax, (x + 4.15, y - .2), (x + 1.1, y - .2), RED, 2, ls='--')
        if k == 1:
            for d in (.9, -.9): ax.add_patch(Rectangle((x + .4, y + d - .3), .6, .6, fc=INK)); ax.plot([x + 1, x + 4.2], [y + d, y], color=c, lw=2.5)
            ax.annotate('', (x + .7, y + .55), (x + .7, y - .55), arrowprops=dict(arrowstyle='<->', lw=1.8))
        if k in (2, 3):
            ax.add_patch(Rectangle((x + .4, y - .4), .5, .8, fc=INK)); n = 4 if k == 2 else 3
            for i in range(n): r = .7 + .62 * i; w = 24 if k == 2 else 38; ax.add_patch(Wedge((x + .9, y), r, -w, w, width=.07, fc=c, alpha=1 - .17 * i))


@_show
def strom(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'
    fig = plt.figure(figsize=figsize); a = fig.add_axes([.07, .13, .91, .50]); g = fig.add_axes([.07, .68, .91, .26]); rng = np.random.default_rng(5)
    t = np.linspace(0, 90, 900); h = .35 + .5 * np.exp(-((t - 28) / 7.) ** 2) + .75 * np.exp(-((t - 62) / 4.) ** 2); i = 18 + 55 * (h - .35) * 1.05 + np.convolve(rng.normal(0, 3, 908), np.ones(9) / 9, 'valid')
    for x in np.arange(0, 90, .45): k = np.interp(x, t, h) * (.85 + .3 * rng.random()); g.plot([x, x + rng.normal(0, .12)], [0, k], color='#4E9A4B', lw=2.2)
    g.set(xlim=(0, 90), ylim=(0, 1.35)); g.axis('off'); g.text(0, 1.2, 'Bewuchs entlang der Reihe' if D else 'Vegetation along the row', fontsize=14.5, color='#2d6b2b', weight='bold')
    a.plot(t, i, color=ORANGE, lw=3); a.axhline(45, color=RED, ls='--', lw=2); a.text(1, 47, 'zu viel Last' if D else 'overload', color=RED, fontsize=14); a.fill_between(t, 45, i, where=i > 45, color=RED, alpha=.25)
    a.set(xlim=(0, 90), ylim=(0, 72)); a.set_xlabel('Zeit (s)' if D else 'time (s)', fontsize=14); a.set_ylabel('Motorstrom (A)' if D else 'motor current (A)', fontsize=14); a.tick_params(labelsize=12)


def _szene(n=(210, 330)):
    """Einfach gerechnetes Kamerabild einer Fahrgasse (synthetisch)."""
    H, W = n; Y, X = np.mgrid[0:H, 0:W]; b = np.zeros((H, W, 3)); hz = 85
    b[:] = [.62, .80, .95]; rng = np.random.default_rng(1); r = rng.random((H, W))
    m = Y > hz; b[m] = np.c_[.32 + .12 * r[m], .55 + .16 * r[m], .22 + .1 * r[m]]
    for z in (1.0, 1.35, 1.85, 2.6, 3.8, 5.6)[::-1]:
        s = 1 / z
        for d in (-1, 1):
            x = W / 2 + d * 150 * s; y0 = hz + 125 * s; k = r * .12
            st = (abs(X - x) < 7 * s) & (Y < y0) & (Y > y0 - 120 * s); b[st] = [.42, .30, .20]
            kr = ((X - x) / (62 * s)) ** 2 + ((Y - (y0 - 125 * s)) / (50 * s)) ** 2 < 1; b[kr] = np.c_[.18 + k[kr], .42 + k[kr] * 1.5, .16 + k[kr]]
    return b, X, Y, r


@_show
def stoerungen(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'
    b, X, Y, r = _szene(); H, W = X.shape
    g = 1 - np.clip(np.hypot(X - W * .5, Y - 60) / 190, 0, 1); gegen = np.clip(b * .45 + (g[..., None] ** 1.3) * np.array([1.25, 1.15, .9]), 0, 1)
    v = np.clip(.45 + .45 * np.sin(X / 45.) * np.cos(Y / 38.) * .5 + .25, 0, .85)[..., None]; staub = b * (1 - v) + np.array([.78, .70, .58]) * v
    f = np.zeros((H, W)); rng = np.random.default_rng(8)
    for _ in range(17): cx, cy, q = rng.integers(0, W), rng.integers(0, H), rng.integers(9, 30); f = np.maximum(f, np.clip(1.6 - np.hypot(X - cx, Y - cy) / q * 1.6, 0, 1))
    dreck = b * (1 - f[..., None] * .92) + np.array([.28, .21, .14]) * f[..., None] * .92
    N = [(b, 'Gute Sicht' if D else 'Good visibility', 'so stellt man es sich vor' if D else 'as we imagine it', GREEN), (gegen, 'Gegenlicht' if D else 'Backlight', 'Blende, Kontrast; LiDAR hilft' if D else 'exposure control; lidar helps', RED), (staub, 'Staub' if D else 'Dust', 'Radar sieht hindurch' if D else 'radar sees through', RED), (dreck, 'Schmutz auf der Linse' if D else 'Dirt on the lens', 'erkennen, reinigen, warnen' if D else 'detect, clean, warn', RED)]
    fig, axs = plt.subplots(1, 4, figsize=figsize); fig.subplots_adjust(left=.01, right=.99, bottom=.17, top=.88, wspace=.05)
    for a, (im, t, u, c) in zip(axs, N): a.imshow(im[:, 40:-40], aspect='auto', interpolation='bilinear'); a.set_xticks([]); a.set_yticks([]); [s.set_visible(True) or s.set_color('#bbb') for s in a.spines.values()]; a.set_title(t, fontsize=17, weight='bold', color=c, pad=9); a.set_xlabel(u, fontsize=14, labelpad=9)


@_show
def sensorkonzept(L='de', figsize=(11.5, 4.6)):
    D = L == 'de'
    fig, ax = _leer(figsize, 23, 9.2)
    for y in (1.1, 8.1): [(ax.add_patch(Circle((x, y), .8, fc='#8CC28A', ec='#6FAE6D')), ax.add_patch(Circle((x, y), .17, fc='#8A6A4A'))) for x in np.arange(1.2, 23, 2.6)]
    x, y = 10.2, 4.6
    ax.add_patch(Wedge((x + 1.2, y), 9.5, -32, 32, fc=BLUE, alpha=.16)); ax.add_patch(Wedge((x + 1.2, y), 6, -58, 58, fc=GREEN, alpha=.20)); ax.add_patch(Wedge((x - 2.3, y), 3.2, 135, 225, fc=PURPLE, alpha=.28))
    ax.add_patch(Circle((x, y), 2.3, fc='none', ec=RED, lw=2, ls='--')); draufsicht(ax, x, y, 1.9)
    T = [(18.6, 4.6, 'Kamera' if D else 'Camera', 'Hindernisse' if D else 'obstacles', BLUE), (14.4, 4.6, 'LiDAR', 'Stämme, Abstand' if D else 'trunks, distance', '#12734c'), (3.4, 4.6, 'Kamera hinten' if D else 'Rear camera', 'Mulchbild' if D else 'mown strip', PURPLE), (10.2, 7.55, 'GNSS, IMU', 'Position und Drehung' if D else 'position and rotation', INK), (10.2, 1.6, 'Strom, Drehzahl' if D else 'Current, speed', 'Last am Mulchwerk' if D else 'load on the blades', '#B35C0C')]
    for a, b, t, u, c in T: ax.text(a, b + .28, t, ha='center', va='center', fontsize=15, weight='bold', color=c, bbox=dict(fc='white', ec='none', alpha=.8, pad=1.5), zorder=12); ax.text(a, b - .35, u, ha='center', va='center', fontsize=12.5, bbox=dict(fc='white', ec='none', alpha=.8, pad=1), zorder=12)


# ---------------------------------------------------------------- Ausbau: Grundlagen, Odometrie, IMU, GNSS, Umgebung, Prozess
GOLD, TEAL, BRAUN = '#B8860B', '#0E7C8B', '#8A6A4A'
FRAGE = [GOLD, PURPLE, BLUE, TEAL, '#C2640F', GREEN]     # Farben der sechs Fragen (Unterkapitel 3.2 bis 3.7)


def _feld(ax, x, y, w, h, fc='#F8FAFC', ec='#dfe5ea', lw=1.5, r=.2, **k):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, **k))


def _marke(ax, x, y, D):
    _feld(ax, x - .6, y - .25, 1.2, .5, INK, 'none', r=.2, zorder=9); ax.text(x, y - .01, 'neu' if D else 'new', ha='center', va='center', fontsize=12, weight='bold', color='white', zorder=10)


@_show
def sinne(L='de', figsize=(11.5, 4.6)):
    """Welche Sinne des Fahrers welcher Sensor ersetzt; zugleich die Landkarte des Kapitels."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2)
    for x, t, ha in ((.5, 'Das macht der Fahrer' if D else 'What the driver does', 'left'), (9.0, 'Das braucht der Roboter' if D else 'What the robot needs', 'left'), (16.6, 'Die Frage dahinter' if D else 'The question behind it', 'left')): ax.text(x, 8.75, t, fontsize=15, weight='bold', color='#59636d', ha=ha, va='center')
    Z = _de(L, [('schaut auf den Tacho', 'Drehgeber an den Rädern', 'Wie weit bin ich gefahren?'), ('spürt Kurven und Hang im Sitz', 'IMU', 'Wohin drehe ich mich?'), ('kennt seine Anlage', 'GNSS', 'Wo bin ich?'), ('schaut nach vorn', 'LiDAR, Kamera, Radar', 'Was ist um mich herum?'), ('hört den Motor, schaut zurück', 'Motorstrom, hintere Kamera', 'Wie läuft die Arbeit?'), ('merkt, wenn etwas nicht stimmt', 'Prüfung der Messwerte', 'Kann ich mich darauf verlassen?')],
            [('looks at the speedometer', 'encoders on the wheels', 'How far have I driven?'), ('feels bends and slope in the seat', 'IMU', 'Which way am I turning?'), ('knows the orchard', 'GNSS', 'Where am I?'), ('looks ahead', 'lidar, camera, radar', 'What is around me?'), ('hears the engine, looks back', 'motor current, rear camera', 'How is the work going?'), ('notices when something is wrong', 'checking the readings', 'Can I rely on it?')])
    for i, (a, b, c) in enumerate(Z):
        y = 7.55 - 1.38 * i; f = FRAGE[i]
        _feld(ax, .2, y - .57, 7.6, 1.14); ax.text(.55, y, a, va='center', fontsize=14.5)
        pfeil(ax, (7.9, y), (8.65, y), f, 3)
        _feld(ax, 8.75, y - .57, 7.0, 1.14, 'white', f, 2.2); ax.text(9.1, y, b, va='center', fontsize=14.5, weight='bold', color=f)
        ax.add_patch(Circle((16.95, y), .42, fc=f)); ax.text(16.95, y - .02, f'3.{i + 2}', ha='center', va='center', fontsize=11.5, weight='bold', color='white'); ax.text(17.6, y, c, va='center', fontsize=13)


@_show
def zielscheibe(L='de', figsize=(11.5, 4.4)):
    """Präzision und Richtigkeit an vier Zielscheiben (simuliert)."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8); rng = np.random.default_rng(11)
    N = [((0, 0), .16, 'richtig und präzise' if D else 'true and precise', 'so soll es sein' if D else 'as it should be', GREEN), ((.95, .75), .16, 'präzise, aber falsch' if D else 'precise but not true', 'kalibrieren hilft' if D else 'calibration helps', '#C2640F'), ((0, 0), .75, 'richtig, aber unpräzise' if D else 'true but not precise', 'mitteln hilft' if D else 'averaging helps', BLUE), ((.8, -.7), .7, 'weder noch' if D else 'neither', 'beides nötig' if D else 'needs both', RED)]
    for k, (m, s, t, u, c) in enumerate(N):
        x, y = 2.9 + 5.73 * k, 4.35
        for r, f in ((2.45, '#EEF2F5'), (1.65, '#DDE5EB'), (.85, '#CAD6DF')): ax.add_patch(Circle((x, y), r, fc=f, ec='white', lw=2))
        ax.plot([x - .25, x + .25], [y, y], color=INK, lw=2); ax.plot([x, x], [y - .25, y + .25], color=INK, lw=2)
        p = rng.normal(0, s, (14, 2)); p -= p.mean(0) * .8; ax.scatter(x + m[0] + p[:, 0], y + m[1] + p[:, 1], s=46, color=c, ec='white', lw=.8, zorder=5)
        ax.text(x, 7.6, t, ha='center', va='center', fontsize=15.5, weight='bold', color=c); ax.text(x, 1.15, u, ha='center', va='center', fontsize=14.5, color='#333')


@_show
def sensorplan(L='de', n=0, figsize=(11.5, 4.6)):
    """Mitwachsendes Sensorkonzept: n der sechs Fragen (3.2 bis 3.7) sind beantwortet; Teil n ist neu."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2); cx, cy = 5.6, 4.85; G = '#b9c2ca'
    ax.text(cx, 8.75, 'Unser Mulcher bekommt Sinne' if D else 'Our mulcher gets its senses', ha='center', va='center', fontsize=15, weight='bold')
    def teil(ab, x, y, w, h, r=.12, zo=5):
        da, neu, c = n >= ab, n == ab, FRAGE[ab - 1]
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=c if da else 'white', ec=INK if neu else (c if da else G), lw=3 if neu else 1.8, ls='-' if da else (0, (4, 3)), zorder=zo))
    def text(ab, x, y, t, ha='center'): ax.text(x, y, t, ha=ha, va='center', fontsize=12.8, color=FRAGE[ab - 1] if n >= ab else '#888', weight='bold' if n == ab else 'normal', zorder=8)
    if n >= 4: ax.add_patch(Wedge((9.55, cy), 1.95, -38, 38, fc=TEAL, alpha=.2))
    if n >= 5: ax.add_patch(Wedge((1.35, cy), 1.15, 140, 220, fc=FRAGE[4], alpha=.22))
    for x in (4.4, 7.6):
        for y in (cy - 2.2, cy + 1.5): ax.add_patch(FancyBboxPatch((x, y), 1.5, .7, boxstyle='round,pad=0,rounding_size=.12', fc='#444', ec='none', zorder=1)); teil(1, x + .5, y + .16, .5, .38, .06)
    ax.add_patch(FancyBboxPatch((3.9, cy - 1.5), 5.6, 3.0, boxstyle='round,pad=0,rounding_size=.3', fc='#DCE6F5', ec='#9DB7DD', lw=2, zorder=2))
    ax.add_patch(FancyBboxPatch((1.6, cy - 2.4), 1.7, 4.8, boxstyle='round,pad=0,rounding_size=.12', fc='#F7D9BC', ec='#D9A36C', lw=2, zorder=3))
    teil(5, 2.1, cy - .35, .7, .7, .3); teil(5, 1.2, cy - .3, .36, .6, .08); teil(2, 6.1, cy - .42, .84, .84, .1); teil(3, 8.0, cy + .55, .62, .62, .3); teil(4, 9.1, cy - .75, .5, .62, .08); teil(4, 9.1, cy + .1, .5, .62, .08)
    text(1, 6.75, cy - 2.6, 'Drehgeber' if D else 'encoders'); text(2, 6.52, cy - .82, 'IMU'); text(3, 7.75, cy + .86, 'GNSS', 'right'); text(4, 10.5, cy + 1.75, 'LiDAR,\nKamera' if D else 'lidar,\ncamera'); text(5, 2.45, cy + 2.8, 'Strom, Kamera' if D else 'current, camera')
    ax.text(.25, .62, 'Weiß er schon:' if D else 'It knows:', va='center', fontsize=13, color='#444')
    for i, (t, w) in enumerate(zip(_de(L, ['Strecke', 'Drehung', 'Ort', 'Umgebung', 'Arbeit'], ['distance', 'rotation', 'place', 'surroundings', 'work']), (1.65, 1.7, 1.05, 2.15, 1.45))):
        ab = i + 1; da = n >= ab; x = 3.35 + sum((1.65, 1.7, 1.05, 2.15, 1.45)[:i]) + .14 * i; c = FRAGE[i]
        _feld(ax, x, .24, w, .76, c if da else 'white', INK if n == ab else (c if da else G), 2.8 if n == ab else 1.6, .3, ls='-' if da else (0, (4, 3))); ax.text(x + w / 2, .6, t, ha='center', va='center', fontsize=12, weight='bold' if da else 'normal', color='white' if da else '#888')
    N = _de(L, [('Wie weit bin ich gefahren?', 'Drehgeber an den Radmotoren'), ('Wohin drehe ich mich?', 'IMU fest am Rahmen'), ('Wo bin ich?', 'RTK-GNSS, immer mit Status'), ('Was ist um mich herum?', 'LiDAR und Frontkamera'), ('Wie läuft die Arbeit?', 'Motorstrom, Drehzahl, hintere Kamera'), ('Kann ich mich darauf verlassen?', 'prüfen, ergänzen, notfalls anhalten')],
            [('How far have I driven?', 'encoders on the wheel motors'), ('Which way am I turning?', 'IMU fixed to the frame'), ('Where am I?', 'RTK GNSS, always with its status'), ('What is around me?', 'lidar and front camera'), ('How is the work going?', 'motor current, speed, rear camera'), ('Can I rely on it?', 'check, complement, stop if necessary')])
    for i, (f, a) in enumerate(N):
        y = 8.38 - 1.51 * i; c = FRAGE[i]; fertig, dran, neu = i < n, i == n, i == n - 1
        _feld(ax, 12.1, y - .68, 10.7, 1.36, '#EEF7F1' if neu else ('#FFF8E6' if dran else 'white'), INK if neu else (c if fertig or dran else '#d5dbe0'), 3.2 if neu else (2 if fertig or dran else 1.5), .2, ls=(0, (4, 3)) if dran else '-')
        ax.add_patch(Circle((12.95, y), .47, fc=c if fertig else 'white', ec=c if fertig or dran else G, lw=2.3)); ax.text(12.95, y - .03, '✓' if fertig else str(i + 1), ha='center', va='center', fontsize=15.5, weight='bold', color='white' if fertig else (c if dran else '#999'), family='DejaVu Sans')
        ax.text(13.7, y + (.29 if fertig else 0), f, va='center', fontsize=14.2, weight='bold', color=INK if fertig or dran else '#999')
        if fertig: ax.text(13.7, y - .31, a, va='center', fontsize=12.8, color=c)
        if neu: _marke(ax, 21.95, y + .33, D)
        if dran: ax.text(22.5, y, 'als Nächstes' if D else 'next', ha='right', va='center', fontsize=12.3, color='#8a6400')


@_show
def radweg(L='de', figsize=(11.5, 4.4)):
    """Vom Impuls zum Weg: ein abgerolltes Rad mit Zahlenbeispiel."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8); r = 1.25; U = 2 * np.pi * r; y0 = 1.9
    ax.add_patch(Rectangle((.4, y0 - .28), 22.2, .28, fc='#B79A78'))
    for k, x in enumerate((1.9, 1.9 + U, 1.9 + 2 * U)):
        ax.add_patch(Circle((x, y0 + r), r, fc='#e9edf0' if k else '#fff', ec='#333', lw=7, alpha=1 if k == 0 else .75)); ax.add_patch(Circle((x, y0 + r), .16, fc='#333')); ax.plot([x, x], [y0 + r, y0 + .06], color=RED, lw=4, solid_capstyle='round')
    for k in range(2):
        a, b = 1.9 + k * U, 1.9 + (k + 1) * U; ax.annotate('', (b, y0 - .75), (a, y0 - .75), arrowprops=dict(arrowstyle='<|-|>', color=GOLD, lw=2.6)); ax.text((a + b) / 2, y0 - 1.25, ('1 Umdrehung = ' if D else '1 turn = ') + ('1,26 m' if D else '1.26 m'), ha='center', va='center', fontsize=14.5, color='#8a6400', weight='bold')
    ax.annotate('', (1.9 + r, y0 + 2 * r + .3), (1.9 - r, y0 + 2 * r + .3), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=2)); ax.text(1.9 + r + .25, y0 + 2 * r + .3, '40 cm', va='center', fontsize=14)
    K = _de(L, [('2.500 Impulse', 'gezählt'), ('2,5 Umdrehungen', 'geteilt durch 1.000'), ('3,14 m Weg', '2,5 · π · 0,40 m')], [('2,500 pulses', 'counted'), ('2.5 turns', 'divided by 1,000'), ('3.14 m driven', '2.5 · π · 0.40 m')])
    for i, (t, u) in enumerate(K):
        x = 8.0 + 5.55 * i; kasten(ax, x + 1.0, 7.35, 4.7, 1.75, t, [INK, GOLD, GREEN][i], 15.5, unter=u, voll=i == 2)
        if i < 2: pfeil(ax, (x + 3.42, 7.35), (x + 4.15, 7.35), '#777', 3)


@_show
def raddifferenz(L='de', figsize=(11.5, 4.5)):
    """Aus den Wegen zweier Räder werden Strecke und Drehung (Spurbreite 1 m)."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.0); b = 1.9; k = lambda x: f'{x:+.1f}'.replace('.', ',' if D else '.').replace('-', '−')
    F = [(1.0, 1.0, 'beide gleich' if D else 'both equal', 'geradeaus' if D else 'straight on'), (.9, 1.1, 'rechts mehr' if D else 'right further', 'Linkskurve' if D else 'left bend'), (-.2, .2, 'entgegengesetzt' if D else 'opposite', 'dreht am Ort' if D else 'turns on the spot')]
    from matplotlib.transforms import Affine2D
    def wagen(x, y, w, a):
        T = Affine2D().rotate(w).translate(x, y) + ax.transData
        ax.add_patch(FancyBboxPatch((-.62, -.6), 1.24, 1.2, boxstyle='round,pad=0,rounding_size=.15', fc='#2F6FDF' if a > .5 else '#C9D8F2', ec='none', transform=T, zorder=4 if a > .5 else 2))
        for s in (-1, 1): ax.add_patch(Rectangle((-b / 2 - .16 if s < 0 else b / 2 - .16, -.42), .32, .84, fc='#222' if a > .5 else '#b9c2ca', transform=T, zorder=5 if a > .5 else 3))
        if a > .5: ax.add_patch(Polygon([(-.24, .05), (.24, .05), (0, .45)], fc='white', transform=T, zorder=6))
    for i, (l, r, t, u) in enumerate(F):
        X = .3 + 7.6 * i; _feld(ax, X, .15, 7.2, 8.7); ax.text(X + 3.6, 8.2, t + ': ' + u, ha='center', va='center', fontsize=15.5, weight='bold', color=FRAGE[0])
        s = b; x0, y0 = X + 2.0, 4.0; dl, dr = l * s, r * s; w = (dr - dl) / b * (1 if i < 2 else 1.0); d = (dl + dr) / 2; n = 30
        P = np.zeros((n + 1, 3)); P[0] = x0, y0, 0
        for j in range(n): h = P[j, 2] + w / n / 2; P[j + 1] = P[j, 0] - d / n * np.sin(h), P[j, 1] + d / n * np.cos(h), P[j, 2] + w / n
        wagen(x0, y0, 0, .3); wagen(*P[-1], 1)
        for sg, c in ((-1, ORANGE), (1, GREEN)):
            q = np.c_[P[:, 0] + sg * b / 2 * np.cos(P[:, 2]), P[:, 1] + sg * b / 2 * np.sin(P[:, 2])]; ax.plot(*q.T, color=c, lw=3.5, zorder=7); ax.plot(*q[-1], 'o', color=c, ms=8, zorder=8)
        q = X + 3.95; ax.text(q, 6.5, ('links  ' if D else 'left  ') + k(l) + ' m', fontsize=14, color='#B35C0C', weight='bold', va='center'); ax.text(q, 5.75, ('rechts  ' if D else 'right  ') + k(r) + ' m', fontsize=14, color='#12734c', weight='bold', va='center')
        dd, ww = (l + r) / 2, r - l; ax.text(X + 3.6, 1.95, ('Strecke = Mittelwert = ' if D else 'distance = mean = ') + k(dd).replace('+0,0', '0').replace('+0.0', '0') + ' m', ha='center', va='center', fontsize=13.5)
        ax.text(X + 3.6, 1.05, ('Drehung = Unterschied / b = ' if D else 'rotation = difference / b = ') + f'{np.degrees(ww):.0f}°', ha='center', va='center', fontsize=13.5, weight='bold')


@_show
def fehlerquellen(L='de', figsize=(11.5, 4.5)):
    """Vier Ursachen für Odometriefehler; blau = systematisch, rot = zufällig."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.0)
    N = _de(L, [('Radumfang falsch', 'Reifendruck, Last, Abrieb', 'Strecke zu lang\noder zu kurz', BLUE), ('Links und rechts\nungleich', 'ein Reifen etwas platter', 'geradeaus wirkt\nwie eine Kurve', BLUE), ('Spurbreite ungenau', 'breite Reifen, weicher Boden', 'jede Kurve zu weit\noder zu eng', BLUE), ('Schlupf', 'nasses Gras, Hang, Wenden', 'Rad dreht,\nMaschine nicht', RED)],
            [('Wrong wheel\ncircumference', 'tyre pressure, load, wear', 'distance too long\nor too short', BLUE), ('Left and right\nunequal', 'one tyre a little flatter', 'straight looks\nlike a bend', BLUE), ('Track width\nuncertain', 'wide tyres, soft soil', 'every bend too wide\nor too tight', BLUE), ('Slip', 'wet grass, slope, turning', 'wheel turns,\nmachine does not', RED)])
    for i, (t, u, f, c) in enumerate(N):
        X = .25 + 5.7 * i; m = X + 2.7; _feld(ax, X, 1.35, 5.4, 7.5, ec=c, lw=2); ax.text(m, 8.05, t, ha='center', va='center', fontsize=15, weight='bold', color=c, linespacing=1.05); ax.text(m, 3.55, u, ha='center', va='center', fontsize=12.6, color='#555'); ax.text(m, 2.35, f, ha='center', va='center', fontsize=14, weight='bold', linespacing=1.1)
        y = 5.55
        if i == 0:
            ax.plot([X + .7, X + 4.7], [y - 1.0] * 2, color=BRAUN, lw=5); ax.add_patch(Circle((m, y + .05), 1.02, fc='none', ec='#aaa', lw=2, ls='--')); ax.add_patch(Ellipse((m, y - .1), 2.15, 1.75, fc='#eef1f4', ec='#333', lw=6))
            ax.add_patch(Circle((m, y - .1), .13, fc='#333'))
        if i in (1, 2):
            ax.add_patch(FancyBboxPatch((m - .6, y - .8), 1.2, 1.6, boxstyle='round,pad=0,rounding_size=.15', fc='#2F6FDF', ec='none'))
            if i == 1: ax.add_patch(Rectangle((m - 1.25, y - .62), .4, 1.24, fc='#222')); ax.add_patch(Rectangle((m + .85, y - .48), .4, .96, fc='#D62728'))
            else: [ax.add_patch(Rectangle((m + s - .32, y - .62), .64, 1.24, fc='#222')) for s in (-1.15, 1.15)]; ax.annotate('', (m - .83, y - 1.0), (m + .83, y - 1.0), arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=2)); ax.annotate('', (m - 1.47, y + 1.05), (m + 1.47, y + 1.05), arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=2))
        if i == 3:
            ax.plot([X + .7, X + 4.7], [y - 1.0] * 2, color='#4E9A4B', lw=6); ax.add_patch(Circle((m, y), .95, fc='#eef1f4', ec='#333', lw=6)); ax.add_patch(Circle((m, y), .13, fc='#333'))
            ax.annotate('', (m + .55, y + .3), (m - .55, y + .3), arrowprops=dict(arrowstyle='-|>', color=RED, lw=3, connectionstyle='arc3,rad=-.5', mutation_scale=18))
            for k in range(3): ax.plot([m - 1.2 - .35 * k, m - 1.55 - .4 * k], [y - .75 + .22 * k, y - .55 + .3 * k], color='#4E9A4B', lw=3)
    ax.add_patch(Circle((3.2, .65), .2, fc=BLUE)); ax.text(3.6, .65, 'systematisch: immer gleich, lässt sich kalibrieren' if D else 'systematic: always the same, can be calibrated', va='center', fontsize=13.5); ax.add_patch(Circle((14.7, .65), .2, fc=RED)); ax.text(15.1, .65, 'zufällig: jedes Mal anders' if D else 'random: different every time', va='center', fontsize=13.5)


def _seite(ax, x, y, s=1., w=0.):
    """Mulcher von der Seite (Fahrtrichtung rechts), um w Radiant gedreht; (x, y) = Radaufstand Mitte."""
    from matplotlib.transforms import Affine2D
    T = Affine2D().scale(s).rotate(w).translate(x, y) + ax.transData
    for p, c in ((((-1.75, .22), (-1.0, .22), (-1.0, .85), (-1.75, .85)), ORANGE), (((-1.0, .42), (1.05, .42), (1.05, 1.15), (-1.0, 1.15)), BLUE)): ax.add_patch(Polygon(p, closed=True, fc=c, ec=INK, lw=1.4, transform=T, zorder=4))
    for a in (-.62, .68): ax.add_patch(Circle((a, .4), .4, fc='#333', transform=T, zorder=5)); ax.add_patch(Circle((a, .4), .15, fc='#ddd', transform=T, zorder=6))
    ax.add_patch(Rectangle((.75, 1.15), .2, .3, fc=INK, transform=T, zorder=4))


@_show
def imuachsen(L='de', figsize=(11.5, 4.5)):
    """Drei Drehungen: Wanken, Nicken, Gieren in drei Ansichten."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.0)
    N = _de(L, [('Nicken', 'von der Seite', 'Fährt er bergauf?'), ('Wanken', 'von hinten', 'Steht er schräg am Hang?'), ('Gieren', 'von oben', 'Wohin dreht er sich?')], [('Pitch', 'from the side', 'Is it driving uphill?'), ('Roll', 'from behind', 'Is it tilted on a slope?'), ('Yaw', 'from above', 'Which way is it turning?')])
    for i, (t, u, f) in enumerate(N):
        X = .3 + 7.6 * i; m = X + 3.6; w = i == 2; _feld(ax, X, .2, 7.2, 8.6, '#F6F0FA' if w else '#F8FAFC', PURPLE if w else '#dfe5ea', 2.4 if w else 1.5)
        ax.text(m, 8.05, t, ha='center', va='center', fontsize=18, weight='bold', color=PURPLE); ax.text(m, 7.3, u, ha='center', va='center', fontsize=13, color='#666'); ax.text(m, 1.0, f, ha='center', va='center', fontsize=15, weight='bold' if w else 'normal')
        if i == 0:
            a = np.radians(14); ax.add_patch(Polygon([(X + .5, 2.2), (X + 6.7, 2.2), (X + 6.7, 2.2 + 6.2 * np.tan(a))], fc='#CDE6C8')); _seite(ax, m, 2.2 + 3.1 * np.tan(a) + .02, 1.25, a)
            ax.annotate('', (m + 2.0, 5.6), (m + 2.55, 3.9), arrowprops=dict(arrowstyle='<|-|>', color=PURPLE, lw=3.2, connectionstyle='arc3,rad=.35', mutation_scale=18))
        if i == 1:
            a = np.radians(12); from matplotlib.transforms import Affine2D
            ax.add_patch(Polygon([(X + .5, 2.2), (X + 6.7, 2.2), (X + 6.7, 2.2 + 6.2 * np.tan(a))], fc='#CDE6C8')); T = Affine2D().rotate(a).translate(m, 2.2 + 3.1 * np.tan(a)) + ax.transData
            ax.add_patch(FancyBboxPatch((-.95, .5), 1.9, 1.15, boxstyle='round,pad=0,rounding_size=.1', fc=BLUE, ec=INK, transform=T)); [ax.add_patch(Rectangle((q - .22, 0), .44, 1.0, fc='#333', transform=T)) for q in (-1.15, 1.15)]
            ax.annotate('', (m + 1.7, 6.0), (m - 1.75, 5.3), arrowprops=dict(arrowstyle='<|-|>', color=PURPLE, lw=3.2, connectionstyle='arc3,rad=-.35', mutation_scale=18))
        if i == 2:
            draufsicht(ax, m, 4.2, 1.7); ax.annotate('', (m + 1.2, 6.2), (m + 2.0, 4.2), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=3.4, connectionstyle='arc3,rad=.3', mutation_scale=20)); ax.annotate('', (m - 1.5, 2.2), (m - 2.35, 4.2), arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=3.4, connectionstyle='arc3,rad=.3', mutation_scale=20))


@_show
def drift(L='de', figsize=(11.5, 4.5)):
    """Ein konstanter Messfehler, einmal bzw. zweimal aufsummiert."""
    D = L == 'de'; t = np.linspace(0, 300, 400); fig, A = plt.subplots(1, 2, figsize=figsize); fig.subplots_adjust(left=.075, right=.985, top=.86, bottom=.15, wspace=.24); a, b = A
    a.plot(t, .05 * t, color=PURPLE, lw=4); a.fill_between(t, 0, .05 * t, color=PURPLE, alpha=.12); a.set_ylim(0, 20); a.set_yticks([0, 5, 10, 15, 20]); a.set_ylabel('Winkelfehler (°)' if D else 'angle error (°)', fontsize=14); a.set_title('Drehrate → Winkel: einmal aufsummiert' if D else 'turn rate → angle: summed once', fontsize=15, weight='bold', color=PURPLE)
    a.plot(60, 3, 'o', color=PURPLE, ms=10); a.annotate('nach 1 min: 3°' if D else 'after 1 min: 3°', (60, 3), (30, 9.5), fontsize=14, arrowprops=dict(arrowstyle='-', color='#777'))
    e = .5 * .05 * t ** 2; b.plot(t, e, color=RED, lw=4); b.fill_between(t, 0, e, color=RED, alpha=.12); b.set_ylim(0, 2400); b.set_ylabel('Ortsfehler (m)' if D else 'position error (m)', fontsize=14); b.set_title('Beschleunigung → Ort: zweimal aufsummiert' if D else 'acceleration → position: summed twice', fontsize=15, weight='bold', color=RED)
    b.plot(60, 90, 'o', color=RED, ms=10); b.annotate('nach 1 min: 90 m' if D else 'after 1 min: 90 m', (60, 90), (20, 900), fontsize=14, arrowprops=dict(arrowstyle='-', color='#777'))
    for x in A: x.set_xlim(0, 300); x.set_xticks(range(0, 301, 60)); x.set_xticklabels([str(i) for i in range(6)]); x.set_xlabel('Zeit (min)' if D else 'time (min)', fontsize=14); x.tick_params(labelsize=12)


@_show
def gyrodometrie(L='de', figsize=(11.5, 3.95)):
    """Vier Reihen mit rutschenden Wenden: nur Räder gegen Räder plus Gierrate (simuliert)."""
    D = L == 'de'; ds = .1; R = 1.75; w = []
    for k in range(4):
        w += [0.] * int(40 / ds)
        if k < 3: n = int(np.pi * R / ds); w += [(1 if k % 2 == 0 else -1) * np.pi / n] * n
    w = np.array(w)
    slip = np.where(w != 0, w * .08, 0) + .00012
    gyro = np.full(len(w), 2.2e-5)
    def bahn(q, s=1.):
        t = np.r_[0, np.cumsum(q)]; m = (t[1:] + t[:-1]) / 2; return np.vstack([[0, 0], np.cumsum(np.c_[np.cos(m), np.sin(m)] * ds * s, axis=0)])
    P, O, K = bahn(w), bahn(w + slip, 1.01), bahn(w + gyro, 1.01)
    fig, a = plt.subplots(figsize=figsize); fig.subplots_adjust(left=.06, right=.70, top=.97, bottom=.14)
    a.plot(*O.T, color=RED, lw=3, ls='--'); a.plot(*K.T, color=PURPLE, lw=3.4); a.plot(*P.T, color=GREEN, lw=4, alpha=.75)
    for q, c in ((O, RED), (K, PURPLE), (P, GREEN)): a.plot(*q[-1], 'o', color=c, ms=11, zorder=6)
    a.set_aspect('equal'); a.set_yticks([-10, -5, 0, 5, 10]); a.set_xlabel('x (m)', fontsize=14); a.set_ylabel('y (m)', fontsize=14); a.tick_params(labelsize=12)
    fo, fk = np.hypot(*(O - P)[-1]), np.hypot(*(K - P)[-1]); z = lambda v: f'{v:.1f}'.replace('.', ',' if D else '.')
    for y, c, t, u in ((.86, GREEN, 'wirklich gefahren' if D else 'actually driven', ''), (.62, RED, 'nur Räder' if D else 'wheels only', ('am Ende ' if D else 'finally ') + z(fo) + ' m ' + ('daneben' if D else 'off')), (.34, PURPLE, 'Strecke vom Rad,\nDrehung von der IMU' if D else 'distance from wheels,\nrotation from IMU', ('am Ende ' if D else 'finally ') + z(fk) + ' m ' + ('daneben' if D else 'off'))):
        fig.text(.725, y, t, fontsize=15.5, weight='bold', color=c, va='center', linespacing=1.1); fig.text(.725, y - (.085 if '\n' not in t else .115), u, fontsize=14, color='#333', va='center')


def _sat(ax, x, y, s=1., w=0.):
    from matplotlib.transforms import Affine2D
    T = Affine2D().scale(s).rotate_deg(w).translate(x, y) + ax.transData
    ax.add_patch(Rectangle((-.3, -.22), .6, .44, fc='#444', transform=T, zorder=5)); [ax.add_patch(Rectangle((d, -.13), .6, .26, fc=BLUE, transform=T, zorder=5)) for d in (-1., .4)]


@_show
def gnssfehler(L='de', figsize=(11.5, 4.6)):
    """Weg des Signals mit typischen Fehlern je Quelle (Werte nach NovAtel)."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2)
    ax.add_patch(Rectangle((0, 0), 10.6, 9.2, fc='#F3F8FD')); ax.add_patch(Rectangle((0, 5.1), 10.6, 1.35, fc='#DDD3F0')); ax.add_patch(Rectangle((0, 2.9), 10.6, 1.0, fc='#CFE6F5')); ax.add_patch(Rectangle((0, 0), 10.6, .75, fc='#B9D9A6'))
    ax.text(.25, 5.78, 'Ionosphäre' if D else 'ionosphere', fontsize=13, va='center', color='#5b3f94'); ax.text(6.0, 3.4, 'Troposphäre' if D else 'troposphere', fontsize=13, va='center', color='#1d5f8a')
    _sat(ax, 4.4, 8.3, .9, -12); _sat(ax, 8.6, 8.4, .9, 14)
    ax.plot([4.5, 5.6], [8.0, 1.95], color=GREEN, lw=2.8); ax.plot([8.5, 9.35, 5.75], [8.05, 2.35, 1.95], color=RED, lw=2.5, ls='--')
    ax.add_patch(Rectangle((9.35, .75), 1.1, 2.5, fc='#c9b39a', ec='#8a6d4a')); ax.add_patch(Polygon([(9.15, 3.25), (10.6, 3.25), (9.9, 4.0)], fc='#a5583c'))
    _seite(ax, 5.2, .75, .85); ax.plot([5.6, 5.6], [1.7, 1.9], color=INK, lw=2.5); ax.add_patch(Ellipse((5.6, 1.95), .55, .2, fc=INK)); _baum(ax, 1.9, .75, .55)
    N = _de(L, [('Ionosphäre', 5, '#6A4FC8'), ('Satellitenbahn', 2.5, BLUE), ('Satellitenuhr', 2, BLUE), ('Umwege (Mehrwege)', 1, RED), ('Troposphäre', .5, '#1d7fb8'), ('Rauschen im Empfänger', .3, '#777')], [('Ionosphere', 5, '#6A4FC8'), ('Satellite orbit', 2.5, BLUE), ('Satellite clock', 2, BLUE), ('Detours (multipath)', 1, RED), ('Troposphere', .5, '#1d7fb8'), ('Receiver noise', .3, '#777')])
    ax.text(11.3, 8.65, 'Typischer Fehler im Abstand, ohne Korrektur' if D else 'Typical range error without correction', fontsize=14.5, weight='bold', va='center')
    for i, (t, v, c) in enumerate(N):
        y = 7.6 - 1.13 * i; ax.text(11.3, y, t, fontsize=13.5, va='center'); ax.add_patch(Rectangle((16.3, y - .33), v * .9, .66, fc=c)); ax.text(16.3 + v * .9 + .2, y, f'± {v:g} m'.replace('.', ',' if D else '.'), fontsize=13.5, va='center', weight='bold')
        weg = c not in (RED, '#777'); ax.text(22.7, y, ('✓' if weg else '✗'), family='DejaVu Sans', fontsize=17, va='center', ha='center', color=GREEN if weg else RED, weight='bold')
    ax.text(22.8, .75, '✓ Eine Basisstation sieht denselben Fehler   ✗ nicht' if D else '✓ A base station sees the same error   ✗ it does not', fontsize=12.8, va='center', ha='right', family=['Liberation Sans', 'DejaVu Sans'], color='#444')


@_show
def rtkstatus(L='de', figsize=(11.5, 4.6)):
    """Fahrt vom freien Feld unter die Kronen und zurück: Satelliten, Status, Fehler (simuliert)."""
    D = L == 'de'; rng = np.random.default_rng(6); fig = plt.figure(figsize=figsize)
    o = fig.add_axes([.075, .70, .905, .28]); o.set(xlim=(0, 100), ylim=(0, 7)); o.axis('off'); o.plot([0, 100], [.4, .4], color='#8CC28A', lw=6)
    for x in np.arange(32, 76, 5.2):
        o.add_patch(Rectangle((x - .3, .4), .6, 2.6, fc=BRAUN)); o.add_patch(Ellipse((x, 4.2), 6.2, 3.6, fc='#8CC28A'))
    _m = lambda x: (o.add_patch(FancyBboxPatch((x - 2, .9), 4, 1.4, boxstyle='round,pad=0,rounding_size=.3', fc=BLUE, ec=INK, zorder=5)), [o.add_patch(Ellipse((x + d, .9), 1.1, 1.0, fc='#333', zorder=6)) for d in (-1.2, 1.2)])
    _m(10); o.text(10, 3.3, 'freie Sicht' if D else 'open sky', ha='center', fontsize=13); o.text(88, 3.3, 'freie Sicht' if D else 'open sky', ha='center', fontsize=13)
    s = fig.add_axes([.075, .57, .905, .10]); s.set(xlim=(0, 100), ylim=(0, 1)); s.axis('off')
    B = [(0, 33, 'FIX', GREEN), (33, 41, 'FLOAT', '#E6A700'), (41, 63, 'ohne Korrektur' if D else 'no correction', RED), (63, 84, 'FLOAT', '#E6A700'), (84, 100, 'FIX', GREEN)]
    for a, b, t, c in B: s.add_patch(Rectangle((a, 0), b - a, 1, fc=c, ec='white', lw=2)); s.text((a + b) / 2, .47, t, ha='center', va='center', color='white', fontsize=13.5, weight='bold')
    e = fig.add_axes([.075, .14, .905, .38]); x = np.arange(0, 100, .4); g = np.where(x < 33, .015, np.where(x < 41, .2, np.where(x < 63, 1.8, np.where(x < 84, .20, .015))))
    y = g * np.exp(np.convolve(rng.normal(0, .55, len(x) + 4), np.ones(5) / 5, 'valid')); C = np.select([g < .02, g < 1], [GREEN, '#E6A700'], RED)
    e.scatter(x, y, s=16, c=C); e.set_yscale('log'); e.set(xlim=(0, 100), ylim=(.006, 6)); e.axhline(.5, color=INK, ls='--', lw=1.6); e.text(.6, .62, 'so viel Platz bleibt bis zum Stamm' if D else 'this much room remains to the trunk', fontsize=13)
    e.set_yticks([.01, .1, 1]); e.set_yticklabels(['1 cm', '10 cm', '1 m']); e.minorticks_off(); e.set_ylabel('Fehler' if D else 'error', fontsize=14); e.set_xlabel('gefahrener Weg (m)' if D else 'distance driven (m)', fontsize=14); e.tick_params(labelsize=12)


@_show
def richtung(L='de', figsize=(11.5, 4.5)):
    """Eine Antenne kennt nur den Ort, zwei kennen auch die Richtung."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.0)
    N = _de(L, [('Eine Antenne, Stillstand', 'Richtung unbekannt', RED), ('Eine Antenne, Fahrt', 'Richtung aus zwei Orten,\nvorwärts oder rückwärts?', '#C2640F'), ('Zwei Antennen', 'Richtung auch im Stand', GREEN)], [('One antenna, standing still', 'heading unknown', RED), ('One antenna, moving', 'heading from two places,\nforwards or backwards?', '#C2640F'), ('Two antennas', 'heading even when standing', GREEN)])
    for i, (t, u, c) in enumerate(N):
        X = .3 + 7.6 * i; m = X + 3.6; _feld(ax, X, .2, 7.2, 8.6); ax.text(m, 8.05, t, ha='center', va='center', fontsize=16, weight='bold', color=c); ax.text(m, 1.15, u, ha='center', va='center', fontsize=14, linespacing=1.15)
        if i == 0:
            for w in (0, 60, 120, 180, 240, 300): pfeil(ax, (m + .5 * np.cos(np.radians(w)), 4.7 + .5 * np.sin(np.radians(w))), (m + 2.1 * np.cos(np.radians(w)), 4.7 + 2.1 * np.sin(np.radians(w))), '#c3cbd2', 3)
            ax.add_patch(Circle((m, 4.7), .3, fc=BLUE)); ax.text(m + 1.3, 4.7 + .55, '?', fontsize=24, color=RED, weight='bold', ha='center', va='center')
        if i == 1:
            P = [(m - 2.4, 3.3), (m - 1.0, 4.1), (m + .4, 4.9), (m + 1.8, 5.7)]
            for j, p in enumerate(P): ax.add_patch(Circle(p, .24, fc=BLUE, alpha=.3 + .23 * j))
            pfeil(ax, (P[0][0], P[0][1] + .9), (P[3][0], P[3][1] + .9), '#C2640F', 3.2, art='<|-|>')
        if i == 2:
            draufsicht(ax, m, 4.6, 2.1, 22); a = np.radians(22); q = [(m + d * np.cos(a), 4.6 + d * np.sin(a)) for d in (-1.0, 1.0)]
            [ax.add_patch(Circle(p, .3, fc='white', ec=INK, lw=3, zorder=9)) for p in q]; ax.plot(*zip(*q), color=INK, lw=2, ls=':', zorder=9); pfeil(ax, (m + 1.7 * np.cos(a), 4.6 + 1.7 * np.sin(a)), (m + 3.2 * np.cos(a), 4.6 + 3.2 * np.sin(a)), GREEN, 4); ax.text(m + .9, 3.0, 'Abstand 1 m' if D else '1 m apart', fontsize=13.5, ha='left', va='center')


@_show
def koordinaten(L='de', figsize=(11.5, 4.6)):
    """Von Breite und Länge zu Metern auf dem eigenen Feld (Beispielwerte, 52 Grad Nord)."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2); K = lambda t: t if D else t.replace(',', '.')
    x, y, R = 3.6, 4.9, 2.9; ax.add_patch(Circle((x, y), R, fc='#DCEBF7', ec='#7fa8c9', lw=2))
    for f in (-.55, 0, .55): h = R * np.sqrt(1 - f * f); ax.plot([x - h, x + h], [y + f * R] * 2, color='#9dbdd6', lw=1.4)
    for f in (.35, .75): ax.add_patch(Ellipse((x, y), 2 * R * f, 2 * R, fc='none', ec='#9dbdd6', lw=1.4))
    px, py = x + .45, y + 2.05; ax.plot(px, py, 'o', color=RED, ms=11, zorder=5); ax.text(x, 8.6, 'Der Empfänger liefert Grad' if D else 'The receiver delivers degrees', ha='center', va='center', fontsize=14.5, weight='bold')
    ax.text(x, 1.15, K('52,3599300° N') + '\n' + K('7,9725280° ' + ('O' if D else 'E')), ha='center', va='center', fontsize=14, linespacing=1.25)
    pfeil(ax, (6.9, 4.9), (8.4, 4.9), '#777', 4)
    X, Y, W, H = 9.0, 2.0, 6.6, 5.9; ax.add_patch(Rectangle((X, Y), W, H, fc='#F1F7EE', ec='#9cc79a', lw=2))
    for i in range(4):
        for j in range(6): ax.add_patch(Circle((X + 1.9 + 1.15 * i, Y + .95 + .85 * j), .26, fc='#8CC28A'))
    ax.plot(X + .55, Y + .5, 's', color=INK, ms=9); pfeil(ax, (X + .55, Y + .5), (X + 2.6, Y + .5), RED, 3.2); pfeil(ax, (X + .55, Y + .5), (X + .55, Y + 2.6), BLUE, 3.2); ax.text(X + 2.75, Y + .42, 'x (Ost)' if D else 'x (east)', color=RED, fontsize=13, va='center', bbox=dict(fc='#F1F7EE', ec='none', pad=1)); ax.text(X + .3, Y + 2.95, 'y (Nord)' if D else 'y (north)', color=BLUE, fontsize=13, va='center', bbox=dict(fc='#F1F7EE', ec='none', pad=1))
    draufsicht(ax, X + 3.05 + .575, Y + 3.9, .55, 90); ax.text(X + W / 2, 8.6, 'Der Roboter rechnet in Metern' if D else 'The robot calculates in metres', ha='center', va='center', fontsize=14.5, weight='bold'); ax.text(X + W / 2, 1.15, 'Nullpunkt: Hoftor, x = 12,40 m, y = 31,75 m' if D else 'origin: farm gate, x = 12.40 m, y = 31.75 m', ha='center', va='center', fontsize=13)
    T = _de(L, [('1° nach Norden', '111 km'), ('1° nach Osten (hier)', '68 km'), ('5. Nachkommastelle', 'rund 1 m'), ('7. Nachkommastelle', 'rund 1 cm')], [('1° north', '111 km'), ('1° east (here)', '68 km'), ('5th decimal place', 'about 1 m'), ('7th decimal place', 'about 1 cm')])
    for i, (a, b) in enumerate(T): yy = 7.0 - 1.5 * i; _feld(ax, 16.2, yy - .62, 6.6, 1.24); ax.text(16.5, yy, a, fontsize=12.8, va='center'); ax.text(22.55, yy, b, fontsize=14, va='center', ha='right', weight='bold', color=BLUE)


@_show
def ebenen(L='de', figsize=(11.5, 4.6)):
    """2D- und 3D-LiDAR von der Seite: eine Ebene, viele Ebenen, Lücken in der Ferne."""
    D = L == 'de'; fig, A = plt.subplots(2, 1, figsize=figsize); fig.subplots_adjust(left=.01, right=.99, top=.99, bottom=.01, hspace=.05)
    for k, ax in enumerate(A):
        ax.set(xlim=(-1.6, 21.6), ylim=(-.55, 4.1)); ax.axis('off'); ax.add_patch(Rectangle((-1.6, -.35), 23.2, .35, fc='#B9D9A6')); h = .9
        ax.add_patch(Rectangle((-1.45, .35), 1.6, .4, fc=BLUE)); [ax.add_patch(Circle((q, .3), .3, fc='#333')) for q in (-1.1, -.2)]; ax.add_patch(Rectangle((-.12, h - .15), .3, .3, fc=INK, zorder=6))
        Z = [(9.5, .28, .32, '#C2640F', 'Rehkitz' if D else 'fawn'), (14, .2, 1.75, PURPLE, 'Mensch' if D else 'person'), (19.5, .05, 3.2, BRAUN, 'Stamm' if D else 'trunk')]
        for x, w, z, c, t in Z:
            if t in ('Stamm', 'trunk'): ax.add_patch(Rectangle((x - .1, 0), .2, 3.0, fc=c)); ax.add_patch(Ellipse((x, 3.3), 2.6, 1.3, fc='#8CC28A', alpha=.8))
            elif z < 1: ax.add_patch(Ellipse((x, z / 2), 2 * w + .2, z, fc=c))
            else: ax.add_patch(Rectangle((x - w, 0), 2 * w, 1.4, fc=c)); ax.add_patch(Circle((x, 1.58), .18, fc=c))
            ax.text(x + .45, 2.0 if z > 1 else .55, t, fontsize=12.5, color=c, weight='bold')
        W = [0] if k == 0 else np.arange(-15, 15.1, 2)
        for w in W:
            tt = np.tan(np.radians(w)); r = 20 if tt >= 0 else min(20, h / -tt); tr = None
            for x, bw, z, c, t in Z:
                yy = h + x * tt; bb = .1 if t in ('Stamm', 'trunk') else bw
                if x - bb < r and 0 < h + (x - bb) * tt < (3.0 if t in ('Stamm', 'trunk') else z): r = x - bb; tr = 1; break
            if h + r * tt > 4.0: r = (4.0 - h) / tt
            ax.plot([.1, r], [h + .1 * tt, h + r * tt], color=RED, lw=1.5, alpha=.65)
            if tr: ax.plot(r, h + r * tt, 'o', color=RED, ms=7, zorder=7)
            elif tt < 0 and r < 20: ax.plot(r, 0, 'o', color=RED, ms=4, alpha=.7)
        ax.text(-1.4, 3.6, ('2D-LiDAR: eine Ebene' if D else '2D lidar: one layer') if k == 0 else ('3D-LiDAR: 16 Ebenen, je 2° Abstand' if D else '3D lidar: 16 layers, 2° apart'), ha='left', fontsize=15, weight='bold', bbox=dict(fc='white', ec='none', alpha=.85, pad=2))


@_show
def kamera(L='de', figsize=(11.5, 4.5)):
    """Eine Kamera misst Winkel, keine Entfernung: naher dünner und ferner dicker Stamm sehen gleich aus."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.0); y = 4.7
    _feld(ax, .3, .3, 15.0, 8.4); ax.text(7.8, 8.05, 'von oben' if D else 'from above', ha='center', va='center', fontsize=13, color='#666')
    ax.add_patch(Rectangle((.9, y - .45), 1.0, .9, fc=INK)); ax.add_patch(Polygon([(1.9, y - .25), (2.3, y - .45), (2.3, y + .45), (1.9, y + .25)], fc=INK))
    k = .115; ax.add_patch(Polygon([(1.9, y), (14.6, y + 12.7 * k), (14.6, y - 12.7 * k)], fc=TEAL, alpha=.13)); [ax.plot([1.9, 14.6], [y, y + s * 12.7 * k], color=TEAL, lw=2) for s in (-1, 1)]
    for x, t, c, d in ((5.7, '10 cm', '#C2640F', '4 m'), (13.3, '30 cm', BRAUN, '12 m')): ax.add_patch(Circle((x, y), (x - 1.9) * k * .985, fc=c, ec=INK, lw=1.5, zorder=4)); ax.text(x, y + (x - 1.9) * k + .75, ('Stamm ' if D else 'trunk ') + t, ha='center', va='center', fontsize=14, weight='bold', color=c); ax.annotate('', (x, 1.5 if x > 8 else 2.5), (1.9, 1.5 if x > 8 else 2.5), arrowprops=dict(arrowstyle='<|-|>', color='#666', lw=1.8)); ax.text((x + 1.9) / 2, (1.5 if x > 8 else 2.5) - .45, d, ha='center', va='center', fontsize=13.5)
    ax.text(19.3, 8.05, 'im Bild' if D else 'in the image', ha='center', va='center', fontsize=13, color='#666')
    for i, c in enumerate(('#C2640F', BRAUN)):
        x = 15.9 + 3.55 * i; ax.add_patch(Rectangle((x, 2.5), 3.2, 4.8, fc='#CFE5F5', ec=INK, lw=2)); ax.add_patch(Rectangle((x, 2.5), 3.2, 1.7, fc='#8CC28A')); ax.add_patch(Rectangle((x + 1.25, 2.9), .7, 4.38, fc=c))
    ax.text(19.25, 1.45, 'gleich breit!' if D else 'same width!', ha='center', va='center', fontsize=17, weight='bold', color=RED)


@_show
def weitere(L='de', figsize=(11.5, 4.5)):
    """Ultraschall, Radar, Wärmebild: was sie zusätzlich können."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.0)
    N = _de(L, [('Ultraschall', 'billig, aber breite Keule:\nWo genau, bleibt offen', ORANGE), ('Radar', 'durch Staub hindurch,\nmisst auch das Tempo', GREEN), ('Wärmebild', 'findet Warmes im Gras,\nam besten vor kühlem Boden', RED)], [('Ultrasound', 'cheap, but a wide beam:\nexact place unknown', ORANGE), ('Radar', 'sees through dust,\nalso measures speed', GREEN), ('Thermal camera', 'finds warm things in grass,\nbest against cool ground', RED)])
    for i, (t, u, c) in enumerate(N):
        X = .3 + 7.6 * i; m = X + 3.6; _feld(ax, X, .2, 7.2, 8.6); ax.text(m, 8.05, t, ha='center', va='center', fontsize=17, weight='bold', color=c); ax.text(m, 1.2, u, ha='center', va='center', fontsize=14, linespacing=1.15); y = 4.9
        if i == 0:
            ax.add_patch(Rectangle((X + .5, y - .4), .45, .8, fc=INK)); ax.add_patch(Wedge((X + .95, y), 4.7, -27, 27, fc=c, alpha=.25)); ax.add_patch(Wedge((X + .95, y), 4.72, -27, 27, width=.12, fc=c))
            for a, da in ((19, 1), (0, 0), (-19, 0)): q = np.radians(a); ax.add_patch(Circle((X + .95 + 4.95 * np.cos(q), y + 4.95 * np.sin(q)), .3, fc=BRAUN if da else 'none', ec=BRAUN, lw=2, ls='-' if da else ':')); 
            ax.text(X + 3.3, y - .05, '3 m', fontsize=15, weight='bold', ha='center', va='center')
        if i == 1:
            rng = np.random.default_rng(2); ax.add_patch(Rectangle((X + .5, y - .4), .45, .8, fc=INK)); [ax.add_patch(Wedge((X + .95, y), .9 + .95 * j, -20, 20, width=.09, fc=c)) for j in range(5)]
            ax.scatter(X + 2.2 + 2.3 * rng.random(170), y - 1.9 + 3.8 * rng.random(170), s=rng.integers(8, 90, 170), color='#C9AE84', alpha=.55, lw=0); ax.add_patch(Rectangle((X + 5.55, y - 1.1), .55, 1.75, fc=PURPLE)); ax.add_patch(Circle((X + 5.83, y + .95), .28, fc=PURPLE)); pfeil(ax, (X + 5.4, y + 1.75), (X + 4.0, y + 1.75), PURPLE, 3); ax.text(X + 4.75, y + 2.2, '1,2 m/s' if D else '1.2 m/s', fontsize=13.5, color=PURPLE, ha='center', va='center', weight='bold')
        if i == 2:
            H = np.zeros((90, 130)); Y, Q = np.mgrid[0:90, 0:130]; rng = np.random.default_rng(4); H += .22 + .10 * np.kron(rng.random((18, 26)), np.ones((5, 5))); H += .75 * np.exp(-(((Q - 80) / 15.) ** 2 + ((Y - 52) / 8.) ** 2) ** 1.6) + .7 * np.exp(-(((Q - 98) / 6.) ** 2 + ((Y - 42) / 5.) ** 2) ** 1.6)
            ax.imshow(np.clip(H, 0, 1), cmap='inferno', extent=(X + .7, X + 6.5, 2.7, 7.0), aspect='auto', vmin=0, vmax=1, interpolation='bilinear', zorder=3)
    ax.set(xlim=(0, 23), ylim=(0, 9.0)); ax.set_aspect('equal')


@_show
def spektrum(L='de', figsize=(11.5, 4.15)):
    """Reflexion von Blatt, gestresstem Blatt und Boden (vereinfacht, simuliert)."""
    D = L == 'de'; l = np.linspace(400, 950, 500); sg = lambda x: 1 / (1 + np.exp(-x)); fig = plt.figure(figsize=figsize); a = fig.add_axes([.075, .15, .60, .80])
    R = lambda v: .04 + .08 * (1 - v) + (.07 + .02 * (1 - v)) * np.exp(-((l - 550) / 38) ** 2) + .09 * (1 - v) * sg((l - 590) / 15) * (1 - sg((l - 690) / 12)) + (.20 + .30 * v) * sg((l - 718) / 11)
    B = .07 + .22 * (l - 400) / 550
    for x0, x1, c in ((430, 490, '#3f6fd8'), (520, 580, '#3fa34d'), (630, 690, '#D62728'), (780, 940, '#8c7aa9')): a.axvspan(x0, x1, color=c, alpha=.16)
    for x, t, c in ((460, 'Blau' if D else 'blue', '#2b55b5'), (550, 'Grün' if D else 'green', '#2c7a38'), (660, 'Rot' if D else 'red', '#B71C1C'), (860, 'nahes Infrarot (NIR)' if D else 'near infrared (NIR)', '#5d4a80')): a.text(x, 64, t, ha='center', fontsize=13.5, weight='bold', color=c)
    a.plot(l, 100 * R(.95), color=GREEN, lw=4.5); a.plot(l, 100 * R(.15), color='#C9A400', lw=4.5); a.plot(l, 100 * B, color=BRAUN, lw=3.5, ls='--'); a.set(xlim=(400, 950), ylim=(0, 69)); a.set_yticks(range(0, 61, 20)); a.set_xlabel('Wellenlänge (nm)' if D else 'wavelength (nm)', fontsize=14); a.set_ylabel('Reflexion (%)' if D else 'reflectance (%)', fontsize=14); a.tick_params(labelsize=12)
    for y, c, t, u in ((.82, GREEN, 'vitales Blatt' if D else 'healthy leaf', 'schluckt Rot, spiegelt NIR' if D else 'absorbs red, reflects NIR'), (.56, '#9a7d00', 'gestresstes Blatt' if D else 'stressed leaf', 'mehr Rot, weniger NIR' if D else 'more red, less NIR'), (.30, BRAUN, 'nackter Boden' if D else 'bare soil', 'steigt gleichmäßig an' if D else 'rises steadily')): fig.text(.71, y, t, fontsize=16, weight='bold', color=c); fig.text(.71, y - .075, u, fontsize=14, color='#333')


@_show
def grashoehe(L='de', figsize=(11.5, 4.5)):
    """Grashöhe aus zwei Abständen: Ultraschall trifft die Spitzen, LiDAR auch den Boden."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.0); rng = np.random.default_rng(7); y0 = 1.1
    for i in (0, 1):
        X = .3 + 11.4 * i; c = ORANGE if i == 0 else TEAL; _feld(ax, X, .2, 11.0, 8.6); ax.add_patch(Rectangle((X + .2, y0 - .4), 10.6, .4, fc='#B79A78')); m = X + 3.6; ys = 7.0
        for x in np.arange(X + .4, X + 7.0, .13): h = 2.35 * (.72 + .33 * rng.random()); ax.plot([x, x + rng.normal(0, .12)], [y0, y0 + h], color='#4E9A4B', lw=2, alpha=.85)
        ax.add_patch(Rectangle((m - .6, ys), 1.2, .5, fc=INK)); ax.text(X + 5.5, 8.2, ('Ultraschall: ein Wert, die Spitzen' if D else 'Ultrasound: one value, the tips') if i == 0 else ('LiDAR: viele Werte, auch der Boden' if D else 'Lidar: many values, also the ground'), ha='center', va='center', fontsize=15, weight='bold', color='#B35C0C' if i == 0 else TEAL)
        if i == 0: ax.add_patch(Polygon([(m, ys), (m - 1.3, y0 + 2.35), (m + 1.3, y0 + 2.35)], fc=c, alpha=.28, zorder=4))
        else:
            for a in np.linspace(-1.9, 1.9, 13): e = y0 + 2.35 * rng.choice([0, .45, .8, .9, .97], p=[.25, .15, .2, .2, .2]); f = (ys - e) / (ys - y0); ax.plot([m, m + a * f], [ys, e], color=c, lw=1.3, alpha=.8, zorder=4); ax.plot(m + a * f, e, 'o', color=RED, ms=7, zorder=6)
        q = X + 7.5; ax.annotate('', (q, y0), (q, ys), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.8)); ax.text(q + .2, 2.6, 'Einbauhöhe' if D else 'mounting height', fontsize=13, va='center'); ax.text(q + .2, 2.05, '80 cm', fontsize=14, weight='bold', va='center')
        ax.annotate('', (X + .75, y0 + 2.35), (X + .75, ys), arrowprops=dict(arrowstyle='<|-|>', color=c, lw=2.2)); ax.text(X + .95, 5.6, 'gemessen' if D else 'measured', fontsize=13, va='center'); ax.text(X + .95, 5.05, '48 cm', fontsize=14, weight='bold', va='center', color='#B35C0C' if i == 0 else TEAL)
        ax.text(q + .2, 4.95, 'Grashöhe' if D else 'grass height', fontsize=13, va='center'); ax.text(q + .2, 4.35, '80 − 48 = 32 cm', fontsize=14, weight='bold', va='center', color='#2d6b2b')


@_show
def prozess(L='de', figsize=(11.5, 4.6)):
    """Jede Arbeit hat ihre eigenen Messgrößen."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2)
    for x, t in ((.5, 'Arbeit' if D else 'Work'), (5.0, 'Während der Arbeit messen' if D else 'Measure during work'), (14.2, 'Danach prüfen' if D else 'Check afterwards')): ax.text(x, 8.7, t, fontsize=14.5, weight='bold', color='#59636d', va='center')
    Z = _de(L, [('Mulchen', 'Motorstrom, Drehzahl', 'Schnitthöhe, stehen gebliebenes Gras'), ('Spritzen', 'Druck, Durchfluss', 'Belag auf dem Blatt'), ('Säen', 'Körner zählen mit Lichtschranke', 'Abstand und Zahl der Pflanzen'), ('Hacken', 'Zugkraft, Arbeitstiefe', 'restliches Unkraut, verschüttete Kultur'), ('Ernten', 'Durchsatz, Gewicht, Feuchte', 'Verluste, beschädigte Früchte')],
            [('Mulching', 'motor current, blade speed', 'cutting height, grass left standing'), ('Spraying', 'pressure, flow rate', 'deposit on the leaf'), ('Sowing', 'counting seeds with a light barrier', 'spacing and number of plants'), ('Hoeing', 'draught force, working depth', 'remaining weeds, buried crop'), ('Harvesting', 'throughput, weight, moisture', 'losses, damaged fruit')])
    for i, (a, b, c) in enumerate(Z):
        y = 7.35 - 1.6 * i; an = i == 0; _feld(ax, .2, y - .68, 22.6, 1.36, '#FDF3EA' if an else ('#F5F7F9' if i % 2 == 0 else 'white'), '#C2640F' if an else '#dfe5ea', 2.4 if an else 1.2)
        ax.text(.6, y, a, fontsize=15.5, weight='bold', va='center', color='#C2640F' if an else INK); ax.text(5.0, y, b, fontsize=14.5, va='center'); ax.text(14.2, y, c, fontsize=14.5, va='center')


@_show
def plausibel(L='de', figsize=(11.5, 4.5)):
    """Zwei Tempomessungen im Vergleich verraten Schlupf und GNSS-Ausfall (simuliert)."""
    D = L == 'de'; rng = np.random.default_rng(9); t = np.arange(0, 60, .2); v = np.full(len(t), 1.1); glatt = lambda s, n: np.convolve(rng.normal(0, s, len(t) + n - 1), np.ones(n) / n, 'valid')
    rad = v + glatt(.03, 5); sat = v + glatt(.05, 5); s = (t > 17) & (t < 25); sat[s] -= .62 * np.sin(np.pi * (t[s] - 17) / 8) ** .5; rad[s] += .1 * np.sin(np.pi * (t[s] - 17) / 8); j = (t > 40) & (t < 50); sat[j] = 1.1 + glatt(1.5, 7)[j]
    fig, a = plt.subplots(figsize=figsize); fig.subplots_adjust(left=.075, right=.985, top=.97, bottom=.15); a.axvspan(17, 25, color=ORANGE, alpha=.16); a.axvspan(40, 50, color=RED, alpha=.12)
    a.plot(t, rad, color=GOLD, lw=3.4, label='Tempo laut Rädern' if D else 'speed from the wheels'); a.plot(t, sat, color=BLUE, lw=2.8, label='Tempo laut GNSS' if D else 'speed from GNSS'); a.set(xlim=(0, 60), ylim=(0, 3.0)); a.set_yticks([0, 1, 2, 3]); a.set_xlabel('Zeit (s)' if D else 'time (s)', fontsize=14); a.set_ylabel('Tempo (m/s)' if D else 'speed (m/s)', fontsize=14); a.tick_params(labelsize=12); a.legend(frameon=False, fontsize=14, loc='upper left')
    a.text(21, 2.05, 'Räder rutschen:' if D else 'Wheels slip:', ha='center', fontsize=14, weight='bold', color='#B35C0C'); a.text(21, 1.78, 'GNSS glauben' if D else 'trust GNSS', ha='center', fontsize=14); a.text(45, 2.72, 'GNSS springt:' if D else 'GNSS jumps:', ha='center', fontsize=14, weight='bold', color=RED); a.text(45, 2.46, 'Rädern glauben' if D else 'trust the wheels', ha='center', fontsize=14)


@_show
def fahrt(L='de', figsize=(11.5, 4.6)):
    """Eine Arbeitsfahrt in fünf Abschnitten: Wer hilft wann bei der Ortung? (eigene Einschätzung)"""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2); X = [7.4 + 3.3 * i for i in range(5)]; G, O, R_ = GREEN, '#6DB894', '#D9DEE3'
    K = _de(L, ['Hof', 'Feldweg', 'Gasse unter\nKronen', 'Vorgewende', 'Nachtfahrt\nin der Gasse'], ['farmyard', 'farm track', 'row under\ncanopy', 'headland', 'night, in\nthe row'])
    Z = _de(L, [('Drehgeber', 'ooo.o'), ('IMU', 'ooooo'), ('RTK-GNSS', '.+.o.'), ('LiDAR', '+.+o+'), ('Frontkamera', 'oooo.')], [('Encoders', 'ooo.o'), ('IMU', 'ooooo'), ('RTK GNSS', '.+.o.'), ('Lidar', '+.+o+'), ('Front camera', 'oooo.')])
    for x, t in zip(X, K): ax.text(x, 8.35, t, ha='center', va='center', fontsize=13.8, weight='bold', linespacing=1.05)
    for i, (n, w) in enumerate(Z):
        y = 6.75 - 1.27 * i; ax.text(.4, y, n, fontsize=15, va='center', weight='bold')
        for x, z in zip(X, w): _feld(ax, x - 1.55, y - .5, 3.1, 1.0, {'+': G, 'o': O, '.': R_}[z], 'none', r=.15); ax.text(x, y - .02, _de(L, {'+': 'führt', 'o': 'hilft', '.': 'unsicher'}, {'+': 'leads', 'o': 'helps', '.': 'unreliable'})[z], ha='center', va='center', fontsize=13.5, color='#59636d' if z == '.' else 'white', weight='bold')
    ax.text(11.5, .55, 'Im Vorgewende führt keiner allein: Dort braucht es alle zusammen.' if D else 'On the headland no sensor leads alone: there it takes all of them together.', ha='center', va='center', fontsize=14, color='#333')


# ---------------------------------------------------------------- Herleitung der Odometrie
def _wagen(ax, x, y, w, b, s=1., blass=False):
    """Differentialantrieb von oben, w = Blickrichtung in Radiant (0 = nach rechts), b = Spurbreite."""
    from matplotlib.transforms import Affine2D
    T = Affine2D().rotate(w).translate(x, y) + ax.transData; c, k = ('#C9D8F2', '#b9c2ca') if blass else (BLUE, '#222'); z = 3 if blass else 6
    ax.add_patch(FancyBboxPatch((-.62 * s, -b * .32), 1.24 * s, b * .64, boxstyle='round,pad=0,rounding_size=.14', fc=c, ec='none', transform=T, zorder=z))
    for q in (-b / 2, b / 2): ax.add_patch(Rectangle((-.42 * s, q - .15 * s), .84 * s, .3 * s, fc=k, transform=T, zorder=z + 1))
    ax.add_patch(Polygon([(.12 * s, -.22 * s), (.12 * s, .22 * s), (.5 * s, 0)], fc='white', transform=T, zorder=z + 1))


def _schritt(ax, y, h, nr, titel, c, zeilen, x=11.7, w=11.1, fs=18):
    _feld(ax, x, y, w, h, 'white', c, 2.4); ax.add_patch(Circle((x + .75, y + h - .62), .42, fc=c)); ax.text(x + .75, y + h - .64, str(nr), ha='center', va='center', fontsize=14, weight='bold', color='white')
    ax.text(x + 1.4, y + h - .62, titel, va='center', fontsize=14.5, weight='bold', color=c)
    for dx, dy, t in zeilen: ax.text(x + dx, y + dy, t, va='center', fontsize=fs)


@_show
def herleitung(L='de', figsize=(11.5, 4.6)):
    """Strecke und Drehung aus zwei Bögen um den Momentanpol."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2); px, py, R, b, a = 1.0, 1.75, 6.1, 2.8, np.radians(47); t = np.linspace(0, a, 60)
    ax.add_patch(Wedge((px, py), 1.9, 0, 47, fc=PURPLE, alpha=.16)); ax.text(px + 2.35 * np.cos(a / 2), py + 2.35 * np.sin(a / 2), r'$\Delta\theta$', fontsize=20, color=PURPLE, ha='center', va='center')
    for w in (0, a): ax.plot([px, px + (R + b / 2) * np.cos(w)], [py, py + (R + b / 2) * np.sin(w)], color='#9aa5ae', lw=1.6, ls='--', zorder=1)
    _wagen(ax, px + R, py, np.pi / 2, b, 1., True); _wagen(ax, px + R * np.cos(a), py + R * np.sin(a), np.pi / 2 + a, b)
    for r, c, lw, n in ((R - b / 2, ORANGE, 4, '$s_l$'), (R, INK, 2.4, '$d$'), (R + b / 2, GREEN, 4, '$s_r$')):
        ax.plot(px + r * np.cos(t), py + r * np.sin(t), color=c, lw=lw, ls='-' if r != R else (0, (5, 3)), zorder=8); m = a * .5; ax.text(px + (r + .05) * np.cos(m), py + (r + .05) * np.sin(m), n, fontsize=21, color={ORANGE: '#B35C0C', GREEN: '#12734c'}.get(c, c), ha='center', va='center', zorder=9, bbox=dict(fc='white', ec='none', pad=1.5))
    ax.add_patch(Circle((px, py), .2, fc=RED, zorder=9)); ax.text(px - .7, py + 5.6, 'Momentanpol:\num ihn dreht sich\ndie Maschine' if D else 'Centre of rotation:\nthe machine turns\naround it', fontsize=13, color=RED, va='center', linespacing=1.15); ax.plot([px, px], [py + .3, py + 4.7], color=RED, lw=1, ls=':')
    ax.annotate('', (px, .75), (px + R, .75), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.8)); ax.text(px + R / 2, .32, '$R$', fontsize=18, ha='center', va='center')
    ax.annotate('', (px + R - b / 2, .75), (px + R + b / 2, .75), arrowprops=dict(arrowstyle='-', color='none')); ax.annotate('', (px + R - b / 2, 8.75), (px + R - b / 2, 8.75), arrowprops=dict(arrowstyle='-', color='none'))
    ax.annotate('', (px + R - b / 2, .95), (px + R + b / 2, .95), arrowprops=dict(arrowstyle='<|-|>', color=BLUE, lw=1.8)); ax.text(px + R + .75, .42, '$b$', fontsize=18, ha='center', va='center', color=BLUE)
    _schritt(ax, 6.3, 2.75, 1, 'Jedes Rad fährt einen Bogen: Winkel mal Radius' if D else 'Each wheel follows an arc: angle times radius', INK, [(.7, .8, r'$s_l = \Delta\theta\,(R - \frac{b}{2})$'), (6.0, .8, r'$s_r = \Delta\theta\,(R + \frac{b}{2})$')])
    _schritt(ax, 3.25, 2.75, 2, 'Abziehen: R fällt weg' if D else 'Subtract: R drops out', PURPLE, [(.7, .85, r'$s_r - s_l = \Delta\theta \cdot b$'), (6.0, 1.0, r'$\Rightarrow\ \ \Delta\theta = \dfrac{s_r - s_l}{b}$')], fs=19)
    _schritt(ax, .2, 2.75, 3, 'Addieren: b fällt weg' if D else 'Add: b drops out', GOLD, [(.7, .85, r'$s_r + s_l = 2\,\Delta\theta\,R = 2\,d$'), (6.0, 1.0, r'$\Rightarrow\ \ d = \dfrac{s_l + s_r}{2}$')], fs=19)


@_show
def ortneu(L='de', figsize=(11.5, 4.5)):
    """Eine Strecke in Blickrichtung zerlegen: Kosinus für x, Sinus für y."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.0); K = lambda t: t if D else t.replace('{,}', '.'); x, y, d, a = 2.6, 2.4, 7.2, np.radians(30); X, Y = x + d * np.cos(a), y + d * np.sin(a)
    pfeil(ax, (.7, .7), (10.6, .7), '#777', 2.2); pfeil(ax, (.7, .7), (.7, 8.5), '#777', 2.2); ax.text(10.7, .35, 'x', fontsize=16, ha='center', va='center'); ax.text(.3, 8.5, 'y', fontsize=16, ha='center', va='center')
    _wagen(ax, x, y, a, 1.5, .95, True); _wagen(ax, X, Y, a, 1.5, .95)
    ax.plot([x, X], [y, y], color=RED, lw=4, zorder=8); ax.plot([X, X], [y, Y], color=BLUE, lw=4, zorder=8); ax.plot([x, X], [y, Y], color=GOLD, lw=4.5, zorder=9); ax.add_patch(Rectangle((X - .45, y), .45, .45, fc='none', ec='#777', lw=1.5))
    ax.add_patch(Wedge((x, y), 2.6, 0, 30, fc=PURPLE, alpha=.18, zorder=2)); ax.text(x + 3.05 * np.cos(a / 2), y + 3.05 * np.sin(a / 2), r'$\theta$', fontsize=20, color=PURPLE, ha='center', va='center')
    ax.text((x + X) / 2 - .35, (y + Y) / 2 + .65, '$d$', fontsize=22, color='#8a6400', ha='center', va='center', zorder=10); ax.text((x + X) / 2 + .6, y - .6, r'$\Delta x$', fontsize=20, color=RED, ha='center', va='center'); ax.text(X + .75, (y + Y) / 2 - .35, r'$\Delta y$', fontsize=20, color=BLUE, ha='center', va='center')
    ax.text(x - .1, y - 1.2, 'vorher' if D else 'before', fontsize=13, color='#59636d', ha='center', va='center'); ax.text(X - .2, Y + 1.25, 'nachher' if D else 'after', fontsize=13, weight='bold', ha='center', va='center')
    _schritt(ax, 6.15, 2.65, 1, 'Wie weit nach rechts?' if D else 'How far to the right?', RED, [(.7, .8, r'$\Delta x = d \cdot \cos\theta$'), (5.6, .8, K(r'$2\,\mathrm{m} \cdot \cos 30^\circ = 1{,}73\,\mathrm{m}$'))], x=12.1, w=10.7, fs=17)
    _schritt(ax, 3.2, 2.65, 2, 'Wie weit nach oben?' if D else 'How far up?', BLUE, [(.7, .8, r'$\Delta y = d \cdot \sin\theta$'), (5.6, .8, K(r'$2\,\mathrm{m} \cdot \sin 30^\circ = 1{,}00\,\mathrm{m}$'))], x=12.1, w=10.7, fs=17)
    _schritt(ax, .25, 2.65, 3, 'Auf den alten Ort addieren' if D else 'Add to the old place', GREEN, [(.7, .8, (r'$x_\mathrm{neu} = x + \Delta x$' if D else r'$x_\mathrm{new} = x + \Delta x$')), (5.6, .8, (r'$y_\mathrm{neu} = y + \Delta y$' if D else r'$y_\mathrm{new} = y + \Delta y$'))], x=12.1, w=10.7, fs=17)


@_show
def halberwinkel(L='de', figsize=(11.5, 4.5)):
    """In der Kurve: alte, neue oder mittlere Richtung? Zahlen für d = 1,2 m und 23 Grad (0,4 rad)."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.0); a = np.radians(62); x, y, d = 1.7, 1.6, 7.6; R = d / a; t = np.linspace(0, a, 80); E = (x + R * np.sin(a), y + R * (1 - np.cos(a)))
    ax.plot(x + R * np.sin(t), y + R * (1 - np.cos(t)), color=INK, lw=5, zorder=7, solid_capstyle='round')
    for w, c, n in ((0, RED, r'$\theta$'), (a, ORANGE, r'$\theta + \Delta\theta$'), (a / 2, GREEN, r'$\theta + \frac{\Delta\theta}{2}$')):
        q = (x + d * np.cos(w), y + d * np.sin(w)); ax.plot([x, q[0]], [y, q[1]], color=c, lw=3.4, ls='-' if w == a / 2 else (0, (5, 3)), zorder=6); ax.plot(*q, 'o', color=c, ms=13, zorder=8)
        if w == a / 2: ax.text(q[0] + .45, q[1] + .55, n, fontsize=18, color='#12734c', ha='left', va='center')
        else: ax.text(q[0] + (.3 if w == 0 else .35), q[1] + (.75 if w == 0 else .35), n, fontsize=18, color='#B35C0C' if c == ORANGE else c, ha='center' if w == 0 else 'left', va='center')
    _wagen(ax, x, y, 0, 1.5, .95, True); _wagen(ax, *E, a, 1.5, .95); ax.text(4.9, 1.0, 'alte Richtung' if D else 'old direction', fontsize=13, color=RED, ha='center', va='center'); ax.text(2.0, 6.0, 'neue\nRichtung' if D else 'new\ndirection', fontsize=13, color='#B35C0C', ha='center', va='center', linespacing=1.1); ax.text(7.7, 3.0, 'wirklicher\nBogen' if D else 'real arc', fontsize=13, weight='bold', ha='center', va='center', linespacing=1.1)
    ax.text(17.4, 8.55, 'Fehler nach einem Schritt mit 1,2 m und 23°' if D else 'Error after one step of 1.2 m and 23°', ha='center', va='center', fontsize=13.5, color='#59636d')
    for i, (c, n, u, f) in enumerate(((RED, 'alte Richtung' if D else 'old direction', 'als gäbe es keine Kurve' if D else 'as if there were no bend', '24 cm'), (ORANGE, 'neue Richtung' if D else 'new direction', 'als wäre er sofort gedreht' if D else 'as if it had turned at once', '24 cm'), (GREEN, 'mittlere Richtung' if D else 'middle direction', 'genau dazwischen' if D else 'exactly in between', '< 1 cm'))):
        yy = 5.75 - 2.72 * i; _feld(ax, 12.1, yy, 10.7, 2.35, '#EEF7F1' if i == 2 else 'white', c, 3 if i == 2 else 2.2); ax.text(12.7, yy + 1.55, n, fontsize=16, weight='bold', color='#B35C0C' if c == ORANGE else c, va='center'); ax.text(12.7, yy + .75, u, fontsize=13.5, color='#444', va='center'); ax.text(22.2, yy + 1.18, f, fontsize=22, weight='bold', color='#B35C0C' if c == ORANGE else c, ha='right', va='center')
