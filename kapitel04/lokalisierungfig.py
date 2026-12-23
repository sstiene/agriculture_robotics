# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 4. Grundlage: agrarfig.py. Alle Punktwolken sind simuliert. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer

STAMM = [PURPLE, ORANGE, BLUE, RED, '#0090C8', '#B8860B', '#12734c', '#C2185B']


def _wolke(seed=3):
    """Baumreihen links und rechts der Fahrgasse: Punkte (x, y, z) und Nummer des Stamms (-1 = Boden, -2 = Gras)."""
    r = np.random.default_rng(seed); P, N = [], []
    g = np.c_[r.uniform(0, 16, 1500), r.uniform(-3.2, 3.2, 1500), np.abs(r.normal(0, .05, 1500))]; P.append(g); N += [-1] * 1500
    h = np.c_[r.uniform(0, 16, 420), r.choice([-1, 1], 420) * r.normal(2, .45, 420), r.uniform(.06, .38, 420)]; P.append(h); N += [-2] * 420
    k = 0
    for x in (2.2, 6.1, 9.9, 13.8):
        for s in (-1, 1):
            cx, cy = x + r.normal(0, .12), s * 2 + r.normal(0, .08); w = r.uniform(0, 2 * np.pi, 130); P.append(np.c_[cx + .11 * np.cos(w), cy + .11 * np.sin(w), r.uniform(.1, 2.1, 130)]); N += [k] * 130; k += 1
    return np.vstack(P), np.array(N)


@_show
def punktwolke(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; P, N = _wolke(); fig = plt.figure(figsize=figsize)
    T = [('1. Rohdaten' if D else '1. Raw data', 'nur Punkte, keine Bedeutung' if D else 'just points, no meaning'), ('2. Boden entfernt' if D else '2. Ground removed', 'alles unter 40 cm ist weg' if D else 'everything below 40 cm gone'), ('3. Zu Objekten gruppiert' if D else '3. Grouped into objects', 'acht Stämme mit Position' if D else 'eight trunks with positions')]
    for i, (t, u) in enumerate(T):
        a = fig.add_axes([.012 + .333 * i, .13, .31, .74]); m = np.ones(len(P), bool) if i == 0 else P[:, 2] > .4
        x, y, z = P[m].T; o = np.argsort(-y); c = np.array(['#4a5560'] * len(x)) if i < 2 else np.array([STAMM[n % 8] for n in N[m]])
        a.add_patch(Polygon([(-1.3, -.9), (14.7, -.9), (17.3, .9), (1.3, .9)], fc='#F4F2ED', ec='#ddd6c9', lw=1))          # Schrägbild: x + 0,4 y nach rechts, z + 0,28 y nach oben
        a.scatter((x + .4 * y)[o], (z * 1.15 + .28 * y)[o], s=5 if i == 0 else 10, c=c[o], alpha=.6 if i == 0 else .9, linewidths=0); a.set(xlim=(-1.6, 17.6), ylim=(-1.2, 3.6)); a.axis('off')
        fig.text(.168 + .333 * i, .94, t, ha='center', va='center', fontsize=16.5, weight='bold'); fig.text(.168 + .333 * i, .06, u, ha='center', va='center', fontsize=13.5, color='#555')


@_show
def karten(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; r = np.random.default_rng(6); fig, (a, b) = plt.subplots(1, 2, figsize=figsize); fig.subplots_adjust(left=.02, right=.98, top=.86, bottom=.15, wspace=.06)
    B = [(x + r.normal(0, .1), y + r.normal(0, .06)) for y in (2, 5, 8) for x in np.arange(1.5, 20, 2.4)]; H, W = 50, 105; G = np.full((H, W), .5)
    Y, X = np.mgrid[0:H, 0:W] * .2
    for y in (3.5, 6.5): G[np.abs(Y - y) < 1.35] = 0
    G[(Y < 2.4) & (Y > 1.) | (Y > 7.6) & (Y < 9)] = 0
    for x, y in B: G[np.hypot(X - x, Y - y) < .3] = 1
    G[(np.abs(X - 12) < .35) & (np.abs(Y - 3.5) < .35)] = 1
    a.imshow(G, cmap='Greys', vmin=0, vmax=1.15, origin='lower', extent=(0, 21, 0, 10), interpolation='nearest'); a.set_xticks(np.arange(0, 21.1, 1), []); a.set_yticks(np.arange(0, 10.1, 1), []); a.grid(color='#d7dde2', lw=.6); a.tick_params(length=0)
    for x, y in B: b.add_patch(Circle((x, y), .33, fc='#8A6A4A')); b.add_patch(Circle((x, y), .75, fc='none', ec='#8CC28A', lw=1.5))
    M = (9.5, 3.5); draufsicht(b, *M, 1.0)
    for x, y in B:
        if abs(x - M[0]) < 4.5 and abs(y - M[1]) < 2: b.plot([M[0], x], [M[1], y], color=BLUE, lw=1.8, ls='--')
    b.set(xlim=(0, 21), ylim=(0, 10)); b.set_aspect('equal'); b.set_xticks([]); b.set_yticks([]); [s.set_visible(True) for q in (a, b) for s in q.spines.values()]
    for q, t, u in ((a, 'Belegungsgitter' if D else 'Occupancy grid', 'schwarz: belegt, weiß: frei, grau: unbekannt' if D else 'black: occupied, white: free, grey: unknown'), (b, 'Landmarkenkarte' if D else 'Landmark map', 'nur Stämme; ihr Muster verrät die Position' if D else 'trunks only; their pattern reveals the position')):
        q.set_title(t, fontsize=17, weight='bold', pad=9); q.set_xlabel(u, fontsize=14, labelpad=8)


@_show
def hindernis(L='de', figsize=(11.5, 4.5)):
    """Drei Szenen: oben das Bild, unten was die Geometrie sieht."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9); r = np.random.default_rng(2)
    N = [('Hohes Gras' if D else 'Tall grass', 'überfahrbar' if D else 'can be driven over', GREEN), ('Stein im Gras' if D else 'Stone in the grass', 'anhalten' if D else 'stop', RED), ('Liegendes Kitz' if D else 'Fawn lying down', 'anhalten' if D else 'stop', RED)]
    for k, (t, u, c) in enumerate(N):
        x = .3 + 7.65 * k; ax.text(x + 3.5, 8.6, t, ha='center', va='center', fontsize=17, weight='bold')
        ax.add_patch(Rectangle((x, 4.85), 7, 3.25, fc='#E9F2FB')); ax.add_patch(Rectangle((x, 4.85), 7, .4, fc='#B79A78'))
        if k == 1: ax.add_patch(Polygon([(x + 2.3, 5.2), (x + 2.6, 6.2), (x + 3.5, 6.75), (x + 4.5, 6.35), (x + 4.8, 5.2)], fc='#8f979e', ec='#6c747b', lw=1.5))
        if k == 2: ax.add_patch(Ellipse((x + 3.5, 5.85), 2.7, 1.25, fc='#B5713A')); ax.add_patch(Ellipse((x + 4.8, 6.35), .85, .6, fc='#B5713A')); [ax.add_patch(Ellipse((x + 4.65 + d, 6.8), .2, .55, fc='#a0602d')) for d in (-.1, .22)]; [ax.add_patch(Circle((x + 2.7 + i * .33, 6.05 + .12 * (-1) ** i), .07, fc='white')) for i in range(5)]
        for g in np.arange(x + .1, x + 6.95, .11 if k == 0 else .16):
            h = (1.2 + .55 * r.random()) if 2 < g - x < 5 and k == 0 else .45 + .5 * r.random(); ax.plot([g, g + r.normal(0, .08)], [5.2, 5.2 + h], color='#4E9A4B', lw=2)
        n = 110; px = x + 2.2 + 2.7 * r.random(n); py = 1.55 + 1.55 * np.sqrt(np.clip(1 - ((px - x - 3.55) / 1.5) ** 2, 0, 1)) * r.random(n) ** .5; ax.add_patch(Rectangle((x, 1.2), 7, 3.2, fc='#F3F5F7'))
        ax.scatter(np.r_[x + 7 * r.random(90), px], np.r_[1.45 + .12 * r.random(90), py], s=9, color='#4a5560'); ax.text(x + .2, 4.05, 'LiDAR', fontsize=12.5, color='#666', va='center')
        ax.text(x + 3.5, .5, u, ha='center', va='center', fontsize=16.5, weight='bold', color=c)


@_show
def semantik(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8)
    F = {'baum': GREEN, 'mensch': RED, 'pfahl': '#8A6A4A', 'gras': '#8fbf3f'}
    for x0, sem in ((.3, False), (11.9, True)):
        ax.add_patch(Rectangle((x0, 1.2), 10.8, 6.2, fc='#E9F2FB')); ax.add_patch(Rectangle((x0, 1.2), 10.8, 1.5, fc='#DCE9D2'))
        for x, w, h, k in ((1.6, .5, 4.2, 'baum'), (4.2, .3, 2.6, 'pfahl'), (6.5, .9, 3.2, 'mensch'), (9.1, 1.8, 1.4, 'gras')):
            X = x0 + x; c = F[k] if sem else '#5b6874'; y = 2.
            if k == 'baum': ax.add_patch(Rectangle((X - .22, y), .44, 2.2, fc=c)); ax.add_patch(Circle((X, y + 3.2), 1.25, fc=c)); b = (X - 1.35, y - .1, 2.7, 4.7)
            if k == 'pfahl': ax.add_patch(Rectangle((X - .17, y), .34, 2.8, fc=c)); b = (X - .4, y - .1, .8, 3.1)
            if k == 'mensch': ax.add_patch(Circle((X, y + 2.75), .36, fc=c)); ax.add_patch(FancyBboxPatch((X - .4, y + 1.1), .8, 1.2, boxstyle='round,pad=0,rounding_size=.2', fc=c)); [ax.add_patch(Rectangle((X + d, y), .3, 1.15, fc=c)) for d in (-.36, .06)]; b = (X - .7, y - .1, 1.4, 3.4)
            if k == 'gras': [ax.plot([X + d, X + d * 1.35], [y, y + 1.5 - abs(d) * .5], color=c, lw=3.5) for d in np.linspace(-.8, .8, 11)]; b = (X - 1.3, y - .1, 2.6, 1.8)
            if not sem: ax.add_patch(Rectangle(b[:2], b[2], b[3], fc='none', ec=BLUE, lw=2.5, ls='--'))
            else:
                n = {'baum': 'Baum' if D else 'tree', 'pfahl': 'Pfahl' if D else 'post', 'mensch': 'Mensch' if D else 'person', 'gras': 'Gras' if D else 'grass'}[k]; ax.text(X, 1.62, n, ha='center', va='center', fontsize=15, weight='bold', color=c if k != 'gras' else '#5d8a1c')
        ax.text(x0 + 5.4, 8.15, ('Kapitel 7: Was ist es?' if D else 'Chapter 7: What is it?') if sem else ('Dieses Kapitel: Wo ist etwas?' if D else 'This chapter: Where is something?'), ha='center', va='center', fontsize=17, weight='bold', color=PURPLE if sem else BLUE)
        ax.text(x0 + 5.4, .55, ('entscheidet, ob gehalten, umfahren oder gearbeitet wird' if D else 'decides whether to stop, go round or work') if sem else ('Position und Größe, alle Kästen gleich' if D else 'position and size, all boxes alike'), ha='center', va='center', fontsize=13.5, color='#555')


def _g(x, m, s): return np.exp(-(x - m) ** 2 / 2 / s ** 2) / s / np.sqrt(2 * np.pi)


@_show
def bayes(L='de', figsize=(11.5, 2.75)):
    """Bayes-Filter auf einer Linie: gleichverteilt, Baum gesehen, 2 m gefahren, wieder Baum gesehen."""
    D = L == 'de'; x = np.linspace(0, 12, 1201); dx = x[1] - x[0]; B = [1, 4, 6, 10.5]
    p0 = np.ones_like(x) / 12; z = .12 + sum(np.exp(-(x - b) ** 2 / 2 / .28 ** 2) for b in B); n = lambda p: p / p.sum() / dx
    p1 = n(p0 * z); k = np.arange(-300, 301) * dx; ker = _g(k, 2, .3); p2 = np.convolve(p1, ker, 'same') * dx; p2 = n(p2); p3 = n(p2 * z)
    T = [('1  Keine Ahnung' if D else '1  No idea', 'überall gleich wahrscheinlich' if D else 'equally likely everywhere', p0, GREY), ('2  „Neben mir ist ein Baum“' if D else '2  “There is a tree beside me”', 'Korrektur: vier Berge' if D else 'correction: four peaks', p1, GREEN), ('3  2 m gefahren' if D else '3  Drove 2 m', 'Vorhersage: verschoben, flacher' if D else 'prediction: shifted, flatter', p2, RED), ('4  „Wieder ein Baum“' if D else '4  “A tree again”', 'Korrektur: ein Berg gewinnt' if D else 'correction: one peak wins', p3, GREEN)]
    fig, ax = plt.subplots(1, 4, figsize=figsize); fig.subplots_adjust(left=.01, right=.99, top=.86, bottom=.14, wspace=.05)
    for a, (t, u, p, c) in zip(ax, T):
        a.fill_between(x, p, color=c, alpha=.3); a.plot(x, p, color=c, lw=2.8); [a.add_patch(Ellipse((b, -.075), .75, .085, fc='#7DBB6A')) for b in B]; a.set(xlim=(0, 12), ylim=(-.13, .9), xticks=[], yticks=[]); a.axhline(0, color='#555', lw=1.2); a.spines[['left', 'bottom']].set_visible(False)
        a.set_title(t, fontsize=14, weight='bold', pad=5); a.set_xlabel(u, fontsize=13, labelpad=3, color=c if c != GREY else '#555')


@_show
def banane(L='de', figsize=(11.5, 3.9)):
    """10 m geradeaus mit unsicherer Richtung: echte Wolke und EKF-Ellipse (95 %)."""
    D = L == 'de'; r = np.random.default_rng(4); fig, ax = plt.subplots(1, 2, figsize=figsize); fig.subplots_adjust(left=.01, right=.99, top=.88, bottom=.02, wspace=.03)
    for a, g, t in zip(ax, (4, 20), ('Richtung auf ±4° bekannt: passt' if D else 'Heading known to ±4°: fits', 'Richtung auf ±20° bekannt: passt nicht' if D else 'Heading known to ±20°: does not fit')):
        w = np.radians(g) * r.normal(size=700); d = 10 + .3 * r.normal(size=700); a.scatter(d * np.cos(w), d * np.sin(w), s=9, color=RED, alpha=.4, lw=0)
        q = np.sqrt(5.99); a.add_patch(Ellipse((10, 0), 2 * q * .3, 2 * q * 10 * np.radians(g), fc='none', ec=BLUE, lw=3.5)); a.plot([1.2, 10], [0, 0], color='#777', lw=1.6, ls=':'); a.plot(10, 0, '+', color=BLUE, ms=16, mew=3.5); draufsicht(a, 0, 0, 1.8)
        a.set(xlim=(-3, 30), ylim=(-9.3, 9.3)); a.set_aspect('equal'); a.axis('off'); a.set_title(t, fontsize=16, weight='bold', pad=5)
        a.text(15.2, 3.4, 'mögliche Orte nach\n10 m Fahrt' if D else 'possible positions\nafter 10 m', color=RED, fontsize=14, va='center', weight='bold'); a.text(15.2, -3.4, 'was der EKF glaubt\n(95-%-Ellipse)' if D else 'what the EKF believes\n(95% ellipse)', color=BLUE, fontsize=14, va='center', weight='bold')


@_show
def verteilung(L='de', figsize=(11.5, 2.5)):
    """Dieselbe Verteilung als Kurve, als Gaußkurve und als Partikel."""
    D = L == 'de'; r = np.random.default_rng(2); x = np.linspace(0, 12, 600); G = [(2.4, .45, .3), (6.3, .8, .5), (10, .4, .2)]; p = sum(w * _g(x, m, s) for m, s, w in G); m0 = sum(w * m for m, s, w in G); s0 = np.sqrt(sum(w * (s * s + (m - m0) ** 2) for m, s, w in G))
    S = np.concatenate([r.normal(m, s, int(w * 90)) for m, s, w in G]); fig, ax = plt.subplots(1, 3, figsize=figsize); fig.subplots_adjust(left=.01, right=.99, top=.85, bottom=.04, wspace=.05)
    for i, (a, t) in enumerate(zip(ax, ('Was wir wissen' if D else 'What we know', 'Als Gaußkurve' if D else 'As a Gaussian', 'Als 90 Partikel' if D else 'As 90 particles'))):
        a.plot(x, p, color=INK if i == 0 else '#bbb', lw=2.8 if i == 0 else 1.8); a.axhline(0, color='#555', lw=1.2); a.set(xlim=(0, 12), ylim=(-.1, .36), xticks=[], yticks=[]); a.spines[['left', 'bottom']].set_visible(False); a.set_title(t, fontsize=16, weight='bold', pad=4)
    ax[0].fill_between(x, p, color='#999', alpha=.3); q = _g(x, m0, s0); ax[1].plot(x, q, color=BLUE, lw=3); ax[1].fill_between(x, q, color=BLUE, alpha=.2); ax[1].text(6, .31, 'drei Berge werden einer' if D else 'three peaks become one', ha='center', color=BLUE, fontsize=13.5)
    ax[2].vlines(S, -.07, 0, color=RED, lw=1.6, alpha=.7); h, e = np.histogram(S, np.arange(0, 12.1, .5), density=True); ax[2].bar(e[:-1], h, .5, align='edge', color=RED, alpha=.25); ax[2].text(6, .31, 'viele Striche = wahrscheinlich' if D else 'many ticks = likely', ha='center', color=RED, fontsize=13.5)
