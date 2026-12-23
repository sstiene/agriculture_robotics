# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 8. Grundlage: agrarfig.py. Alle Daten sind simuliert. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer


@_show
def gut_schlecht(L='de', figsize=(11.5, 4.6)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9.2); r = np.random.default_rng(3)
    N = [('Mulchen' if D else 'Mulching', 'Schnitthöhe, Lücken' if D else 'cutting height, gaps', GREEN), ('Hacken' if D else 'Hoeing', 'Unkraut weg, Kultur heil' if D else 'weeds gone, crop intact', ORANGE), ('Säen' if D else 'Sowing', 'Tiefe, Abstand' if D else 'depth, spacing', BLUE), ('Spritzen' if D else 'Spraying', 'Bedeckung, Abdrift' if D else 'coverage, drift', PURPLE)]
    ax.text(.95, 5.95, 'gut' if D else 'good', rotation=90, ha='center', va='center', fontsize=17, weight='bold', color='#12734c'); ax.text(.95, 3.0, 'schlecht' if D else 'poor', rotation=90, ha='center', va='center', fontsize=17, weight='bold', color=RED)
    for i, (t, u, c) in enumerate(N):
        x = 1.7 + 5.35 * i; ax.text(x + 2.5, 8.6, t, ha='center', va='center', fontsize=18, weight='bold', color=c); ax.text(x + 2.5, .75, u, ha='center', va='center', fontsize=14.5, weight='bold')
        for j, y in enumerate((4.75, 1.8)):
            ax.add_patch(Rectangle((x, y), 5, 2.6, fc='#F4F8FB', ec=GREEN if j == 0 else RED, lw=2.5)); b = y + (.35 if i != 2 else 1.55); ax.add_patch(Rectangle((x + .04, y + .05), 4.92, b - y - .05, fc='#B79A78'))
            if i == 0: [ax.plot([g, g + r.normal(0, .03)], [b, b + (.55 + .06 * r.random() if j == 0 or not (1.6 < g - x < 3.1) else 1.5 + .3 * r.random())], color='#4E9A4B', lw=2) for g in np.arange(x + .1, x + 4.95, .1)]
            if i == 1:
                for k in range(4):
                    g = x + .7 + 1.2 * k; tot = j == 1 and k == 2
                    if not tot: [ax.add_patch(Ellipse((g + s * .28, b + .6), .62, .3, angle=s * 28, fc='#2e8b57')) for s in (-1, 1)]; ax.plot([g, g], [b, b + .6], color='#2e8b57', lw=3)
                    else: ax.add_patch(Ellipse((g, b + .1), .95, .25, fc='#a98f4a'))
                if j: [ax.plot([g, g + d], [b, b + .7], color='#B5482A', lw=3) for g in (x + 1.3, x + 3.75) for d in (-.25, 0, .25)]
            if i == 2: [ax.add_patch(Circle((x + (.6 + .95 * k if j == 0 else [.5, .9, 2.3, 3.4, 4.5][k]), b - (.6 if j == 0 else [.25, 1.1, .55, 1.2, .15][k])), .15, fc='#E8C34A', ec='#7a5f12')) for k in range(5)]; ax.plot([x + .05, x + 4.95], [b - .6] * 2, color=GREEN, lw=1.5, ls='--')
            if i == 3:
                for k in range(3): g = x + .9 + 1.6 * k; ax.add_patch(Rectangle((g - .14, y + 2.2), .28, .25, fc=INK)); q = 0 if j == 0 else 1.3; ax.add_patch(Polygon([(g, y + 2.2), (min(g - .85 + q, x + 4.95), b), (min(g + .85 + q, x + 4.95), b)], fc=CYAN, alpha=.35))
                if j: pfeil(ax, (x + .4, y + 1.35), (x + 1.5, y + 1.35), '#666', 2.5); ax.text(x + .35, y + 1.7, 'Wind', fontsize=12)


@_show
def zeitachse(L='de', figsize=(11.5, 4.3)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.6)
    ax.add_patch(Rectangle((.5, 3.75), 10.2, .9, fc=ORANGE)); ax.text(5.6, 4.2, 'während der Arbeit' if D else 'during work', ha='center', va='center', color='white', fontsize=16, weight='bold'); ax.add_patch(Rectangle((10.85, 3.75), 11.4, .9, fc=PURPLE)); ax.text(16.5, 4.2, 'danach' if D else 'afterwards', ha='center', va='center', color='white', fontsize=16, weight='bold'); pfeil(ax, (.5, 3.35), (22.5, 3.35), INK, 2)
    N = [(2.4, 6.6, 'Motorstrom' if D else 'Motor current', 'jede Zehntelsekunde' if D else 'every tenth of a second', ORANGE), (8.0, 6.6, 'Kamera hinten' if D else 'Rear camera', 'jede Sekunde' if D else 'every second', ORANGE), (14.0, 6.6, 'Drohne' if D else 'Drone', 'am selben Tag' if D else 'same day', PURPLE), (19.8, 6.6, 'Zollstock' if D else 'Folding rule', 'Stichprobe von Hand' if D else 'manual sample', PURPLE)]
    for x, y, t, u, c in N: kasten(ax, x, y, 4.7, 1.9, t, c, 16, unter=u); ax.plot([x, x], [4.65, 5.65], color=c, lw=2)
    ax.text(5.6, 2.2, 'schnell, aber ungenau' if D else 'fast but imprecise', ha='center', va='center', fontsize=17, weight='bold', color='#B35C0C'); ax.text(5.6, 1.25, 'gut zum Regeln' if D else 'good for control', ha='center', va='center', fontsize=15); ax.text(16.5, 2.2, 'genau, aber spät' if D else 'precise but late', ha='center', va='center', fontsize=17, weight='bold', color=PURPLE); ax.text(16.5, 1.25, 'gut zum Prüfen und Lernen' if D else 'good for checking and learning', ha='center', va='center', fontsize=15)


@_show
def regelkreisbild(L='de', figsize=(11.5, 4.3)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.6)
    ax.text(1.5, 6.15, 'Ziel' if D else 'Target', ha='center', fontsize=15.5, weight='bold'); ax.text(1.5, 4.45, '6 cm hoch' if D else '6 cm high', ha='center', va='center', fontsize=13.5, color='#444'); pfeil(ax, (.5, 5.4), (3.1, 5.4)); ax.add_patch(Circle((3.75, 5.4), .62, fc='white', ec=INK, lw=2.5)); ax.text(3.75, 5.4, '–', ha='center', va='center', fontsize=26, weight='bold')
    for x, w, t, u, c in ((7.6, 4.3, 'Regler' if D else 'Controller', 'Was ändere ich?' if D else 'What do I change?', PURPLE), (13.6, 4.6, 'Mulcher', 'Tempo, Drehzahl, Höhe' if D else 'speed, rotor, height', ORANGE), (19.6, 4.0, 'Ergebnis' if D else 'Result', 'Mulchbild' if D else 'mown strip', GREEN)): kasten(ax, x, 5.4, w, 2., t, c, 17, unter=u)
    for a, b in ((4.4, 5.4), (9.8, 11.25), (15.95, 17.55)): pfeil(ax, (a, 5.4), (b, 5.4))
    kasten(ax, 11.6, 1.5, 5.6, 1.6, 'Sensor' , BLUE, 17, unter='Kamera misst die Höhe' if D else 'camera measures height'); ax.plot([19.6, 19.6], [4.35, 1.5], color='#777', lw=2.5); pfeil(ax, (19.6, 1.5), (14.5, 1.5)); ax.plot([8.75, 3.75], [1.5, 1.5], color='#777', lw=2.5); pfeil(ax, (3.75, 1.5), (3.75, 4.75))
    ax.text(13.6, 8.1, 'Störungen: Bewuchs, Boden, Hang' if D else 'Disturbances: vegetation, soil, slope', ha='center', va='center', fontsize=15.5, color=RED, weight='bold'); pfeil(ax, (13.6, 7.7), (13.6, 6.5), RED, 3)


@_show
def grenzlast(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'; fig, a = plt.subplots(figsize=figsize); fig.subplots_adjust(left=.08, right=.97, top=.95, bottom=.16)
    x = np.linspace(5, 60, 200); y = .25 + .1 * np.exp((x - 22) / 9.5); g = 22 + 9.5 * np.log((1.5 - .25) / .1); a.axvspan(5, g - 4, color=ORANGE, alpha=.09); a.axvspan(g - 4, g, color=GREEN, alpha=.22); a.axvspan(g, 60, color=RED, alpha=.10)
    a.plot(x, y, color=INK, lw=4); a.axhline(1.5, color=RED, ls='--', lw=2); a.text(5.7, 1.6, 'höchstens 1,5 % Verlust' if D else 'at most 1.5% loss', color=RED, fontsize=14.5); a.plot(g - 2, .25 + .1 * np.exp((g - 24) / 9.5), 'o', ms=15, color='#12734c')
    for p, t, c in (((g + 1) / 2, 'verschenkt Leistung' if D else 'wastes capacity', '#B35C0C'), (g - 2, 'Grenzlast' if D else 'load\nlimit', '#12734c'), ((g + 60) / 2, 'verliert Korn' if D else 'loses grain', RED)): a.text(p, 3.55 if c != RED else .75, t if t != 'Grenzlast' else 'Grenz-\nlast', ha='center', va='center', fontsize=16, weight='bold', color=c)
    a.set_yticks(range(5)); a.set(xlim=(5, 60), ylim=(0, 4)); a.set_xlabel('Durchsatz (t/h), steigt mit der Fahrgeschwindigkeit' if D else 'throughput (t/h), rises with driving speed', fontsize=14.5); a.set_ylabel('Kornverlust (%)' if D else 'grain loss (%)', fontsize=14.5); a.tick_params(labelsize=12)


@_show
def teilflaeche(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; from matplotlib.colors import LinearSegmentedColormap; cm = LinearSegmentedColormap.from_list('n', ['#F6E3B4', '#9CC46B', '#2d6b2b']); fig, ax = plt.subplots(1, 3, figsize=figsize); fig.subplots_adjust(left=.01, right=.99, top=.86, bottom=.14, wspace=.05)
    Y, X = np.mgrid[0:60, 0:90]; f = .5 + .32 * np.sin(X / 17.) * np.cos(Y / 15.) + .2 * np.exp(-((X - 66) ** 2 + (Y - 18) ** 2) / 260.); karte = np.repeat(np.repeat(f[5::10, 5::10], 10, 0), 10, 1); r = np.random.default_rng(1); jetzt = f + .22 * np.exp(-((X - 25) ** 2 + (Y - 42) ** 2) / 130.); spur = np.repeat(jetzt[3::6], 6, 0) + 0
    for a, z, t, u in ((ax[0], karte, 'Karte' if D else 'Map', 'geplant im Winter, sieht den ganzen Schlag' if D else 'planned in winter, sees the whole field'), (ax[1], spur, 'Sensor', 'misst heute, kennt die Vorgeschichte nicht' if D else 'measures today, does not know the history'), (ax[2], .5 * karte + .5 * spur, 'Beides' if D else 'Both', 'Karte gibt vor, Sensor korrigiert' if D else 'map sets the target, sensor corrects')): a.imshow(z, cmap=cm, vmin=0, vmax=1.1, origin='lower', aspect='auto'); a.set_xticks([]); a.set_yticks([]); a.set_title(t, fontsize=18, weight='bold', pad=9); a.set_xlabel(u, fontsize=13, labelpad=9); [s.set_visible(True) for s in a.spines.values()]
    for a in ax[1:]:
        for y in range(6, 60, 6): a.axhline(y - .5, color='white', lw=1)


@_show
def modell_daten(L='de', figsize=(11.5, 4.4)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 8.8)
    N = [(3.9, 'Physik' if D else 'Physics', 'Kräfte, Leistung, Masse' if D else 'forces, power, mass', BLUE, 'gilt auch, wo nie\ngemessen wurde' if D else 'holds even where nobody\nhas measured'), (19.1, 'Daten' if D else 'Data', 'Versuche, Betrieb' if D else 'trials, operation', ORANGE, 'erfasst auch, was\nniemand erklären kann' if D else 'captures what nobody\ncan explain')]
    for x, t, u, c, v in N: kasten(ax, x, 6.6, 6.2, 2.2, t, c, 19, voll=True, unter=u); ax.text(x, 4.3, v, ha='center', va='center', fontsize=14.5, color='#333')
    kasten(ax, 11.5, 5.6, 6.4, 2.9, 'Digitaler\nZwilling' if D else 'Digital\ntwin', PURPLE, 20, voll=True); pfeil(ax, (7.1, 6.3), (8.2, 5.9), BLUE, 4); pfeil(ax, (15.9, 6.3), (14.8, 5.9), ORANGE, 4)
    kasten(ax, 11.5, 1.35, 9.6, 1.6, 'Einstellungen für heute' if D else 'Settings for today', GREEN, 17, unter='tausendmal probiert, ohne einen Halm zu mähen' if D else 'tried a thousand times without mowing a blade'); pfeil(ax, (11.5, 4.1), (11.5, 2.25), GREEN, 4)
