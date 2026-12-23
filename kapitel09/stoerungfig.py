# -*- coding: utf-8 -*-
"""Abbildungen für Kapitel 9. Grundlage: agrarfig.py. Signale sind simuliert. DE/EN über Parameter L."""
from agrarfig import *
from agrarfig import _show, _de, _leer


@_show
def signaturen(L='de', figsize=(11.5, 4.5)):
    """Vier Störungen und ihr Signalmuster."""
    D = L == 'de'; r = np.random.default_rng(7); x = np.linspace(0, 10, 300); z = lambda s=.035: np.convolve(r.normal(0, s, 304), np.ones(5) / 5, 'valid') * 1.6; g = lambda c, w: 1 / (1 + np.exp(-(x - c) / w))
    N = [('Verstopfung' if D else 'Blockage', 'Strom steigt,\nDrehzahl fällt' if D else 'current rises,\nspeed drops', .35 + .55 * g(5.5, .22) + z(), .85 - .5 * g(5.7, .25) + z(.02), 'Strom' if D else 'current', 'Drehzahl' if D else 'rotor'), ('Stumpfe Messer' if D else 'Blunt blades', 'Strom steigt langsam,\nüber Tage' if D else 'current creeps up\nover days', .30 + .042 * x + z(), .85 + z(.02), 'Strom' if D else 'current', 'Drehzahl' if D else 'rotor'),
         ('Festgefahren' if D else 'Stuck', 'Räder drehen,\nPosition steht' if D else 'wheels turn,\nposition stands still', .8 + z(.02), np.where(x < 5.5, .08 + .11 * x, .685) + z(.01), 'Radtempo' if D else 'wheels', 'Weg (GNSS)' if D else 'distance (GNSS)'), ('Blinder Sensor' if D else 'Blind sensor', 'Wert ändert sich\nnicht mehr' if D else 'value no longer\nchanges', np.where(x < 5.5, .5 + .22 * np.sin(x * 2.3) + z(.05), .5 + .22 * np.sin(5.5 * 2.3)), None, 'Abstand' if D else 'distance', '')]
    fig, ax = plt.subplots(1, 4, figsize=figsize); fig.subplots_adjust(left=.015, right=.985, top=.87, bottom=.25, wspace=.09)
    for a, (t, u, p, q, n, m) in zip(ax, N):
        a.axvspan(5.5 if t not in ('Stumpfe Messer', 'Blunt blades') else 7.5, 10, color=RED, alpha=.10); a.plot(x, p, color=ORANGE, lw=3.2)
        if q is not None: a.plot(x, q, color=BLUE, lw=3.2)
        a.set(xlim=(0, 10), ylim=(0, 1.22), xticks=[], yticks=[]); a.set_title(t, fontsize=17.5, weight='bold', pad=9); a.set_xlabel(u, fontsize=14.5, labelpad=8); a.text(.2, 1.12, n, color='#C2640F', fontsize=13, weight='bold', va='center'); a.text(9.8, 1.12, m, color=BLUE, fontsize=13, weight='bold', va='center', ha='right')


@_show
def eskalation(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    N = [('1  Selbst lösen' if D else '1  Fix it itself', 'zurücksetzen,\nneu versuchen' if D else 'back up,\ntry again', GREEN), ('2  Einschränken' if D else '2  Limit', 'langsamer,\nReihe auslassen' if D else 'slow down,\nskip a row', '#B8860B'), ('3  Sicher anhalten' if D else '3  Stop safely', 'Messer aus,\nBremse an' if D else 'blades off,\nbrake on', ORANGE), ('4  Mensch rufen' if D else '4  Call a human', 'sagen, was los ist\nund was versucht wurde' if D else 'say what is wrong\nand what was tried', PURPLE)]
    for i, (t, u, c) in enumerate(N): x, h = .4 + 4.35 * i, 2.3 + 1.25 * i; ax.add_patch(Rectangle((x, .5), 4.25, h, fc=c)); ax.text(x + 2.12, .5 + h - .65, t, ha='center', va='center', color='white', fontsize=16, weight='bold'); ax.text(x + 2.12, .5 + h - 1.62, u, ha='center', va='center', color='white', fontsize=13)
    ax.add_patch(FancyBboxPatch((18.6, .5), 4.0, 8.1, boxstyle='round,pad=0,rounding_size=.2', fc='#FDECEC', ec=RED, lw=4)); ax.add_patch(Circle((20.6, 6.6), 1.05, fc=RED, ec='#FFD54A', lw=7)); ax.text(20.6, 6.6, 'STOP', ha='center', va='center', color='white', fontsize=16, weight='bold'); ax.text(20.6, 4.55, 'Not-Halt' if D else 'Emergency\nstop', ha='center', va='center', fontsize=18, weight='bold', color=RED); ax.text(20.6, 2.6, 'keine Stufe:\nwirkt jederzeit,\nunabhängig vom\nRechner' if D else 'not a level:\nworks any time,\nindependent of the\ncomputer', ha='center', va='center', fontsize=13.5, color='#7a1f1f', linespacing=1.2)
    ax.text(.4, 8.3, 'So weit unten wie möglich lösen' if D else 'Solve it as far down as possible', fontsize=16, weight='bold', color='#444', va='center'); pfeil(ax, (.6, 4.0), (10.6, 7.3), '#999', 2.5)


@_show
def zustaende(L='de', figsize=(11.5, 4.5)):
    D = L == 'de'; fig, ax = _leer(figsize, 23, 9)
    N = [(3.2, 5.6, 'Normal', 'volles Tempo' if D else 'full speed', GREEN), (11.2, 5.6, 'Eingeschränkt' if D else 'Degraded', 'langsam, mit Vorsicht' if D else 'slow, with caution', '#B8860B'), (19.4, 5.6, 'Sicherer Halt' if D else 'Safe stop', 'Messer aus, wartet' if D else 'blades off, waiting', RED)]
    for x, y, t, u, c in N: kasten(ax, x, y, 5.4, 2.4, t, c, 18, voll=True, unter=u)
    pfeil(ax, (5.95, 6.1), (8.45, 6.1), INK, 2.8); ax.text(7.2, 7.75, 'ein Sensor\nfällt aus' if D else 'one sensor\nfails', ha='center', va='center', fontsize=14); pfeil(ax, (13.95, 6.1), (16.65, 6.1), INK, 2.8); ax.text(15.3, 7.75, 'zweiter fällt aus\noder Zweifel' if D else 'second one fails\nor in doubt', ha='center', va='center', fontsize=14)
    pfeil(ax, (8.45, 5.0), (5.95, 5.0), GREEN, 2.8); ax.text(7.2, 3.75, 'Sensor wieder\nplausibel' if D else 'sensor plausible\nagain', ha='center', va='center', fontsize=13.5, color='#12734c')
    ax.plot([19.4, 19.4, 3.2], [4.35, 1.6, 1.6], color=PURPLE, lw=2.8); pfeil(ax, (3.2, 1.6), (3.2, 4.35), PURPLE, 2.8); ax.text(11.3, 2.15, 'nur ein Mensch gibt wieder frei' if D else 'only a human can release it again', ha='center', va='center', fontsize=15.5, weight='bold', color=PURPLE)
    ax.text(11.3, .75, 'Wächter: Jeder Baustein meldet sich regelmäßig. Bleibt das Zeichen aus, geht es nach rechts.' if D else 'Watchdog: every component reports regularly. If the signal is missing, move to the right.', ha='center', va='center', fontsize=13.5, color='#444')
