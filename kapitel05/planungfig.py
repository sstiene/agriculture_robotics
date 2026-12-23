# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 5. Grundlage: agrarfig.py. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer


@_show
def vorgewende(L='de', figsize=(11.5, 4.4)):
    """Anteil des Vorgewendes (umlaufend, 12 m) an drei Feldgrößen, maßstäblich."""
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8); s = 5.6 / 200; x = .4
    for W, H in ((400, 200), (200, 100), (100, 50)):
        w, h = W * s, H * s; y = 1.9; v = 12; a = 1 - (W - 2 * v) * (H - 2 * v) / (W * H); ha = W * H / 1e4
        ax.add_patch(Rectangle((x, y), w, h, fc='#F6D3B3', ec=ORANGE, lw=1.5)); ax.add_patch(Rectangle((x + v * s, y + v * s), w - 2 * v * s, h - 2 * v * s, fc='#C6E0B4'))
        z = ('%g' % ha).replace('.', ',') if D else '%g' % ha
        ax.text(x + w / 2, y - .55, f'{z} ha', ha='center', va='center', fontsize=16); ax.text(x + w / 2, y - 1.25, f'{a * 100:.0f} %' if D else f'{a * 100:.0f}%', ha='center', va='center', fontsize=22, weight='bold', color='#B35C0C'); x += w + 1.0
    ax.add_patch(Rectangle((13.9, 7.35), .6, .45, fc='#F6D3B3', ec=ORANGE)); ax.text(14.8, 7.57, 'Vorgewende, 12 m breit' if D else 'headland, 12 m wide', va='center', fontsize=14.5); ax.add_patch(Rectangle((13.9, 6.45), .6, .45, fc='#C6E0B4')); ax.text(14.8, 6.67, 'Kernfläche mit geraden Bahnen' if D else 'core area with straight passes', va='center', fontsize=14.5)


@_show
def abweichung(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8)
    for y in (.9, 7.9): [(ax.add_patch(Circle((x, y), .75, fc='#8CC28A', ec='#6FAE6D')), ax.add_patch(Circle((x, y), .17, fc='#8A6A4A'))) for x in np.arange(1, 23, 2.4)]
    ax.plot([0, 23], [4.4, 4.4], color=GREEN, lw=3.5, ls=(0, (6, 3))); ax.text(20.3, 4.85, 'Sollbahn' if D else 'target path', color='#12734c', fontsize=16, weight='bold', ha='center')
    x, y, w = 8.2, 2.75, 17; draufsicht(ax, x, y, 1.75, w); c, s = np.cos(np.radians(w)), np.sin(np.radians(w))
    pfeil(ax, (x, y), (x, 4.4), RED, 3, '<|-|>'); ax.text(x - .45, 3.75, '$e$', fontsize=30, color=RED, ha='right', va='center')
    ax.plot([x, x + 7.2], [y, y], color='#777', lw=1.8, ls=':'); ax.plot([x, x + 7.2 * c], [y, y + 7.2 * s], color=BLUE, lw=2.5, zorder=3); ax.add_patch(Wedge((x, y), 5.2, 0, w, width=.12, fc=BLUE)); ax.text(x + 5.75, y + .78, r'$\psi$', fontsize=28, color=BLUE, ha='center', va='center')
    ax.text(4.6, 5.5, 'Querabweichung: Wie weit daneben?' if D else 'cross-track error: how far off?', fontsize=15.5, color=RED, weight='bold', ha='center', va='center', bbox=dict(fc='white', ec='none', alpha=.85)); ax.text(17.3, 2.45, 'Winkelfehler: Wie schief?' if D else 'heading error: how skewed?', fontsize=15.5, color=BLUE, weight='bold', ha='center', va='center', bbox=dict(fc='white', ec='none', alpha=.85))


@_show
def nav2(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8)
    kasten(ax, 11.5, 7.5, 9.5, 1.8, 'Behavior Tree', PURPLE, 17, voll=True, unter='Ablauf: planen, fahren, bei Problemen erholen' if D else 'procedure: plan, drive, recover from problems')
    for x, t, u, c in ((3.6, 'Planner', 'Welcher Weg führt\nzum Ziel?' if D else 'Which route leads\nto the goal?', BLUE), (11.5, 'Controller', 'Wie lenke ich\njetzt gerade?' if D else 'How do I steer\nright now?', GREEN), (19.4, 'Behaviors', 'Was tun, wenn ich\nfeststecke?' if D else 'What if I\nget stuck?', RED)):
        kasten(ax, x, 4.4, 6.2, 2.2, t, c, 17, unter=u); pfeil(ax, (11.5 + (x - 11.5) * .42, 6.55), (x, 5.6), '#777', 2.3, '<|-|>')
    for x, t, u in ((3.6, 'Globale Kostenkarte' if D else 'Global costmap', 'ganze Anlage' if D else 'whole orchard'), (11.5, 'Lokale Kostenkarte' if D else 'Local costmap', 'nähere Umgebung, aus Sensoren' if D else 'surroundings, from sensors')):
        kasten(ax, x, 1.2, 6.6, 1.6, t, '#5b6874', 15, unter=u); pfeil(ax, (x, 2.05), (x, 3.25))
    pfeil(ax, (6.8, 4.4), (8.3, 4.4), BLUE, 3); ax.text(7.55, 4.85, 'Weg' if D else 'path', ha='center', fontsize=13, color=BLUE); ax.text(19.4, 1.2, 'z. B. zurücksetzen,\nwarten, neu suchen' if D else 'e.g. back up, wait,\nsearch again', ha='center', va='center', fontsize=13.5, color='#555')


@_show
def mission(L='de', figsize=(11.5, 4.6)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2)
    F = [(6.0, 6.3, 4.6, 2.3, 'A'), (12.6, 6.7, 5.4, 1.9, 'B'), (18.0, 4.0, 4.6, 2.2, 'C')]
    ax.plot([2.4, 5.2, 11.4, 17.0, 20.3], [4.9, 5.2, 5.6, 5.3, 3.45], color='#c9c2b5', lw=13, solid_capstyle='round', zorder=1)
    for x, y, w, h, n in F: ax.add_patch(Rectangle((x, y), w, h, fc='#EAF4E4', ec='#6b8f55', lw=2)); ax.text(x + w - .3, y + h - .4, n, fontsize=18, weight='bold', ha='right', va='center', color='#4b6b38')
    ax.add_patch(Rectangle((.5, 4.0), 2.5, 1.5, fc='#D9A08B', ec='#8a4b38', lw=2)); ax.add_patch(Polygon([(.3, 5.5), (3.2, 5.5), (1.75, 6.5)], fc='#8a4b38')); ax.text(1.75, 4.75, 'Hof' if D else 'Farm', ha='center', va='center', fontsize=14.5, weight='bold'); kasten(ax, 1.75, 3.3, 2.7, .8, 'Laden' if D else 'Charging', PURPLE, 12.5, voll=True)
    R = [(3, 4.9), (5.2, 5.2), (7.2, 5.45), (7.2, 7.6), (9.4, 7.6), (9.4, 5.6), (13.4, 5.6), (13.4, 7.7), (16.8, 7.7), (16.8, 5.35)]; ax.plot(*zip(*R), color=BLUE, lw=3.2, zorder=4); draufsicht(ax, 15.2, 7.7, .75)
    ax.plot([16.8, 18.6, 18.6], [5.35, 4.6, 4.6], color=BLUE, lw=3.2, ls=':', zorder=4)
    S = [(1.0, 'P'), (.5, 'F'), (3.0, 'A'), (.4, 'F'), (2.4, 'B'), (.7, 'F'), (1.5, 'L'), (.8, 'F'), (2.7, 'C')]; c = {'P': '#5b6874', 'F': GREEN, 'L': PURPLE}; x = .5; k = 22 / sum(a for a, _ in S)
    for a, n in S:
        w = a * k; ax.add_patch(Rectangle((x, 1.15), w - .07, 1.15, fc=c.get(n, ORANGE)))
        t = {'P': 'Rüsten' if D else 'Set-up', 'L': 'Laden' if D else 'Charge', 'F': ''}.get(n, ('Feld ' if D else 'Field ') + n); ax.text(x + w / 2, 1.72, t, ha='center', va='center', color='white', fontsize=13.5, weight='bold'); x += w
    ax.text(.5, .55, 'Zeit' if D else 'time', fontsize=14, va='center'); pfeil(ax, (1.7, .55), (4.5, .55), INK, 1.8); [(ax.add_patch(Rectangle((x, .38), .45, .35, fc=f)), ax.text(x + .65, .55, t, va='center', fontsize=13.5)) for x, f, t in ((8, ORANGE, 'Arbeit' if D else 'work'), (12, GREEN, 'Fahrt' if D else 'travel'), (16, PURPLE, 'Laden' if D else 'charging'))]
