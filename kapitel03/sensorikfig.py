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
